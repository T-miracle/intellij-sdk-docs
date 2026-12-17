<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 上下文帮助

<link-summary>为上下文帮助选择合适的组件。</link-summary>

当功能在 UI 或应用行为中不明确时，使用上下文帮助简要说明其工作方式。
功能的完整描述应提供在 [产品网页帮助](https://www.jetbrains.com/help/idea/) 中。

上下文帮助可以以 [内联帮助文本](inline_help_text.md) 形式显示，在 [帮助提示工具提示](tooltip.md) 中，以及在 [空状态](empty_state.md) 中。

## 内联帮助文本 {id="inline-help-text"}
在空间不受限制且不常使用的设置对话框中使用 [内联帮助文本](inline_help_text.md)。
由于设置很少更改，用户可能会忘记其用途，因此立即显示信息是合理的。

<img src="context_help_inline_text.png" alt="内联文本中的上下文帮助" width="706"/>

## 提示文本 {id="tooltip"}

使用 [提示框](tooltip.md)：
- 如果空间不足以显示内联帮助文本。
- 在频繁使用的对话框、工具窗口或弹出窗口中。
  一个人使用界面的频率越高，他们越可能记住每个选项的作用。
- 对于没有标签的图标或其他控件。

<img src="context_help_tooltip.png" alt="提示框中的上下文帮助" width="706"/>


## 空状态 {id="empty-state"}

在工具窗口、表格、树形结构和其他容器的 [空状态](empty_state.md) 中填写：
- 数据缺失的原因
- 可以修复该问题的操作
- 指向网页帮助中对应文章的链接。

<img src="empty_state_structure.png" alt="工具窗口的空状态" width="706"/>


## 何时使用 {id="when-to-use"}

下面是关于 [提示框](tooltip.md) 和 [内联文本](inline_help_text.md) 的规则。
<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <img src="context_help_explain.png" alt="解释一个设置"/>
    </td>
    <td>
        <p>解释短操作或设置名称无法清晰传达的复杂行为。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_input_format.png" alt="说明输入格式要求"/>
    </td>
    <td>
        <p>提供输入格式要求和示例。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_alternatives.png" alt="建议其他方式"/>
    </td>
    <td>
        <p>建议替代方案。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_input_warning.png" alt="警告可能的问题"/>
    </td>
    <td>
        <p>警告可能存在的问题。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_limitation.png" alt="解释限制"/>
    </td>
    <td>
        <p>说明限制条件。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_navigation.png" alt="提供快速导航到相关设置"/>
    </td>
    <td>
        <p>提供快速导航到相关设置的链接。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="context_help_terms.png" alt="解释 IDE 特有的实体"/>
    </td>
    <td>
        <p>解释 IDE 特有的实体。</p>
    </td>
  </tr>
</table>

## 不适用的情况 {id="when-not-to-use"}

### 不解释 UI {id="do-not-explain-ui"}
不使用上下文帮助来说明用户界面的工作方式。
如果需要解释，考虑重新设计 UI。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="context_help_explain_ui_correct.png" alt="不要解释 UI 元素应该如何工作"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="context_help_explain_ui_incorrect.png" alt="错误的 UI 需要额外说明"/>
    </td>
  </tr>
</table>

### 不解释常见操作 {id="do-not-explain-common-actions"}
不解释常见操作和实体。
在此情况下，显示一个包含操作名称和快捷键的常规工具提示。
<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="context_help_explain_simple_correct.png" alt="不要解释常见的操作"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="context_help_explain_simple_incorrect.png" alt="常见操作在提示框中已说明"/>
    </td>
  </tr>
</table>

### 不在 UI 中添加上下文帮助 {id="do-not-clutter-ui-with-context-help"}
不解释每个选项。
过多的帮助图标或过多的内联文本会使对话框显得杂乱，视觉上更难导航。
如果所有选项都需要解释，考虑重写标签以使其更清晰。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="context_help_explain_too_many_correct.png" alt="不要解释每一个选项"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="context_help_explain_too_many_incorrect.png" alt="每个选项都有其提示信息"/>
    </td>
  </tr>
</table>

## 使用方法 {id="how-to-use"}

参阅 [内联帮助文本](inline_help_text.md)、[提示文本](tooltip.md) 和 [](empty_state.md)。

