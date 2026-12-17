<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 拆分按钮

<link-summary>使用拆分按钮的界面指南。</link-summary>

<tldr>

**实现**：[`JBOptionButton`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBOptionButton.kt)

</tldr>

拆分按钮是普通 [按钮](button.topic) 和下拉按钮的组合。

![](split_button.png){width=706}

## 结构组成 {id="anatomy"}
拆分按钮由左侧的主操作和右侧显示较少见操作的下拉按钮组成：

![拆分按钮的操作结构](split_button_anatomy.png){width=706}

## 何时使用 {id="when-to-use"}

### 超过两个相关操作 {id="more-than-two-related-actions"}
当与主操作相关的操作超过两个，且空间不足以放置独立按钮时，应将这些操作放入下拉菜单中：

![拆分按钮中的相关操作](split_button_related_actions.png){width=706}
### 第二个操作是危险且不常见的 {id="the-second-action-is-dangerous-and-uncommon"}
危险操作可能破坏用户数据且难以恢复。
为避免用户误触危险操作，如果该操作较为罕见，应将其隐藏在下拉菜单中，例如 <control>Force Push</control>：

![拆分按钮中的危险操作](split_button_dangerous_action.png){width=706}

一个罕见的危险操作可以是菜单中唯一的操作。
<note>罕见操作是指在极少数情况下为特定目的而调用的操作。
例如，<control>Force Push</control> 操作与 <control>Commit and Push...</control> 操作不同，仅在特定条件下可用
并覆盖罕见的用户场景。
因此，它可以被视为罕见操作，并被隐藏在下拉菜单中。</note>

## 不适用的情况 {id="when-not-to-use"}

### 无关操作 {id="unrelated-actions"}

如果无关操作被隐藏在下拉菜单中，将难以找到：

<format color="E55765" style="bold">错误</format>

<img src="split_button_unrelated_actions.png" alt="无关操作" width="706"/>

<format color="369650" style="bold">正确</format>

<img src="split_button_unrelated_actions_correct.png" alt="不同按钮上的无关操作" width="706"/>


### 仅有一个相关操作 {id="only-one-related-action"}

将单个操作放入下拉菜单中并不会节省大量空间：

<format color="E55765" style="bold">错误</format>

<img src="split_button_one_action.png" alt="一个相关操作" width="706"/>

<format color="369650" style="bold">正确</format>

<img src="split_button_one_two_buttons.png" alt="不同按钮上的无关操作" width="706"/>

<note><control>Exception</control>：如果该操作是 <a anchor="the-second-action-is-dangerous-and-uncommon"> 危险且罕见 </a>，可以将其放入菜单中。</note>

## 使用方法 {id="how-to-use"}

