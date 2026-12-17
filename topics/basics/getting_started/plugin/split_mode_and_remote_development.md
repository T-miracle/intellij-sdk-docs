<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 分离模式与远程开发

<primary-label ref="2026.1"/>

<link-summary>为单体 IDE 和分进程 IDE 会话设计插件，并从一开始就验证前端和后端行为。</link-summary>

<tldr>

**代码**：[IntelliJ 平台模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template)

**视频**：[创建一个对远程开发友好的 IntelliJ 插件](https://www.youtube.com/watch?v=T2VvY6kgALY)

</tldr>

## 分离模式概述 {id="split-mode-overview"}

文档使用以下基本术语：

- **远程开发**：一种工作流，其中 IDE 前端连接到本地或另一台机器上运行的后端
- **分离模式**：本质上是远程开发的同义词，一种 JetBrainsIDE 配置，其中前端和后端作为独立进程运行
- **分离插件**（原生远程开发插件）：由专用前端、后端和共享模块组成的插件，确保每个部分在分离模式下运行在正确的一端边

> 请参阅 [模块化插件](modular_plugins.md) 部分以获取关于插件模块的详细信息。

远程开发改变了插件代码的运行方式。
在分离模式下，前端进程负责渲染用户界面，而后端进程托管项目模型、索引、分析、执行等重型工作。
后端进程可能运行在同一台机器上，也可能在另一台主机、容器或云端。

提供用户界面、输入辅助或其他对延迟敏感功能的插件，应从一开始就考虑这一架构模型。
本文解释了远程开发在 JetBrainsIDEs中的术语、动机和架构，也被称为 **Split Mode**。
文中还描述了如何在分离模式下运行、调试和测试 IDE。

## 远程开发支持的优势 {id="remote-development-support-benefits"}

IDE 中的远程开发支持为最终用户提供了多项优势：

* 可以使用比本地笔记本电脑更强大的硬件。
* 在与本地操作系统不同的操作系统上工作（适用于跨平台开发）。
* 将笔记本电脑用作轻量客户端（通常无需在本地保留源代码）。
* 将敏感代码保留在公司服务器上，同时仍可实现“随时随地”工作。

## 插件中应用分离模式的优势 {id="benefits-of-applying-split-mode-in-plugins"}

应用分离模式架构为插件带来的以下优势：

* 用户体验的响应性不受延迟或网络连接不稳定的影响
* 一些 API 自然归属于后端或前端，确保它们在正确的一端运行至关重要。
  以文件系统事件监听器为例：插件可能希望监听项目源代码所在位置的文件系统事件，而不是在客户端侧监听。
* 分离模式变得越来越流行，受到 JetBrainsIDE客户群体的青睐，而这些客户本身也可能是插件的潜在使用者。

## 非分屏插件存在的问题 {id="problems-with-non-split-plugins"}

一些功能在分离模式下无需任何特殊处理即可正常工作。
这些功能包括：

* LSP
* MCP
* 检查和注解器
* 快速修复和意图操作
* 补全贡献者
* 引用提供者
* 运行配置
* 查找使用提供者
* 内联提示

通常，非分屏插件依赖于只能在后端运行的插件和模块，这迫使插件只能在后端加载。
如果一个在后端启用的插件提供了其他功能，例如UI或编辑辅助，这些功能在前端同样可用，但会受到延迟影响，导致用户体验不佳。
例如：

* 语言支持、词法分析器和语法分析器在后端处理，并仅在后端暴露其输出，例如 PSI 树。
  前端不包含文件结构信息，仅通过将后端传来的高亮信息应用到编辑文件的相应范围来渲染高亮。
* 输入辅助功能在后端处理，然后发送到前端，因此会受到延迟问题的影响。
* UI 组件、操作、对话框和弹出窗口在后端渲染，渲染命令随后传输到前端。
  它们无需额外工作，但会受到延迟问题的影响，最终的用户体验通常质量不足。

## 分离模式架构 {id="split-mode-architecture"}

分离模式的高层架构可总结如下图所示：

![高层架构概览](split-mode-high-level-architecture.png){width=420}

分片插件是一个由**模块**组成的插件，这些模块实现其功能的不同部分，并在 IntelliJ JetBrains IDE 的后端、前端或所有位置上加载。
这些模块被称为**后端**、**前端**和**共享**插件模块。

运行在分离模式下的 IDE 实质上是两个独立的进程。
单体 IDE 是一个单一进程。

拆分插件在单体 IDE 中运行完全正常。
唯一的区别是前端和后端功能被合并到了同一个进程中。

IntelliJ 平台通过检查模块对相应 `intellij.platform.frontend` 和 `intellij.platform.backend` 模块的依赖关系，来判断该模块属于前端还是后端。
如果依赖关系未满足，该模块将不会被加载。
当 IDE 以单体模式运行时，前端和后端依赖关系均得到满足。
请参阅 [插件管理](plugin_management_in_split_mode.md) 以获取更多详情。

更详细的架构在以下图表中展示：

![低层架构概览](split-mode-low-level-architecture.png){width=640}

前端和后端代码通过 RPC 调用相互通信。
IntelliJ 平台提供的 RPC 框架暗示存在一个共享插件模块，
该模块无论 IDE 模式如何都会被加载。

模块之间的关系如下：

- **共享**模块定义了 RPC 接口。
- **前端**模块依赖于**共享**模块，并通过这些接口调用 RPC。
- **后端**模块依赖于**共享**模块，并实现 RPC 接口。

因此，主要流程是通过 RPC 从前端获取或发送数据到后端。

通过 RPC 传输的数据必须是可序列化的；*kotlinx.serialization* 框架用于实现这一点。
数据在底层通过安全协议传输，因此无需额外措施。

在单体 IDE 中，整个机制运行在单个进程中，RPC 执行期间没有网络访问。
实际上，可以将 RPC 函数调用视为 Kotlin 中的普通挂起函数调用，
因此在 Split Mode 中已正确实现的功能，自然也能在单体 IDE 中良好运行。

## 在 Split Mode 下运行 Sandbox IDE {id="running-the-sandbox-ide-in-split-mode"}

详情请参阅 [配置插件以支持分离模式](configuring_split_mode.md#basic-configuration)。

## 在 Split Mode 下运行测试 {id="running-tests-in-split-mode"}

这里有两个常见需求：

1. 插件业务逻辑可以使用 IntelliJ 测试框架（参见 [IntelliJ 平台测试扩展](tools_intellij_platform_gradle_plugin_testing_extension.md#intellijPlatformTesting)）进行常规单元测试。

   验证特定类功能的测试可以放置在任意内容模块中。
   然而，测试整个插件需要将测试类放入插件主模块的根目录下。
   这是为了正确组装类路径，该路径将包含 <path>plugin.xml</path> 文件，并正确注册所有内容模块中的插件扩展。

2. 分离模式下的插件 UI 可通过 Starter/Driver UI 测试进行验证。
   请参阅 [插件 UI 测试示例](integration_tests_ui.md#plugin-ui-test-example) 中关于安装构建后的插件并检查其 UI 的测试，以及 [参数化启动器示例](https://github.com/JetBrains/ide-starter-examples/blob/main/intellij.tools.ide.starter.examples.plugins/src/integrationTest/kotlin/PluginTest.kt#L73-L104) 中关于在单体模式和分离模式下运行测试的内容。
   Starter 示例在创建其上下文之前设置了 `ConfigurationStorage.splitMode(...)`；这与 [配置插件以启用分离模式](configuring_split_mode.md#custom-run-and-test-tasks) 中描述的 Gradle 沙箱设置是分开的。

## 在分离模式下调试 IDE {id="debugging-the-ide-in-split-mode"}

使用 <control>Run IDE (Split Mode)</control> 运行配置，该配置将在本地启动前端和后端进程。

[模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template) 已经内置了这样的运行配置。
若要在现有项目中添加它，请使用以下步骤。

<procedure title="创建“运行 IDE（分离模式）”运行配置">

1. 请确保使用 IntelliJ Platform Gradle Plugin 版本 2.14 或更高版本。
2. 通过“执行 Gradle 任务”操作或在终端中调用 `:generateSplitModeRunConfigurations` 任务。
3. 任务完成后，将生成一个复合的 `Run IDE (Split Mode)` 运行配置，可在运行窗口中选择并用于调试或正常运行。
   > 从 IntelliJ Platform Gradle Plugin 2.15.0 开始，生成的运行配置会在额外标签页中显示完整的后端或前端 IDE 日志文件。

</procedure>

为了为分离模式的后端或前端进程启用额外的 `DEBUG` 或 `TRACE` 日志类别，请在 Gradle 构建脚本中配置 `runIdeBackend` 和 `runIdeFrontend` 任务，具体方法参阅 [](configuring_split_mode.md#configuring-debug-and-trace-logs)。

## 手动测试分离模式并模拟延迟 {id="testing-split-mode-manually-and-emulating-latency"}

将后端部署到真实的远程机器，并不是检查该功能是否正确拆分的最简单或最快方式。
在 Split Mode IDE 中运行功能的主要问题是它们会受到延迟问题的影响。
这可以在本地运行的 Split Mode 中轻松模拟。

<procedure title="模拟与后端的慢连接">

1. 通过在被测试的 IDE 中指定系统属性 `-Didea.is.internal=true` 来启用 [内部模式](enabling_internal.md)。
2. 在目标 IDE 左上角打开 **Split Mode** 小部件。
3. 切换到 **Connection Config (internal)** 选项卡。
4. 勾选 **Enable Connection Widget** 复选框。
5. 在 **Direct Ping** 字段中指定一个合理的较大值——这将延迟 IDE 中所有通过 RPC 通信的内容。

   ![IDE 中的分离模式控件](remdev_split_mode_widget.png){width=706}

</procedure>

注意不要设置延迟过高——如果某个功能尚未正确拆分，用户体验将会非常差。

指定延迟可使用户体验到接近插件所提供功能的真实感受。
如果插件运行正确且快速，那么它很可能已充分准备用于 Split Mode 和远程开发环境。

<include from="snippets.topic" element-id="missingContent"/>
