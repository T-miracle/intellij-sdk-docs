<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 切换按钮

<link-summary>使用切换按钮的 UI 指南。</link-summary>

<tldr>

**实现**：参阅 [](#control)

</tldr>

切换按钮用于在“开启”和“关闭”状态之间切换。

![](toggle_button_example.png){width=53}

## 何时使用 {id="when-to-use"}

在搜索结果中使用切换按钮来切换项目状态：

![](example_se.png){width=676}

不要在对话框和菜单中的项目上使用切换按钮。
取而代之，在对话框中使用复选框，在菜单中使用勾选标记：

![](when_to_use_dialog_or_menu.png){width=400}

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

搜索结果中的切换按钮应与设置或菜单中的选项保持一致。
标签和大小写应与选项标签保持一致：

![](label_checkbox.png){width=228 style=block}
*偏好设置中的设置*

![](label_checkbox_se.png){width=676 style=block}
*搜索结果中的相同设置*

不要在搜索结果中仅提供设置项。

[//]: # (TODO: See [discoverability]&#40;discoverability.md&#41; for details.)

如果设置项位于树形结构或菜单中，请使用切换按钮的标签说明其所在位置：

![](label_tree.png){width=387 style=block}
*树形结构中的设置*

![](label_tree_se.png){width=676 style=block}
*在搜索结果中相同的设置；不同树层级之间用冒号分隔*

![](label_menu.png){width=497 style=block}
*在主菜单中的设置*

![](label_menu_se.png){width=676 style=block}
*在搜索结果中相同的设置；第一个菜单层级用竖线分隔，其余层级用冒号分隔*

请参阅 [复选框](checkbox.topic) 以编写复选框标签和菜单标签。

[//]: # (TODO: and [menu]&#40;menu_list.md&#41;)

不要在项目名称中添加“On”或“Off”字样，因为状态描述已包含在切换按钮中。

### 控制 {id="control"}

切换按钮通过 [`OnOffButton`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/OnOffButton.java) 实现。
但通常不要直接使用该类。
如果满足以下任一模式，IDE 会自动将按钮放入搜索结果中：

1. 如果这是系统、编辑器或其他类型的设置，请为该选项注册相应的 [`BooleanOptionDescription`](%gh-ic%/platform/platform-api/src/com/intellij/ide/ui/search/BooleanOptionDescription.java)。
   选项可以绑定（但不局限于）到在 <path>plugin.xml</path> 中注册的 [`SearchTopHitProvider`](%gh-ic%/platform/platform-api/src/com/intellij/ide/SearchTopHitProvider.kt) 实例，并使用 `<search.topHitProvider implementation="fq.class.name"/>` 标签进行配置。

   例如，请参阅 [`SystemOptionsTopHitProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/ui/SystemOptionsTopHitProvider.java)，它表示 <control>Reopen last project on startup</control> 复选框与 `BooleanOptionDescription` 的匹配关系。

2. 实现一个继承自 [`ToggleAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/ToggleAction.java) 的自定义操作，并在 <path>plugin.xml</path> 中注册该操作。

切换按钮在被鼠标点击或在项目行上按下 <shortcut>Enter</shortcut> 时会改变状态。
