<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 多光标

<link-summary>在单个编辑器中处理多个光标。</link-summary>

<tldr>

**产品帮助**：[多光标和选择范围](https://www.jetbrains.com/help/idea/multicursor.html)

</tldr>

大多数编辑器操作（键盘导航、文本插入和删除等）将独立应用于每个光标。
每个光标都有其关联的选择范围，这是一个连续的文档字符范围（可以为空）。
当某个操作后两个或多个光标位于同一视觉位置时，它们将合并为一个光标，其关联的选择范围也将合并为一个。
当多个光标的选择范围发生重叠时，也会发生类似情况：仅保留一个光标，其选择范围将被合并。

存在一个“主光标”概念——非多光标感知操作以及需要单点文档上下文的操作（如代码补全）将在此光标上执行。
目前，最近一个光标被视为主光标。

## 核心功能 {id="core-functionality"}

与多光标实现相关的核心逻辑，例如访问当前存在的光标、添加和移除光标，可通过 [`CaretModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/CaretModel.java) 获取。
关于文本选择，请参阅 [`SelectionModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/SelectionModel.java)。

`CaretModel` 和 `SelectionModel` 中用于查询和修改光标及选择位置的方法，默认在主光标上生效。
在 `CaretModel.runForEachCaret()` 方法的上下文中，它们操作的是当前光标。

`SelectionModel.getBlockSelectionStarts()` 和 `getBlockSelectionEnds()` 在多光标状态下工作，返回所有选定区域。

## 编辑器操作 {id="editor-actions"}

### `EditorAction` 和 `EditorActionHandler` {id="editoraction-and-editoractionhandler"}

当调用 [`EditorActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionHandler.java) 时，会向其传递一个额外参数：一个其应操作的光标实例，或在无光标上下文时为 `null`。
如果处理器调用另一个处理器（同一 `actionId` 的委托处理器或完全不相关的处理器），该参数通常应原样传递给委托处理器（除非未向处理器提供上下文光标，但需要在特定光标上调用另一个处理器）。
当然，如果处理器的功能与光标/选择位置无关，可以直接忽略光标参数。

如果处理器需要实现多光标功能，可以在重写的 `doExecute` 方法中显式实现，但如果只需在每个光标上调用该方法，则只需向 `EditorActionHandler` 构造函数传递一个参数，即可在未提供特定光标上下文时，使 `doExecute` 对每个光标被调用。

### 编辑器操作委托 {id="editor-action-delegates"}

以下委托可用：

* [`EnterHandlerDelegate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/enter/EnterHandlerDelegate.java)
* [`BackspaceHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/BackspaceHandlerDelegate.java)
* [`JoinLinesHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/JoinLinesHandlerDelegate.java)
* [`EditorNavigationDelegate`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/EditorNavigationDelegate.java)
* [`SmartEnterProcessor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/smartEnter/SmartEnterProcessor.java)
* [`CommentCompleteHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/CommentCompleteHandler.java)
* [`StatementUpDownMover`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/moveUpDown/StatementUpDownMover.java)
* [`CodeBlockProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/CodeBlockProvider.java)

在处理程序中无需进行任何修改以支持多个光标 —— 它们已经为每个光标位置被调用。

## 输入操作 {id="typing-actions"}

### `TypedActionHandler`, `TypedHandlerDelegate`

[`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java) 和 [`TypedHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/TypedHandlerDelegate.java) 的实现仅在每个输入字符时被调用一次。
如果这些处理程序需要支持多个光标，则必须显式实现该功能。

[`EditorModificationUtil`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/EditorModificationUtil.java).
`typeInStringAtCaretHonorMultipleCarets()` 方法可用于执行此类情况下的常见任务：将相同文本插入到所有光标位置，并/或将所有光标相对地移动到当前位置。
其使用示例：

* [`TypedAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedAction.java).
* [`XmlGtTypedHandler`](%gh-ic%/xml/xml-ui-common/src/com/intellij/codeInsight/editorActions/XmlGtTypedHandler.java).

> [`TypedHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/TypedHandlerDelegate.java) 的实现会自动为每个光标被调用。
> 如果希望在输入时实现自定义多光标行为，则需要提供 [`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java)。
>
{style="note"}

## 代码洞察操作 {id="code-insight-actions"}

继承自 [`CodeInsightAction`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/actions/CodeInsightAction.java) 的现有操作仅对主光标有效。
为了支持多个光标，应继承 [`MultiCaretCodeInsightAction`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/actions/MultiCaretCodeInsightAction.java) 代替。
每个光标可能对应不同的编辑器和 PSI 实例，因此无法使用旧 API。
