<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具栏

<link-summary>使用工具栏的界面指南。</link-summary>


<tldr>

**相关**: [](action_system.md#buildingToolbarPopupMenu)

</tldr>

工具栏提供对常用操作和设置的快速访问。
它会出现在对话框、弹出窗口、工具窗口、列表、树形结构和表格中。

![包含 6 个图标和下拉列表的工具栏](toolbar.png){width=706}

## 工具栏项目 {id="toolbar-items"}

![包含各种 UI 控件的工具栏：操作图标按钮、下拉图标按钮、切换图标按钮、拆分图标按钮、搜索字段、按钮、标签、工具栏下拉列表以及溢出箭头](toolbar_items.png){width=706}

以下控件可以出现在工具栏上：
* [图标按钮](icon_button.md): 操作、切换按钮或下拉菜单
* [拆分图标按钮](split_icon_button.md)
* [工具栏下拉列表](toolbar_drop_down.md)
* [搜索字段](search_field.md)
* [按钮](button.topic)
* 分隔线
* 标签
* 向右箭头（三角形）

## 在工具栏上添加哪些项目 {id="what-items-to-add-on-toolbar"}

### 常用项目 {id="frequently-used-items"}
添加经常使用的操作和设置：
* 如果有使用统计，该功能的用户使用频率超过5%。
* 如果使用统计信息不可用：
  * 为该功能最常见的使用场景添加必要的项目。
  * 如果可能，为缺少使用统计日志的工具栏项目添加使用统计记录。
    使用 3 到 4 周后检查统计信息。
    如果项目被少于 5% 的功能用户使用，考虑将其从工具栏中移除。


<note>例外：一些操作由于广为人知，使用频率最高，例如复制和粘贴操作。
只将此类操作放置在工具栏中以推广其使用。
否则，仅将其放置在上下文菜单或主菜单中。</note>

### 新项目 {id="new-items"}
当为已存在工具栏的 UI 区域添加新的操作或设置时：如果新项目预计使用频繁，应添加以提升其可发现性。


## 使用方法 {id="how-to-use"}

### 位置 {id="location"}

工具栏可以是水平的或垂直的。
应该使用哪种类型，取决于工具栏所服务的控件类型。

#### 列表、树形结构、表格 {id="lists-trees-tables"}

对于出现在对话框和弹出窗口中的列表、树形结构和表格，使用水平工具栏。
将工具栏放置在控件的顶部。

![一个带有 5 个图标水平工具栏的工具栏，位于树形结构上方](toolbar_dialogs_horizontal.png){width=706}

#### 垂直工具窗口 {id="vertical-tool-windows"}

对于默认为垂直的工具窗口，使用水平工具栏。

![提交工具窗口，其上方有一个水平工具栏，下方是一个显示变更的树形结构](toolbar_vertical_tool_window.png){width=706}

#### 水平工具窗口 {id="horizontal-tool-windows"}

对于默认为水平的工具窗口，使用垂直工具栏。
在工具窗口的左侧放置工具栏。

![问题工具窗口，左侧有一个垂直工具栏，其中包含文件错误的列表](toolbar_horizontal_tool_window.png){width=706}

<br/>

如果一个水平工具窗口包含多个区域，且满足以下条件，则在除第一个区域之外的区域右侧放置工具栏：
* 这些区域采用主从布局，左侧为列表或树形结构，右侧为所选项目详情。
* 工具栏包含偶尔使用的操作，例如在 <control>Build</control> 工具窗口的 <control>Console</control> 部分中的 <control>Soft-Wrap</control> 设置。

这样工具栏就不会破坏主区域与详情区域之间的连接。


![构建工具窗口，其 Console 部分右侧有一个垂直工具栏](toolbar_horizontal_tool_window_at_right.png){width=706}

<br/>

水平工具栏可以在水平工具窗口中用于以下两种情况：
* 工具栏包含用于进程管理的操作，例如在 <control>Debug</control> 工具窗口中的 <control>Step In</control> 和 <control>Step Out</control>，或在 <control>Run</control> 工具窗口中的 <control>Run</control> 和 <control>Stop</control>。
  水平工具栏使操作更加醒目且易于访问。
* 工具栏包含需要水平空间的项目，例如在 <control>Git</control> 工具窗口中的 <control>search field</control> 和 <control>drop-down lists</control>。

![调试工具窗口，其上方有一个水平工具栏，包含运行、停止、继续、暂停、步进进入、步进退出等操作](toolbar_horizontal_tool_window_hor_toolbar_debug.png){width=706}


![Git 工具窗口，其上方有一个水平工具栏，包含一个搜索字段和四个下拉列表，用于过滤提交列表](toolbar_horizontal_tool_window_hor_toolbar_git.png){width=706}


### 项目对齐 {id="items-alignment"}
在垂直工具栏中，始终将项目顶部对齐。

在水平工具栏中：
* 默认情况下左对齐项目。
* 将使用频率较低的项目右对齐。

![键映射设置，包含一个树形结构和其上方的工具栏：工具栏左侧有展开、折叠和编辑图标按钮，右侧有一个搜索字段和另一个图标按钮](toolbar_items_alignment.png){width=706}


### 项目分组 {id="items-grouping"}
将相关工具栏项分组，并用线条分隔不同的组。

![一个包含三个图标组的工具栏：Build、Run、Debug 和 Profile 属于 Run 操作组；Git Update、Push、Diff 和另外两个属于 Git 操作组；Project Structure 和 Settings 属于 Settings 组](toolbar_items_grouping.png){width=706}

<br/>

如果有多个无关的图标，不要在每个图标后添加分隔线。
如果工具栏上图标数量不超过 5 个，可以完全省略分隔线。

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="toolbar_separators_correct.png" alt="一个包含五个图标且无分隔线的工具栏" width="378"/>
        </td>
        <td><format color="E55765" style="bold">错误</format>
            <img src="toolbar_separators_incorrect.png" alt="一个包含五个图标和三个分隔线的工具栏" width="378"/></td>
    </tr>
</table>

#### 标签 {id="label"}

如果标签有助于使图标更清晰，或者需要突出图标，就为图标组添加标签。
图标组加上标签后会更加醒目。

![一个水平工具栏，包含三个图标组，其中一组带有标签](toolbar_items_grouping_with_label.png){width=706}


### 项目顺序 {id="items-order"}
默认情况下，将独立项或组按以下顺序排列。

如果有使用统计信息，且热门项目未出现在工具栏的顶部或左侧，考虑按使用频率排序。

![一个垂直工具栏，图标类别从上到下依次为：操作、视图选项、一个用于在工具窗口中打开预览面板的操作、设置](toolbar_items_order.png){width=706}


### 工具栏溢出 {id="toolbar-overflow"}
工具栏的宽度通常由其所属的元素决定。
如果工具栏上没有足够的空间容纳所有项目，这些项目将被隐藏在 <control>chevron</control> 之下。
将箭头悬停显示隐藏的项目。

建议将工具栏项目数量控制在默认可见范围内。
否则项目将被隐藏，难以发现它们。

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <img src="toolbar_overflow.png" alt="一个位于树形结构上方的水平工具栏，包含七个图标，并在右侧显示一个溢出箭头" width="378"/>
        </td>
        <td>
            <img src="toolbar_overflow_hover.png" alt="与上图相同的界面，但溢出箭头被悬停：包含九个图标的完整工具栏变为可见" width="378"/>
        </td>
    </tr>
</table>


#### 避免使用两个工具栏 {id="avoid-two-toolbars"}
不要通过添加更多工具栏来抵消工具栏溢出。
如果工具栏项目过多：
* 将项目分组到下拉图标按钮下
* 根据 [](#what-items-to-add-on-toolbar) 中的指南移除不受欢迎的项目

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="more_toolbars_correct.png" alt="一个包含七个图标的垂直工具栏" width="378"/>
        </td>
        <td>
            <format color="E55765" style="bold">错误</format>
            <img src="more_toolbars_incorrect.png" alt="两个垂直工具栏叠加在一起，总共包含19个图标" width="378"/>
        </td>
    </tr>
</table>


### 工具栏边框 {id="toolbar-border"}

对于 <control>tool windows</control> 中的可滚动内容，如果内容处于顶部滚动位置，则不要显示工具栏边框。
当内容被滚动到工具栏下方时才显示边框。

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <img src="toolbar_scroll_top.png" alt="一个树形结构，上方有一个工具栏。树形结构位于顶部滚动位置，工具栏边框不可见。" width="378"/>
        </td>
        <td>
            <img src="toolbar_scroll_under.png" alt="一个树形结构，上方有一个工具栏。树形结构被工具栏遮挡，工具栏边框可见。" width="378"/>
        </td>
    </tr>
</table>


在非工具窗口区域，始终显示边框是可以接受的。


## 自定义 {id="customization"}

提供在主窗口中自定义工具栏的能力。
为此，请在 <ui-path>Settings | Appearance & Behavior | Menus and Toolbars</ui-path> 页的列表中添加工具栏。

