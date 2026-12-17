<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具窗口设计

<link-summary>使用工具窗口的 UI 指南。</link-summary>

工具窗口是主 IDE 窗口内的一个面板。
有关工具窗口的详细信息，请参阅 [IntelliJ IDEA Web 帮助](https://www.jetbrains.com/help/idea/tool-windows.html)。
有关实现工具窗口的详细信息，请参阅 [](tool_windows.md)。

![](toolwindow.png){width=706}

## 何时使用 {id="when-to-use"}

工具窗口提供访问代码所需信息、工具和服务的途径。
它们允许用户管理项目、运行和调试应用程序、查看 git 变更，以及与外部系统交互——所有这些操作都不需要离开主工作区。

<!-- Use the tool window to show a large amount of information that the user needs while working side-by-side with the editor or other tool windows. For example, viewing the project structure, running and debugging an application, and viewing git log.

## When not to use

### Small amount of information

If the amount of information is small, show it in the editor, main toolbar, status bar, or popup. For example, show version control changes in the editor gutter, breadcrumbs in the main toolbar, current branch and file details in the status bar, quick doc in a popup.

### Main window content is not needed

If the user does not need the information from the main window to complete an operation, show the content in the popup or dialog window. For example, the <control>Search Everywhere</control> popup, <control>Settings</control> dialog.
-->

## 工具窗口结构 {id="tool-window-structure"}

![](toolwindow_structure.png){width=706}

### 工具窗口名称 {id="tool-window-name"}

* 名称应为 [简短且描述性](writing_short.md)，最好不超过两个词。
* 使用标题大小写格式。
* 如果存在常用缩写，应在工具窗口名称显示在条带时提供缩写。
  例如，<code>Pull Requests</code> 变为 <code>PR</code>。

<table border="false" style="none">
    <tr>
        <td width="378"><img src="toolwindow_name.png" alt=""/></td>
        <td width="378"><img src="toolwindow_name_stripes.png" alt=""/></td>
    </tr>
</table>

<!--Show the tool window name in the tool window button and header. If there are tabs in the tool window header, add a colon after the tool window name. Otherwise, do not add it.-->

### 图标 {id="icon"}

为工具窗口按钮添加图标。
图标应以两种尺寸创建：20×20px 和 16×16px，灰色，单色。
参阅如何创建图标在 [图标指南](icons_style.md) 中。

<!--### Icon

Follow [tool window icons guidelines](icons_style#NNN.md) to create correct icons for tool windows.
// TODO: publish this chapter when the guideline about icons is public too
-->

#### 图标徽章用于反馈 {id="icon-badge-for-feedback"}

如果工具窗口内容发生变化，就在图标上方显示一个彩色徽章，可包含不同类型反馈，例如新更新或错误。

当内容变化时，不要更改工具窗口按钮的图标。

![](toolwindow_badge.png){width=706}

<!--**Exception:** <control>Problems</control> and <control>Event Log</control> icons change color and show the current status.-->

### 选项卡 {id="tabs"}

添加 [选项卡](tabs.md) 来分组相关内容或创建相似实例，例如运行会话、文件历史记录、查找结果。
相似实体的选项卡应可关闭。

![](toolwindow_tabs.png){width=706}

### 工具栏 {id="toolbar"}

为 [常用操作和过滤器](toolbar.md#what-items-to-add-on-toolbar) 添加一个工具栏。
详情请参阅 [工具栏指南](toolbar.md)。

<!--Put tool window viewing mode settings under the gear icon in the header. If there is no toolbar, put other options under the gear icon as well. For example, see the gear icon in the Project tool window.-->

## 使用方法 {id="how-to-use"}

### 可见性 {id="visibility"}

如果工具窗口尚未包含内容，则默认仅在窗口包含所有项目都可能使用的基础功能时显示其按钮，例如 <control>Version Control</control> 或 <control>Problems</control>。
否则，默认隐藏工具窗口按钮。
被隐藏的工具窗口仍可在 <control>More tool windows</control> 菜单中找到。

<table border="false" style="none">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="toolwindow_more_correct.png" alt=""/></td>
        <td width="50%"><format color="red" style="bold">错误 </format><img src="toolwindow_more_incorrect.png" alt=""/></td>
    </tr>
</table>

如果工具窗口与当前项目配置无关，请不要显示工具窗口按钮。
例如，对于没有 Maven 配置文件的项目，请不要显示 <control>Maven</control> 工具窗口。

### 方向 {id="orientation"}

#### 垂直窗口 {id="vertical-window"}

垂直工具窗口适用于树形结构，例如项目、结构或 Maven 工具窗口。

![](toolwindow_vertical.png){width=706}

#### 水平窗口 {id="horizontal-window"}

水平工具窗口适用于表格、宽内容或主从面板，例如 Git 日志、终端或问题列表。

![](toolwindow_horizontal.png){width=706}

### 空状态 {id="empty-state"}

如果工具窗口尚未包含内容，请显示 [空状态](empty_state.md) 以帮助用户开始使用该工具窗口。

<table border="false" style="none">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="toolwindow_empty_state_correct.png" alt=""/></td>
        <td width="50%"><format color="red" style="bold">错误 </format><img src="toolwindow_empty_state_incorrect.png" alt=""/></td>
    </tr>
</table>
