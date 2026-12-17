<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 启动协程
<primary-label ref="2024.1"/>

<link-summary>从不同上下文启动协程的技术。</link-summary>

<include from="coroutines_snippets.md" element-id="learnCoroutines"/>

在 IntelliJ 平台中，协程可以通过以下几种方式启动：
1. [具有自身作用域的服务](#launching-coroutine-from-service-scope).
2. [`currentThreadCoroutineScope`](#using-currentthreadcoroutinescope) 函数用于 [执行操作](action_system.md#overriding-the-anactionactionperformed-method)。
3. [`runBlockingCancellable`](#using-runblockingcancellable) 函数。（不推荐）

## 从服务作用域启动协程 {id="launching-coroutine-from-service-scope"}

推荐的方法是创建一个 [服务](plugin_services.md)，通过构造函数注入接收 [其作用域](coroutine_scopes.md#service-scopes)，并在服务方法中启动协程。
注意，虽然创建服务实例会分配额外资源，但使用专用服务和作用域仍然是轻量且从根本上安全的协程启动方案。
尽可能使用该方法。

模式如下：

<tabs>
<tab title="应用服务">

```kotlin
@Service
class MyApplicationService(
  private val cs: CoroutineScope
) {
  fun scheduleSomething() {
    cs.launch {
      // do something
    }
  }
}
```

</tab>
<tab title="项目服务">

```kotlin
@Service(Service.Level.PROJECT)
class MyProjectService(
  private val project: Project,
  private val cs: CoroutineScope
) {
  fun scheduleSomething() {
    cs.launch {
      // do something
    }
  }
}
```

</tab>
</tabs>

注入的作用域是为每个服务创建的，因此每个实例都有一个独立的作用域，且共享一个 [交集作用域](coroutine_scopes.md#intersection-scopes) 作为父作用域。
当容器（应用/项目）关闭或插件卸载时，注入的作用域会被取消。

## 使用 `currentThreadCoroutineScope` {id="using-currentthreadcoroutinescope"}

在 [`AnAction.actionPerformed()`](action_system.md#overriding-the-anactionactionperformed-method) 中执行的操作行为可以通过 [`currentThreadCoroutineScope`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 在协程中运行：

```kotlin
internal class MyAction : AnAction() {
  override fun actionPerformed(e: AnActionEvent) {
    val file = e.getData(LangDataKeys.PSI_FILE) ?: return
    currentThreadCoroutineScope().launch {
      // use suspending APIs:
      val targets = readAction {
        // do something in read
      }
      withContext(Dispatchers.EDT) {
        // show some UI
      }
    }
  }
  // ...
}
```

与 [服务作用域](#launching-coroutine-from-service-scope) 方法相比，使用 `currentThreadCoroutineScope()` 使 Action System 基础设施能够控制启动的协程，并在需要时取消它。
在服务作用域的情况下，基础设施代码无法控制从操作中启动的协程，因为服务作用域是“更全局”的，并且比操作触发器存在时间更长。

## 使用 `runBlockingCancellable` {id="using-runblockingcancellable"}

> 使用 `runBlockingCancellable` 不被推荐。
> 尽可能使用 [服务作用域](#launching-coroutine-from-service-scope)。
>
{style="warning"}

在标准的基于协程的应用程序中，阻塞代码与挂起代码之间的桥梁是 [`runBlocking`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html) 函数。

在 IntelliJ 平台中，类似目的由 [`runBlockingCancellable`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 函数实现。
除了与 `runBlocking` 具有相同语义外，当当前进度指示器或当前任务被取消时，操作也会被取消。

<include from="snippets.topic" element-id="missingContent"/>
