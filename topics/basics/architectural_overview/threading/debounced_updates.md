<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 延迟和批量处理更新
<primary-label ref="2026.2"/>

<link-summary>DebouncedUpdates 是用于在时间窗口内批量处理事件并在延迟后执行的工具，替代了已弃用的 MergingUpdateQueue。</link-summary>

[`DebouncedUpdates`](%gh-ic%/platform/ide-core/src/com/intellij/util/ui/update/DebouncedUpdates.kt) 是用于在时间窗口内批量处理事件并在延迟后执行的工具。
它是围绕 Kotlin 通道构建的一个轻量级包装器，提供防抖、可选的去重以及测试工具。
它是已弃用 `MergingUpdateQueue` 的推荐替代方案。

> `DebouncedUpdates` 自 2026.2 版本起可用，并被标记为 `@ApiStatus.Experimental`。
> 它可以从 Kotlin 和 Java 中使用。
>
{style="note"}

典型使用场景包括：

- **响应 VFS 或编辑器事件** —— 通过 `BulkFileListener` 或文档变更触发的防抖通知，
  使得一次性保存多个文件仅触发一次更新
- **搜索字段防抖** — 每次按键都提交搜索请求，但仅在用户停止输入后才处理
- **批量处理重绘或无效化请求** — 收集在短时间内连续触发的多个请求，并一起处理，
  可选地按键进行去重
- **延迟执行耗时操作** — 将 SDK 检测、索引重建等昂贵操作推迟到系统空闲时执行

## 创建一个队列 {id="creating-a-queue"}

使用工厂方法之一创建队列。
结果必须作为字段或属性存储，因为这是用于排队项目和在测试中检查处理状态的句柄。

### `forScope`

