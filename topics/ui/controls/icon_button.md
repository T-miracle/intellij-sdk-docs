<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 图标按钮

<link-summary>使用图标按钮的 UI 规范。</link-summary>

<tldr>

**实现**：[`ActionButton`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/actionSystem/impl/ActionButton.java)

</tldr>

<table style="none" border="false" column-width="fixed">
    <tr>
        <td><img src="toolbar_icon_button.png" alt="使用链接替代按钮" width="378"/></td>
        <td>
            一个工具栏的图标按钮仅包含一个图标。
            图标按钮有三种类型：
            <list>
                <li> 一个 <b> 操作 </b> 会立即触发。</li>
                <li> 一个 <b> 切换 </b> 会在开启和关闭状态之间切换。</li>
                <li> 一个 <b> 下拉菜单 </b> 会打开一个菜单。</li>
            </list>
        </td>
    </tr>
</table>

## 何时使用 {id="when-to-use"}

请遵循 [工具栏](toolbar.md#what-items-to-add-on-toolbar) 的指南。

## 使用方法 {id="how-to-use"}

### 图标 {id="icon"}
使用一个 [现有图标](https://intellij-icons.jetbrains.design) 或根据 [图标规范](icons_style.md) 创建一个新的。

### 提示文本 {id="tooltip"}
<table style="none" border="false" column-width="fixed">
    <tr>
        <td><img src="toolbar_icon_button_tooltip.png" alt="使用链接替代按钮" width="378"/></td>
        <td>为图标按钮始终提供提示文本。如果存在快捷键，请一并包含。详情参阅 <a href="tooltip.md"> 提示文本 </a>。</td>
    </tr>
</table>

### 状态 {id="states"}
<table style="none" border="false" column-width="fixed">
    <tr>
        <td><img src="toolbar_icon_button_states.png" alt="使用链接替代按钮" width="378"/></td>
        <td>当某个操作在特定上下文中不可用时，应禁用图标按钮。</td>
    </tr>
</table>

### 过滤标签 {id="filter-badge"}
<img src="toolbar_icon_button_badge.png" alt="使用链接替代按钮" width="706"/>

对于过滤操作，当选择非默认选项时，在图标上显示一个标签。
标签有助于判断内容是处于默认状态还是已过滤状态。

### 搜索选项图标 {id="search-option-icon"}
<img src="toolbar_icon_button_search_option.png" alt="使用链接替代按钮" width="706"/>

搜索选项图标具有更明显的按下状态，以便快速识别哪些内容会影响搜索结果。
详情请参阅 [搜索选项](search_field.md#search-options)。
