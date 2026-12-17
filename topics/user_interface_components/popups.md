<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 弹出窗口

<link-summary>创建不同类型的弹出窗口。</link-summary>

IntelliJ 平台用户界面广泛使用弹出窗口——即没有边框（无显式关闭按钮）且在失去焦点时自动消失的半模态窗口。
在插件中使用这些控件可确保插件与 IDE 其他部分之间拥有一致的用户体验。

提示框可选地显示标题，可选地移动和调整大小（并支持记住其大小），并且可以嵌套（当选择一个项目时显示另一个提示框）。

[`JBPopupFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/JBPopupFactory.java) 创建显示不同类型组件的提示框，具体取决于实际需求。
最常用的几种方法是：

| 方法                          | 说明                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `createComponentPopupBuilder()` | <p>通用方法，允许显示任意 [Swing](https://docs.oracle.com/javase/tutorial/uiswing/) 组件。</p><p> 参阅 [`ComponentPopupBuilder`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/ComponentPopupBuilder.java) 的方法以获取可能的选项。</p><p>**示例：** [`IntentionPreviewPopupUpdateProcessor`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/intention/impl/preview/IntentionPreviewPopupUpdateProcessor.kt) 创建一个显示意图预览的提示框。</p> |
| `createPopupChooserBuilder()`   | <p>用于从一个简单的 `java.util.List` 中选择一个或多个项目。</p><p> 参阅 [`PopupChooserBuilder`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/PopupChooserBuilder.java) 的方法以获取可能的选项。</p><p>**示例：** [`ShowMessageHistoryAction`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/actions/ShowMessageHistoryAction.kt) 创建一个在提交信息文本区域中显示最近提交消息历史的提示框。</p>                                            |
| `createConfirmation()`          | <p>用于在两个选项之间进行选择，并根据所选选项执行不同的操作。</p><p>**示例：** [`VariableInplaceRenamer`](%gh-ic%/platform/lang-impl/src/com/intellij/refactoring/rename/inplace/VariableInplaceRenamer.java) 在原地重命名操作中提供无效变量名后显示确认弹窗。</p>                                                                                                                                          |
| `createActionGroupPopup()`      | <p>显示来自一个 [操作组](grouping_actions_tutorial.md) 的操作，并执行用户选择的操作。</p><p>**示例：** [`ShowRecentFindUsagesGroup`](%gh-ic%/platform/lang-impl/src/com/intellij/find/impl/ShowRecentFindUsagesGroup.java) 通过 <ui-path>Edit / Find Usages / Recent Find Usages</ui-path> 调用，并显示最近的“查找使用”分组弹窗。</p>                                                                                                                              |

### 操作组 {id="action-groups"}

操作组弹窗除了支持常规的箭头键外，还支持通过键盘以多种方式选择操作。
传递 [`JBPopupFactory.ActionSelectionAid`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/JBPopupFactory.java) 枚举中的一个常量，以决定操作是否可以通过其序号对应的键进行选择
- 按下对应序号的键
- 输入其部分文本（快速搜索）
- 按下其快捷键字符

对于项目集合固定的弹出菜单，推荐的选中方式是顺序编号。
对于项目数量可变且可能很大的弹出菜单，快速搜索通常效果最佳。

### 列表弹出菜单 {id="list-popups"}

要创建一个比简单
[`JList`](https://docs.oracle.com/en/java/javase/24/docs/api/java.desktop/javax/swing/JList.html)
更灵活的列表式弹出菜单，并且不将可能的选择项作为操作组中的操作表示，应使用
[`JBPopupFactory.createListPopup()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/JBPopupFactory.java)
并配合一个
[`ListPopupStep`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/ui/popup/ListPopupStep.java)
实现（通常使用 [`BaseListPopupStep`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/util/BaseListPopupStep.java) 作为基础）。
需要重写的关键方法有：
- `getTextFor()` - 返回项目显示的文本
- `onChosen()` - 当项目被选中时被调用

在 `onChosen()` 方法中返回一个新的弹出步骤以实现分层（嵌套）弹出菜单。

### 显示弹出菜单 {id="showing-popup"}

一旦创建了弹出菜单，可通过调用其中一个 `show()` 方法来显示它。
让 IntelliJ 平台根据上下文自动选择位置，通过调用 `showInBestPositionFor()`，或者通过像 `showUnderneathOf()` 和 `showInCenterOf()` 这样的方法显式指定位置。

> `show()` 方法会立即返回，并不会等待弹出框关闭。
>
{style="note"}

当弹出框关闭时执行某些操作，可以使用以下方法之一：
- 使用 `addListener()` 方法将其附加一个监听器
- 重写弹出内容中的某个方法，例如 [`PopupStep.onChosen()`](%gh-ic%/platform/core-ui/src/openapi/ui/popup/PopupStep.java)
- 为弹出框内的自定义组件附加事件处理器
