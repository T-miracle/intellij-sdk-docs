<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 自定义语言的文档支持

<link-summary>为自定义语言提供代码文档，用户将鼠标悬停在符号上或调用快速文档操作时即可查看。</link-summary>

<tldr>

**产品帮助**：[快速文档](https://www.jetbrains.com/help/idea/viewing-reference-information.html#inline-quick-documentation)

</tldr>

自定义语言可以在 IDE 内部直接显示各种构造的文档，例如函数、方法、类或其他元素。
用户可以选择 <ui-path>View | Quick Documentation</ui-path> 或将鼠标悬停在符号上访问文档。
这将打开一个弹出窗口，显示类型信息、参数、使用说明或示例。
文档内容的来源可能有所不同。
通常是从源代码中的注释中提取（例如Javadoc 注释），
也可以访问外部资源，例如网页。

自 IntelliJ 平台 2023.1 版本起，
插件开发者可以根据具体使用场景选择实现新 Documentation Target API 中的三个扩展点（EPs）之一。
这些扩展点支持从
[当前编辑器中的偏移量](coordinates_system.md#editor-coordinate-systems),
[PSI 元素](psi_elements.md) 或 [符号](symbols.md) 中构建文档。
关于如何实现这些扩展点的详细信息，请参阅 [](#documentation-target-api) 部分。

> 针对早于 2023.1 版本的平台版本，插件必须使用 [文档提供者 API](#documentation-provider-api)。
> 注意，只要向新 API 的迁移尚未完成，
> [自定义语言教程](documentation_provider.md) 将继续使用 `DocumentationProvider`。
>
{title="面向 2023.1 之前的 IDE 版本" style="note"}

## 文档目标 API {id="documentation-target-api"}
<primary-label ref="2023.1"/>

自定义语言开发者可以从中选择三个不同的扩展点（EPs）来为用户提供文档。
为确保清晰并避免混淆，以下是对整体方法的高层次概览，
概述了主要组件及其交互关系。

<procedure title="总体方法">

1. 实现以下其中一个扩展点
   该实现应提取请求文档所需的相关实体（例如 一个 PSI 元素）。
   它返回实例的
   [`DocumentationTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationTarget.kt),
   这将在后续部分中详细说明。
2. `DocumentationTarget` 的实现提供了计算渲染文档的功能，
   其在 [文档工具窗口](https://www.jetbrains.com/help/idea/documentation-tool-window.html) 中的呈现，
   或在代码上悬停时显示的独立提示。
3. 渲染的文档是一个实例的
   [`DocumentationResult`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationResult.kt),
   包含 HTML 格式的文档，但也可包含图片或外部 URL。
   `DocumentationResult` 可以在构建文档耗时过长且会阻塞 IDE 时异步使用
   并会阻塞 IDE。

</procedure>

{style="full"}
`DocumentationTargetProvider`
: 实现
[`DocumentationTargetProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationTargetProvider.java)
并注册为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.backend.documentation.targetProvider"/></include>，以在 `PsiFile` 中特定偏移量处构建文档，通过重写 `documentationTargets()` 实现。

`PsiDocumentationTargetProvider`
: 实现
[`PsiDocumentationTargetProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/PsiDocumentationTargetProvider.java)
并注册为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.backend.documentation.psiTargetProvider"/></include>，以通过重写 `documentationTarget()` 为 PSI 元素构建文档。

`SymbolDocumentationTargetProvider`
: 实现
[`SymbolDocumentationTargetProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/SymbolDocumentationTargetProvider.java)
并将其注册为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.backend.documentation.symbolTargetProvider"/></include>，然后重写 `documentationTarget()` 来生成 [符号](symbols.md) 的文档。

### `DocumentationTarget`

以上每个实现都返回实例的
[`DocumentationTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationTarget.kt).
主要工作在 `computeDocumentation()` 中完成，从现有信息中构建文档。
如果插件实现了已弃用的
[`DocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/DocumentationProvider.java)
之前，
那么 `computeDocumentation()` 应完成原先在 `DocumentationProvider.generateDoc()` 中执行的工作。

除了显示文档外，
`computeDocumentationHint()` 方法在用户将鼠标悬停在元素上且按住 <shortcut>Ctrl</shortcut>/<shortcut>Cmd</shortcut> 键时，返回要显示的文本
或当 <ui-path>Settings | Editor | Code Editing | Show quick documentation on hover</ui-path> 启用时。
在旧 API 中，该方法被称为 `DocumentationProvider.getQuickNavigateInfo()`。

`createPointer()` 方法负责实例恢复，并确保在不同读操作之间访问实体。
在实现 `createPointer()` 方法时，必须处理已失效的 PSI 元素。
与 PSI 元素不同，`DocumentationTarget`API 不包含 `isValid()` 方法
且当实例（以及所有包含的对象）无法恢复时，返回的指针应为 `null`。
参阅
[`KotlinDocumentationTarget.createPointer()`](%gh-ic%/plugins/kotlin/code-insight/kotlin.code-insight.k2/src/org/jetbrains/kotlin/idea/k2/codeinsight/quickDoc/KotlinDocumentationTarget.kt)
作为参考。

### 示例 {id="documentationtarget-api-examples"}
{#documentationtarget-api-examples}

- [`KotlinPsiDocumentationTargetProvider`](%gh-ic%/plugins/kotlin/code-insight/kotlin.code-insight.k2/src/org/jetbrains/kotlin/idea/k2/codeinsight/quickDoc/KotlinPsiDocumentationTargetProvider.kt)
- [`KotlinDocumentationTarget`](%gh-ic%/plugins/kotlin/code-insight/kotlin.code-insight.k2/src/org/jetbrains/kotlin/idea/k2/codeinsight/quickDoc/KotlinDocumentationTarget.kt)
- [`PsiElementDocumentationTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/lang/documentation/psi/PsiElementDocumentationTarget.kt)

## 文档提供者 API {id="documentation-provider-api"}

> 自 IntelliJ 平台 2023.1 版本起，文档提供者 API 已弃用
> 插件开发者应使用 [](#documentation-target-api) 替代。
>
{title="弃用说明" style="note"}

自定义语言开发者通常从
[`AbstractDocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/AbstractDocumentationProvider.java)
继承，而不是实现
[`DocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/DocumentationProvider.java).
此实现需要在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.documentationProvider"/></include> 中进行注册。

主要工作在 `generateDoc()` 中完成，它有两个 PSI 元素参数：
请求文档的目标元素以及光标下原始元素。
如果 IntelliJ 平台选择的目标元素对语言不适用，请重写 `getCustomDocumentationElement()`
并提供正确的元素。

完成这些步骤后，可以进一步实现以下附加功能：

* 实现 `getQuickNavigateInfo()` 以在鼠标悬停时，当按下 <shortcut>Ctrl</shortcut>/<shortcut>Cmd</shortcut> 时显示应显示的文本。
* 实现 `generateHoverDoc()` 以在鼠标悬停时显示不同的内容。
* 实现 `getDocumentationElementForLookupItem()` 以在自动补全弹出框中对某个元素调用 <ui-path>View | Quick Documentation</ui-path> 时，返回合适的 PSI 元素。
* 实现 `getUrlFor()` 和 [`ExternalDocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/ExternalDocumentationProvider.java) 以从在线资源中获取元素的文档。

### 示例 {id="documentationprovider-api-examples"}
{#documentationprovider-api-examples}

[自定义语言教程](documentation_provider.md) 包含针对简单语言的 `DocumentationProvider` 逐步指南。
此外，IntelliJ 平台代码中还存在其他语言的多种实现，例如：

* [属性语言插件](%gh-ic%/plugins/properties) 包含一个简洁且易于理解的 [`DocumentationProvider`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/PropertiesDocumentationProvider.java)，类似于自定义语言教程中展示的内容。
* `DocumentationMarkup` 的使用示例可在 [`ThemeJsonDocumentationProvider`](%gh-ic%/plugins/devkit/intellij.devkit.themes/src/ThemeJsonDocumentationProvider.java) 中找到。

## 进一步提示 {id="further-tips"}

此外，可以将自定义操作集成到文档内联提示和弹出窗口中，使用
[`DocumentationActionProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/documentation/DocumentationActionProvider.java).
该提供者应注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.documentationActionProvider"/></include>。

目标元素的文档如何创建，由自定义语言开发者自行决定。
一种常见做法是提取并格式化文档注释。
为格式化文档内容，使用
[`DocumentationMarkup`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/DocumentationMarkup.java)
以实现一致的输出结果。

> 使用 [`HtmlSyntaxInfoUtil`](%gh-ic%/platform/lang-impl/src/com/intellij/openapi/editor/richcopy/HtmlSyntaxInfoUtil.java) 创建基于词法分析器的高亮代码示例。
>
