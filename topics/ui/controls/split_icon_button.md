<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 拆分图标按钮

<link-summary>使用拆分图标按钮的用户界面指南。</link-summary>

<tldr>

**实现**：[`SplitButtonAction`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/actionSystem/SplitButtonAction.java)

</tldr>

拆分图标按钮出现在水平 [工具栏](toolbar.md) 上，由两部分组成：主图标和用于操作列表的三角形图标。

![](split_icon_button.png){width=706}

## 何时使用 {id="when-to-use"}

如果满足以下所有条件，可使用拆分图标按钮来减少水平工具栏上的操作数量：
* 工具栏上已有许多控件。
* 存在一组相似的操作。
* 用户更频繁地调用某一项操作，而非其他操作。
  或用户多次调用某项操作，然后切换到另一项操作并再次多次调用，但不会频繁在操作之间切换。

<note>决定是否将操作添加到工具栏时，请遵循 <a href="toolbar.md#what-items-to-add-on-toolbar"> 工具栏 </a> 指南。</note>

## 使用方法 {id="how-to-use"}

### 为菜单中的所有操作添加图标 {id="add-icons-to-all-menu-actions"}
确保下拉菜单中的所有操作都有图标。
当选择一个操作时，其图标将在工具栏中显示。

![](split_icon_button_main_action_icon.png){width=706}

### 禁用不可用的操作 {id="disable-unavailable-actions"}
不要隐藏不可用的操作，而是以禁用状态显示，以帮助用户将来定位它们。
操作菜单应始终打开，即使其中所有项目都已禁用。

![](split_icon_button_disabled_item.png){width=706}