### 主要操作 {id="main-action"}
参阅 [普通按钮规则](button.topic#how-to-use)。

### 下拉按钮 {id="dropdown-button"}
#### 点击 {id="click"}

<list>
<li>显示包含次级操作的下拉菜单。</li>
<li>当点击菜单外部或在第二个下拉按钮点击时，隐藏菜单。</li>
</list>

#### 鼠标悬停 {id="hover"}
显示提示信息：

<img src="split_button_tooltip_on_hover.png" width="706" alt="鼠标悬停时的提示"/>

### 下拉菜单 {id="dropdown-menu"}

将相关操作放入下拉菜单中。
不要在下拉菜单中重复主操作，否则会让人困惑如何触发主操作——是通过按钮还是从菜单中触发。

<format color="E55765" style="bold">错误</format>

![下拉菜单中重复的操作](split_button_duplicated_action.png){width=706}

<format color="369650" style="bold">正确</format>

![下拉菜单中唯一的操作](split_button_related_actions.png){width=706}

如果下拉菜单中的操作包含危险操作，请在其上方和下方添加分隔线，以降低误操作的可能性：

![下拉菜单中的危险操作](split_button_dangerous_action_separator.png){width=706}

[//]: # (### Reduce split button to simple action buttons)

[//]: # ()

[//]: # (The Split button can be reduced to simple action buttons which are laid out automatically next to each other. This is controlled by the following option in settings:)

[//]: # (<ui-path>Settings | Appearance & Behavior | Appearance | Merge buttons in dialogs</ui-path>)

[//]: # ()

[//]: # (<p>For example, the <control>Commit</control> button reduced to its components &#40;the option is disabled&#41; looks like the following:</p>)

[//]: # ()

[//]: # (![]&#40;reduced.png&#41;{width=500})

## 键盘导航与快捷键 {id="keyboard-navigation-shortcuts"}

* 如果下拉按钮是默认按钮，则当按下 [默认值](button.topic#default) 按钮快捷键时，触发主操作。

* 当按下 <shortcut>Alt+Shift+Enter</shortcut> 时，打开下拉菜单并选中第一个菜单项。

* 当按钮获得焦点时，不要显示下拉菜单。

### 将焦点聚焦在按钮上 {id="focus-on-the-button"}

<table style="none">

[//]: # (  <tr>)

[//]: # (    <td width="15%">)

[//]: # (        <p><shortcut>Enter</shortcut></p>)

[//]: # (        <p><shortcut>Ctrl+Enter</shortcut></p>)

[//]: # (    </td>)

[//]: # (    <td width="85%">Invoke the default button action.</td>)

[//]: # (  </tr>)
  <tr>
    <td><shortcut>Space</shortcut></td>
    <td>触发主操作。</td>
  </tr>
  <tr>
    <td><shortcut>Arrow Down</shortcut></td>
    <td>显示包含次级操作的下拉菜单，并将焦点移至菜单中的第一个项目。</td>
  </tr>
  <tr>
    <td>
        <p><shortcut>Tab</shortcut></p>
        <p><shortcut>Shift + Tab</shortcut></p>
    </td>
    <td>将焦点移至拆分按钮旁边的控件，并隐藏下拉菜单。</td>
  </tr>
</table>

### 将焦点聚焦在下拉菜单上 {id="focus-on-the-dropdown-menu"}

<table style="none">
  <tr>
    <td width="15%">
        <p><shortcut>Enter</shortcut></p>
        <p><shortcut>Space</shortcut></p>
    </td>
    <td width="85%">执行所选操作。</td>
  </tr>
  <tr>
    <td>
        <p><shortcut>Arrow Down</shortcut></p>
        <p><shortcut>Arrow Up</shortcut></p>
    </td>
    <td>
        <ul>
            <li>在元素间进行导航。</li>
            <li>在顶部元素上按下 <shortcut>Arrow Down</shortcut> 将焦点移动到底部元素。</li>
            <li>在底部元素上按下 <shortcut>Arrow Up</shortcut> 将焦点移动到顶部元素。</li>
        </ul>
    </td>
  </tr>
  <tr>
    <td><shortcut>Esc</shortcut></td>
    <td>关闭下拉菜单，并将焦点移回拆分按钮。</td>
  </tr>
</table>

[//]: # (## Sizes and placement)

[//]: # ()
[//]: # (Follow the rules for the [simple button]&#40;button.topic&#41;.)

[//]: # ()
[//]: # (### Button)

[//]: # ()
[//]: # (The width of the split button equals to the width of the main button &#40;follow the rules of the [simple button]&#40;button.topic&#41;&#41; plus the width of the dropdown button.)

[//]: # ()
[//]: # (| Windows                              | Mac                            | Darcula                            |)

[//]: # (|--------------------------------------|--------------------------------|------------------------------------|)

[//]: # (| ![]&#40;win-button-size.png&#41;{width="92"} | ![]&#40;mac-sizes.png&#41;{width="90"} | ![]&#40;darcula-sizes.png&#41;{width="94"} |)

[//]: # ()
[//]: # (A different width for the split button makes it easier to understand that this button is different from other buttons in the dialog.)

[//]: # ()
[//]: # (### Menu)

[//]: # ()
[//]: # (Follow the rules for menus with regard to sizes, colors, fonts and spacing.)

[//]: # ()
[//]: # (Menu item height and spacing between the menu and the button:)

[//]: # ()
[//]: # (![]&#40;button-and-dropdown-sizes.png&#41;{width=232})

[//]: # ()
[//]: # (## Style)

[//]: # ()
[//]: # (Increase line height in the dropdown menuto lessen the chance of choosing the wrong menu item by mistake.)

[//]: # ()
[//]: # (Leave 2px around the separator inactive to lessen the chance of choosing the wrong menu item by mistake:)

[//]: # ()
[//]: # (![]&#40;selected.png&#41;{width=218})

[//]: # ()
[//]: # (Align the dropdown with the button left border:)

[//]: # ()
[//]: # (![]&#40;split_button_alignment.png&#41;{width=219})