将队列的生命周期与一个 `CoroutineScope` 绑定。
当作用域被取消时，队列停止处理。
当队列的生命周期应与一个 [服务作用域](coroutine_scopes.md#use-service-scopes) 一致时，这是最常见的选项：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@Service(Service.Level.PROJECT)
class MyService(cs: CoroutineScope) {
  private val updateQueue = DebouncedUpdates.forScope<Unit>(cs, "my-update", 500.milliseconds)
    .runLatest { doUpdate() }

  fun scheduleUpdate() = updateQueue.queue(Unit)
}
```

</tab>
<tab title="Java" group-key="java">

```java
@Service(Service.Level.PROJECT)
public final class MyService {
  private final UpdateQueue<Unit> updateQueue;

  public MyService(CoroutineScope cs) {
    updateQueue = DebouncedUpdates.<Unit>forScope(cs, "my-update", 500)
      .runLatest(ignored -> doUpdate());
  }

  public void scheduleUpdate() {
    updateQueue.queue(Unit.INSTANCE);
  }
}
```

</tab>
</tabs>

### `forComponent`

将队列的生命周期与一个 Swing 组件绑定。
当组件不可见时，处理会自动暂停；组件再次可见时，处理会自动恢复：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
class MyPanel : JPanel() {
  private val updateQueue = DebouncedUpdates.forComponent<Unit>(this, "my-panel-update", 300.milliseconds)
    .runLatest { refreshContent() }
}
```

</tab>
<tab title="Java" group-key="java">

```java
public final class MyPanel extends JPanel {
  private final UpdateQueue<Unit> updateQueue =
    DebouncedUpdates.<Unit>forComponent(this, "my-panel-update", 300)
      .runLatest(ignored -> refreshContent());
}
```

</tab>
</tabs>

### `cancelOnDispose`

可选地，使用 `forScope` 或 `forComponent` 创建的队列，当一个 [`Disposable`](%gh-ic%/platform/util/src/com/intellij/openapi/Disposable.java) 被释放时也可以被取消：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
DebouncedUpdates.forScope<Unit>(cs, "my-update", 500.milliseconds)
  .cancelOnDispose(disposable)
  .runLatest { doUpdate() }
```

</tab>
<tab title="Java" group-key="java">

```java
DebouncedUpdates.<Unit>forScope(cs, "my-update", 500)
  .cancelOnDispose(disposable)
  .runLatest(ignored -> doUpdate());
```

</tab>
</tabs>

## 执行模式 {id="execution-modes"}

### `runLatest`

仅执行延迟窗口内最近添加的一项。
中间项会被丢弃。
这是最常见的模式，适用于 UI 刷新、状态同步或搜索防抖。

从 Java 中，使用 `.withContext(...)` 显式指定执行分发器：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
private val updateQueue = DebouncedUpdates.forScope<Unit>(cs, "my-update", 300.milliseconds)
  .runLatest { withContext(Dispatchers.UI) { repaint() } }
```

</tab>
<tab title="Java" group-key="java">

```java
private final UpdateQueue<Unit> updateQueue = DebouncedUpdates.<Unit>forScope(cs, "my-update", 300)
  .withContext(CoroutinesKt.getUI(Dispatchers.INSTANCE))
  .runLatest(ignored -> repaint());
```

</tab>
</tabs>

### `runBatched`

收集延迟窗口内所有已排队的项，并将其作为 `List` 交付。
适用于所有事件必须被处理，而不仅仅是最后一项的情况：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
private val redrawQueue = DebouncedUpdates.forScope<RedrawRequest>(
  scope, "redraw", 300.milliseconds
)
  .restartTimerOnAdd(true)
  .runBatched { requests ->
    requests.distinctBy { it.document to it.line }
      .forEach { redraw(it.document, it.line, it.editor) }
  }
```

</tab>
<tab title="Java" group-key="java">

```java
private final UpdateQueue<RedrawRequest> redrawQueue =
  DebouncedUpdates.<RedrawRequest>forScope(scope, "redraw", 300)
    .restartTimerOnAdd(true)
    .runBatched(requests -> {
      requests.stream()
        .distinct()
        .forEach(r -> redraw(r.getDocument(), r.getLine(), r.getEditor()));
    });
```

</tab>
</tabs>

### `runBatchedDistinct`

类似于 `runBatched`，但通过相等性去重项，并将其作为 `Set` 交付：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
private val invalidationQueue = DebouncedUpdates.forScope<VirtualFile>(cs, "invalidate", 2000.milliseconds)
  .runBatchedDistinct { files -> invalidate(files) }
```

</tab>
<tab title="Java" group-key="java">

```java
private final UpdateQueue<VirtualFile> invalidationQueue =
  DebouncedUpdates.<VirtualFile>forScope(cs, "invalidate", 2000)
    .runBatchedDistinct(files -> invalidate(files));
```

</tab>
</tabs>

## 防抖模式 vs. 限流模式 {id="debounce-vs-throttle-mode"}

默认情况下，计时器在第一个项目被加入队列时启动（节流模式 — 无论新项目数量，均以固定间隔运行）。
设置 `.restartTimerOnAdd(true)` 切换到防抖模式 — 每收到一个新项目，计时器都会重置，
因此处理仅在静默期结束后进行：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// Debounce: process 500ms after the last keystroke
DebouncedUpdates.forComponent<Unit>(searchField, "search", 500.milliseconds)
  .restartTimerOnAdd(true)
  .runLatest { performSearch() }
```

</tab>
<tab title="Java" group-key="java">

```java
// Debounce: process 500ms after the last keystroke
DebouncedUpdates.<Unit>forComponent(searchField, "search", 500)
  .restartTimerOnAdd(true)
  .runLatest(ignored -> performSearch());
```

</tab>
</tabs>

## 测试 {id="testing"}

关键测试方法包括：

- `queue.waitForAllExecuted(timeout)` — 暂停或阻塞，直到所有队列中的项目被处理（建议在非EDT线程中使用）
- `queue.isAllExecuted` — 非阻塞检查，
  与 `PlatformTestUtil.waitWithEventsDispatching()` 配合使用

```kotlin
myService.scheduleUpdate()
updateQueue.waitForAllExecuted(5.seconds)
// assert results
```

## 从 `MergingUpdateQueue` 迁移到新模式 {id="migrating-from-mergingupdatequeue"}

`DebouncedUpdates` 覆盖了绝大多数 `MergingUpdateQueue` 的使用场景：
- 具有固定身份的更新（例如`Update.create("key") { ... }`） — 使用 `runLatest`，仅保留最新项目
- 没有固定身份、随时间累积的更新 — 使用 `runBatched` 或 `runBatchedDistinct`，并在批处理处理器中处理优先级或合并逻辑

仅在需要通过 `activate()`/`suspend()`/`resume()` 手动激活/暂停的情况下保留 `MergingUpdateQueue`。

| 在 (`MergingUpdateQueue`) 之前                                                           | 在 (`DebouncedUpdates`) 之后                                   |
|-----------------------------------------------------------------------------------------|--------------------------------------------------------------|
| `new MergingUpdateQueue(name, delay, true, component, this, component, true)`           | `DebouncedUpdates.forComponent(component, name, delay)`      |
| `new MergingUpdateQueue(name, delay, true, null, this)`                                 | `DebouncedUpdates.forScope(cs, name, delay)`                 |
| `.setRestartTimerOnAdd(true)`                                                           | `.restartTimerOnAdd(true)`                                   |
| `queue.queue(Update.create("key") { doWork() })`                                        | `queue.queue(Unit)` 与 `runLatest` 结合使用                         |
| `queue.queue(Update.create(item) { doWork(item) })`                                     | `queue.queue(item)` 与 `runBatched` 结合使用                        |
| `queue.flush()` 在测试中使用                                                                | `queue.waitForAllExecuted(5.seconds)`                        |

请参阅 [`DebouncedUpdates`](%gh-ic%/platform/ide-core/src/com/intellij/util/ui/update/DebouncedUpdates.kt) KDoc 获取完整的 API 参考。
