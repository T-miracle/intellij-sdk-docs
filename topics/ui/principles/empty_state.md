<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 空状态

<link-summary>在空的 UI 区域中提供如何填充数据的说明。</link-summary>

<tldr>

**实现**：[`ComponentWithEmptyText`](%gh-ic%/platform/platform-api/src/com/intellij/util/ui/ComponentWithEmptyText.java)

</tldr>

工具窗口、列表、树形结构、表格、主-详情布局或其他容器组件的空状态应为用户提供建议信息。
空状态应包含以下内容：
- [容器为空的原因](#reason-why-empty)
- [填充该区域的操作](#actions-to-fill-the-area)
- [指向相应帮助主题的链接](#help-topic)

<img src="empty_state_structure.png" alt="工具窗口的空状态" width="706"/>

## 空的原因 {id="reason-why-empty"}

### 说明当前状态 {id="explain-the-current-state"}

默认模式为 `No [entity] added.`
如果 `added`、`created`、`configured` 或其他词语在特定情况下是同义词，请使用 `added` 以保持一致性。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_reason_correct.png" alt="空状态中的正确文本" width="378" />
    </td>
    <td >
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_reason_incorrect.png" alt="空状态中的文本错误" width="378"/>
    </td>
  </tr>
</table>

### 保持精确性 {id="be-precise"}

<p>不引入当前上下文中未使用的实体。
相反，应使用当前 UI 中的术语，以便用户清楚地了解缺少的是什么：</p>

<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_clear_reason.png" alt="原因明确"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_unclear_reason.png" alt="原因不明确"/></td>
  </tr>
</table>

## 填充区域的操作 {id="actions-to-fill-the-area"}

操作有助于用户理解应从何处开始，而不是在工具栏中搜索合适的图标。
它还可以介绍快捷键。

### 使用一个或两个操作 {id="use-one-or-two-actions"}

三个或更多操作会使用户难以决定从何处开始。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_actions_correct.png" alt="一个操作"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_actions_incorrect.png" alt="三个操作"/>
    </td>
  </tr>
</table>

在极少数情况下，当需要列出所有可能的起始点时，使用列表布局。

如果有足够的空间（例如，在水平工具窗口中），可以使用表格布局来放置操作链接、快捷键和操作描述：
<img src="empty_state_table.png" alt="操作的表格布局" width="706"/>

### 从工具栏打开菜单 {id="open-menus-from-the-toolbar"}

如果某个操作会打开工具栏菜单，则应在与对应工具栏按钮相同的位置打开该菜单。
这将解释哪个工具栏图标会打开该菜单。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_menu_correct.png" alt="工具栏菜单"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_menu_incorrect.png" alt="操作下的菜单"/>
    </td>
  </tr>
</table>

### 说明在没有操作时应如何处理 {id="explain-what-to-do-when-there-is-no-action"}

如果没有可以通过点击链接执行的操作，
添加一段描述所有必需步骤的文本：

<img src="empty_state_no_actions.png" alt="说明在没有操作时应如何处理" width="706"/>

### 隐藏工具栏 {id="hide-the-toolbar"}

如果该区域的工具栏与空状态中的操作不一致，则隐藏该区域的工具栏。
在这种情况下，通常其他工具栏操作均不相关。

<format color="369650" style="bold">正确</format>

<img src="empty_state_no_actions.png" alt="隐藏空状态的工具栏" width="706"/>

<format color="E55765" style="bold">错误</format>

<img src="empty_state_toolbar.png" alt="工具栏不需要" width="706"/>

## 帮助主题 {id="help-topic"}
<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <img src="empty_state_link_to_help.png" alt="链接到帮助主题"/>
    </td>
    <td>
    <control>Link to a help topic</control>
    <p>在工具窗口和 <a anchor="empty-state-of-the-master-detail-layout"> 主-详情布局 </a> 中，
提供一个指向帮助主题的链接，以解释该功能。
在开头添加问号图标。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="empty_state_inline_help.png" alt="表格下方的内联提示"/>
    </td>
    <td>
      <control>Context help in inline hints</control>
      <p>在表格、树形结构和列表中，根据 <a href="context_help.md" anchor="inline-help-text"> 内联文本帮助 </a> 规则提供说明。
 避免在这些情况下使用问号链接，因为这些组件通常不需要深入解释。</p>
</td>
</tr>
</table>

## 主-详情布局的空状态 {id="empty-state-of-the-master-detail-layout"}

主-详情布局包含左侧的列表或树形结构（主部分）
和右侧的详情区域。

- 如果主区域为空，显示解释、操作以及指向帮助文章的链接。
- 如果详情区域为空，无需提供解释。
  此情况下，显示用于填充该区域的操作。

<img src="empty_state_master_detail_layout.png" alt="空的主-详情布局" width="706"/>



## 编写指南 {id="writing-guidelines"}

### 标点符号 {id="punctuation"}

空状态中的句子之间用句号分隔，但操作链接后不加句号。
如果该操作链接打开需要用户输入的对话框或弹出窗口，请使用链接末尾的省略号。
<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_punctuation_correct.png" alt="空状态中的标点正确"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_punctuation_incorrect.png" alt="空状态中的标点错误"/>
    </td>
  </tr>
</table>

### 大小写规范 {id="capitalization"}

在空状态文本和链接中使用句子大写。
<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_capitalization_correct.png" alt="修正空状态中的大写格式"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_capitalization_incorrect.png" alt="空状态中大写格式错误"/>
    </td>
  </tr>
</table>

### 避免使用过多动词 {id="avoid-excessive-verbs"}

- 在操作中避免使用描述物理操作的词语，如 `press` 或 `click`——这些操作从链接的交互方式中已经显而易见。

- 避免使用 `add new`。
  仅使用 `add`，因为在空 UI 区域的上下文中，这仅仅是新增内容。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_verbs_correct.png" alt="空状态中动词使用正确"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_verbs_incorrect.png" alt="空状态中动词使用错误"/>
    </td>
  </tr>
</table>


## 尺寸和位置 {id="sizes-and-placement"}

[//]: # (The minimum text width is 40 characters. If an area is too narrow to show the minimum text width, show text in area fields, and if no fields are left, under the area borders.)

[//]: # ()
[//]: # (<format color="Red" style="bold">Incorrect</format>)

[//]: # ()
[//]: # (![]&#40;nbsp-incorrect.png&#41;{width=379})

[//]: # ()
[//]: # (<format color="Green" style="bold">Correct</format>)

[//]: # ()
[//]: # (![]&#40;nbsp-correct.png&#41;{width=379})

[//]: # ()
[//]: # (The text is center-aligned. If possible, the center for the help topic link should be calculated with a 16px inset on the left. This helps visually align the help link with the lines above it.)

[//]: # ()
[//]: # (![]&#40;database-tw-markup1.png&#41;{width=300})

垂直间距：

<img src="empty_state_vertical_spacing.png" alt="空状态的垂直间距" width="706"/>

最小的左右边距：

<img src="empty_state_horizontal_spacing.png" alt="空状态的水平间距" width="706"/>

在以下情况下使用不间断空格：
* 操作名称与快捷键之间
* 用于冠词和介词
<table style="none" border="false" column-width="fixed">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="empty_state_non_breaking_space_correct.png" alt="空状态中非断行空格使用正确"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="empty_state_non_breaking_space_incorrect.png" alt="空状态中非断行空格使用错误"/>
    </td>
  </tr>
</table>

[//]: # (The text should wrap when a UI area’s width changes:)

[//]: # ()
[//]: # (![]&#40;database-tw-horizontal.png&#41;{width=579})

[//]: # ()
[//]: # (![]&#40;database-tw.png&#41;{width=300})

[//]: # (## Style)

[//]: # ()
[//]: # (The link should not be underlined.)

[//]: # ()
[//]: # (In Darcula:)

[//]: # ()
[//]: # (![]&#40;database-tw-darcula.png&#41;{width=300})

[//]: # ()
[//]: # (Use non-breaking spaces for articles and prepositions in the instructional text.)

[//]: # ()
[//]: # (Use non-breaking spaces for articles and prepositions in the instructional text.)

