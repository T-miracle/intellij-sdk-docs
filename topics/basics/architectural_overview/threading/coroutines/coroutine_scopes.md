<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 协程作用域
<primary-label ref="2024.1"/>

<link-summary>IntelliJ 平台中协程作用域的说明。</link-summary>

<include from="coroutines_snippets.md" element-id="learnCoroutines"/>

Kotlin 的协程遵循结构化并发原则。
这意味着每个协程都在一个特定的 [CoroutineScope](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/) 中运行，该作用域定义了协程的生命周期。
这确保了协程不会丢失或泄漏。
外层作用域只有在其所有子协程完成之后才会完成。
外层作用域的取消也会导致其所有子协程被取消。
结构化并发确保代码中的任何错误都能被正确报告且不会丢失。

## IntelliJ 平台作用域 {id="intellij-platform-scopes"}

IntelliJ 平台提供了特殊的协程作用域，以帮助确保从平台或插件代码中运行的协程具有正确的结构化并发。
取消后，平台会等待每个作用域的完成。
使用正确的父作用域可确保当子协程不再需要时会被正确取消，从而防止资源泄漏。

以下图表展示了作用域及其父子关系：

![IntelliJ 平台协程作用域](intellij_platform_coroutine_scopes.svg)

图中展示的所有作用域都是 [监控作用域](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/supervisor-scope.html) —— 它们会忽略子作用域的失败。

每个协程作用域只能有一个实际的父作用域，由实线箭头指向。
虚线箭头指向虚构的父级，这些父级遵循实际的协程父-子语义：
- 父作用域在其自身取消时会取消其子作用域；
- 父作用域在等待其子作用域完成之前，不会认为自己已完成；
- 失败的子作用域会取消其父作用域（但实际上由于展示的作用域是监督者，这一行为并未发生）；

**Application×Plugin** 和 **Project×Plugin** 是 [交集作用域](#intersection-scopes)，拥有两个语义父级（实际父级和虚构父级）。

### 主作用域 {id="main-scopes"}

- **Root** - 根作用域覆盖所有协程。
  这是通过 [`runBlocking`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html) 协程构建器启动的标准根作用域。

- **Application** - 与 [`Application`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java) 容器（组件管理器）生命周期相关联的作用域。
  在应用关闭时会被取消。
  这会触发 **Application×Plugin** 作用域的取消，随后其子作用域，包括 **Project×Plugin** 作用域。

- **Project** - 一个与 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java) 容器（组件管理器）生命周期相关的作用域。
  当项目被关闭时，该作用域会被取消。
  这会触发 **Project×Plugin** 作用域的取消，随后其子作用域。

- **Plugin** - 一个与插件生命周期相关的作用域。
  当相应插件被卸载时，该作用域会被取消。
  这会触发 **Application×Plugin** 作用域的取消，随后其子作用域，包括 **Project×Plugin** 作用域。

### 交集作用域 {id="intersection-scopes"}

- **Application×Plugin** - 一个为 **Application** 和 **Plugin** 作用域交集的范围。
  当应用程序关闭或相应插件被卸载时，该作用域会被取消。
  这会触发其子作用域以及 **Project×Plugin** 作用域的取消，随后其子作用域。
- **Project×Plugin** - 一个既是 **Project** 又是 **Plugin** 作用域的交集。
  当项目关闭或相应插件卸载时，该作用域会被取消。

交集作用域使得创建生命周期受限于应用/项目和插件生命周期的协程成为可能，例如
插件提供的应用/项目 [服务](plugin_services.md)。

### 服务作用域 {id="service-scopes"}

<snippet id="serviceScopes">

