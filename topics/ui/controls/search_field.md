<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 搜索字段

<link-summary>使用搜索字段的用户界面指南。</link-summary>

<tldr>

**实现**：[`SearchTextField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/SearchTextField.java)

</tldr>

搜索字段是一个 [输入字段](input_field.md)，帮助用户定位对象、操作或文本。

![](search_field.png){width=706}

[//]: # (TODO: See another article for [search results]&#40;search_results.md&#41;.)

## 何时使用 {id="when-to-use"}

当特定对象在一眼望过去时难以找到时，使用搜索字段：

* 存在大量对象，例如在 VCS 日志表或打开大文件的编辑器中。
* 对象不在单一位置，例如控件分布在不同的设置页面中。

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

不要在搜索字段中添加标签 <control>Search</control>。
放大镜图标具有自解释性。

<table style="none" border="false">
    <tr>
        <td><format style="bold" color="Green">修正 </format><img src="search_field_label_correct.png" width="378"/></td>
        <td><format style="bold" color="Red">错误 </format><img src="search_field_label_incorrect.png" width="378"/></td>
    </tr>
</table>

### 占位符 {id="placeholder"}

提供提示，例如搜索范围，作为占位符文本。

![](search_field_hints.png){width=706}

### 搜索和替换字段 {id="search-and-replace-fields"}

当搜索和替换字段同时显示时，用占位符标记以区分它们：

![](search_field_search_replace.png){width=706}

### 搜索选项 {id="search-options"}

在搜索字段内使用 [图标按钮](icon_button.md) 以节省空间，避免过度填充界面。

![](search_field_search_options.png){width="706"}

图标按钮在启用时应改变背景颜色，以便清楚地显示哪些选项当前已启用。

![](search_field_enabled_icons.png){width=706}

### 选项卡导航 {id="tab-navigation"}

使用 <control>Tab</control> 使图标按钮易于访问。
聚焦的按钮应具有彩色边框。

![](search_field_tab_focus.png){width=706}

### 清除搜索字符串 {id="clear-a-search-string"}

当搜索字段已填写时，显示 <control>Clear</control> 按钮 <icon src="../../../images/ui/search_field/search_field_close_icon.png" width="20"/>。
当按钮被点击时，清除搜索字段并恢复为默认内容。

![](search_field_clear_search.png){width=706}

当搜索可配置选项时，在选项按钮左侧显示清除按钮。
这样，选项按钮在清除按钮出现时不会跳动。

![](search_field.png){width=706}

### 多行搜索字符串 {id="multiline-search-strings"}

如果需要多行搜索，请使用“换行”<icon src="../../../images/ui/search_field/search_field_new_line_icon.png" width="16"/> 操作按钮。
该按钮应放置在其他搜索选项的左侧。

![](search_field_multiline.png){width=706}

新行操作的默认快捷键：<shortcut>⇧⌘⏎</shortcut> 用于 macOS，<shortcut>Ctrl + Shift + Enter</shortcut> 用于 Windows/Linux。

### 过滤器 {id="filters"}

为复杂搜索提供过滤功能。
不要在搜索查询中使用过滤属性。

<table style="none" border="false">
    <tr>
        <td><format style="bold" color="Green">修正 </format><img src="search_field_attributes_correct.png" width="378"/></td>
        <td><format style="bold" color="Red">错误 </format><img src="search_field_attributes_incorrect.png" width="378"/></td>
    </tr>
</table>

### 搜索历史 {id="search-history"}

当搜索历史可用时，使用带有箭头的放大镜图标。
点击放大镜图标时，在弹出窗口中显示搜索历史。

![](search_field_history.png){width=706}

历史操作的键盘快捷键在所有系统中均为 <shortcut>Alt + Down</shortcut>。

将搜索字符串添加到历史记录中：

* 在 <shortcut>Enter</shortcut> 时，针对已执行的搜索。
* 当搜索字段失去焦点时，针对任何按键触发的搜索。

## 尺寸和位置 {id="sizes-and-placement"}

### 位置 {id="placement"}

将搜索字段置于被搜索内容之上，并垂直对齐。
例如，<control>Settings</control> 对话框中的搜索字段与过滤设置树垂直对齐。

![](search_field_placement.png){width=706}

<!-- #### Inline search

Fit the search field to a popup window or to a toolbar if it has top borders.
This way the overall form looks less complex.

<table style="none" border="false">
    <tr>
        <td><format style="bold" color="Green">Correct</format><img src="search_field_placement_correct.png" width="378"/></td>
        <td><format style="bold" color="Red">Incorrect</format><img src="search_field_placement_incorrect.png" width="378"/></td>
    </tr>
</table> -->

#### 快速搜索 {id="speed-search"}

当搜索功能作为其他功能的补充，或空间受限时，按需显示搜索字段。
搜索字段应可通过 <shortcut>⌘+F</shortcut> 在 macOS 上，以及 <shortcut>Ctrl + F</shortcut> 在 Windows/Linux 上访问。
例如，项目视图中的空间有限且内容过载，无法始终显示搜索栏：

![](search_field_project.png){width=706}

### 尺寸 {id="sizes"}

#### 与其他控件组合使用 {#grouped-search-size}

当搜索字段作为输入框显示在一组控件中（例如工具窗口的工具栏）时，请遵循 [输入尺寸指南](input_field.md#sizes-and-placement)。

#### 位于列表和树形视图上方 {#list-trees-search-size}

当放置在列表或树视图上方时，将字段扩展至列表或树的宽度。

<!-- #### In a toolbar {#toolbar-search-size}

* For a search field shown without a toolbar, for example, Search in trees, the search width could be adjusted on typing to accommodate input.
* For a search field that is not fitted to a toolbar, set the minimum width to 200 px. -->
