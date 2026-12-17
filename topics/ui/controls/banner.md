<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 顶部横幅

<link-summary>关于在界面中使用横幅的指南。</link-summary>

<tldr>

**实现**：[`EditorNotificationProvider`](%gh-ic%/platform/platform-api/src/com/intellij/ui/EditorNotificationProvider.java)

**相关**: [](informing_users.md#editor-banner)

</tldr>

一个横幅通知会向用户告知项目中特定上下文的状态。
例如，当某个文件缺少或配置损坏时。

![](banner_error.png){width=796}

## 何时使用 {id="when-to-use"}

如果用户操作需要在文件标签页、工具窗口或对话框中引起注意，但无需立即执行，则使用横幅。

![](tool-window.png){width=600 style=block}
*需要重新连接数据库才能进行编辑。*

![](dialog-example.png){width=500 style=block}
*需要安装组件才能运行可用的虚拟设备。*

**不要**在没有特定 UI 组件可关联时使用横幅。
此时请在主窗口中使用 [气泡通知](balloon.md)。

对于其他所有情况，请选择另一种通知类型。

### 横幅的类型 {id="types-of-banners"}

#### 信息 {id="information"}

当操作可以提升用户的流程效率，但被视为可选且可安全忽略时，应使用横幅。

![](information-example.png){width=733 style=block}
*新的工具窗口 UI 被建议用于优化版本控制的工作流程。*

#### 警告 {id="warning"}

用于建议可能影响用户工作流程的操作。

![](warning-example.png){width=698 style=block}
*生成的文件应直接进行编辑。*

#### 错误 {id="error"}

用于建议用户为解除工作流程阻塞而必须执行的操作。

![](banner_error.png){width=796 style=block}
*语法高亮及其他检查在未为项目定义 JDK 时将失效。*

## 使用方法 {id="how-to-use"}

![](banner_structure.png){width=504}

### 提示信息 {id="message"}

* 提示信息应为 [简短且描述性](writing_short.md)（最多两句话），并遵循 [标点符号](punctuation.md) 指南。
* 使用句子首字母大写的形式（句子大小写）。

### 操作 {id="actions"}

* 操作名称应为 [简短且描述性](writing_short.md)，最好不超过两个到三个词。
* 使用句子首字母大写的形式（句子大小写）。
* 将操作数量限制在两个以内，以确保在特定上下文中行动呼吁清晰明确。
* 优先使用内置的 '隐藏' 操作，而不是创建独立的操作。

### 图标（可选） {id="icon-optional"}

* 可以使用 16&times;16 个图标来补充信息，例如一个礼物图标用于宣传功能。

### 位置 {id="placement"}

* 将横幅放置在相关 UI 组件的顶部。
* 可以浮动或与内容相邻，具体取决于可用空间的大小以及是否需要最小化内容的垂直移动。

![](float-example.png){width=509}

*横幅会浮现在预览表面之上，以减少代码编辑过程中的移动。*
