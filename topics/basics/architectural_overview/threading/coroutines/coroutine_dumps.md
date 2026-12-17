<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 协程转储
<primary-label ref="2024.1"/>

<link-summary>协程转储格式说明。</link-summary>

<include from="coroutines_snippets.md" element-id="learnCoroutines"/>

<ui-path>Help | Diagnostic Tools | Dump Threads</ui-path> 操作会生成一个线程转储，这在调查卡死或死锁问题时非常有用。
线程转储包含转储创建时刻存在的所有应用程序线程和协程。

## 协程转储格式 {id="coroutine-dump-format"}

协程转储格式为：

```text
- parent coroutine header
	at stackframe
	at stackframe
	...
	- child coroutine 0 header
		at stackframe
		at stackframe
		...
		- grandchild coroutine header
			at stackframe
			at stackframe
			...
	- child coroutine 1 header
	- child coroutine 2 header
		at stackframe
		at stackframe
		...
```

每个协程条目以 `-` 字符开始。
缩进表示父-子关系。
协程条目可能不包含堆栈跟踪（参见 `child coroutine 1 header`），因为它没有可执行体，或者尚未开始执行。

一个协程头部示例：

```text
-[x5 of] "my task":StandaloneCoroutine{Active}, state: SUSPENDED [ComponentManager(ApplicationImpl@xxxxxxxx), Dispatchers.EDT]
```

其格式如下：

```text
-[xN of] "name":CoroutineClass{JobState}, state: STATE [context]
```

### `[xN of]`

某个子树重复出现 N 次（仅在 N > 1 时显示）。

### `name`

协程名称。

特别名称：
- `ApplicationImpl@xxxxxxxx container` - 应用程序协程。
- `ProjectImpl@xxxxxxxx container` - 项目协程。
- `com.intellij.*.AClass` - 与某个特定类实例、例如、扩展或服务绑定的协程。
  未命名的协程难以识别，因此建议将 `CoroutineName(someName)` 添加到协程上下文之中。
- `(a x b)` - 协程 `a` 和 `b` 的交集，例如`(ApplicationImpl@56422718 x com.example.myplugin)` 是应用与插件作用域的交集。
  参阅 [](coroutine_scopes.md#intersection-scopes)。

### `CoroutineClass{JobState}`

协程的 `toString()`：
- `CoroutineClass` - 一个协程类。
  显著值：
    - `StandaloneCoroutine` 和 `LazyStandaloneCoroutine` 由 [`launch`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html) 创建。
    - `DeferredCoroutine` 和 `LazyDeferredCoroutine` 由 [`async`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 创建。
    - `BlockingCoroutine` 由 [`runBlockingCancellable()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 创建。
    - `ProducerCoroutine` 由 [`produce`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/produce.html) 创建。
    - `ChildScope` 由 [`childScope`](%gh-ic%/platform/util/coroutines/src/coroutineScope.kt) 创建。
- `JobState` - 协程 `Job` 的状态。
  可能的状态及状态转移可在 [`Job`'s KDoc](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/) 中找到。

### `state: STATE`

协程的状态。

可能的状态：
- `CREATED` - 协程已创建但尚未启动。
- `SUSPENDED` - 协程已执行至堆栈跟踪中的最后帧。
  这是它上次运行的位置。
- `RUNNING` - 协程当前正由一个线程执行。
  其堆栈跟踪反映了协程当前正在执行的操作（可能正在等待某个事件，否则除非执行大量 CPU 密集型任务，否则很少看到 `RUNNING` 协程）。

### `[context]`

一个协程上下文。
上下文元素之间用 `,` 分隔。

重要的上下文元素：
- `no parent and no name` 来自启动追踪器。
  它不应出现在应用或项目协程及其子协程中。
- `ComponentManager(ApplicationImpl@xxxxxxxx)`- 应用或项目，作为协程的父协程。
- `BlockingEventLoop`, `Dispatchers.Default`, `Dispatchers.IO`, `LimitedDispatcher`, `Dispatchers.EDT` - a [协程分发器](coroutine_dispatchers.md).
  缺失意味着 [Dispatchers.Default](coroutine_dispatchers.md#default-dispatcher)。
- `ModalityState.xxx`- 模态状态。
  缺失意味着 [`ModalityState.nonModal()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ModalityState.java)。

  当 EDT 处于模态状态时，所有非模态协程都会被挂起，直到模态状态结束，EDT 也会同时恢复为非模态状态。

  一些 `RUNNING` 协程可能在 `invokeAndWait` 调用中被阻塞，这意味着 `invokeAndWait` 为其中一个协程使用了非模态的默认模态状态，原因有两个：
    - 协程在其上下文中包含正确的模态状态，但 `invokeAndWait` 并未察觉到这一点
    - 一个模态协程等待另一个无关的协程，而该协程又需要非模态的EDT线程来完成。

  在常规线程转储和阻塞代码中也能发现相同问题，但协程是挂起而非阻塞线程，因此只能观察到最后的帧，而这通常已足够。

<include from="snippets.topic" element-id="missingContent"/>
