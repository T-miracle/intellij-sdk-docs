<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 文本选择

<link-summary>提供在扩展或缩小文本选择时使用的额外文本范围。</link-summary>

## 扩展/缩小文本选择 {id="extendingshrinking-text-selection"}

实现 [`ExtendWordSelectionHandler`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/ExtendWordSelectionHandler.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.extendWordSelectionHandler"/></include> 中注册它，于 <path>[plugin.xml](plugin_configuration_file.md)</path> 提供额外的文本范围，用于在扩展或缩小选择时使用。
从 `canSelect(PsiElement)` 返回 `true`，用于需要额外文本范围的 PSI 元素。
IntelliJ 平台将调用 `select(PsiElement, CharSequence, int, Editor)` 处理这些元素；在其中计算额外的文本范围，并以 `List<TextRange>` 形式返回。

参阅：

- [](surround_with.md)
- [](additional_minor_features.md)

### 实现 {id="implementation"}

IntelliJ 平台 IDE 中的两个操作 [扩展选择和缩小选择](https://www.jetbrains.com/help/idea/working-with-source-code.html#editor_code_selection) 会根据源代码结构调整选定的文本。
这使得用户不仅能选择表达式、代码块和函数定义，还能选择整行代码或 Javadoc 注释中的标签。

在实现自定义语言时，IntelliJ 平台提供了此扩展点的基本实现，根据 PSI 结构选择代码，以及选择整行代码。
在许多情况下，这足以提供良好的用户体验。
然而，有时提供额外的区域是有利的，用户可能希望在扩展或缩小选择时能够选择这些区域。

此扩展点有两个需要实现的方法：

1. `canSelect(PsiElement)` 在每个 PSI 元素上被调用，从光标位置的元素开始，逐级向上遍历其父元素。
   返回 `true` 以指示为该 PSI 元素包含更多的文本范围。
2. `select(PsiElement, CharSequence, int, Editor)` 返回在感兴趣的 PSI 元素内计算和返回的文本范围。

### 使用场景示例 {id="example-use-case"}

自定义语言开发人员的一个可能使用场景是函数调用 `f(a, b)`，其中函数调用节点有两个参数作为其子节点。
如果光标位于参数 `a`，扩展选择会首先选择参数 `a` 本身，然后在下一步扩展以覆盖整个函数调用。
然而，选择所有参数列表的中间步骤可能是有用的。
这可以通过以如下方式实现该扩展点：

1. 创建一个实现 `ExtendWordSelectionHandler` 的类，并将其注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.extendWordSelectionHandler"/></include> 中的 <path>plugin.xml</path>。
2. `canSelect(PsiElement)` 方法应返回 `true` 用于函数调用节点。
   这表明 `select(PsiElement, CharSequence, int, Editor)` 将针对函数调用节点被调用。
3. 当调用 `select()` 方法时，使用函数调用 PSI 元素或编辑器文本提取跨越参数 `a` 和 `b` 的文本范围，并以包含一个元素的 `List<TextRange>` 返回。

### 进一步洞察与调试 {id="further-insight-and-debugging"}

查看其他实现方式可以有效帮助理解该扩展点的工作原理。
有关此扩展点的更多细节，请参阅 [`DocTagSelectioner`](%gh-ic%/java/java-frontback-impl/src/com/intellij/codeInsight/editorActions/wordSelection/DocTagSelectioner.java)。
它提供了在 Javadoc 注释中选择标签名称（如 `@param`）的功能。
浏览具有 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.extendWordSelectionHandler"/></include> 实现的开源插件列表。

IntelliJ 平台中也有一些关键位置，在调试时可以设置断点。
当用户调用 _Extend Selection_ 时，由 [`SelectWordHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/SelectWordHandler.java) 处理。
然而，大部分工作实际上是在 [`SelectWordUtil`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/SelectWordUtil.java) 中完成的，其中 `processElement()` 会检查当前 PSI 元素适用的该扩展点的实现。
如果其中某项实现从其 `canSelect()` 方法返回 `true`，则会在 `askSelectioner()` 函数中提取额外的文本范围。
这些位置是设置断点并进行调试的良好候选位置。
