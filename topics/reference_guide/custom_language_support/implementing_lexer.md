<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实现词法分析器

<link-summary>了解词法分析器如何将文件内容拆分为词法单元。</link-summary>

[词法分析器](https://en.wikipedia.org/wiki/Lexical_analysis)（lexer）负责将文件内容拆分为词法单元（token）。
词法分析器是几乎所有自定义语言插件功能的基础，从基本的语法高亮到高级代码分析功能。

词法分析器的 API 由 [`Lexer`](%gh-ic%/platform/core-api/src/com/intellij/lexer/Lexer.java) 定义。

IDE 在三个主要上下文中调用词法分析器，如果需要，插件可以提供不同的词法分析器实现：

*  [语法高亮](syntax_highlighting_and_error_highlighting.md#lexer): 从扩展点实现中返回词法分析器
   [`SyntaxHighlighterFactory`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/fileTypes/SyntaxHighlighterFactory.java)
   在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.syntaxHighlighterFactory"/></include> 中注册的接口。

*  [构建文件的语法树](grammar_and_parser.md): 词法分析器预期从这里返回
   [`ParserDefinition.createLexer()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java)
   实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.parserDefinition"/></include> 中。

*  构建文件中单词的索引：
   如果使用基于词法分析器的单词扫描器实现，则会将词法分析器传递给
   [`DefaultWordsScanner`](%gh-ic%/platform/indexing-impl/src/com/intellij/lang/cacheBuilder/DefaultWordsScanner.java)
   构造函数。
   参阅 [](find_usages.md)。

用于语法高亮的词法分析器可以被增量调用，以仅处理文件的变更部分。
相反，用于其他上下文的词法分析器总是被调用以处理整个文件或嵌入在不同语言文件中的完整语言结构。

### 词法分析器状态 {id="lexer-state"}

一个可以增量使用的词法分析器可能需要返回其 *状态*，这意味着对应文件中每个位置的上下文。
例如，一个 [Java 词法分析器](%gh-ic%/java/java-syntax/src/com/intellij/java/syntax/lexer/JavaLexer.kt) 可以为顶层上下文、注释上下文和字符串字面量上下文拥有独立的状态。

语法高亮词法分析器的一个基本要求是，其状态必须由从 `Lexer.getState()` 返回的单个整数表示。
该状态将在词法分析从文件中间恢复时，传递给 `Lexer.start()` 方法，同时包含待处理片段的起始偏移量。
在其他上下文中使用的词法分析器始终可以从 `getState()` 返回 `0`。

### 词法分析器实现 {id="lexer-implementation"}

为自定义语言插件创建词法分析器的最简单方式是使用 [JFlex](https://jflex.de)。

类 [`FlexLexer`](%gh-ic%/platform/core-impl/src/com/intellij/lexer/FlexLexer.java) 和 [`FlexAdapter`](%gh-ic%/platform/core-impl/src/com/intellij/lexer/FlexAdapter.java) 将 JFlex 词法分析器适配到 IntelliJ 平台词法分析器 API。
一个 [JFlex 的修补版本](https://github.com/JetBrains/intellij-deps-jflex) 可以与位于 [IntelliJ 平台](https://github.com/JetBrains/intellij-community) 源代码中的词法分析器骨架文件 [`idea-flex.skeleton`](%gh-ic%/tools/lexer/idea-flex.skeleton) 配合使用，以创建与 `FlexAdapter` 兼容的词法分析器。
JFlex 的修补版本提供了一个新的命令行选项 `--charat`，该选项会将 JFlex 生成的代码修改为与 IntelliJ 平台骨架兼容。
启用 `--charat` 选项会将词法分析的源数据作为 `java.lang.CharSequence` 传递，而不是字符数组。

在使用 JFlex 开发词法分析器时，[Grammar-Kit 插件](https://plugins.jetbrains.com/plugin/6606-grammar-kit) 可能非常有用。
它为编辑 JFlex 文件提供了语法高亮及其他有用功能（<path>*.flex</path>）。

> 词法分析器（尤其是基于 JFlex 的词法分析器）必须覆盖整个文件，词法单元之间不能有遗漏。遇到当前位置不允许出现的字符时，应生成专用的词法单元。
> 词法分析器绝不能因遇到无效字符而提前中止。
>
{style="note"}

**示例：**
- [JFlex](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/parsing/Properties.flex) 的定义文件用于 [属性语言插件](%gh-ic%/plugins/properties)
- [自定义语言支持教程：词法分析器](lexer_and_parser_definition.md)

### 词法单元类型 {id="token-types"}

词法分析器中的词法单元类型由 [`IElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IElementType.java) 实例定义。
所有语言共用的许多词法单元类型在 [`TokenType`](%gh-ic%/platform/core-api/src/com/intellij/psi/TokenType.java) 中定义。
自定义语言插件应在适用时重用这些词法单元类型。
对于其他词法单元类型，插件需要创建新的 [`IElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IElementType.java) 实例，并将其与使用该词法单元类型的语言关联。
每当词法分析器遇到特定词法单元类型时，应始终返回相同的 [`IElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IElementType.java) 实例。

**示例：**
[词法单元类型](%gh-ic%/plugins/properties/properties-psi-api/src/com/intellij/lang/properties/parsing/PropertiesTokenTypes.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)

相关类型组（如 例如关键字）可使用 [`TokenSet`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/TokenSet.java) 定义。
一种语言的所有 `TokenSet` 应被组织在一个专用的 `$Language$TokenSets` 类中以供重用。

**示例：**
[`GroovyTokenSets`](%gh-ic%/plugins/groovy/groovy-psi/src/org/jetbrains/plugins/groovy/lang/psi/GroovyTokenSets.java)

### 内嵌语言 {id="embedded-language"}

在词法分析器层面可以实现的一个重要特性是，在单个文件中混合使用多种语言，例如在模板语言中嵌入 Java 代码片段。
假设某种语言支持将其片段嵌入到另一种语言中。
在这种情况下，它需要定义用于不同嵌入类型片段的变色标记（chameleon）词法单元类型，且这些词法单元类型需要实现 [`ILazyParseableElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/ILazyParseableElementType.java)。
包裹语言的词法分析器需要将嵌入语言的整个片段作为单一的变色标记返回，该标记的类型由嵌入语言定义。
为了解析变色标记的内容，IDE 将通过调用 [`ILazyParseableElementType.parseContents()`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/ILazyParseableElementType.java) 来调用嵌入语言的解析器。
