<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 选项卡

<link-summary>使用标签页的 UI 指南。</link-summary>

<tldr>

**实现**：[`JBTabbedPane`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBTabbedPane.java)

</tldr>


![选项卡](01_Tabs.png){width=706}

## 何时使用 {id="when-to-use"}

使用标签页来组织相关的内容。
遵循规则 [控件组](groups_of_controls.md)。

> 对于编辑器标签页，使用另一个组件 — [`JBEditorTabs`](%gh-ic%/platform/platform-api/src/com/intellij/ui/tabs/impl/JBEditorTabs.kt)
>
>在工具窗口中，标签页会自动生成。
>请参阅 [工具窗口](tool_window.md)。
>
{style="note"}

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

* 为标签页标签使用标题大写格式。
* 使标签简短，最好不超过三个词。
* 避免使用通用词汇，如“通用”或“高级”。
* 请参阅 [编写简短且清晰的](writing_short.md)。


<format color="369650" style="bold">正确</format>

![隐藏无法显示的标签页](02_How_to_use_correct.png){width=706}

<format color="E55765" style="bold">错误</format>

![隐藏无法显示的标签页](02_How_to_use_incorrect.png){width=706}


###  标签页顺序与布局 {id="tab-order-and-layout"}

将最常使用的功能内容放置在第一个标签页中。

当标签页无法容纳屏幕空间时，会自动隐藏在下拉组件下。
建议标签页数量不超过 8 个，但数量并非严格限制。

![隐藏无法显示的标签页](03_How_to_use.png){width=706}

### 无法使用的内容 {id="unavailable-content"}

当功能不可用时，不要移除或禁用该标签页。
在标签页内容区域中解释为何该标签页内容不可用。

## 位置 {id="placement"}

### 位置 {id="position"}

始终将标签页置于内容上方。
也可以放置在其他位置——底部、左侧或右侧——但此类布局极为罕见，可能会使用户困惑。


### 独立内容 {id="independent-content"}

不要在选项卡下放置独立的内容。
对此类内容应创建独立的选项卡。

<format color="369650" style="bold">正确</format>

![独立内容的正确放置](06_Placement_correct.png){width=706}

<format color="E55765" style="bold">错误</format>

![独立内容的错误放置](06_Placement_incorrect.png){width=706}

### 选项卡上方的控件 {id="controls-above-tabs"}
当选项卡上方存在其他 UI 控件时，应使用垂直缩进将其分开。

![标签页上方的 UI 控件](07_Placement_correct.png){width=706}

### 选项卡边框 {id="tabs-border"}

* 确保选项卡边框延伸至选项卡所占区域的边缘。
* 不要在选项卡内容区域周围添加可见边框。

<format color="369650" style="bold">正确</format>

![正确的底部边框](04_Placement_correct.png){width=706}

<format color="E55765" style="bold">错误</format>

![错误的底部边框](04_Placement_incorrect.png){width=706}

<format color="E55765" style="bold">错误</format>

![给标签内容添加边框](05_Placement_incorrect.png){width=706}
