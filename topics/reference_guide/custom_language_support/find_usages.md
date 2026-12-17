<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 查找用法

<link-summary>在自定义语言中实现“查找使用”操作的介绍。</link-summary>

<tldr>

**产品帮助**：[查找用法](https://www.jetbrains.com/help/idea/find-highlight-usages.html)

</tldr>

“查找使用”操作是一个多步骤过程，该过程的每个步骤都需要自定义语言插件的参与。

语言插件通过注册 [`FindUsagesProvider`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 的实现参与“查找使用”过程
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.findUsagesProvider"/></include> 中，并通过使用 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 和 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 实现 PSI。

> 在函数参数和局部变量等情况下，考虑重写 [`PsiElement.getUseScope()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 以返回更窄的作用域。
> 例如，返回最近函数定义的作用域可以显著减少在重命名此类元素时需要解析的文件数量以及需要解析的引用数量。

_查找使用_ 操作的步骤如下：
* 在 _查找使用_ 操作可以被调用之前，IDE 会为自定义语言中每个文件中的单词构建索引。
  使用从 [`FindUsagesProvider.getWordsScanner()`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 返回的 [`WordsScanner`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/cacheBuilder/WordsScanner.java) 实现，加载每个文件的内容，并将其传递给单词扫描器，同时传递单词消费者。
  单词扫描器将文本分解为单词，为每个单词定义上下文（代码、注释或字面量），并将单词传递给消费者。
  实现单词扫描器的最简单方式是使用 [`DefaultWordsScanner`](%gh-ic%/platform/indexing-impl/src/com/intellij/lang/cacheBuilder/DefaultWordsScanner.java) 实现，将其传入lexer token类型的集合，这些类型被当作标识符、字面量和注释处理。
  默认的单词扫描器将使用lexer将文本分解为标记，并处理注释和字面量标记文本的拆分为单独的单词。
* 当用户调用 _Find Usages_ 操作时，IDE 会定位需要搜索的 PSI 元素的引用。
  光标位置处的 PSI 元素（即光标位置处标记的直接树父元素）必须是 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 或 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java)，且能解析为 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)。
  单词缓存将用于搜索来自 [`PsiNamedElement.getName()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 方法返回的文本。
  同时，如果 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 文本范围包含除 `getName()` 返回的标识符之外的其他文本（例如，如果 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 表示一个 JavaScript 函数，且其文本范围包含函数名称之外的“`function`”关键字），则必须重写 `getTextOffset()` 方法以适配 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)，并返回该元素文本范围内标识符名称的起始偏移量。
* 一旦定位到元素，IDE 会调用 [`FindUsagesProvider.canFindUsagesFor()`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 来询问插件该_查找使用_操作是否适用于该特定元素。
* 当向用户显示_查找使用_对话框时，会调用 [`FindUsagesProvider.getType()`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 和 [`FindUsagesProvider.getDescriptiveName()`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 以确定元素应如何向用户呈现。
* 对于包含搜索词的每个文件，IDE 会构建 PSI 树并递归遍历该树。
  每个元素的文本被分割为单词，然后进行扫描。
  如果该元素被索引为标识符，将检查每个单词是否为 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java)，并解析到被搜索的该元素的使用处。
  如果该元素被索引为注释或字面量，且启用了注释或字面量的搜索，则检查该单词是否等于被搜索元素的名称。
* 收集到使用情况后，结果将在使用情况面板中显示。
  每个找到的元素显示的文本来自 [`FindUsagesProvider.getNodeText()`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java) 方法。
  为了按类型分组结果，需实现 [`UsageTypeProvider`](%gh-ic%/platform/usageView-impl/src/com/intellij/usages/impl/rules/UsageTypeProvider.java)
  并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.usageTypeProvider"/></include> 中注册以提供自定义或预定义的 [`UsageType`](%gh-ic%/platform/usageView/src/com/intellij/usages/impl/rules/UsageType.java)。

**示例：**
- 在 [属性语言插件](%gh-ic%/plugins/properties) 中实现 [`FindUsagesProvider`](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/findUsages/PropertiesFindUsagesProvider.java)
- [自定义语言支持教程：查找用法](find_usages_provider.md)

### 结果分组 {id="grouping-results"}

为了使找到的元素标题在“查找使用”工具窗口的标题中正确显示，请提供 [`ElementDescriptionProvider`](%gh-ic%/platform/core-api/src/com/intellij/psi/ElementDescriptionProvider.java) 的实现。
此情况下传递给提供者的 [`ElementDescriptionLocation`](%gh-ic%/platform/core-api/src/com/intellij/psi/ElementDescriptionLocation.java) 将是一个 [`UsageViewLongNameLocation`](%gh-ic%/platform/usageView/src/com/intellij/usageView/UsageViewLongNameLocation.java) 实例。

**示例：**
[`ElementDescriptionProvider`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/PropertiesDescriptionProvider.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)