**应用服务** 和 **项目服务** 范围分别绑定到应用和项目 [服务](plugin_services.md#types) 生命周期。
它们是 [](coroutine_scopes.md#intersection-scopes) 的子级，这意味着当应用/项目关闭或插件卸载时，它们会被取消。

服务范围通过构造函数注入提供给服务。支持以下构造函数签名：

- `MyService(CoroutineScope)` 用于应用和项目服务
- `MyProjectService(Project, CoroutineScope)` 用于项目服务

每个服务实例都会收到自己的范围实例。注入的范围上下文包含 [`Dispatchers.Default`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html) 和 [`CoroutineName(serviceClass)`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-name/)。

完整示例请参阅 [](launching_coroutines.md#launching-coroutine-from-service-scope)。

</snippet>

## 使用正确的作用域 {id="using-a-correct-scope"}

### 使用服务作用域 {id="use-service-scopes"}

如果插件需要在协程中运行一些代码，大多数情况下推荐的做法是创建一个单独的 [服务](plugin_services.md)，该对象通过构造函数接收其 [自定义作用域](#service-scopes)，并在该作用域中启动协程。
此方法确保使用了正确的作用域，防止泄漏，并避免错误地取消作用域及意外终止所有（例如、应用或项目的）协程。

> 请注意，自 2024.2 版本起，`AnAction.actionPerformed()` 逻辑可以在 [当前线程协程作用域](launching_coroutines.md#using-currentthreadcoroutinescope) 中执行。
>
{style="note"}

请参阅 [](launching_coroutines.md) 部分以获取详细信息。

> 以下部分描述了如果错误地使用协程作用域可能会出现的问题。
> 这有助于更好地理解平台作用域，以及为何必须使用上述 [服务化方法](#use-service-scopes)。
>
{style="warning"}

### 不要使用应用/项目作用域 {id="do-not-use-applicationproject-scope"}

应用和项目作用域通过 `Application.getCoroutineScope()` 和 `Project.getCoroutineScope()` 暴露出来。
绝不要使用这些方法，因为它们已被弃用，未来将被移除。

使用这些作用域很容易导致项目或插件类泄漏。

1. 项目泄漏：
    ```kotlin
    application.coroutineScope.launch {
      project.getService(PsiDirectoryFactory::class.java)
    }
    ```
    关闭项目会取消其作用域。
    应用作用域仍然保持活跃，项目发生泄漏。

    ```mermaid
    gantt
        dateFormat X
        %% do not remove trailing space in axisFormat
        axisFormat ‎
        section Lifetimes
            Application Scope : 0, 10
            Project Scope     : done, 2, 8
            Project leak      : crit, 4, 10
    ```

2. 插件泄漏：
    ```kotlin
    project.coroutineScope.launch {
      project.getService(MyPluginService::class.java)
    }
    ```
    卸载插件会取消其作用域。
    项目作用域仍然保持活跃，插件类发生泄漏。

    ```mermaid
    gantt
        dateFormat X
        %% do not remove trailing space in axisFormat
        axisFormat ‎
        section Lifetimes
            Project Scope        : 0, 10
            Plugin Scope         : done, 2, 8
            MyPluginService leak : crit, 4, 10
    ```

### 不要使用交集作用域 {id="do-not-use-intersection-scopes"}

没有 API 可以获取 **Application×Plugin** 和 **Project×Plugin** [交集作用域](#intersection-scopes)，
但假设存在一个暴露 **Project×Plugin** 作用域的方法：

```kotlin
/**
 * Returns the correct intersection scope for the project and plugin
 * by a given plugin class.
 */
fun Project.getCoroutineScope(pluginClass: Class<*>): CoroutineScope
```

使用此作用域可能导致插件泄漏：

```kotlin
project.getCoroutineScope(PluginBService::class.java).launch {
  project.getService(PluginAService::class.java)
}
```

卸载插件 A 会取消其作用域。
**Project × Plugin B** 的作用域仍保持活跃，插件 A 的类将被泄漏。

```mermaid
gantt
    dateFormat X
    %% do not remove trailing space in axisFormat
    axisFormat ‎
    section Lifetimes
        Application Scope                               : done, 0, 10
        Project Scope                                   : done, 2, 9
        Plugin A Scope                                  : active, done, 1, 6
        Project × Plugin A Scope                        : active, done, 2, 6
        Plugin B Scope                                  : 4, 10
        Project × Plugin B Scope                        : 4, 9
        PluginAService leak                             : crit, 5, 9
        Correct PluginAService lifetime should end here : active, milestone, 6, 6
```

<include from="snippets.topic" element-id="missingContent"/>
