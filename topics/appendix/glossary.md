<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 词汇表

<link-summary>IntelliJ 平台特定术语词汇表。</link-summary>

参阅 [Oracle 的 Java 技术术语词典](https://www.oracle.com/java/technologies/glossary.html)。

## A

抽象语法树 _(AST)_ {id=abstract-syntax-tree}
: [抽象语法树](implementing_parser_and_psi.md) 表示源输入文件的结构。
<br/>&rarr;&nbsp;[_程序结构接口_](#program-structure-interface)

注解器 {id=annotator}
: 基于底层 &rarr;&nbsp;[_程序结构接口_](#program-structure-interface) 元素提供 [语义高亮](syntax_highlighting_and_error_highlighting.md)。
<br/>&rarr;&nbsp;[_检查_](#inspection)

## B

阻塞上下文 {id=blocking-context}
: 在 [阻塞上下文](execution_contexts.topic#blocking-context) 中执行意味着在没有协程上下文访问的线程上执行任务。
<br/>&rarr;&nbsp;[_挂起上下文_](#suspending-context)
<br/>&rarr;&nbsp;[_协程执行上下文_](#coroutine-execution-context)
<br/>&rarr;&nbsp;[_协程作用域_](#coroutine-scope)
<br/>&rarr;&nbsp;[_协程_](#coroutine)

## C

`CancellationException`_(CE)_ {id=cancellationexception}
: `java.util.concurrent.CancellationException`，`kotlin.coroutines.cancellation.CancellationException`(标准库中的类型别名)，`kotlinx.coroutines.CancellationException`(kotlinx-coroutines中的类型别名)
<br/>&rarr;&nbsp;[_ProcessCanceledException_](#processcanceledexception)

代码洞察 {id=code-insight}
: 代码洞察是用于自动补全、检查、意图操作、类型推断以及其他与代码分析相关的功能的通用术语。

协程 {id=coroutine}
: 一个 [Kotlin 协程](kotlin_coroutines.md) 执行单元，允许以顺序/声明式代码风格高效处理并发和异步任务。

协程调度器 {id=coroutine-dispatcher}
: 协程上下文的一部分。
决定相应协程在哪个线程或线程池上执行。
请参阅 [](coroutine_dispatchers.md) 以获取更多详情。
<br/>&rarr;&nbsp;[_协程_](#coroutine)

协程执行上下文 {id=coroutine-execution-context}
: 在 [协程执行上下文](execution_contexts.topic#blocking-context) 中执行意味着从协程执行代码（挂起或非挂起/阻塞）。

协程作用域 {id=coroutine-scope}
: [协程作用域](coroutine_scopes.md) 定义协程的生命周期，并确保协程取消和结构化并发的正确处理。
<br/>&rarr;&nbsp;[_协程_](#coroutine)

## D

文档对象模型 _(DOM)_ {id=document-object-model}
: [DOM](xml_models_dom.md) 基于自定义语义模型抽象了对XML文件的操作。

## E

事件分派线程 _(EDT)_ {id=event-dispatch-thread}
: [事件分派线程](https://docs.oracle.com/javase/tutorial/uiswing/concurrency/dispatch.html) 负责处理所有 Swing 事件。
参阅 [](threading_model.md) 和 [](coroutine_dispatchers.md#edt-dispatcher)。

扩展点 _(EP)_ {id=extension-point}
: 大多数功能由平台或插件提供的 [使用扩展点](plugin_extensions.md) 提供。
插件也可以 [定义自己的](plugin_extension_points.md) 以实现可扩展性。

外部系统 _(ES)_ {id=external-system}
: [](external_system_integration.md) 可用于集成外部项目管理系统。

## F

功能使用统计 _(FUS)_ {id=feature-usage-statistics}
: JetBrains 内部 API 用于跟踪 IDE 中功能的使用情况。

基于文件的索引 _(FBI)_ {id=file-based-index}
: [基于文件的索引](file_based_indexes.md) 允许基于项目文件存储键值信息。

## G

Gradle 构建脚本 {id=gradle-build-script}
: 一种使用 Kotlin (<path>build.gradle.kts</path>) 或 Groovy (<path>build.gradle</path>) 编写的配置文件，用于描述插件的构建过程和依赖关系。

## I

检查 {id=inspection}
: 支持可配置的 [语义高亮](code_inspections_and_intentions.md)。
<br/>&rarr;&nbsp;[_注解器_](#annotator)

意图操作 {id=intention}
: 为常见代码问题提供一个 [自动修复](code_inspections_and_intentions.md)。

## L

语言服务器协议 _(LSP)_ {id=language-server-protocol}
: 开发工具与语言服务器之间的通信标准，参阅 [](language_server_protocol.md)。

本地历史 _(LVCS)_ {id=local-history}
: 一个内置的 [&rarr;&nbsp;_Version Control System_](#version-control-system)，用于跟踪项目 [本地](https://www.jetbrains.com/help/idea/local-history.html) 中的所有变更。

界面外观 _(LaF)_ {id=look-and-feel}
: 定义用户界面的视觉外观和行为；参阅 [Swing 入门教程](https://docs.oracle.com/javase/tutorial/uiswing/lookandfeel/index.html)。

## J

JetBrains 项目系统 _(JPS)_ {id=jetbrains-project-system}
: 在 [外部构建](external_builder_api.md#accessing-project-model-and-configuration-from-external-build) 进程中表示项目模型。

JetBrains 运行时 _(JBR)_ {id=jetbrains-runtime}
: [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 是所有基于 IntelliJ 平台的 IDE 的默认内置运行时，由 JetBrains 提供。

## N

非阻塞读操作 _(NBRA)_ {id=non-blocking-read-action}
: 一个 &rarr;&nbsp;[_读操作_](#read-action)，由 &rarr;&nbsp;[_写操作_](#write-action) 取消。
参阅 [](threading_model.md#non-blocking-read-actions)。

## P

`ProcessCanceledException` _(PCE)_ {id=processcanceledexception}
: [`ProcessCanceledException`](%gh-ic%/platform/util/base/multiplatform/src/com/intellij/openapi/progress/ProcessCanceledException.kt) 表示当前运行的操作已被终止，应尽快完成的异常。
<br/>&rarr;&nbsp;[_CancellationException_](#cancellationexception)

程序结构接口 _(PSI)_ {id=program-structure-interface}
: [程序结构接口](psi.md) 代表源输入文件的语法和语义代码模型。
<br/>&rarr;&nbsp;[_抽象语法树_](#abstract-syntax-tree)
<br/>&rarr;&nbsp;[_占位符_](#stubs)

## R

读操作 _(RA)_ {id=read-action}
: 允许以读取目的访问与代码相关的数据结构。
参阅 [](threading_model.md)。
<br/>&rarr;&nbsp;[_非阻塞读操作_](#non-blocking-read-action)
<br/>&rarr;&nbsp;[_写操作_](#write-action)

运行配置 _(RC)_ {id=run-configuration}
: [运行配置](run_configurations.md) 允许从 IDE 内部运行外部进程。

## S

结构化搜索与替换 _(SSR)_ {id=structural-search-and-replace}
: 允许通过定义被搜索代码片段的结构来进行搜索和替换，参阅 [](plugin_alternatives.md#structural-search-and-replace-inspections)。

模板（Stub） {id=stubs}
: 二进制序列化紧凑格式中 &rarr;&nbsp;[_程序结构接口_](#program-structure-interface) 树的一个子集，参阅 [](stub_indexes.md)。

挂起 Context {id=suspending-context}
: 在 [挂起 Context](execution_contexts.topic#suspending-context-coroutines) 中执行意味着在 Kotlin 协程中执行任务。
<br/>&rarr;&nbsp;[_阻塞上下文_](#blocking-context)
<br/>&rarr;&nbsp;[_协程执行上下文_](#coroutine-execution-context)
<br/>&rarr;&nbsp;[_协程_](#coroutine)

符号 {id=symbol}
: 某个模型中的语义元素，例如 语言或框架模型，参阅 [](symbols.md)。

## U

统一抽象语法树 _(UAST)_ {id=unified-abstract-syntax-tree}
: 在 &rarr;&nbsp;[_程序结构接口_](#program-structure-interface) 不同 JVM 语言上的 [抽象层](uast.md)。

## V

版本控制系统 _(VCS)_ {id=version-control-system}
: [版本控制系统](vcs_integration_for_plugins.md) 的 API 允许访问内置功能以及添加自定义实现。

虚拟文件 _(VF)_ {id=virtual-file}
: 一个 [虚拟文件](virtual_file.md) 代表在 &rarr;&nbsp;[_虚拟文件系统_](#virtual-file-system) 中的一个文件。

虚拟文件系统 _(VFS)_ {id=virtual-file-system}
: 一个 [虚拟文件系统](virtual_file_system.md) 提供了统一的 API，用于处理以 &rarr;&nbsp;[_虚拟文件_](#virtual-file) 表示的文件。

## W

写操作 _(WA)_ {id=write-action}
: 允许访问用于写入目的的代码相关数据结构。
参阅 [](threading_model.md)。
<br/>&rarr;&nbsp;[_读操作_](#read-action)

允许读取的写操作 _(WARA)_ {id=write-allowing-read-action}
: 一个协程 &rarr;&nbsp;[_读操作_](#read-action)，由进入的 &rarr;&nbsp;[_写操作_](#write-action) 触发取消。
详情请参阅 [](coroutine_read_actions.topic#coroutine-read-actions-api)。
<br/>&rarr;&nbsp;[_挂起上下文_](#suspending-context)
<br/>&rarr;&nbsp;[_协程_](#coroutine)

写入阻塞读操作 _(WBRA)_ {id=write-blocking-read-action}
: 一个协程 &rarr;&nbsp;[_读操作_](#read-action)，会阻塞进入的 &rarr;&nbsp;[_写操作_](#write-action)。
详情请参阅 [](coroutine_read_actions.topic#coroutine-read-actions-api)。
<br/>&rarr;&nbsp;[_挂起上下文_](#suspending-context)
<br/>&rarr;&nbsp;[_协程_](#coroutine)

<include from="snippets.topic" element-id="missingContent"/>
