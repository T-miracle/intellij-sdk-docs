<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 元素模式

<link-summary>使用元素模式匹配特定结构的 PSI 元素。</link-summary>
<p id="excerpt">
元素模式提供了一种通用方式来指定对象上的条件。
</p>
插件作者使用它们来检查 PSI 元素是否符合特定结构。
就像正则表达式对字符串测试一个（子）字符串是否匹配特定模式一样，元素模式用于对 PSI 元素的嵌套结构设置条件。
它们在 IntelliJ 平台中的两个主要应用是：

1. 指定在为自定义语言实现 [一个补全贡献者](completion_contributor.md) 时，自动补全应发生的场景。
2. 指定通过 [一个 PSI 引用贡献者](psi_references.md#contributed-references) 提供额外引用的 PSI 元素。

然而，插件开发者很少直接实现 [`ElementPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/ElementPattern.java)。
相反，使用 IntelliJ 平台提供的高层模式类：

| 类                                                                                               | 主要内容                                                                                                             | 典型示例                                                                                                                                                                                                                                                                          |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`StandardPatterns`](%gh-ic%/platform/core-api/src/com/intellij/patterns/StandardPatterns.java)     | 字符串和字符模式的工厂（见下文）；逻辑运算如 and、or、not                                     | [`LogbackReferenceContributor`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/ext/logback/LogbackReferenceContributor.kt), [`RegExpCompletionContributor`](%gh-ic%/RegExpSupport/src/org/intellij/lang/regexp/RegExpCompletionContributor.java)                                 |
| [`PlatformPatterns`](%gh-ic%/platform/core-api/src/com/intellij/patterns/PlatformPatterns.java)     | PSI、IElement 和 VirtualFile 模式的工厂                                                                     | [`FxmlReferencesContributor`](%gh-ic%/plugins/javaFX/src/org/jetbrains/plugins/javaFX/fxml/refs/FxmlReferencesContributor.java), [`PyDataclassCompletionContributor`](%gh-ic%/python/python-psi-impl/src/com/jetbrains/python/codeInsight/completion/PyDataclassCompletionContributor.kt) |
| [`PsiElementPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/PsiElementPattern.java)   | 用于 PSI 的模式；用于检查子节点、父节点或相邻叶子节点                                                     | [`XmlCompletionContributor`](%gh-ic%/xml/impl/src/com/intellij/codeInsight/completion/XmlCompletionContributor.java)                                                                                                                                                                      |
| [`CollectionPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/CollectionPattern.java)   | 过滤和检查模式集合；主要用于为其他高层模式类提供功能           | [`PsiElementPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/PsiElementPattern.java)                                                                                                                                                                                         |
| [`TreeElementPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/TreeElementPattern.java) | 专门用于检查（PSI）树结构的模式                                                                   | [`PyMetaClassCompletionContributor`](%gh-ic%/python/python-psi-impl/src/com/jetbrains/python/codeInsight/completion/PyMetaClassCompletionContributor.java)                                                                                                                                |
| [`StringPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/StringPattern.java)           | 检查字符串是否匹配，具有特定长度，具有特定的开头或结尾，或属于一组字符串中的某一个 | [`AbstractGradleCompletionContributor`](%gh-ic%/plugins/gradle/java/src/codeInsight/AbstractGradleCompletionContributor.kt)                                                                                                                                                               |
| [`CharPattern`](%gh-ic%/platform/core-api/src/com/intellij/patterns/CharPattern.java)               | 检查字符是否为空白字符、数字或 Java 标识符部分                                                      | [`CompletionUtil`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/completion/CompletionUtil.java)                                                                                                                                                                            |

IntelliJ 平台中的一些内置语言实现了自己的模式类，并可提供额外示例：

- [`XmlPatterns`](%gh-ic%/xml/xml-psi-api/src/com/intellij/patterns/XmlPatterns.java) 为 XML 属性、值、实体和文本提供了模式。
- [`PsiJavaPatterns`](%gh-ic%/java/java-psi-api/src/com/intellij/patterns/PsiJavaPatterns.java) 为 Java 中的字面量、字符串、参数以及方法/函数参数提供了模式。
- [`DomPatterns`](%gh-ic%/xml/dom-openapi/src/com/intellij/patterns/DomPatterns.java) 建立在 `XmlPatterns` 之上，并作为包装器，为 [DOM API](xml_models_dom.md) 提供进一步的模式。

## 示例 {id="examples"}

元素模式的良好起点是 [自定义语言支持教程](custom_language_support_tutorial.md)。
它们被用于教程中的 [补全](completion_contributor.md#define-a-completion-contributor) 和 [引用](reference_contributor.md#define-a-reference-contributor) 贡献者部分。
然而，IntelliJ 平台源代码中提供了许多内置语言（如 JSON、XML、Groovy、Markdown 等）的元素模式示例。
查看上表中的引用或搜索高级模式类的使用情况，将提供一个全面的列表，展示元素模式在实际代码中的应用方式。

例如，在 JavaFX 插件 [`FxmlReferencesContributor`](%gh-ic%/plugins/javaFX/src/org/jetbrains/plugins/javaFX/fxml/refs/FxmlReferencesContributor.java) 中，可以找到一个示例，用于判断给定的 PSI 元素是否是位于 <path>*.fxml</path> 文件中的 XML 属性值。

```java
XmlAttributeValuePattern attributeValueInFxml =
    XmlPatterns.xmlAttributeValue().inVirtualFile(
        virtualFile().withExtension(JavaFxFileTypeFactory.FXML_EXTENSION)
    );
```

如上代码所示，元素模式可以堆叠和组合，以创建更复杂的条件。
[`JsonCompletionContributor`](%gh-ic%/json/backend/src/com/intellij/json/codeinsight/JsonCompletionContributor.java) 中还包含另一个对 PSI 元素有更多要求的示例。

```java
PsiElementPattern.Capture<PsiElement> AFTER_COMMA_OR_BRACKET_IN_ARRAY =
    psiElement()
        .afterLeaf("[", ",")
        .withSuperParent(2, JsonArray.class)
        .andNot(
            psiElement().withParent(JsonStringLiteral.class)
        );
```

以上模式确保了 PSI 元素：

1. 在打开括号或逗号之后出现，通过在相邻的叶子元素上施加限制来表达这一点。
2. 具有 `JsonArray` 作为二级父元素，这表明 PSI 元素必须位于 JSON 数组内部。
3. 不具有 `JsonStringLiteral` 作为父元素，从而避免了数组内部包含括号或逗号的字符串导致误匹配的情况。

这个最后的例子表明，即使对于简单的模式，也必须仔细考虑边界情况。

## 工具与调试 {id="tools-and-debugging"}

处理元素模式可能比较棘手，插件开发者需要对底层 PSI 结构有扎实的理解才能正确实现。
因此，建议使用 [PsiViewer 插件或内置的 PSI 查看器](explore_api.md#internalMode) 并验证元素确实具有预期的结构和属性。

### 调试 {id="debugging"}

在本节中，假设插件开发者已经具备基本的 [一个调试器](https://www.jetbrains.com/help/idea/debugging-code.html) 使用知识，了解如何 [设置断点](https://www.jetbrains.com/help/idea/using-breakpoints.html#set-breakpoints)，以及如何设置 [断点的条件](https://www.jetbrains.com/help/idea/using-breakpoints.html#properties)。

在调试元素模式时，插件开发者需要牢记，元素模式的实例化位置与其实际使用位置是无关的。
例如，补全贡献者的模式在注册贡献者时被实例化，但补全时输入过程中才会进行模式检查。
因此，找到 IntelliJ 平台中调试元素模式的正确位置是第一步重要工作。

然而，在 `ElementPattern` 内部设置断点会导致大量误报，因为元素模式在 IDE 中被广泛使用。
一种过滤这些误报的方法是在断点上设置条件。
要找到模式被检查的位置，请按照以下步骤操作：

1. 在 `ElementPattern.accepts()` 方法上设置断点。
2. 为断点设置条件，检查模式字符串是否包含模式的_可识别部分_。
3. 进行调试，当断点触发时，确保是正确的模式，并检查调用栈以找到使用模式检查的相关方法。
4. 调试相关方法，例如 那些填充补全变体或查找引用的方法。

注意，可以通过在模式被**实例化**的位置设置断点，并检查其字符串表示来找到模式的可识别部分。

### 调试示例 {id="debugging-example"}

在上述 Markdown 代码示例中，`MarkdownLinkDestinationImpl` 被用于元素模式中。
现在，在以下位置设置断点：

```text
com.intellij.patterns.ElementPattern#accepts(
  java.lang.Object,
  com.intellij.util.ProcessingContext
)
```

在断点上右键单击，并设置以下条件：

```java
toString().contains("MarkdownLinkDestinationImpl")
```

现在启动一个调试会话，并打开一个 Markdown 文件。
当断点命中时，[调试工具窗口](https://www.jetbrains.com/help/idea/debug-tool-window.html) 中的调用堆栈显示在方法 `doGetReferencesFromProviders` 内于 [`ReferenceProvidersRegistryImpl`](%gh-ic%/platform/core-impl/src/com/intellij/psi/impl/source/resolve/reference/ReferenceProvidersRegistryImpl.java) 中检查了引用提供者。
这为后续调查提供了良好的起点。
