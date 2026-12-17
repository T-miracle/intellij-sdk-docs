<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实现解析器和 PSI

<link-summary>介绍如何解析自定义语言文件代码，并将其表示为 AST 和 PSI 树。</link-summary>

在 IntelliJ 平台中解析文件是一个两步过程。

首先构建抽象语法树（AST），定义程序的结构。
AST 节点由 IDE 内部创建，并由 [`ASTNode`](%gh-ic%/platform/core-api/src/com/intellij/lang/ASTNode.java) 实例表示。
每个 AST 节点都有一个关联的元素类型 [`IElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IElementType.java) 实例，元素类型由语言插件定义。
文件的 AST 树顶层节点需要具有一个特殊的元素类型，该类型扩展了 [`IFileElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IFileElementType.java)。

AST 节点与底层文档中的文本范围直接对应。
AST 树的最底层节点对应由 [词法分析器](implementing_lexer.md) 返回的单个标记，而更高层级的节点对应多个标记的片段。
对 AST 树节点执行的操作，例如插入、删除、重新排序节点等，会立即反映为底层文档文本的变更。

第二，一个 [PSI](psi.md) 树在 AST 上构建，为特定语言构造添加语义和操作方法。
PSI 树的节点由实现 [`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 的类表示，并由语言插件在 [`ParserDefinition.createElement()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 方法中创建。
一个文件的 PSI 树顶层节点需要实现 [`PsiFile`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java)，并在 [`ParserDefinition.createFile()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 方法中创建。

**示例：**
[`ParserDefinition`](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/parsing/PropertiesParserDefinition.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)

> 为避免在初始化 `ParserDefinition` 扩展点实现时产生不必要的类加载，所有 `TokenSet` 返回值应使用专用 `$Language$TokenSets` 类中的常量。
>
> 参阅检查 <control>Plugin DevKit | Code | Non-platform TokenSet declared in ParserDefinition</control>（2023.3）。
>
{style="note" title="在 ParserDefinition 中使用 TokenSet"}

PSI 的生命周期在 [基础知识](fundamentals.md) 中有更详细的描述。

IntelliJ 平台提供了 PSI 实现的基础类，包括 [`PsiFileBase`](%gh-ic%/platform/core-impl/src/com/intellij/extapi/psi/PsiFileBase.java)，[`PsiFile`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java) 的基础实现，以及 [`ASTWrapperPsiElement`](%gh-ic%/platform/core-impl/src/com/intellij/extapi/psi/ASTWrapperPsiElement.java)，[`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 的基础实现。

### 解析器实现 {id="parser-implementation"}

虽然手动编写解析器是可行的，但强烈推荐使用 [Grammar-Kit](https://plugins.jetbrains.com/plugin/6606-grammar-kit) 插件从 BNF 语法规范生成解析器及其对应的 PSI 类。
除了代码生成，它还为语法文件编辑提供了多种功能：语法高亮、快速导航、重构等，以及通过 [](tools_gradle_grammar_kit_plugin.md) 与 Gradle 的集成。
Grammar-Kit 插件是基于其自身引擎构建的；其源代码和文档可在 [GitHub](https://github.com/JetBrains/Grammar-Kit) 上找到。

如需复用现有的 ANTLRv4 语法文件，请参阅 [antlr4-intellij-adaptor](https://github.com/antlr/antlr4-intellij-adaptor) 第三方库。

语言插件将解析器实现作为 [`PsiParser`](%gh-ic%/platform/core-api/src/com/intellij/lang/PsiParser.java) 的实现提供，该实现由 [`ParserDefinition.createParser()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 返回。
解析器接收一个 [`PsiBuilder`](%gh-ic%/platform/core-api/src/com/intellij/lang/PsiBuilder.java) 实例，用于从 [词法分析器](implementing_lexer.md) 获取标记流，并持有正在构建的AST的中间状态。

> 解析器必须处理由词法分析器返回的所有标记，直到流结束（直到 [`PsiBuilder.getTokenType()`](%gh-ic%/platform/core-api/src/com/intellij/lang/PsiBuilder.java) 返回 `null`）——即使这些标记不符合语言语法。

解析器通过在从词法分析器接收到的标记流中设置标记对（[`PsiBuilder.Marker`](%gh-ic%/platform/core-api/src/com/intellij/lang/PsiBuilder.java) 实例）来工作。
每一对标记定义了AST树中单个节点所对应的词法标记范围。
如果一对标记被嵌套在另一对标记中（起始位置在另一对之后，结束位置在另一对之前），则它成为外层标记对的子节点。

标记对的元素类型以及由此创建的AST节点的类型，在设置结束标记时指定，通过调用 `PsiBuilder.Marker.done()` 完成。
同时，也可以在设置结束标记之前就丢弃一个开始标记。
`drop()` 方法仅丢弃一个开始标记，不会影响其之后添加的任何标记；而 `rollbackTo()` 方法会丢弃开始标记以及其之后添加的所有标记，并将词法分析器位置重置回开始标记的位置。
这些方法可用于实现解析时的向前查看（lookahead）。

`PsiBuilder.Marker.precede()` 方法在从右向左解析时特别有用，当在特定位置所需标记的数量在读取更多输入之前无法确定时。
例如，一个二元表达式 `a+b+c` 需要被解析为 `( (a+b) + c )`。
因此，在词法单元 'a' 的位置需要两个开始标记，但直到读取词法单元 'c' 之后才能知道这一点。
当解析器到达紧跟在 'b' 后面的 '+' 标记时，可以调用 `precede()` 在 'a' 位置复制起始标记，然后在 'c' 之后放置对应的结束标记。

**示例：**

- [自定义语言支持教程：语法和解析器](grammar_and_parser.md)（使用 Grammar-Kit）
- [属性语言插件](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties) 的简单 [`PropertiesParser`](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/parsing/PropertiesParserDefinition.java) 实现。
- RegEx 语言的复杂 [`RegExpParser`](%gh-ic%/RegExpSupport/src/org/intellij/lang/regexp/RegExpParser.java)

#### 空白字符和注释 {id="whitespace-and-comments"}

`PsiBuilder` 的一个核心特性是其对空白字符和注释的处理。
被视为空白字符或注释的标记类型由 `getWhitespaceTokens()` 和 `getCommentTokens()` 在 [`ParserDefinition`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 中定义。
`PsiBuilder` 会自动从传递给 `PsiParser` 的标记流中省略空白字符和注释标记，并调整 AST 节点的标记范围，以确保前导和尾随的空白字符标记不包含在节点内。

大多数语言无需覆盖默认返回语言无关 [`TokenSet.WHITE_SPACE`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/TokenSet.java) 的 `getWhitespaceTokens()`。
从 [`ParserDefinition.getCommentTokens()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 返回的标记集也用于搜索 [待办事项](https://www.jetbrains.com/help/idea/using-todo.html)。

为了更好地理解为简单表达式构建 PSI 树的过程，请参阅以下示意图：

![PsiBuilder](PsiBuilder.gif)

### PSI 实现 {id="psi-implementation"}

通常，为自定义语言实现 PSI 没有唯一的正确方式，插件作者可以根据使用 PSI 的代码（如错误分析、重构等）选择最方便的 PSI 结构和方法集。

然而，自定义语言的 PSI 实现必须使用一个基础接口，以支持诸如 [](rename_refactoring.md) 和 [](find_usages.md) 这样的功能。
每个可以重命名或引用的元素（如类定义、方法定义等）都需要实现 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)，并包含方法 `getName()` 和 `setName()`。

可用于实现和使用 PSI 的几个函数可以在 `com.intellij.psi.util` 包中找到，特别是位于 [`PsiUtilCore`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiUtilCore.java) 和 [`PsiTreeUtil`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiTreeUtil.java) 中。

> 使用 [PsiViewer 插件或内置的 PSI 查看器](explore_api.md#internalMode) 来探索和检查 PSI。
>

请参阅 [索引与 PSI 声明](indexing_and_psi_stubs.md) 以了解高级主题。
