<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 用户界面概览

<link-summary>IntelliJ IDE 布局及核心 UI 组件简介</link-summary>

默认情况下，所有基于 IntelliJ 的 IDE 均使用以下布局：

<img src="ui_overview_main_window.png" alt="主窗口" width="1000"/>

所有基于 IntelliJ 的 IDE 的主应用窗口默认包含以下部分：
* [主工具栏](#main-toolbar) 位于顶部
* [条带](#stripes) 位于左侧和右侧，提供对工具窗口的快速访问
* [工具窗口](#tool-windows) 环绕编辑器的右侧、左侧和底部
* [编辑区域](#editor-area)
* [状态栏](#status-bar) 位于底部


IntelliJ 平台还提供了以下容器元素：
* [对话框](#dialogs)
* [弹出窗口](#popups)
* [通知](#notifications)
* [上下文菜单](#context-menus)

请参阅 [](Components.topic) 中的完整 UI 组件列表。

## 主工具栏 {id="main-toolbar"}
主工具栏提供对管理 IDE 和项目最常用工具的快速访问。
主工具栏是完全 [可定制](https://www.jetbrains.com/help/idea/customize-actions-menus-and-toolbars.html#customize-main-toolbar) 的，
这意味着用户可以隐藏不需要的控件和按钮，并添加新的控件。

<img src="ui_overview_main_toolbar.png" alt="主工具栏" width="1000"/>

### 项目小部件 {id="project-widget"}
一个下拉控件，用于打开现有项目或创建新项目：

<img src="ui_overview_project_widget.png" width="706" alt="项目小部件"/>

### VCS 小部件 {id="vcs-widget"}
一个用于管理 VCS 分支的下拉控件：

<img src="ui_overview_vcs_widget.png" width="706" alt="VCS 小部件"/>

### 运行小部件 {id="run-widget"}
一个用于选择运行配置的下拉控件，以及用于运行和调试代码的按钮：

<img src="ui_overview_run_widget.png" alt="运行小部件" width="706"/>

### 工具栏按钮 {id="toolbar-buttons"}
提供快速访问搜索、设置及其他重要 IDE 功能的图标按钮。

<img src="ui_overview_main_toolbar_buttons.png" alt="主工具栏按钮" width="706"/>

### 主菜单（在 Windows 和 Linux 上） {id="main-menu-on-windows-and-linux"}
在 Windows 和 Linux 上，工具栏还包含汉堡按钮：

<img src="ui_overview_main_toolbar_windows.png" alt="Windows 系统上的主工具栏" width="1000"/>

点击汉堡按钮后，菜单项会显示在右侧：

<img src="ui_overview_main_toolbar_windows_expanded.png" alt="主菜单展开" width="1000"/>

用户也可以选择将菜单显示在工具栏上方：

<img src="ui_overview_main_toolbar_windows_expanded_dark_down.png" alt="主菜单在单独一行上展开" width="1000"/>


## 工具窗口 {id="tool-windows"}
工具窗口是主应用程序窗口内的面板，用于解决不同任务，
例如，在项目工具窗口中导航项目文件，或在终端工具窗口中使用终端：
终端工具窗口：

<img src="ui_overview_tool_window.png" alt="终端工具窗口" width="706"/>

详情请参阅 [工具窗口](tool_window.md)。

## 条带 {id="stripes"}

主窗口的左右两侧包含垂直条带，其中包含工具窗口按钮。
默认情况下这些按钮以图标形式显示，但可以配置为在图标下方显示工具窗口名称：

<img src="ui_overview_stripes.png" alt="条带" width="706"/>

详情请参阅 [显示和隐藏工具窗口名称](https://www.jetbrains.com/help/idea/tool-windows.html#show_or_hide_tool_window_names)。

## 编辑区域 {id="editor-area"}

编辑器区域是 IntelliJ IDE 中用于编写、阅读和修改代码的主要工作区域：

<img src="ui_overview_editor.png" alt="编辑器" width="1000"/>

### 代码编辑器 {id="code-editor"}

IntelliJ 代码编辑器提供高亮显示、导航、重构以及其他强大的代码洞察功能。
有关实现细节，请参阅 [编辑器基础功能](editor_basics.md)。

### 编辑器选项卡 {id="editor-tabs"}

选项卡显示文件名和扩展名。
它们可以是 [固定显示](https://www.jetbrains.com/help/idea/using-code-editor.html#pin-or-unpin-a-tab)、[在独立窗口中打开](https://www.jetbrains.com/help/idea/using-code-editor.html#detach_tab) 或在 [分屏视图](https://www.jetbrains.com/help/idea/using-code-editor.html#split_screen) 中。

<img src="ui_overview_tabs.png" alt="编辑器选项卡" width="706"/>

有关编辑器中选项卡操作的更多细节，请参阅 [编辑器选项卡](https://www.jetbrains.com/help/idea/using-code-editor.html#manage_tabs)。
如需 UI 组件参考，请参阅 [选项卡](tabs.md)。

### 检查小部件 {id="inspection-widget"}
编辑器右上角的小控件显示错误、警告和拼写错误的数量，并允许导航到项目工具窗口中的详细视图。

<img src="ui_overview_inspection_widget.png" alt="检查小部件" width="706"/>

详情请参阅 [文件和项目分析](https://www.jetbrains.com/help/idea/file-and-project-analysis.html#analysis-current-file)。

### 编辑器边栏（Gutter） {id="gutter"}
编辑器左侧的垂直区域，提供重要信息和操作图标，便于快速访问。
显示行号以及折叠、导航和运行及调试代码的按钮，以及版本控制（VCS）条带和其他控件。

<img src="ui_overview_gutter.png" alt="编辑器边距" width="706"/>

详情请参阅 [编辑器边距](https://www.jetbrains.com/help/idea/editor-gutter.html)。

### 内联提示 {id="inlays"}

提示信息，显示额外内容如参数类型或变量值，并提供交互控件以显示注解、使用情况等。

<img src="ui_overview_inlays.png" alt="内联提示" width="706"/>

请参阅 [实现细节](inlay_hints.md) 和 [用户指南](https://www.jetbrains.com/help/idea/inlay-hints.html)。

### 浮动工具栏 {id="floating-toolbar"}
当用户在编辑器中选择一段代码时出现的小工具栏。
包含当前上下文中最常用操作的按钮和控件。
例如快速修复、AI 操作、基础重构以及代码格式化选项：

<img src="ui_overview_floating_toolbar.png" alt="浮动工具栏" width="706"/>

详情请参阅 [浮动工具栏](https://www.jetbrains.com/help/idea/working-with-source-code.html#floating_toolbar)。

## 状态栏 {id="status-bar"}

主窗口底部的状态栏显示项目和 IDE 当前状态以及当前打开文件的路径信息：

<img src="ui_overview_status_bar.png" alt="状态栏" width="706"/>

### 导航栏 {id="navigation-bar"}
状态栏左侧默认由导航栏占据，这是项目工具窗口的紧凑替代方案。
它显示所选文件的路径，并允许用户通过该路径跳转到其他文件和目录：

<img src="ui_overview_navigation_bar.png" alt="导航栏" width="706"/>

### 状态栏组件 {id="status-bar-widgets"}
状态栏右侧包含状态栏组件，用于显示各种 IDE 和项目设置的状态，并提供修改这些设置的操作。
例如，缩进组件显示当前文件代码格式化使用的空格数，并允许用户更改该数值：

<img src="ui_overview_status_bar_widget.png" alt="状态栏组件" width="706"/>

请参阅关于状态栏小部件实现的更多详细信息在 [状态栏组件](status_bar_widgets.md)。

## 对话框 {id="dialogs"}

在 IntelliJ 平台中，对话框是模态窗口，会覆盖主应用程序屏幕，并需要用户操作才能继续。
对话框可能用于不同的目的，例如设置 IDE 和项目、创建新实例、请求确认等。

### 对话框示例 {id="dialog-examples"}

设置：

<img src="ui_overview_settings.png" alt="设置对话框" width="706"/>

欢迎屏幕：

<img src="ui_overview_welcome_screen.png" alt="欢迎屏幕" width="706"/>

新项目向导：

<img src="ui_overview_new_project.png" alt="新项目向导" width="706"/>


## 弹出窗口 {id="popups"}

弹出窗口是一种轻量级窗口，会出现在应用程序屏幕之上。
与对话框不同，弹出窗口没有标准的 OS 标题栏，通常通过点击外部区域关闭。

### 弹出窗口示例 {id="popup-examples"}

补全弹出窗口：

<img src="ui_overview_completion.png" alt="补全弹出框" width="706"/>

文档弹出窗口：

<img src="ui_overview_documentation.png" alt="文档弹出框" width="706"/>


## 通知 {id="notifications"}

在 IntelliJ 平台中，不同的组件会根据消息的严重程度和上下文，向用户传达各种事件和状态变更。

### 气泡提示 {id="balloons"}

[通知气泡](balloon.md) 用于向用户提示与项目或 IDE 相关的事件或系统状态：

<img src="ui_overview_balloon.png" alt="通知气泡" width="706"/>

### 提示 {id="alerts"}

提示是模态窗口，会吸引用户的注意力，以传达关键信息或在继续之前要求确认：

<img src="ui_overview_alert.png" alt="提示" width="706"/>

### 提示横幅 {id="banners"}
[提示横幅](banner.md) 出现在编辑器上方或工具窗口中。
它们告知用户特定上下文的状态，并建议与该上下文相关的操作和快速修复。

<img src="ui_overview_banner.png" alt="顶部横幅" width="706"/>

## 上下文菜单 {id="context-menus"}

上下文菜单列出当前上下文可用的操作，并在右键点击时打开：

<img src="ui_overview_menu.png" alt="上下文菜单" width="706"/>
