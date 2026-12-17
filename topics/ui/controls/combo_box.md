<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 组合框

<link-summary>使用组合框的用户界面指南。</link-summary>

<tldr>

**实现**：[`ComboBox`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/ComboBox.java)

</tldr>

组合框结合了 [下拉列表](drop_down.md) 和 [输入字段](input_field.md)，用户既可以从列表中选择值，也可以输入自定义值。

![一个组合框的预览](combobox.png){width=706}

使用 [`ComboBox`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/ComboBox.java) 代替 `javax.swing.JComboBox`。
要使组合框可编辑，请调用：

```java
comboBox.setEditable(true);
```

## 何时使用 {id="when-to-use"}


### 选择值或输入自定义值 {id="select-value-or-enter-custom"}

当用户需要选择一个值或输入自定义值时，使用组合框：

![一个允许选择预定义值以及输入自定义值的字体大小](combobox_when_to_use_1.png){width=706}

### 返回到之前的状态 {id="return-to-previous-states"}
如果用户可能需要重新访问之前的值，例如保存输入的路径以供后续快速选择，请使用组合框：

![一个带有打开菜单和之前选择值的输入框](combobox_when_to_use_2.png){width=706}

## 不适用的情况 {id="when-not-to-use"}

### 选项数量是有限的 {id="the-number-of-options-is-finite"}

如果选项数量是有限的，且不需要输入自定义值，请使用一个 [下拉列表](drop_down.md) 或 [单选按钮](radio_button.md)：

![主题下拉列表，包含预定义的值列表](combobox_when_not_to_use_1.png){width="706"}

### 无法列出所有值 {id="impossible-to-list-values"}

如果无法列出最可能的选项，请使用一个 [输入字段](input_field.md)：

![端口号输入框](combobox_when_not_to_use_2.png){width=706}

### 包含大量选项且预期有具体值的情况 {id="large-list-with-expected-values"}

如果列表较大，且用户已知所需值且不会查看列表内容，则使用带补全功能的输入字段：

![带补全弹出窗口的输入字段](combobox_when_not_to_use_3.png){width=706}

## 使用方法 {id="how-to-use"}

### 标签和默认值 {id="label-and-default-value"}

对 [标签](drop_down.md#label) 和 [默认值](drop_down.md#default-value) 应遵循 [下拉列表](drop_down.md) 的相同规则。

### 初始状态 {id="initial-state"}

如果列表初始时没有值，则将组合框替换为输入字段。
这样用户就不会浪费时间点击空的组合框，去发现没有可用选项。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="combobox_how_to_use_1_incorrect.png" alt="一个错误的仓库输入字段示例，未填写值"/>
    </td>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="combobox_how_to_use_1_correct.png" alt="一个正确的仓库输入字段示例，未填写值"/>
    </td>
  </tr>
</table>

当用户输入并确认值后，将输入字段替换为组合框：

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="combobox_how_to_use_2_incorrect.png" alt="一个错误的仓库输入字段示例，未填写值"/>
    </td>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="combobox_how_to_use_2_correct.png" alt="一个正确的仓库输入字段示例，未填写值"/>
    </td>
  </tr>
</table>

### 菜单项 {id="menu-items"}

#### 预定义选项 {id="predefined-options"}

在列表中显示预定义或最可能的选项。
遵循 [下拉菜单项](drop_down.md#menu-items) 的规则。

#### 历史输入 {id="previous-inputs"}

如果用户需要返回之前的输入内容，当对话框中的确认按钮被点击时，请将这些值添加到列表末尾：

![下拉组合框，菜单中包含之前输入的值](combobox_menu_items_1.png){width=706}

#### 内置按钮 {id="built-in-button"}

使用 [内置按钮](built_in_button.md) 来添加值或展开组合框，例如浏览按钮：

![带浏览内置按钮的组合框](combobox_menu_items_2.png){width=706}

## 验证 {id="validation"}

如果用户输入了无效值，请将组合框高亮为红色，并在工具提示中显示错误消息。
详情请参阅 [验证错误](validation_errors.md)。

![带错误信息的组合框](combobox_validation.png){width=706}

## 布局方式 {id="how-to-layout"}

遵循 [标记输入控件](layout.md#labeled-input-controls) 的规范。

## 内置行为 {id="built-in-behaviour"}

### 打开菜单 {id="opening-the-menu"}

当组合框获得焦点时，点击右侧的箭头按钮或按下 <shortcut>Down</shortcut> 箭头键可打开菜单。
   菜单默认向下打开。
   如果空间不足，菜单将向上打开。

### 选中值 {id="selected-value"}

在关闭状态下的组合框中显示的值，在打开菜单中将被选中。
如果用户输入了自定义值，则列表中的值不会被选中。

### 移动选择项 {id="moving-the-selection"}

按 <control>Up</control> 和 <control>Down</control> 方向键时，选择项被移动，组合框中的值也会更新。
使用鼠标时，鼠标悬停会改变选择项，点击鼠标按钮或按 <shortcut>Enter</shortcut> 时会更新值。

### 关闭菜单 {id="closing-the-menu"}

菜单在用户点击列表中的项目、按 <shortcut>Enter</shortcut> 或 <shortcut>Esc</shortcut>、点击菜单外部，或切换到其他应用程序时才会关闭。
   或切换到另一个应用程序。
