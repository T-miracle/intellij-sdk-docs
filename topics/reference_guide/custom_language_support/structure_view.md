<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 结构视图

<link-summary>实现一个自定义语言的文件结构视图，显示文件元素树。</link-summary>

<tldr>

**产品帮助**：[源文件结构](https://www.jetbrains.com/help/idea/viewing-structure-of-a-source-file.html)

</tldr>

针对特定文件类型的结构视图实现可以在多个层面进行定制。
如果自定义语言插件提供了 [`StructureView`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureView.java) 的实现，可以完全用自定义的用户界面组件替代标准的结构视图实现。
然而，对于大多数语言来说，这并非必要，可以复用 IntelliJ 平台提供的标准 `StructureView` 实现。

> 要修改现有的结构视图（例如添加或筛选内置语言支持的节点），请使用在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.structureViewExtension"/></include> 中注册的 [`StructureViewExtension`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/structureView/StructureViewExtension.java)。
>

结构视图的起点是 [`PsiStructureViewFactory`](%gh-ic%/platform/editor-ui-api/src/com/intellij/lang/PsiStructureViewFactory.java)，
并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.psiStructureViewFactory"/></include> 中。

**示例：**
- [`PsiStructureViewFactory`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/structureView/PropertiesStructureViewBuilderFactory.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)
- [自定义语言支持教程：结构视图](structure_view_factory.md)

为了复用 IntelliJ 平台对 `StructureView` 的实现，插件会从其 [`PsiStructureViewFactory.getStructureViewBuilder()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/lang/PsiStructureViewFactory.java) 方法返回一个 [`TreeBasedStructureViewBuilder`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/TreeBasedStructureViewBuilder.java)。
作为构建模型，插件可以指定 [`TextEditorBasedStructureViewModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/TextEditorBasedStructureViewModel.java) 的一个子类，并通过重写该子类的方法，为特定语言定制结构视图。

**示例：**
[`StructureViewModel`](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/structureView/PropertiesFileStructureViewModel.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)

主要需要重写的方法是 `getRoot()`，它返回一个 [`StructureViewTreeElement`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureViewTreeElement.java) 的实例。
该接口没有标准实现，因此插件需要完全实现它。

结构视图树通常作为 PSI 树的局部镜像来构建。
在实现 `StructureViewTreeElement.getChildren()` 时，插件可以指定特定 PSI 树节点的哪些子元素需要在结构视图中表示为元素。
另一个重要的方法是 `getPresentation()`，可用于自定义结构视图中表示元素的文本、属性和图标。

`StructureViewTreeElement.getChildren()` 的方法实现需要与 `TextEditorBasedStructureViewModel.getSuitableClasses()` 相匹配。
后者方法返回一个 `PsiElement` 派生类的数组，这些类可作为结构视图中的元素显示。
用于在结构视图首次打开或启用 <control>Autoscroll from source</control> 选项时，选择与光标位置匹配的结构视图项。

**示例：**
[`StructureViewTreeElement`](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/editor/PropertyStructureViewElement.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)
