<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Kotlin 协程
<primary-label ref="2024.1"/>

<link-summary>Kotlin 协程在 IntelliJ 平台中的介绍。</link-summary>

IntelliJ 平台是一个多线程环境，用于执行许多异步和非阻塞任务，以避免 UI 冻结。
这些任务通常在后台线程中执行，这是 JVM 世界中的标准做法。

自版本 1.1 起，[Kotlin](using_kotlin.md) 引入了协程作为对线程的轻量级且更简洁的抽象，使其能够更高效地被使用。
IntelliJ 平台已开始在其 API 和内部代码中采用协程，自 2024.1 版本起，建议优先使用协程而非线程。

> 插件 _必须_ 使用内置的 Kotlin 协程库，详情参阅 [](using_kotlin.md#coroutinesLibraries)。
>
{style="warning"}

### 协程的优势 {id="coroutines-advantages"}

协程轻量化的根本原因在于它们不绑定到操作系统原生线程，而 JVM 线程是绑定的。
这使得内存消耗更少，上下文切换更高效，从而让平台和插件表现更出色。
例如，在标准计算机上运行 100,000 个协程是完全可行的，而使用线程则会导致 `OutOfMemoryError`。

除了性能之外，使用协程还有更多优势：
- 协程极大地简化了编写非阻塞代码的方式。
  以往需要通过难以理解、实现和维护的回调函数来实现的功能，使用协程后看起来就像普通的顺序/命令式代码。
- 协程允许实现结构化并发（协程可以创建子协程），从而方便地管理并发任务的生命周期和错误处理。
  例如，取消父协程会自动取消所有子协程。
- 在 [UI 和后台线程](threading_model.md) 之间切换代码部分的执行非常简单。

### Java 互操作性 {id="java-interoperability"}

协程提供的 Java 互操作性非常有限，基于协程的 API 无法在 Java 代码中被充分使用。

Kotlin 协程对 IntelliJ 平台来说是相对较新的特性，目前尚未广泛应用于公开 API 中。
未来，基于协程的 API 数量将增加，仅使用 Java 可能不足以实现一个功能完整的插件。
需要使用 [Kotlin](using_kotlin.md)，至少部分地，例如，实现基于协程的 [扩展点](plugin_extension_points.md)。

## 学习资源 {id="learning-resources"}

在进入接下来与协程相关的部分之前，强烈建议先阅读以下资源。
这将有助于理解协程并熟练掌握可用的 API：

- [官方 Kotlin 协程指南](https://kotlinlang.org/docs/coroutines-guide.html)
- Roman Elizarov（Kotlin 协程架构师）的 KotlinConf 讲座：
  - [协程简介](https://www.youtube.com/watch?v=_hfBv0a09Jc)
  - [JVM 上协程的深入解析](https://www.youtube.com/watch?v=YrrUCSi72E8)
  - [实践中使用协程](https://www.youtube.com/watch?v=a3agLJQ6vt8)
  - [使用 Flow 实现异步数据流](https://www.youtube.com/watch?v=tYcqn48SMT8)

<include from="snippets.topic" element-id="missingContent"/>
