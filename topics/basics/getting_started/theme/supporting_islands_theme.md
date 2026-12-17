<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 支持岛屿主题

<primary-label ref="2025.3"/>

<link-summary>如何将自定义主题转换为岛屿主题的说明。</link-summary>

请遵循以下指南，将现有自定义主题转换为岛屿主题。

## 定义父主题 {id="defining-the-parent-theme"}

基于默认岛屿主题创建自定义岛屿主题。
为此，请在 <path>\*.theme.json</path> 文件开头定义父主题。
一个深色自定义主题的示例：

```json
{
  "name": "Islands Custom Dark",
    "dark": true,
    "author": "Author Name",
    "editorScheme": "Islands Custom Dark",
    "parentTheme": "Islands Dark",
    "ui": {
    }
}
```

对于浅色主题，继承自 'Islands Light'。

以下是不继承和继承自 'Islands Dark' 的深紫色主题示例：

![无继承的深紫色主题](islands_dark_purple_01.png)

![带继承的深紫色主题](islands_dark_purple_02.png)


## 隐藏侧边栏边框 {id="hiding-sidebar-borders"}
在 Islands 主题中，主窗口周围的侧边栏（包括主工具栏、工具窗口条带和状态栏）没有边框：

为了隐藏边框，请将以下键值设置为 100% 透明值：

```json
"StatusBar.borderColor": "#XXXXXX00",
"ToolWindow.Stripe.borderColor": "#XXXXXX00",
"MainToolbar.borderColor": "#XXXXXX00"
```

`00` 在十六进制值末尾设置颜色为 100% 透明。

带有侧边栏透明边框的 Dark Purple 主题：

![带透明边框的深紫色主题](islands_dark_purple_03.png)


## 主背景颜色 {id="main-background-colors"}

对于 Islands 主题需要更改的主要颜色是工具窗口和主窗口的背景色。

![主窗口的示意图，包含主要背景颜色的键位说明](islands_main_background_colors.png)

<table>
    <tr>
        <th>键</th>
        <th>建议</th>
    </tr>
    <tr>
        <td><code>ToolWindow.background</code><br/>
            <code>ToolWindow.Header.background</code><br/>
            <code>ToolWindow.Header.inactiveBackground</code>
        </td>
        <td>使用编辑器背景色相同，或稍浅或稍深的颜色。</td>
    </tr>
    <tr>
        <td><code>MainWindow.background</code></td>
        <td><b>深色主题：</b> 使用比编辑器和工具窗口背景更浅的颜色。<br/><br/>
            <b>浅色主题：</b> 使用比编辑器和工具窗口背景更暗的颜色。<br/><br/>
            工具窗口/编辑器背景与主窗口背景之间的推荐最小对比度比值是 <b>1.20:1</b>。
        </td>
    </tr>
</table>

深紫色主题，工具窗口和主窗口背景设置为：

![具有正确主背景颜色的深紫色主题](islands_dark_purple_04.png)

## 岛屿边框颜色 {id="islands-border-color"}

根据设计，岛屿区域没有明显的边框颜色。
将 `Island.borderColor` 设置为 `ToolWindow.background` 中的颜色。

深紫色主题，岛屿区域无可见边框：

![深紫色主题，带有正确的岛屿边框颜色](islands_dark_purple_05.png)

## 选中标签颜色 {id="selected-tab-colors"}

Islands 主题为选中标签引入了新的设计：

<img src="islands_tabs.png" alt="新旧选中标签页 UI 的对比" width="706"/>

使用以下键来定义选中标签的颜色。
这些键适用于所有标签，不仅限于编辑器标签。

<table>
    <tr>
        <th>属性</th>
        <th>状态：键</th>
        <th>说明</th>
    </tr>
    <tr>
        <td>边框</td>
        <td>选中：<br/>
            <code>EditorTabs.underlinedBorderColor</code><br/><br/>
            选中但未激活：<br/>
            <code>EditorTabs.inactiveUnderlinedTabBorderColor</code>
        </td>
        <td>一个已存在的颜色键。
            之前该键用于明亮标签的下划线。
            保持颜色值不变，或如果颜色过亮则进行调整。</td>
    </tr>
    <tr>
        <td>背景</td>
        <td>选中：<br/>
            <code>EditorTabs.underlinedTabBackground</code><br/><br/>
            选中但未激活：<br/>
            <code>EditorTabs.inactiveUnderlinedTabBackground</code>
        </td>
        <td>用于标签下方背景的新的颜色键。
            提供一种与标签具有足够对比度的颜色。</td>
    </tr>
</table>

编辑器标签栏的背景由 `EditorTabs.background` 键定义，应与编辑器背景颜色相同。

深紫色主题，其中编辑器标签栏背景和标签颜色已定义：

![深紫色主题，带有正确的选中标签页颜色](islands_dark_purple_06.png)

## 所有岛屿键 {id="all-islands-keys"}

以下是岛屿区域的所有键。
如果 `parentTheme` 设置为 Islands Dark 或 Light，则默认值会继承。
唯一的例外是 `Island.borderColor`，需要手动设置。

<table>
    <tr>
        <th>键</th>
        <th>默认值</th>
        <th>说明</th>
    </tr>
    <tr>
        <td><code>Islands</code></td>
        <td>1</td>
        <td>将主题定义为岛屿主题。</td>
    </tr>
    <tr>
        <td><code>Island.arc</code><br/>
            <code>Island.arc.compact</code>
        </td>
        <td>20<br/>
            16
        </td>
        <td>岛屿的圆角半径。
            值为 2x，UI 中的实际半径为 10 px。</td>
    </tr>
    <tr>
        <td><code>Island.borderWidth</code><br/>
            <code>Island.borderWidth.compact</code>
        </td>
        <td>5<br/>
            4
        </td>
        <td>岛屿之间的距离。
            UI 中显示的实际距离比预期少 1 px。</td>
    </tr>
    <tr>
        <td><code>Island.borderColor</code></td>
        <td>主题颜色</td>
        <td>提供所选的值。
            建议使用与 <code>ToolWindows.background</code> 相同的颜色。</td>
    </tr>
    <tr>
        <td><code>Island.inactiveAlpha</code></td>
        <td>0.44</td>
        <td>当主 IDE 窗口失去焦点时，为了显示非活动状态，所有位于“岛屿”之下的内容将被一个透明度为该值的覆盖层遮蔽。</td>
    </tr>
</table>
