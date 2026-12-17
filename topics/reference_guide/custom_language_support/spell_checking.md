<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 拼写检查

<link-summary>为自定义语言提供拼写检查功能。</link-summary>

<tldr>

**产品帮助**：[拼写检查](https://www.jetbrains.com/help/idea/spellchecking.html)

</tldr>

拼写检查用于检查代码中自然语言的正确性。
语言插件可以通过实现来实现自定义拼写检查
[`SpellcheckingStrategy`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/tokenizer/SpellcheckingStrategy.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spellchecker.support"/></include> 中注册它。

**示例：**

- [自定义语言支持教程：拼写检查](spell_checking_strategy.md)
- [`JavaSpellcheckingStrategy`](%gh-ic%/java/java-impl/src/com/intellij/spellchecker/JavaSpellcheckingStrategy.java)
- [`HtmlSpellcheckingStrategy`](%gh-ic%/spellchecker/xml/src/HtmlSpellcheckingStrategy.java)

## `SpellcheckingStrategy`

`SpellcheckingStrategy` 通过提供方法来定义自定义语言中 PSI 元素的拼写检查行为：

1. 哪些 PSI 元素应由该策略进行检查。
2. 如何从 PSI 元素中提取文本。
3. 文本如何被分割为单个单词。

该类已包含对注释、标识符和纯文本等基本部分的拼写检查默认策略。
如果无需额外功能，只需继承该类并注册即可。

为了对语言中的某些特定元素进行拼写检查，需重写 `getTokenizer()`
并使用 `isMyContext()` 来判断某个 PSI 元素是否应由该策略进行检查。
`getTokenizer()` 方法返回一个
[分词器](%gh-ic%/spellchecker/src/com/intellij/spellchecker/tokenizer/Tokenizer.java)
并在下文进行说明。

### `Tokenizer`

`tokenize()` 方法在 `Tokenizer` 中定义了需要进行拼写检查的 PSI 元素部分，通过将这些部分传递给
[`TokenConsumer`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/tokenizer/TokenConsumer.java).
在最简单的情况下，整个 PSI 元素会被消耗，其全部文本会被分割成单词并进行拼写检查。
对于这些简单情况，`SpellcheckingStrategy` 已经包含预定义的分词器：

- `SpellcheckingStrategy.TEXT_TOKENIZER` 用于简单的文本元素。
- `SpellcheckingStrategy.EMPTY_TOKENIZER` 用于不需要检查的元素。
- `myCommentTokenizer` 用于注释。
- `myXmlAttributeTokenizer` 用于 XML 属性。

然而，存在某些情况，PSI 元素中仅包含文本内容的片段。
在这些情况下，`tokenize()` 可以负责提取正确的文本范围，并将其依次传递给 `TokenConsumer`。
如果语言中的元素需要这种特殊处理，则应通过继承 `Tokenizer` 来定义分词器
并实现 `tokenize()` 中的所需逻辑。

**示例：**
[`MethodNameTokenizerJava`](%gh-ic%/java/java-impl/src/com/intellij/spellchecker/MethodNameTokenizerJava.java)

#### `Splitter`

在 `Tokenizer.tokenize()` 中，`consumeToken()` 方法可以接受一个
[`Splitter`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/inspections/Splitter.java) 实例作为第二个参数。
`Splitter` 定义了文本如何被分割成单词，这并不总是简单地在空白处分割。
例如，标识符或变量采用驼峰命名法或下划线命名法，需要以不同方式分割，以便拼写检查单独的部分。
以示例来看，
[`IdentifierSplitter`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/inspections/IdentifierSplitter.java),
如何将标识符分割为独立的单词。

自定义语言可以通过继承 `Splitter` 并实现 `split()` 方法中的逻辑，来为元素定义特殊的分割规则，以获取文本中的单词。

## 抑制拼写检查 {id="suppressing-spellchecking"}

支持抑制检查注解的自定义语言可以继承
[`SuppressibleSpellcheckingStrategy`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/tokenizer/SuppressibleSpellcheckingStrategy.java)
以使拼写检查可抑制。
实现会重写 `isSuppressedFor()`，以检查所传入元素是否已抑制拼写检查警告
并重写 `getSuppressActions()` 以添加抑制警告的快速修复操作。

**示例：**
[`XmlSpellcheckingStrategy`](%gh-ic%/spellchecker/xml/src/XmlSpellcheckingStrategy.java)

## 提供字典 {id="providing-dictionaries"}

### `BundledDictionaryProvider`

一些自定义语言可能具有特定的固定词汇或键标识符。
这些词汇可以提供在额外的字典中
[BundledDictionaryProvider](%gh-ic%/spellchecker/src/com/intellij/spellchecker/BundledDictionaryProvider.java).
实现 `getBundledDictionaries()` 以返回词汇字典的路径（<path>*.dic</path> 文件）
并将其注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spellchecker.bundledDictionaryProvider"/></include> 中。

**示例：**
[`PythonBundledDictionaryProvider`](%gh-ic%/python/src/com/jetbrains/python/spellchecker/PythonBundledDictionaryProvider.java)

### `RuntimeDictionaryProvider`

[`RuntimeDictionaryProvider`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/dictionary/RuntimeDictionaryProvider.java)
允许提供（动态）字典，这些字典在运行时生成，例如从服务器下载，或从项目源代码即时创建等。
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spellchecker.dictionary.runtimeDictionaryProvider"/></include> 中注册。

**示例：**
[`PyPackagesDictionary`](%gh-ic%/python/src/com/jetbrains/python/packaging/PyPackagesDictionary.kt)

## 语法检查（Grazie 插件）
{id="grammar-checks"}

[Grazie Lite](https://plugins.jetbrains.com/plugin/12175-grazie-lite)（内置）和
[Grazie Pro](https://plugins.jetbrains.com/plugin/16136-grazie-pro/)
插件为所有文本提供智能拼写和语法检查。

要使用下面提到的 API，需在插件 ID `tanvd.grazi` 上添加一个 [依赖](plugin_dependencies.md)。

### `TextExtractor`

为定义如何从 PSI 提取自然语言文本，需实现
[`TextExtractor`](%gh-ic%/plugins/grazie/src/main/kotlin/com/intellij/grazie/text/TextExtractor.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.grazie.textExtractor"/></include> 中注册。

**示例：** [`JavaTextExtractor`](%gh-ic%/plugins/grazie/java/src/main/kotlin/com/intellij/grazie/ide/language/java/JavaTextExtractor.java)

### `ProblemFilter`

为忽略特定报告的问题，实现 [`ProblemFilter`](%gh-ic%/plugins/grazie/src/main/kotlin/com/intellij/grazie/text/ProblemFilter.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.grazie.problemFilter"/></include> 中注册。

**示例：** [`JavadocProblemFilter`](%gh-ic%/plugins/grazie/java/src/main/kotlin/com/intellij/grazie/ide/language/java/JavadocProblemFilter.java)
