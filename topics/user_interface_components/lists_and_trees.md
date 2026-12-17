<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 列表和树控件

<link-summary>创建与 IntelliJ 平台 UI 组件一致的列表和树组件。</link-summary>

### `JBList` 和 `Tree` {id="jblist-and-tree"}

代替标准 [Swing `JList`](https://docs.oracle.com/en/java/javase/24/docs/api/java.desktop/javax/swing/JList.html) 组件，
使用 [`JBList`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBList.java) 作为即插即用的替代方案。
`JBList` 在 `JList` 基础上支持以下额外功能：

* 当项目内容无法适应列表框宽度时，绘制包含完整文本的提示框。
* 当列表框中无项目时，在中间位置绘制灰色文本消息。
  通过调用 `getEmptyText().setText()` 可自定义文本。
* 在列表框右上角绘制忙碌图标，以指示正在进行后台操作。
  可通过调用 `setPaintBusy()` 来启用此功能。

类似地，[`Tree`](%gh-ic%/platform/platform-api/src/com/intellij/ui/treeStructure/Tree.java) 提供了对标准功能的替代方案。
[Swing `JTree`](https://docs.oracle.com/en/java/javase/24/docs/api/java.desktop/javax/swing/JTree.html).
除了 [`JBList`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBList.java) 提供的功能外，它还支持广泛的选区绘制（Mac 风格）以及拖放时的自动滚动。

### `ColoredListCellRenderer` 和 `ColoredTreeCellRenderer` {id="coloredlistcellrenderer-and-coloredtreecellrenderer"}

为了自定义列表框或树中项的显示，可使用 [`ColoredListCellRenderer`](%gh-ic%/platform/platform-api/src/com/intellij/ui/ColoredListCellRenderer.java) 或 [`ColoredTreeCellRenderer`](%gh-ic%/platform/platform-api/src/com/intellij/ui/ColoredTreeCellRenderer.java) 作为单元格渲染器。
使用这些类，可以通过调用 `append()` 组合具有不同属性的多个文本片段，并通过调用 `setIcon()` 为项设置可选图标。
渲染器会自动处理选中项的正确文本颜色设置以及许多平台特定的渲染细节。

### `ListSpeedSearch` 和 `TreeSpeedSearch` {id="listspeedsearch-and-treespeedsearch"}

为了便于通过键盘选择列表框或树中的项，可使用 [`ListSpeedSearch`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/ListSpeedSearch.java) 和 [`TreeSpeedSearch`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/TreeSpeedSearch.java) 在其上安装快速搜索处理器。
这可以通过简单地调用 `new ListSpeedSearch(list)` 或 `new TreeSpeedSearch(tree)` 来实现。
为了自定义用于定位元素的文本，需重写 `getElementText()` 方法。
另一种方式是传递一个函数，将项目转换为字符串。
函数需要作为 `elementTextDelegate` 传递给 [`ListSpeedSearch`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/ListSpeedSearch.java) 构造函数，或作为 `toString` 传递给 [`TreeSpeedSearch`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/TreeSpeedSearch.java) 构造函数。

### `ToolbarDecorator`

在插件开发中，一个非常常见的任务是显示一个列表或树，用户可以在其中添加、删除、编辑或重新排序项目。
该任务的实现受到 [`ToolbarDecorator`](%gh-ic%/platform/platform-api/src/com/intellij/ui/ToolbarDecorator.java) 的极大便利。
该类提供带有项目操作的工具栏，并在底层列表模型支持的情况下自动启用列表框中的拖放重排功能。
工具栏位于列表上方或下方的位置取决于 IDE 运行的平台。

要使用工具栏装饰器：

* 为支持列表框中项目移除和重新排序，确保列表模型实现了 [`EditableModel`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/EditableModel.java)。
  [`CollectionListModel`](%gh-ic%/platform/util/ui/src/com/intellij/ui/CollectionListModel.java) 是一个便捷的模型类，实现了该接口。
* 调用 [`ToolbarDecorator.createDecorator()`](%gh-ic%/platform/platform-api/src/com/intellij/ui/ToolbarDecorator.java) 来创建一个装饰器实例。
* 为支持添加和/或移除项目，调用 `setAddAction()` 和/或 `setRemoveAction()`。
* 为了在标准按钮之外添加其他按钮，调用 `addExtraAction()` 或 `setActionGroup()`。
* 调用 `createPanel()` 并将其返回的组件添加到面板中。

<!--
### AbstractTreeBuilder and AbstractTreeStructure
TODO link to tutorial
-->
