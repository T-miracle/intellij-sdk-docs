<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 协程提示与技巧
<primary-label ref="2024.1"/>

<link-summary>高效使用协程的提示与技巧。</link-summary>

<include from="coroutines_snippets.md" element-id="learnCoroutines"/>

本节介绍高效使用协程的技术，并避免常见的陷阱。

## 在后台线程与 EDT 之间切换 {id="switching-between-the-background-threads-and-edt"}

避免在 Java 中常见的 `invokeLater` 风格：

```kotlin
launch(Dispatchers.EDT) {
  val uiData = collectUiData()
  // switch to Default:
  launch(Dispatchers.Default) {
    val result = compute(uiData)
    // switch to EDT again:
    launch(Dispatchers.EDT) {
      applyUiData(result)
    }
  }
}
```

推荐的方法：

```kotlin
launch(Dispatchers.EDT) {
  val uiData = collectUiData()
  // switch to Default:
  val result = withContext(Dispatchers.Default) {
    compute(uiData)
  }
  // this will be resumed on EDT automatically:
  applyUiData(result)
}
```

## 将任务调度到队列末尾 {id="dispatching-to-the-end-of-a-queue"}

在某些情况下，需要退出当前的 EDT 事件，并在队列中所有事件处理完毕后继续执行。
在非协程上下文中，可以像以下代码片段所示那样实现：

```kotlin
invokeLater {
  step1()
  invokeLater {
    step2()
    invokeLater {
      step3()
    }
  }
}
```

在协程上下文中，使用以下方法：

```kotlin
withContext(Dispatchers.EDT) {
  step1()
  yield() // suspends here, dispatches the following block again on EDT
  step2()
  yield()
  step3()
}
```

此方法适用于任何顺序调度器，例如使用 `Dispatchers.Default.limitedParallelism(1)` 创建。

对于 [`runBlockingCancellable`](launching_coroutines.md#using-runblockingcancellable) 同样适用：

```kotlin
runBlockingCancellable {
  println(1)
  launch {
    print(2)
    yield()
    print(3)
  }
  print(4)
  yield()
  print(5)
  yield()
  print(6)
}
// Output: 142536
```

## 使用固定延迟调度任务 {id="scheduling-tasks-with-a-fixed-delay"}

协程中没有 `scheduleWithFixedDelay()`，因为它可以轻松通过以下代码片段实现：

```kotlin
val job = coroutineScope.launch {
  delay(initialDelayMs)
  while (true) {
    action() // can be suspending as well
    delay(delayMs)
  }
}
```

当任务不再需要时，请记得取消已启动的协程：

```kotlin
job.cancel()
```

或者取消整个作用域：

```kotlin
coroutineScope.cancel()
```

## 限制调度器并行度 {id="limiting-dispatcher-parallelism"}

每次调用 [`limitedParallelism()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/limited-parallelism.html) 都会创建一个新的独立调度器实例，实际上并未限制并行度：

```kotlin
suspend fun doSomething() {
  withContext(Dispatchers.Default.limitedParallelism(3)) {
    // ...
  }
}
```

相反，请将调度器实例存储到一个静态属性中，并将其作为上下文使用：

```kotlin
private val myDispatcher = Dispatchers.Default.limitedParallelism(3)

suspend fun doSomething() {
  withContext(myDispatcher) {
    // ...
  }
}
```

> 不要使用 `limitedParallelism(1)` 进行代码同步。
> 请使用 [`Mutex`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.sync/-mutex/) 代替。
>
{style="warning"}

## 更改模式状态 {id="changing-modality-state"}

避免在运行中的协程中间使用 [更改模态状态](threading_model.md#invoking-operations-on-edt-and-modality)：

```kotlin
cs.launch {
  // ...
  withContext(Dispatchers.EDT + ModalityState.any().asContextElement()) {
    // ...
  }
}
```

在启动协程时，将模式状态添加到上下文中：

```kotlin
cs.launch(ModalityState.current().asContextElement()) {
  // ...
  withContext(Dispatchers.EDT) {
    // ...
  }
}
```

协程可能是在 EDT 接收到用户事件的响应下启动的，此时 `ModalityState.current()` 是可用的。

如果协程是从后台线程启动的，那么它本身就不应被在无关的对话框上调用。
缺乏上下文模式状态实际上等同于指定 `ModalityState.nonModal()`。
