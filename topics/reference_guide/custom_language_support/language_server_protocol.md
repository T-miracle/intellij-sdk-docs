<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 语言服务器协议（LSP）

<primary-label ref="2023.2"/>

<web-summary>
在基于 IntelliJ 的 IDE 中使用语言服务器协议（LSP）来增强开发工具，提供语言特定功能，如代码补全、文档和格式化。
</web-summary>

<link-summary>基于 IntelliJ 的 IDE 中的语言服务器协议（LSP）支持</link-summary>

[语言服务器协议](https://microsoft.github.io/language-server-protocol/)（LSP）是由微软开发的一个开放标准协议。
它实现了开发工具与语言服务器之间的通信。
语言服务器可以提供语言特定功能，如代码补全、文档和格式化，这比从零开始实现语言支持要容易得多。
同时，它减少了对相关语言和工具变更的持续维护和跟踪需求，从而更容易在各种开发环境中提供一致的语言支持。

然而，IntelliJ 平台提供的标准 [](custom_language_support.md) 在与 IDE 功能的集成方面，比语言服务器提供的数据处理和呈现功能更为全面。
因此，LSP 方法不应被视为现有语言 API 的替代方案，而应被视为一种附加价值。

<video src="https://www.youtube.com/watch?v=N4bkzOqxI4E"/>

本次研讨会以
[Contextive 插件](https://plugins.jetbrains.com/plugin/23928-contextive/) 为例，深入介绍 LSP 的功能和实现过程。
该插件用于在代码库中记录和使用领域术语。
Chris Simon 分享了开发过程中遇到的挑战，并为希望使用 LSP 的开发者提供了实用建议。

## 支持的 IDE {id="supported-ides"}

LSP 集成是面向基于 IntelliJ 平台的商业 IDE 开发的扩展。
因此，集成了语言服务器的插件不适用于 [IntelliJ IDEA](idea.md) 的开源构建版本和 Google 提供的 [Android Studio](android_studio.md)。

LSP API 作为 IntelliJ 平台的一部分，在以下 IDE 中公开可用：
IntelliJ IDEA, WebStorm, PhpStorm, PyCharm, DataSpell, RubyMine, CLion, DataGrip, GoLand, Rider, 和 RustRover。

自 2025.1 版本起，它也支持在统一的 [PyCharm 无专业版订阅](https://blog.jetbrains.com/pycharm/2025/04/unified-pycharm/) 中。

## LSP 插件设置 {id="lsp-plugin-setup"}

插件必须针对 [IntelliJ IDEA](idea.md) 版本 `2023.2` 或更高版本。

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

当前 2.x Gradle 插件要求 IntelliJ 平台目标版本为 2023.3 或更高版本；参阅 [](tools_intellij_platform_gradle_plugin.md#requirements)。

相关 <path>build.gradle.kts</path> 配置：

```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

升级 Gradle IntelliJ Plugin 至最新版本。
它将为项目附加 LSP API 源码和代码文档。

相关 <path>build.gradle.kts</path> 配置：

```kotlin
plugins {
  // ...
  id("org.jetbrains.intellij") version "%gradle-intellij-plugin-version%"
}

intellij {
  version = "%ijPlatform%"
  type = "IU"
}
```

对于基于 [IntelliJ 平台插件模板](https://github.com/JetBrains/intellij-platform-plugin-template) 的项目，更新 Gradle IntelliJ Plugin 至最新版本，
并相应修改 <path>gradle.properties</path> 中的值。

</tab>
</tabs>

### plugin.xml

<tabs>

<tab title="2025.2.1+">

配置文件 <path>plugin.xml</path> 必须指定对 LSP 模块的依赖：

```xml

<idea-plugin>
  <!-- ... -->
  <depends>com.intellij.modules.lsp</depends>
</idea-plugin>
```

</tab>

<tab title="2025.2.1 之前版本">

配置文件 <path>plugin.xml</path> 必须指定对 IntelliJ 平台 _Ultimate_ 模块的依赖：

```xml

<idea-plugin>
  <!-- ... -->
  <depends>com.intellij.modules.ultimate</depends>
</idea-plugin>
```

</tab>

</tabs>

### IDE 配置 {id="ide-setup"}

自 2024.2 版本起，LSP API 源码已包含在 `IntelliJ IDEA sources` 构件中。
请参阅 [](tools_intellij_platform_gradle_plugin.md#attaching-sources-in-the-ide) 了解如何启用源码下载。
然后使用 <ui-path>Navigate | Class...</ui-path> 打开 `LspServerState`。
在打开的编辑器中，调用 <control>Download IntelliJ Platform sources</control> 以下载并附加源码。

#### 早期 IDE 版本 {id="earlier-ide-versions"}

LSP API 源码包含在 IntelliJ IDEA 分发包中，可于 <path>\$IDEA_INSTALLATION\$/lib/src/src_lsp-openapi.zip</path> 归档文件中找到。

> 由于在 2024.1 之前版本的 IDE 中存在技术限制，需要手动将源码附加到 IntelliJ IDEAUltimate 依赖项上。
> 要实现此操作，当查看属于 LSP API 的编译类时，运行 _Choose Sources..._ 操作，并指向
> <path>\$IDEA_INSTALLATION\$/lib/src/src_lsp-openapi.zip</path> 文件。
>
{style="note" title="在 2024.1 之前的 IDE 版本中附加源代码"}

## 支持的功能 {id="supported-features"}

IntelliJ 平台提供的 LSP 支持覆盖了以下功能（针对这些版本）：

### 2026.1

- 范围格式化（[`textDocument/rangeFormatting`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_rangeFormatting)）（[IJPL-189558](https://youtrack.jetbrains.com/issue/IJPL-189558)）
- 代码光标（[`textDocument/codeLens`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_codeLens)）（[IJPL-189563](https://youtrack.jetbrains.com/issue/IJPL-189563)）
- 优化导入（[`textDocument/codeAction`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_codeAction) 与 `source.organizeImports`）（[IJPL-198789](https://youtrack.jetbrains.com/issue/IJPL-198789)）
- 重命名重构（[`textDocument/rename`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_rename)）[2026.1.1]（[IJPL-161013](https://youtrack.jetbrains.com/issue/IJPL-161013)）
- 类型格式化（[`textDocument/onTypeFormatting`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_onTypeFormatting)）[2026.1.2]（默认禁用）（[IJPL-189559](https://youtrack.jetbrains.com/issue/IJPL-189559)）

> 上述功能默认全部启用，可通过 [`LspClientDescriptor.lspCustomization`](%gh-ic%/platform/lsp/src/api/LspClientDescriptor.kt)（自 2026.1.4 起）或 [`LspServerDescriptor.lspCustomization`](%gh-ic%/platform/lsp/src/api/LspServerDescriptor.kt)`（2026.1.4 之前）控制。
> 请参阅 [自定义](#customization) 部分以获取详细信息。
>
{style="note"}

### 2025.3

- 服务器发起的进度（[`$/progress`](https://microsoft.github.io/language-server-protocol/specification/#progress)）
- 高亮文件中的引用（[`textDocument/documentHighlight`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_documentHighlight)）
- 跳转到符号（[`workspace/symbol`](https://microsoft.github.io/language-server-protocol/specification/#workspace_symbol)）
- 文件结构 / 结构（[`textDocument/documentSymbol`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_documentSymbol)）
- 面包屑（[`textDocument/documentSymbol`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_documentSymbol)）
- 粘性线条（[`textDocument/documentSymbol`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_documentSymbol)）
- 参数信息（[`textDocument/signatureHelp`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_signatureHelp)）
- 扩展选择 / 收缩选择（[`textDocument/selectionRange`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_selectionRange)）[2025.3.1]（[IJPL-216845](https://youtrack.jetbrains.com/issue/IJPL-216845)）
- 调用层次（[`textDocument/prepareCallHierarchy`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_prepareCallHierarchy)、[`callHierarchy/incomingCalls`](https://microsoft.github.io/language-server-protocol/specification/#callHierarchy_incomingCalls)、[`callHierarchy/outgoingCalls`](https://microsoft.github.io/language-server-protocol/specification/#callHierarchy_outgoingCalls)）[2025.3.1]（[IJPL-210695](https://youtrack.jetbrains.com/issue/IJPL-210695)）
- 类型层次（[`textDocument/prepareTypeHierarchy`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_prepareTypeHierarchy)、[`typeHierarchy/supertypes`](https://microsoft.github.io/language-server-protocol/specification/#typeHierarchy_supertypes)、[`typeHierarchy/subtypes`](https://microsoft.github.io/language-server-protocol/specification/#typeHierarchy_subtypes)）[2025.3.1]（[IJPL-216689](https://youtrack.jetbrains.com/issue/IJPL-216689)）

### 2025.2

- 内联提示（[`textDocument/inlayHint`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_inlayHint)）[2025.2.2]
- 折叠范围（[`textDocument/foldingRange`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_foldingRange)）[2025.2.2]

### 2025.1

- 文档链接 ([`textDocument/documentLink`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_documentLink))
- 拉取诊断 ([`textDocument/diagnostic`](https://microsoft.github.io/language-server-protocol/specifications/#diagnostic)) (2025.2 版本中默认启用) [2025.1.2]

### 2024.3

- 颜色预览 ([`textDocument/documentColor`](https://microsoft.github.io/language-server-protocol/specification#textDocument_documentColor))
- 文档保存通知 ([`textDocument/didSave`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_didSave)) [2024.3.1]
- 跳转到类型声明 ([`textDocument/typeDefinition`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_typeDefinition)) [2024.3.1]

### 2024.2

- 查找用法 ([`textDocument/references`](https://microsoft.github.io/language-server-protocol/specification#textDocument_references))
- 补全项解析请求 ([`completionItem/resolve`](https://microsoft.github.io/language-server-protocol/specification/#completionItem_resolve))
- 代码操作解析请求 ([`codeAction/resolve`](https://microsoft.github.io/language-server-protocol/specification/#codeAction_resolve))
- 语义高亮 ([`textDocument/semanticTokens/full`](https://microsoft.github.io/language-server-protocol/specification/#semanticTokens_fullRequest)) [2024.2.2]

### 2024.1

- 通信通道：Socket
- 执行命令 ([`workspace/executeCommand`](https://microsoft.github.io/language-server-protocol/specification/#workspace_executeCommand))
- 应用一个 WorkspaceEdit ([`workspace/applyEdit`](https://microsoft.github.io/language-server-protocol/specification/#workspace_applyEdit))
- 显示文档请求 ([`window/showDocument`](https://microsoft.github.io/language-server-protocol/specification/#window_showDocument))

### 2023.3

- 意图操作 ([`textDocument/codeAction`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_codeAction))
- 代码格式化 ([`textDocument/formatting`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_formatting))
- 请求取消 ([`$/cancelRequest`](https://microsoft.github.io/language-server-protocol/specification/#cancelRequest))
- 快速文档（[`textDocument/hover`](https://microsoft.github.io/language-server-protocol/specification#textDocument_hover)）[2023.3.2]
- 客户端文件监视器（[`workspace/didChangeWatchedFiles`](https://microsoft.github.io/language-server-protocol/specification#workspace_didChangeWatchedFiles)）[2023.3.2]

### 2023.2

- 通信通道：StdIO
- 错误和警告高亮显示（[`textDocument/publishDiagnostics`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_publishDiagnostics)）
- 错误和警告的快速修复（[`textDocument/codeAction`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_codeAction)）
- 代码补全（[`textDocument/completion`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_completion)）
- 跳转到声明（[`textDocument/definition`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_definition)）

## 基本实现 {id="basic-implementation"}

作为参考，请查看 [Prisma ORM](https://plugins.jetbrains.com/plugin/20686-prisma-orm) 开源插件实现：[Prisma ORM LSP](%gh-ij-plugins%/prisma/src/org/intellij/prisma/ide/lsp)

> 由于 [LSP API 类名重命名](#lsp-api-refactoring)，版本 2026.1.4 与更早版本之间的基本实现存在差异。

<procedure title="最小 LSP 插件配置">

<tabs group="lsp-api-rename-version">

<tab title="2026.1.4+" group-key="2614">

1. 实现 [`LspIntegrationProvider`](%gh-ic%/platform/lsp/src/api/LspIntegrationProvider.kt)，并在 `LspIntegrationProvider.fileOpened()` 方法中启动相关的 LSP 客户端描述符，该描述符可通过 [`LspClientDescriptor.isSupportedFile()`](%gh-ic%/platform/lsp/src/api/LspClientDescriptor.kt) 检查方法判断给定文件是否被支持。
2. [注册](plugin_extensions.md#declaring-extensions) it in <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.lsp.integrationProvider"/></include>.
3. 通过实现 `LspClientDescriptor.createCommandLine()` 来说明如何启动服务器。

   ```kotlin
   import com.intellij.platform.lsp.api.LspIntegrationProvider
   import com.intellij.platform.lsp.api.ProjectWideLspClientDescriptor

   internal class FooLspIntegrationProvider : LspIntegrationProvider {
     override fun fileOpened(
       project: Project,
       file: VirtualFile,
       clientStarter: LspClientStarter
     ) {
       if (file.extension == "foo") {
         clientStarter.ensureClientStarted(
           FooLspClientDescriptor(project)
         )
       }
     }
   }

   private class FooLspClientDescriptor(project: Project)
       : ProjectWideLspClientDescriptor(project, "Foo") {

     override fun isSupportedFile(file: VirtualFile): Boolean {
       return file.extension == "foo"
     }

     override fun createCommandLine(): GeneralCommandLine {
       return GeneralCommandLine("foo", "--stdio")
     }
   }
   ```
</tab>

<tab title="2026.1.4 之前版本" group-key="pre-2614">

1. 实现 [`LspServerSupportProvider`](%gh-ic%/platform/lsp/src/api/LspServerSupportProvider.kt)，并在 `LspServerSupportProvider.fileOpened()` 方法中启动相关的 LSP 服务器描述符，该描述符可通过 [`LspServerDescriptor.isSupportedFile()`](%gh-ic%/platform/lsp/src/api/LspServerDescriptor.kt) 检查方法判断给定文件是否被支持。
2. [注册](plugin_extensions.md#declaring-extensions) it in <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.lsp.serverSupportProvider"/></include>.
3. 通过实现 `LspServerDescriptor.createCommandLine()` 来说明如何启动服务器。

   ```kotlin
   import com.intellij.platform.lsp.api.LspServerSupportProvider
   import com.intellij.platform.lsp.api.ProjectWideLspServerDescriptor

   internal class FooLspServerSupportProvider : LspServerSupportProvider {
     override fun fileOpened(
       project: Project,
       file: VirtualFile,
       serverStarter: LspServerStarter
     ) {
       if (file.extension == "foo") {
         serverStarter.ensureServerStarted(
           FooLspServerDescriptor(project)
         )
       }
     }
   }

   private class FooLspServerDescriptor(project: Project)
       : ProjectWideLspServerDescriptor(project, "Foo") {

     override fun isSupportedFile(file: VirtualFile): Boolean {
       return file.extension == "foo"
     }

     override fun createCommandLine(): GeneralCommandLine {
       return GeneralCommandLine("foo", "--stdio")
     }
   }
   ```

</tab>

</tabs>

</procedure>

### 状态栏集成 {id="status-bar-integration"}

<primary-label ref="2024.1"/>

提供一个专用的 <control>Language Services</control> 状态栏组件，用于监控所有 LSP 服务器的状态。

<tabs group="lsp-api-rename-version">

<tab title="2026.1.4+" group-key="2614">

重写 [`LspIntegrationProvider.createWidgetItem()`](%gh-ic%/platform/lsp/src/api/LspIntegrationProvider.kt) 以提供自定义图标和指向 [设置页面](settings.md) 的链接（如果可用）。

```kotlin
override fun createWidgetItem(
  lspClient: LspClient,
  currentFile: VirtualFile?
) =
  LspClientWidgetItem(
    lspClient, currentFile,
    FooIcons.PluginIcon, FooConfigurable::class.java
  )
```

</tab>

<tab title="2026.1.4 之前版本" group-key="pre-2614">

重写 [`LspServerSupportProvider.createLspServerWidgetItem()`](%gh-ic%/platform/lsp/src/api/LspServerSupportProvider.kt) 以提供自定义图标和指向 [设置页面](settings.md) 的链接（如果可用）。

```kotlin
override fun createLspServerWidgetItem(
  lspServer: LspServer,
  currentFile: VirtualFile?
) =
  LspServerWidgetItem(
    lspServer, currentFile,
    FooIcons.PluginIcon, FooConfigurable::class.java
  )
```

</tab>

</tabs>

如果存在配置问题导致无法启动 LSP 服务器，
插件可以提供一个包含错误信息的组件，并向用户提示如何解决问题。

## 语言服务器集成 {id="language-server-integration"}

语言服务器是一个独立进程，用于分析源代码并为开发工具提供语言特定的功能。
当创建使用 LSP 的插件时，为最终用户提供语言服务器有两种可能性：

- 将一个 [语言服务器实现](https://microsoft.github.io/language-server-protocol/implementors/servers/) 二进制文件打包为资源，随插件一起分发。
- 提供让用户在环境中定义语言服务器二进制文件位置的可能性。

Prisma ORM 插件采用了首个方法，分发 <path>prisma-language-server.js</path> 脚本，并使用本地 Node.js 解释器来运行它。

对于更复杂的情况，插件可能请求提供包含专用 [设置](settings_guide.md) 实现的详细配置。

## 自定义 {id="customization"}

> 要访问 LSP API 的源代码和文档，请参阅 [](#ide-setup)。
>
{style="note"}

<tabs>

<tab title="2025.2+">

为了微调或禁用基于 LSP 的功能，插件可以从 `LspClientDescriptor.lspCustomization`（`LspServerDescriptor.lspCustomization` 版本 2026.1.4 之前）属性返回自定义的 [`LspCustomization`](%gh-ic%/platform/lsp/src/api/customization/LspCustomization.kt) 对象。
可用的自定义选项由 `LspCustomization` 的属性描述。

例如，请参阅 [`PrismaLspClientDescriptor`](%gh-ij-plugins%/prisma/src/org/intellij/prisma/ide/lsp/PrismaLspClientDescriptor.kt)。

新 API 具有向后兼容性。
通过已弃用 `LspServerDescriptor` 属性实现的插件 LSP 自定义将在 2025.2 中继续生效。
新的 LSP 功能仅可通过新 API 进行自定义。

从 2026.1.2 版本开始，按类型格式化（[`textDocument/onTypeFormatting`](https://microsoft.github.io/language-server-protocol/specification/#textDocument_onTypeFormatting)）将成为首个默认禁用的 LSP 功能。
请检查服务器配置，并通过 `LspClientDescriptor.lspCustomization` 启用 [`LspOnTypeFormattingCustomizer`](%gh-ic%/platform/lsp/src/api/customization/LspOnTypeFormattingCustomizer.kt)，在适合的场景下实现输入时格式化。

</tab>

<tab title="2025.2 之前版本">

为精细调整或禁用基于 LSP 的功能，插件可覆盖 `LspServerDescriptor` 的相应属性（详情请参阅其文档）。

</tab>

</tabs>

> 注意，LSP 支持正处于积极开发中，部分自定义选项仅在较新版本中可用。
>
{style="warning"}

为处理来自 LSP 服务器的自定义（未文档化）请求和通知，需覆盖 `LspClientDescriptor.createLsp4jClient()`（在 2026.1.4 之前为 `LspServerDescriptor.createLsp4jClient()`）函数，并根据文档要求实现 `Lsp4jClient`。

为了向 LSP 服务器发送自定义（未文档化）的请求和通知，请重写 `LspClientDescriptor.lsp4jServerClass`（`LspServerDescriptor.lsp4jServerClass` 在 2026.1.4 之前版本中）属性，并实现 `LspClientNotification` 和/或 `LspRequest`。
源代码中的文档包含实现示例。

## 问题排查 {id="troubleshooting"}

所有 IDE 与 LSP 服务器之间的通信日志都会被传递到 IDE 日志文件中。

为了包含这些日志，请在 <control>Help | Diagnostic Tools | Debug Log Settings…</control> 配置对话框中添加以下条目：

```text
#com.intellij.platform.lsp
```

详情请参阅 [](ide_infrastructure.md#logging) 部分。

## 集成概览 {id="integration-overview"}

将语言服务器协议（LSP）集成到基于 IntelliJ 的 IDE 插件中，需要在简单快速的语言支持与复杂自定义语言支持插件及其 IDE 功能之间进行权衡。

在考虑基于 LSP 的方法时，评估为终端用户提供语言服务器所需以下标准至关重要：

- 语言服务器的系统依赖性。
- 网络上最新版本的可用性。
- 与版本间不兼容变更的兼容性。
- 请求用户提供语言服务器二进制路径的可行性。

## 示例插件 {id="sample-plugins"}

使用 LSP 探索第三方插件：
- [`com.intellij.platform.lsp.integrationProvider`](https://jb.gg/ipe?extensions=com.intellij.platform.lsp.integrationProvider) - 自 2026.1.4 版本起
- [`com.intellij.platform.lsp.serverSupportProvider`](https://jb.gg/ipe?extensions=com.intellij.platform.lsp.serverSupportProvider) - 2026.1.4 版本之前

## LSP API 重构 {id="lsp-api-refactoring"}

在 2026.1.4 版本中，LSP API 类被重命名以符合 LSP 术语，其中 IDE 作为 _客户端_ 与外部语言服务器 _进程_ 进行通信。
旧名称的类已被弃用，但仍在 API 中保留并完全可用。

下表列出了关键类的重命名：

| 旧名称                                                                                                                                              | 	新名称                                                                                                                                                                                                                                                                                                                            |
|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`LspServerSupportProvider`](%gh-ic%/platform/lsp/src/api/LspServerSupportProvider.kt)<br/> 扩展点：`com.intellij.platform.lsp.serverSupportProvider` | 	[`LspIntegrationProvider`](%gh-ic%/platform/lsp/src/api/LspIntegrationProvider.kt)<br/> 扩展点：`com.intellij.platform.lsp.integrationProvider`                                                                                                                                                                                     |
| `LspServerSupportProvider.LspServerStarter`                                                                                                      | 	`LspIntegrationProvider.LspClientStarter`                                                                                                                                                                                                                                                                                      |
| [`LspServerDescriptor`](%gh-ic%/platform/lsp/src/api/LspServerDescriptor.kt)                                                                     | 	[`LspClientDescriptor`](%gh-ic%/platform/lsp/src/api/LspClientDescriptor.kt)                                                                                                                                                                                                                                                   |
| [`ProjectWideLspServerDescriptor`](%gh-ic%/platform/lsp/src/api/ProjectWideLspServerDescriptor.kt)                                               | 	[`ProjectWideLspClientDescriptor`](%gh-ic%/platform/lsp/src/api/ProjectWideLspClientDescriptor.kt)                                                                                                                                                                                                                             |
| [`LspServer`](%gh-ic%/platform/lsp/src/api/LspServer.kt)                                                                                         | 	[`LspClient`](%gh-ic%/platform/lsp/src/api/LspClient.kt)                                                                                                                                                                                                                                                                       |
| [`LspServerManager`](%gh-ic%/platform/lsp/src/api/LspServerManager.kt)                                                                           | 	[`LspClientManager`](%gh-ic%/platform/lsp/src/api/LspClientManager.kt)<br/> 服务仅注册到 `LspClientManager` 接口；<br/>`project.service<LspServerManager>()` 返回 null。<br/> 请使用 `LspClientManager.getInstance()`（或 `LspServerManager.getInstance(project)` 以支持 2026.1.4 之前的版本）。 |
| [`LspServerWidgetItem`](%gh-ic%/platform/lsp/src/api/lsWidget/LspServerWidgetItem.kt)                                                            | 	[`LspClientWidgetItem`](%gh-ic%/platform/lsp/src/api/lsWidget/LspClientWidgetItem.kt)                                                                                                                                                                                                                                          |

<include from="snippets.topic" element-id="missingContent"/>
