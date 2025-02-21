<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Kotlin UI DSL Version 2
<primary-label ref="2021.3"/>

<link-summary>Kotlin DSL，用于创建将输入绑定到状态对象的表单界面。</link-summary>

<tldr>

**UI指南** [](layout.md)

</tldr>

> 该页面仅描述**2021.3及更新**版本的IntelliJ平台API
>
> 对于更早的版本，请参阅[](kotlin_ui_dsl.md)
>

Kotlin UI DSL版本2允许创建将输入组件绑定到状态对象的表单界面。
这些表单是使用声明式Kotlin语法构建的，并遵循[](ui_guidelines_welcome.topic)中描述的官方IntelliJ平台UI约定。
该库是用[Kotlin](using_kotlin.md)编写的，可以轻松开发[对话框](dialog_wrapper.md)和[设置](settings.md)等用户界面。

Kotlin UI DSL并不用于构建所有界面，例如[](tool_window.md)，这些控件会产生某些行为，并且不包含绑定到状态对象的任何输入组件。
为此，请使用IntelliJ平台中的[Swing组件](user_interface_components.md)或标准Swing组件。

_Kotlin UI DSL Version 2_ 功能在[`com.intellij.ui.dsl.builder`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder)包中。

## UI DSL示例

强烈建议您查看UI DSL示例，该示例可通过<ui-path>Tools | Internal Actions | UI | UI DSL Showcase</ui-path>。（如果在您的IDE中不可用，请参阅[](internal_actions_intro.md)）

它描述了一些UI DSL的基础知识，并包含解释、提示、可用组件的列表以及许多带有源代码链接的示例。

> 所有如下形式的段落均指向该示例中提供的相关选项卡：
>
> **UI DSL展示标签页：** _标签页名称_（标签页的源码链接）
>

<snippet id="ui_inspector_added_at">

