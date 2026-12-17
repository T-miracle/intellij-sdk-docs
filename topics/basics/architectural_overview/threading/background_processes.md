<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 后台任务

<link-summary>后台任务是在后台线程上执行的计算，可能被中断，并可跟踪其进度。</link-summary>

后台任务是通常在后台线程上执行的耗时计算。
IntelliJ 平台广泛执行后台任务，并为插件提供了两种主要运行方式：
- [进度 API](#progress-api)，支持取消任务并跟踪其进度
- [`Application.executeOnPooledThread()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java) 方法，用于运行不需要进度跟踪的后台任务

## 进度 API {id="progress-api"}
<primary-label ref="obsolete-2024.1"/>

> 靶向 2024.1+ 的插件应使用 [Kotlin 协程](kotlin_coroutines.md)，这是一种更高效的解决方案，并内置了取消机制。
>
> 请参阅 [](execution_contexts.topic) 以获取在不同上下文中使用的基于协程的 API。
>
{style="warning" title="使用 Kotlin 协程"}

进度 API 允许在 BGT 上运行进程，以模态（对话框）、非模态（显示在状态栏中）或不可见的进度形式。
它还支持进程取消和进度跟踪（以已完成工作的分数或文本形式）。

关键类包括：
- [`ProgressManager`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/ProgressManager.java) – 提供执行和管理后台进程的方法。
- [`ProgressIndicator`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/ProgressIndicator.java) – 与运行中的进程相关联的对象。
  它允许取消进程，并可选地跟踪其进度。
  任何时候都可以通过 `ProgressManager.getProgressIndicator()` 获取当前线程的指示器。

  存在许多 `ProgressIndicator` 实现，其中最常用的是：
  - [`EmptyProgressIndicator`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/EmptyProgressIndicator.java) – 不可见（忽略与文本/分数相关的功能），仅用于取消跟踪。
    会记住其创建的 [模态状态](threading_model.md#invoking-operations-on-edt-and-modality)。
  - [`ProgressIndicatorBase`](%gh-ic%/platform/analysis-impl/src/com/intellij/openapi/progress/util/ProgressIndicatorBase.java) – 不可见，但可以通过子类化使其可见。
    存储文本或分数，并允许获取它们，可能在 UI 中显示。
    默认为非模态。
  - [`ProgressWindow`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/progress/util/ProgressWindow.java) – 显示进度，可以是模态或后台模式。
    通常不会直接创建，而是在 `ProgressManager.run` 方法内部实例化。
  - [`ProgressWrapper`](%gh-ic%/platform/core-impl/src/com/intellij/openapi/progress/util/ProgressWrapper.java) – 包装一个现有的进度指示器，通常是为了在具有相同取消策略的另一个线程中运行。
    使用 [`SensitiveProgressWrapper`](%gh-ic%/platform/core-impl/src/com/intellij/concurrency/SensitiveProgressWrapper.java) 可以使另一个线程的指示器独立于主线程进行取消。

- [`Task`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/Task.java) – 封装一个要执行的操作。
  参阅 `Task` 的内部子类，了解后台可运行、模态及其他基础任务类。

### 启动 {id="starting"}

被封装在 `Task` 内的后台进程可以被排队运行。
示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
object : Task.Backgroundable(project, "Synchronizing data", true) {
  override fun run(indicator: ProgressIndicator) {
    // operation
  }
}
  .setCancelText("Stop loading")
  .queue()
```
</tab>
<tab title="Java" group-key="java">

```java
new Task.Backgroundable(project, "Synchronizing data", true) {
  public void run(ProgressIndicator indicator) {
    // operation
  }
}
  .setCancelText("Stop loading")
  .queue();
```
</tab>
</tabs>

> 为了在自定义进度指示器下运行一个可后台执行的任务，例如，`EmptyProgressIndicator` 用于隐藏进度，请使用：
>   ```kotlin
>   ProgressManager.getInstance()
>       .runProcessWithProgressAsynchronously(
>           backgroundableTask, EmptyProgressIndicator())
>   ```
> 注意，应避免从用户界面中隐藏进度，因为这可能会破坏 [UX](plugin_user_experience.md)。

`ProgressManager` 还允许运行未被 `Task` 包装的 `Runnable` 和 `Computable` 实例，通过多个 `run*()` 方法。
示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
ProgressManager.getInstance().runProcessWithProgressSynchronously(
    ThrowableComputable {
      // operation
    },
    "Synchronizing data", true, project
)
```
</tab>
<tab title="Java" group-key="java">

```java
ProgressManager.getInstance().runProcessWithProgressSynchronously(
    () -> {
      // operation
    },
    "Synchronizing data", true, project
);
```
</tab>
</tabs>

### 取消 {id="cancellation"}

进度 API 最重要的特性是，如果计算结果变得无关，则可以取消该过程。
取消可以通过用户操作（点击取消按钮）或在代码中实现，当当前操作因项目中的某些变更而变得过时。
示例：

- 取消符号使用搜索（由用户触发的取消）：
  1. 用户在大型项目中触发 <control>Find Usages</control> 操作。
  2. 结果正在被计算，并逐步呈现给用户。
  3. 用户看到他们感兴趣的位置，或者意识到他们不再需要这些结果了。
  4. 用户在状态栏点击取消按钮，该操作被取消。
- 代码补全（从代码中取消）：
  1. 用户在编辑器中输入一个字母。
  2. 开始计算代码补全的结果。
  3. 用户输入另一个字母。
  4. 在第 2 步中启动的计算现在已过时，并被取消，以开始为新输入计算结果。

在插件代码中准备处理取消请求对于节省 CPU 资源和保持 IDE 响应性至关重要。

#### 请求取消 {id="requesting-cancellation"}

过程可以通过调用 `ProgressIndicator.cancel()` 来标记为已取消。
此方法由启动该过程的基础设施调用，例如当提到的取消按钮被点击时，或由负责触发代码补全的代码调用。

`cancel()` 方法会将进程标记为已取消，实际取消操作则由正在运行的操作自行完成。
请参阅下文关于如何处理取消的说明。

#### 取消处理 {id="handling-cancellation"}

在运行过程的代码中，通过调用 `ProgressIndicator.checkCanceled()` 或 `ProgressManager.checkCanceled()` 来处理取消，如果当前上下文中没有可用的指示器实例。

如果该进程是 [被标记为已取消](#requesting-cancellation)，则调用 `checkCanceled()` 会抛出一个特殊的未检查异常 [`ProcessCanceledException`](%gh-ic%/platform/util/base/multiplatform/src/com/intellij/openapi/progress/ProcessCanceledException.kt)（PCE），实际的取消操作由此触发。
该异常并不代表任何错误，仅用于方便地处理取消操作。
它允许在调用栈的深层取消进程，而无需在每一层都处理取消操作。

PCE 由启动该进程的基础设施处理，必须绝不能记录或吞掉。
如果出于某种原因需要捕获它，必须重新抛出。
使用检查（inspection）
<control>Plugin DevKit | Code | Cancellation exception handled incorrectly</control> (2024.3)
（以前名为 <control>'ProcessCanceledException' handled incorrectly</control>（2023.3））。

所有与 [PSI](psi.md) 或其他后台进程交互的代码，都必须准备在任意时刻被抛出 PCE。

**`checkCanceled()` 应该由运行中的操作频繁调用**，以确保进程的平滑取消。
PSI 内部有很多 `checkCanceled()` 调用。
如果进程执行长时间的非 PSI 活动，应在每个 _Nth_ 循环迭代中插入显式的 `checkCanceled()` 调用，以确保其频繁发生。
使用检查 <control>Plugin DevKit | Code | Cancellation check in loops</control>（2023.1）。

> 从 `checkCanceled()` 抛出 PCE 可在 [内部模式](enabling_internal.md) 中禁用（例如在调试代码时）通过调用：
> - <ui-path>Tools | Internal Actions | Skip Window Deactivation Events</ui-path> (2023.2+)
> - <ui-path>Tools | Internal Actions | Disable ProcessCanceledException</ui-path>（预-2023.2 版本）
>
{style="note" title="禁用 ProcessCanceledException"}

### 追踪进度 {id="tracking-progress"}

向用户显示进度是通过：
- `ProgressIndicator`- 如果当前上下文中可用
- `ProgressManager`- 如果当前上下文中没有指示器实例

使用 `ProgressIndicator` 报告进度时，可采用以下方法：
- `setText(String)`- 设置显示在进度条上方的进度文本
- `setText2(String)`- 设置显示在进度条下方的进度详情文本
- `setFraction(double)`- 设置进度比例：一个介于 0.0（无）到 1.0（全部）之间的数值，反映已完成工作的比例。
  仅适用于确定性指示器。
  比例应为用户提供剩余时间的预估。
  如果这不可行，请考虑将进度设置为不确定状态。
- `setIndeterminate(boolean)` – 标记进度为不确定（用于无法估算工作量的过程）或确定（用于可以使用 `setFraction(double)` 显示已完成工作比例的过程）。

`ProgressManager` 允许通过 `progress()`/`progress2()` 方法报告进度文本，这些方法是 `ProgressIndicator.setText()`/`setText2()` 的对应方法。
此外，它暴露了 `ProgressIndicator.getProgressIndicator()` 方法，用于获取与当前线程关联的指示器实例。

## 在 2025.1 之前：`ProcessCanceledException` 与 调试 {id="pre-20251-processcanceledexception-and-debugging"}

有时，插件开发者在调试会话中检查代码时，会在 `checkCanceled()` 中抛出 PCE。
如果开发者尝试单步越过某行代码，而该行抛出 PCE（可能来自深层调用栈），则调试器下一次停止的位置将是捕获/finally 块，该块拦截了该异常。
这严重破坏了开发者的开发流程，因为分析必须重新开始。

> 安装了 Plugin DevKit 插件后，调试器在单步执行和求值过程中将自动防止抛出 PCE，无需额外操作。
>
{title="2025.1+"}

可通过启用 [内部模式](enabling_internal.md) 中的某个操作来避免这种情况：

<tabs>
<tab title="2023.2+">

<ui-path>Tools | Internal Actions | Skip Window Deactivation Events</ui-path>

禁用操作窗口的失活事件。
这有助于避免因关闭 IDE 开发实例窗口而引发的 PCE。
例如，当 IDE 窗口被失活时，它会关闭补全弹出窗口，从而取消补全过程。

</tab>

<tab title="早期版本">

<ui-path>Tools | Internal Actions | Disable ProcessCanceledException</ui-path>

禁用操作抛出 `ProcessCanceledException`。

</tab>
</tabs>

<include from="snippets.topic" element-id="missingContent"/>
