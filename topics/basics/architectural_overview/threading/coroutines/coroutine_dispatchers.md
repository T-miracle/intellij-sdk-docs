<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 协程调度器
<primary-label ref="2024.1"/>

<link-summary>IntelliJ 平台中协程调度器的说明。</link-summary>

<include from="coroutines_snippets.md" element-id="learnCoroutines"/>

协程始终在由 [`CoroutineContext`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.coroutines/-coroutine-context/) 表示的 [上下文](https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html) 中执行。
上下文中最重要的一部分是调度器，它决定了相应的协程在哪个线程或线程池上执行。

在 IntelliJ 平台中，协程在三个主要调度器上执行：
- [](#default-dispatcher)
- [](#io-dispatcher)
- [](#edt-dispatcher)

## 默认调度器 {id="default-dispatcher"}

[`Dispatchers.Default`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html) 调度器用于执行 CPU 密集型任务。

它确保并行运行的任务数量不超过 CPU 核心的数量。
在一台拥有 10 个 CPU 核心的机器上，一百个线程执行 CPU 密集型工作会导致线程竞争 CPU 时间和过度的线程切换。
这会使 IDE 实际上运行变慢，因此需要限制。
使用默认调度器（或其 [`limitedParallelism()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/limited-parallelism.html) 切片）可以保持一致的 CPU 负载。

## IO 调度器 {id="io-dispatcher"}

[`Dispatchers.IO`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html) 调度器用于执行文件读写、网络操作、外部进程执行等IO操作。

它必须在调用实际IO操作前的最深层位置使用，并在操作完成后立即退出。
示例：

<compare first-title="错误示例" second-title="正确示例" type="top-bottom">

```kotlin
suspend fun readDataFromFile(): Data {
  return withContext(Dispatchers.IO) {
    val fileName = computeFileName()
    val bytes = readFile(fileName)
    Data(parseBytes(bytes))
  }
}
```

```kotlin
suspend fun readDataFromFile(): Data {
  val fileName = computeFileName()
  val bytes = withContext(Dispatchers.IO) {
    readFile(fileName)
  }
  return Data(parseBytes(bytes))
}
```

</compare>

## EDT调度器 {id="edt-dispatcher"}

[`Dispatchers.EDT`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 调度器用于在Swing事件分派线程上执行UI操作。
`Dispatchers.EDT` 在上下文 [模态状态](threading_model.md#invoking-operations-on-edt-and-modality) 中调度到EDT。

### `Dispatchers.Main` 与 `Dispatchers.EDT` 的区别 {id="dispatchersmain-vs-dispatchersedt"}

在Kotlin中，UI相关操作的标准调度器是 [`Dispatchers.Main`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-main.html)。

<tabs>
<tab title="2025.1+">

在IntelliJ平台中，`Dispatchers.Main` 与 `Dispatchers.EDT` 存在差异：
1. 禁止在 `Dispatchers.Main` 中发起读写操作。
   `Dispatchers.Main` 是纯UI调度器，意外访问IntelliJ平台模型可能导致UI冻结。
2. `Dispatchers.Main` 在无法从协程上下文推断模态时，会使用 `any`[模态状态](threading_model.md#invoking-operations-on-edt-and-modality)。
   这有助于确保在使用 `Dispatchers.Main` 的库中提供进度保证。

</tab>

<tab title="早期版本">

在 IntelliJ 平台中，EDT 分发器也作为 `Dispatchers.Main` 安装，因此两者均可使用，但始终优先选择 `Dispatchers.EDT`。

</tab>
</tabs>

仅当协程是 IntelliJ 平台上下文无关的（例如即可以在 IntelliJ 平台上下文之外执行时）才使用 `Dispatchers.Main`。
如有疑问，请使用 `Dispatchers.EDT`。

## 分发器与线程 {id="dispatchers-vs-threads"}

分发器的概念是相对于线程的更高层次抽象。
虽然代码始终在线程上执行，但不要将分发器视为特定的线程实例。

单个协程在整个执行过程中并不绑定到同一线程。
可能出现协程在线程 A 上启动，挂起，最终在线程 B 上完成的情况，即使整个执行过程使用的是相同的分发器上下文。

考虑以下代码片段：

```kotlin
suspend fun doSomething() {
  val fetchedData = suspendingTask()
  withContext(Dispatchers.EDT) {
    updateUI(fetchedData)
  }
}

suspend fun suspendingTask(): Data {
  // fetch data from the internet
}
```

下图展示了一个可能的执行场景：

```mermaid
gantt
    dateFormat X
    %% do not remove trailing space in axisFormat
    axisFormat ‎
    section Thread 1
        suspendingTask() : 2, 3
    section Thread 2
        suspendingTask() : 0, 1
    section EDT
        updateUI() : 3, 4
```

代码的执行过程如下：
1. `suspendingTask` 在 **线程 2** 上启动并部分执行。
2. 当 `suspendingTask` 等待从互联网获取数据时，它被挂起。
3. 接收到数据后，`suspendingTask` 被恢复，但此时它在 **线程 1** 上执行。
4. 执行显式切换到 EDT 分发器，`updateUI` 在 EDT 上执行。


> 此行为可能导致依赖线程特定数据且假设其在相同线程上一致执行的代码出现意外后果。
>
{style="warning"}

<include from="snippets.topic" element-id="missingContent"/>