> 为弄清IDE中的可见组件是如何在代码中创建出来的，请参阅[UI查看器中的`added-at`属性](internal_ui_inspector.md#added-at-property)
> 请注意，它不仅限于使用Kotlin UI DSL创建的组件，还有助于理解任何可见Swing组件的创建。
>

</snippet>

## UI DSL基础

**UI DSL展示标签页：** Basics（源码：[`DemoBasics`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoBasics.kt)）

请看这个简单的UI DSL例子：

```kotlin
panel {
  row("Enter value:") {
    textField()
  }
}
```

所有内容的构建均从`panel {`开始，并返回一个[`DialogPanel`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogPanel.kt)，其中填充了代码中描述的组件。
一个面板可以包含任意数量的行，每一行标记了`row`，从上往下排列。

每一行都由单元格组成，最后一个单元格会占全部剩余空间。
每一行内单元格从左往右排列，顺序与调用工厂方法或`cell()`的顺序相同。
单元格内可以有一个组件或子面板。

如果一行的最后有未被占用的单元格，它们会被合并到最后一个被占用的单元格中。

## `Panel`

[`Panel`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder/Panel.kt)是构建内容的开始。
它由多行以及不同的UI组构成。

### `Panel.row`

添加一行，标签可选。

### `Panel.indent`

**UI DSL展示标签页：** Gaps（源码：[`DemoGaps`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGaps.kt)）

添加标准的左缩进：

```kotlin
row {
  label("Not indented row")
}
indent {
  row {
    label("Indented row")
  }
}
```

### `Panel.separator`

**UI DSL展示标签页：** Groups（源码：[`DemoGroups`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGroups.kt)）

添加一个水平分界线，标题可选。

### `Panel.panel`

创建一个子面板，该子面板占据整个宽度，并在内部使用自己的网格。

### `Panel.rowsRange`

Creates a grouped rows range to perform operations on them like `enabled`, `enabledIf` etc.
All rows use the parent grid.
创建分组行区域，可以对它们进行像`enabled`、`enabledIf`一类的操作。
所有行都使用父网格。

### `Panel.group`

**UI DSL展示标签页：** Groups（源码：[`DemoGroups`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGroups.kt)）

添加一个面板，该面板具有独立的网格、可选标题以及上方和下方的一些垂直间距。

```kotlin
group("Title") {
  row("Row:") {
    textField()
  }
}
```

### `Panel.groupRowsRange`

类似于`Panel.group()`，使用与父面板一样的网格。

### `Panel.collapsibleGroup`

**UI DSL展示标签页：** Groups（源码：[`DemoGroups`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGroups.kt)）

添加一个可折叠面板，该面板具有独立的网格、标题以及上方和下方的一些垂直间距。

```kotlin
collapsibleGroup("Title") {
  row("Row:") {
    textField()
  }
}
```

### `Panel.buttonsGroup`

**UI DSL展示标签页：** Groups（源码：[`DemoGroups`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGroups.kt)）

将`Row.radioButton`组合到同一组中。
如果一组`Row.checkBox`有标题，也请使用该组件。

```kotlin
var value = true
buttonsGroup("Panel.buttonsGroup:") {
 row {
  radioButton("true", true)
 }
 row {
  radioButton("false", false)
 }
}.bind({ value }, { value = it })
```

### `Panel.onApply`/`onReset`/`onIsModified`

注册回调方法，这些回调会在`DialogPanel.apply()`/`reset()`/`isModified()`中调用。

## `Row`

每一行都实现了[`Row`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder/Row.kt)接口，其中包含了用于创建组件的工厂方法（例如`button()`，`label()`，`textField()`等），以及配置该行的方法。

### `Row.layout`

**UI DSL展示标签页：** Row Layout（源码：[`DemoRowLayout`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoRowLayout.kt)）

有三种布局：
- `INDEPENDENT`：该行的所有单元格（包括可能存在的标签）都独立于父网格，即拥有它自己的网格。
- `LABEL_ALIGNED`: 标签对齐到父网格，其它组件独立于父网格。
- `PARENT_GRID`: 所有组件（包括可能存在的标签）均位于父网格中。

提供了标签时，默认值为`LABEL_ALIGNED`，否则为`INDEPENDENT`。

```kotlin
row("Label:") {
  textField()
}
row("Long label:") {
  textField()
}
```

这个实例中标签都对齐了，因为行的默认布局为`LABEL_ALIGNED`。
像这样使用`INDEPENDENT`布局：

```kotlin
row("Long label:") {
  textField()
}.layout(RowLayout.INDEPENDENT)
```

### `Row.resizableRow`

该行将可调整大小，并占用所有可用的垂直间距。
对于多个可调整大小的行，剩余的可用空间将在各行之间平均分配。

### `Row.rowComment`

**UI DSL展示标签页：** Comments（源码：[`DemoComments`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoComments.kt)）

向行尾添加适当颜色和字体的注释。
行的可见性和启用状态也会影响行注释。

### `Row.cell`

添加`component`。
仅在添加自定义控件时调用，标准的控件（比如`label()`，`button()`，`checkbox()`等）可以使用[`Row`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder/Row.kt)中专门的工厂方法。

例如，没有添加密码字段的方法，因此可以使用以下代码：

```kotlin
val passwordField = JPasswordField()
row {
  cell(passwordField)
}
```

### `Row.scrollCell(component)`

添加`component`，并使用[`JBScrollPane`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBScrollPane.java)包装它。

### `Row.topGap`/`bottomGap`

在当前行的上方/下方添加间隙，它与行一同显示。
默认值为`NONE`。
在无关的设置之间，可以使用`SMALL`。
`MEDIUM`在组之间使用，通常由`group()`方法和类似的方法自动设置。

### `Row.visible`/`enabled`

**UI DSL展示标签页：** Enabled/Visible（源码：[`DemoAvailability`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoAvailability.kt)）

递归设置行的可见性/启用状态，包括行注释（参见`Row.rowComment`）和所有子项。
如果其父项是不可见/禁用的，则该行也是不可见/禁用的。

### `Row.visibleIf`/`enabledIf`

**UI DSL展示标签页：** Enabled/Visible（源码：[`DemoAvailability`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoAvailability.kt)）

将行可见性/启用状态绑定到提供的谓词。
下面是一个复选框的示例，其启用状态取决于另一个复选框：

```kotlin
lateinit var checkBox: Cell<JBCheckBox>
row {
  checkBox = checkBox("Check to enable option")
}
row {
  checkBox("Option 1")
}.enabledIf(checkBox.selected)
```

### `Row.panel`

**UI DSL展示标签页：** Groups（源码：[`DemoGroups`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGroups.kt)）

在行的单元格内创建一个子面板。该面板包含其自己的行和单元格。例如，可以通过创建一个包含多个面板的行来创建多个列。

## `Cell`

所有UI DSL构建器中的组件都被包装成了[`Cell`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder/Cell.kt)类。
由于一些组件的附加功能，标准组件不能直接创建，只能通过[`Row`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/dsl/builder/Row.kt)里面的工厂方法（`checkBox()`，`button()`等）来创建，比如`textField()`需要与列宽一起配置，单选按钮需要放置进单选按钮组。

### `Cell.component`

占据该单元格的`JComponent`。

### `Cell.horizontalAlign`/`verticalAlign` {#cell-horizontalVerticalAlign}

> 从2022.3起弃用，请使用[](#cell-align)。

设置单元格内内容的水平/垂直对齐方式。

```kotlin
row("Row:") {
  textField()
    .horizontalAlign(HorizontalAlign.FILL)
}
```

### `Cell.align` {#cell-align}

_2022.3_

更新单元格内组件的水平和/或垂直对齐方式。
默认为`AlignX.LEFT`和`AlignY.CENTER`。

要使内容充满整个单元格，请使用`AlignX.FILL`/`AlignY.FILL`/`Align.FILL`。
对于设置水平和垂直对齐方式，请使用`Align`常量或重载plug operator
，比如`align(AlignX.LEFT + AlignY.TOP)`。

```kotlin
row("Row:") {
  textField()
    .align(AlignX.FILL)
}
```

### `Cell.resizableColumn`

**UI DSL展示标签页：** Tips（源码：[`DemoTips`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoTips.kt)）

将单元格的列标记为可调整大小：该列占据面板中所有剩余的水平空间，并随面板一起改变大小。
可以有多个可调整大小的列，它们将共享剩余的空间。
除了将在同一列的组件设为可调整大小之外，对不同行的组件设置此属性没有任何作用。
注意，列中组件的大小和位置由[](#cell-align)管理。（2022.3之前的版本是[](#cell-horizontalVerticalAlign)）

```kotlin
row("Row") {
  textField()
    .resizableColumn()
  link("Config...") {}
}
```

### `Cell.gap`

**UI DSL展示标签页：** Gaps（源码：[`DemoGaps`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoGaps.kt)）

使用`rightGap`分隔当前行中的下一个单元格。
`Panel.row()`方法会自动在行标签后设置`RightGap.SMALL`间隙。

以下是一些应使用`RightGap.SMALL`的情况

```kotlin
row {
  val checkBox = checkBox("Use mail:")
                  .gap(RightGap.SMALL)
  textField()
}
row("Width:") {
  textField()
    .gap(RightGap.SMALL)
  label("pixels")
}
```

### `Cell.visible`/`enabled`

**UI DSL展示标签页：** Enabled/Visible（源码：[`DemoAvailability`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoAvailability.kt)）

递归设置单元格及其所有子元素的可见性/启用状态。如果存在不可见/禁用的父级，则单元格将不可见/禁用。

### `Cell.visibleIf`/`enabledIf`

**UI DSL展示标签页：** Enabled/Visible（源码：[`DemoAvailability`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoAvailability.kt)）

将单元格的可见性/启用状态与提供的谓词绑定。

```kotlin
row {
  val mailCheckBox = checkBox("Use mail:")
                      .gap(RightGap.SMALL)
  textField()
    .enabledIf(mailCheckBox.selected)
}
```

### `Cell.comment`

**UI DSL展示标签页：** Comments（源码：[`DemoComments`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoComments.kt)）

在单元格左边缘下方添加注释，使用适当的颜色和字体大小（macOS应使用较小字体）。
注释可包含除`<html>`外的HTML标签（该标签会自动添加）。
如果存在后续注释，注释会占据后续注释前的可用宽度，否则占据剩余全部宽度。
单元格的可见性和启用状态同样影响注释。

```kotlin
row("Label:") {
  textField()
    .comment("Comment for textField")
}
```

### `Cell.label`

**UI DSL展示标签页：** Components Labels（源码：[`DemoComponentLabels`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoComponentLabels.kt)）

在指定位置添加标签。
`LabelPosition.TOP` labels occupy available width before the next top label (if present) or the whole remaining width.
`LabelPosition.TOP`类型的标签会占据下一个顶部标签前的可用宽度（如果存在），否则占据全部剩余宽度。
单元格的可见性和启用状态同样影响标签。

```kotlin
row {
  textField()
    .label("Cell label on top:", LabelPosition.TOP)
}
```

### `Cell.onApply`/`onReset`/`onIsModified`

注册通过`DialogPanel.apply()`/`reset()`/`isModified()`方法调用组件时的回调函数。

## 占位符 {id="placeholder"}

用作布局中的预留单元格。
可通过`Row.placeholder()`方法创建，后续可通过组件属性填充内容或重置为`null`。

## 绑定

可通过以下方法将组件值绑定到属性：

### `Cell.graphProperty`

> 已在 2023.3 版本移除，请改用 `validationRequestor(property::afterPropagation)`。

将`component`的值的变更绑定到属性。
属性会在值更改时更新，且与`DialogPanel.apply()`无关。
此方法很少直接使用，对具体的组件有许多扩展方法（详见[](#cellbind)）。

### `Cell.bind`

**UI DSL展示标签页：** Binding（源码：[`DemoBinding`](%gh-ic%/platform/platform-impl/internal/src/com/intellij/internal/ui/uiDslShowcase/DemoBinding.kt)）

通过`componentGet`和`componentSet`方法将`component`绑定到指定属性。
该属性仅在调用`DialogPanel.apply()`时生效，`DialogPanel.isModified()`和`DialogPanel.reset()`方法也会自动支持绑定的属性。

`bind()`方法很少直接使用，具体的组件有许多扩展方法，示例如下：

```kotlin
row {
  checkBox("Checkbox")
    .bindSelected(model::checkbox)
}
row("textField:") {
  textField()
    .bindText(model::textField)
}
row("intTextField(0..100):") {
  intTextField()
    .bindIntText(model::intTextField)
}
row("comboBox:") {
  comboBox(Color.values())
    .bindItem(model::comboBoxColor)
}
row("slider:") {
  slider(0, 100, 10, 50)
    .bindValue(model::slider)
}
row("spinner:") {
  spinner(0..100)
    .bindIntValue(model::spinner)
}
buttonsGroup(title = "radioButton:") {
 for (value in Color.values()) {
  row {
   radioButton(value.name, value)
  }
 }
}.bind(model::radioButtonColor)
```

## 版本1与版本2对比

在UI DSL版本2中，已修复了版本1存在的重要问题，因此强烈建议进行迁移。
关于如何将现有UI DSL代码从版本1迁移到版本2 API，请参见[](#migration-from-version-1)。
版本1已弃用，将在未来平台版本中移除。

主要变更如下：

- 精简API：降低学习成本，提升开发效率。  
  例如：版本1中`Cell.checkBox()`有5个重载方法，现仅保留1个方法。属性绑定功能被提取到`Cell<T>.bindSelected()`方法中。
- 更严格的约束：每个上下文中可用的API范围显著缩小。  
  例如：`row { row {`这类嵌套写法现已被禁止。
- 结构化API：主要基于接口实现，便于通过分组方法学习API。  
  仅有少量API通过扩展函数实现。
- 广泛使用KDoc注释体系。
- 完全移除了MIG布局，由`GridLayout`替代。
  由于MIG是第三方库，修复布局问题（如组件不可见时的显示异常）和扩展功能较为困难。  
  修复了边缘焦点环裁剪问题：当组件靠近面板边界时，面板边距不足会导致焦点环被裁剪。
- 新增[](#placeholder)功能，支持运行时动态替换已显示内容。

### 从版本1迁移 {id="migration-from-version-1"}

新版API与旧版高度兼容且功能覆盖全面，可快速完成迁移。

版本1包名：`com.intellij.ui.layout`  

版本2包名：`com.intellij.ui.dsl.builder`

<procedure title="迁移步骤">

1. 保留界面布局的截图或运行实例作为参考
2. 移除所有`com.intellij.ui.layout`开头的旧版导入
3. 在面板创建处使用IDEA的自动导入建议，选择新版`com.intellij.ui.dsl.builder`
4. 参照下表逐步修复编译错误

</procedure>

| Version 1                                         | Version 2                                                             |
|---------------------------------------------------|-----------------------------------------------------------------------|
| `row { row {`                                     | `indent { row {`                                                      |
| `row { cell(isFullWidth = true)`                  | `row {`                                                               |
| `fullRow {`                                       | `row {`                                                               |
| `titledRow(…) {`                                  | `group(…) {`                                                          |
| `hideableRow`                                     | `collapsibleGroup`                                                    |
| 使用`cell`作为子网格                         | `row { panel { … } }`                                                 |
| `component(…)`或`()`调用         | `cell(…)`                                                             |
| `enableIf`                                        | `enabledIf`                                                           |
| `checkBox(text, bindOptions)`                     | `checkBox(text).bindSelected(bindOptions)`                            |
| `radioButton(text, bindOptions)`                  | `radioButton(text).bindSelected(bindOptions)`                         |
| `comboBox(…, bindOptions)`                        | `comboBox(text).bindItem(bindOptions)`                                |
| `textField(bindOptions, columns)`                 | `textField().bindText(bindOptions).columns(columns)`                  |
| `scrollableTextArea(bindOptions, rows, columns)`  | `textArea().bindText(bindOptions).rows(rows).columns(columns)`        |
| `intTextField(bindOptions, columns, range, step)` | `intTextField(range, step).bindIntText(bindOptions).columns(columns)` |
| `textFieldWithBrowseButton(bindOptions, …)`       | `textFieldWithBrowseButton(…).bindText(bindOptions)`                  |
| `.growPolicy(GrowPolicy.COLUMNS_SHORT)`           | `.columns(SHORT_TEXT)`                                                |
| `.growPolicy(GrowPolicy.MEDIUM_TEXT)`             | `.columns(COLUMNS_MEDIUM)`                                            |
| `label(…, bold = true)`                           | `label(…).bold()`                                                     |
| `withLeftGap()`                                   | 对前一个左单元格使用`Cell.gap(SMALL)`                          |
| `withLeftGap(gapLeft)`                            | 尽可能避免使用自定义间隙                             |
| `withLargeLeftGap()`                              | 不再需要（默认设置大间隙）                                |
| `withValidationOnInput`                           | `validationOnInput`                                                   |
| `withValidationOnApply`                           | `validationOnApply`                                                   |
| `withErrorOnApplyIf`                              | `errorOnApply`                                                        |
| `withBinding`                                     | `bind`                                                                |
