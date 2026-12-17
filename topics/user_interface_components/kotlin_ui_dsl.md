<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Kotlin UI DSL
<primary-label ref="2021.3"/>

<link-summary>使用 Kotlin DSL 创建带有输入组件绑定到状态对象的 UI 表单。</link-summary>

<tldr>

**UI 规范**：[](layout.md)

</tldr>

Kotlin UI DSL 允许创建带有输入组件绑定到状态对象的 UI 表单。
表单使用声明式 Kotlin 语法构建，并遵循 IntelliJ 平台 UI 说明文档中描述的 [](ui_guidelines_welcome.topic)。
该库使用 [Kotlin](using_kotlin.md) 编写，便于开发类似 [对话框](dialog_wrapper.md) 和 [设置页面](settings.md) 的用户界面。

Kotlin UI DSL 并不旨在构建通用 UI，例如 [工具窗口](tool_window.md) 控件，这些控件触发某些操作但不包含与状态对象绑定的输入组件。
为此，请使用 IntelliJ 平台提供的 [自定义 Swing 组件](user_interface_components.md) 或标准控件。

_Kotlin UI DSL_ 函数位于 [`com.intellij.ui.dsl.builder`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder) 包中。

> 从位于 `com.intellij.ui.layout` 包中的旧版本迁移到新版本，请参阅 [迁移指南](kotlin_ui_dsl_old_version.md#migration)。
>

## UI DSL 示例 {id="ui-dsl-examples"}

高度建议查看通过 <ui-path>Tools | Internal Actions | UI | Kotlin UI DSL | UI DSL Showcase</ui-path> 提供的 UI DSL 示例演示。

> 自 2026.2 版本起，此操作需要安装 Plugin DevKit 插件。
> 在早期版本中，需要 [启用内部模式](enabling_internal.md)。
>
{style="note"}

它介绍了 UI DSL 的一些基本概念，并包含解释、提示、所有可用组件的列表，以及许多带源代码链接的示例。

> 下面所有部分均指本演示中相关标签页：
>
> **UI DSL 展示标签页**：_标签名称_（演示标签页源代码链接）
>

<snippet id="ui_inspector_added_at">

> 要了解 IDE 中可见组件是如何通过代码创建的，请参阅该组件的 [UI 检查器中的 `added-at` 属性](internal_ui_inspector.md#added-at-property)。
> 需要注意的是，这不仅限于使用 Kotlin UI DSL 创建的组件，也帮助理解任何可见 Swing 组件的创建过程。
>

</snippet>

## UI DSL 基础知识 {id="ui-dsl-basics"}

**UI DSL 展示标签页**：基础（源码：[`DemoBasics`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoBasics.kt)）

以下是一个简单的 UI DSL 示例：

```kotlin
panel {
  row("Enter value:") {
    textField()
  }
}
```

任何表单内容的构建都从 `panel {` 开始，它返回 [`DialogPanel`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogPanel.kt)，其中包含面板块内描述的组件。
一个面板由任意数量的从上到下垂直排列的带有 `row` 标签的行组成。

每行由单元格组成，其中一行中的最后一个单元格占据剩余的宽度。
在同一行内，单元格从左到右添加，顺序与工厂方法调用或每行中出现的 `cell()` 一致。
单元格可以包含一个组件或一个子面板。

如果一行末尾存在未占用的单元格，它们将与最后一个非空单元格合并为一个单元格。

## `Panel`

[`Panel`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Panel.kt) 是构建内容的起始接口。
它可以包含多个行和不同的UI组。

### `Panel.row`

如果存在标签，则添加带有标签的行。

### `Panel.indent`

**UI DSL 示例标签页**：间隔（来源：[`DemoGaps`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGaps.kt)）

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

**UI DSL 示例标签页**：组（来源：[`DemoGroups`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGroups.kt)）

添加带有可选标题的水平分隔线。

### `Panel.panel`

创建一个占据整个宽度的子面板，并在其内部使用自己的网格布局。

### `Panel.rowsRange`

创建一个分组行范围，以便对这些行执行类似 `enabled`、`enabledIf` 等的操作。
所有行均使用父网格。

### `Panel.group`

**UI DSL 示例标签页**：组（来源：[`DemoGroups`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGroups.kt)）

添加一个带有独立网格、可选标题以及组上下方一些垂直空间的面板。

```kotlin
group("Title") {
  row("Row:") {
    textField()
  }
}
```

### `Panel.groupRowsRange`

与 `Panel.group()` 方法类似，但使用与父级相同的网格。

### `Panel.collapsibleGroup`

**UI DSL 示例标签页**：组（来源：[`DemoGroups`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGroups.kt)）

添加一个可折叠面板，带有独立网格、标题以及组上下方的一些垂直空间。

```kotlin
collapsibleGroup("Title") {
  row("Row:") {
    textField()
  }
}
```

### `Panel.buttonsGroup`

**UI DSL 示例标签页**：组（来源：[`DemoGroups`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGroups.kt)）

将 `Row.radioButton` 合并为一个组。
如果这些行以标题分组，则也必须用于 `Row.checkBox`。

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

注册将在 `DialogPanel.apply()`/`reset()`/`isModified()` 方法中被调用的回调函数。

## `Row`

每行由 [`Row`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Row.kt) 表示。
它包含所有用于创建组件的工厂方法（如 `button()`、`label()`、`textField()` 等）以及行配置方法。

### `Row.layout`

**UI DSL 示例标签页**：行布局（来源：[`DemoRowLayout`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoRowLayout.kt)）

有三种可能的布局：
- `INDEPENDENT`：行中所有单元格（包括标签，如果存在）独立于父网格。
  这意味着该行拥有自己的网格。
- `LABEL_ALIGNED`：标签与父网格对齐，其他组件独立于父网格。
- `PARENT_GRID`：所有组件，包括标签（如果存在），均位于父网格中。

当行提供标签时，默认值为 `LABEL_ALIGNED`，否则为 `INDEPENDENT`。

```kotlin
row("Label:") {
  textField()
}
row("Long label:") {
  textField()
}
```

这里两个标签对齐在一起，因为行默认采用 `LABEL_ALIGNED` 布局。
如果需要独立布局，则应使用 `INDEPENDENT` 布局：

```kotlin
row("Long label:") {
  textField()
}.layout(RowLayout.INDEPENDENT)
```

### `Row.resizableRow`

该行变为可调整大小，并占用所有垂直可用空间。
对于多个可调整大小的行，额外的可用空间将等分分配给各行。

### `Row.rowComment`

**UI DSL 示例标签页**：注释（来源：[`DemoComments`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoComments.kt)）

在行后添加带有适当颜色和字体的注释。
行的可见性和启用状态也会影响行注释。

### `Row.cell`

添加 `component`。
仅用于自定义特定组件，所有标准组件如 `label()`、`button()`、`checkbox()` 等都由专门的 [`Row`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Row.kt) 工厂方法覆盖。

例如，密码字段没有对应方法，因此可以使用以下代码：

```kotlin
val passwordField = JPasswordField()
row {
  cell(passwordField)
}
```

### `Row.scrollCell(component)`

添加 `component` 并用 [`JBScrollPane`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBScrollPane.java) 包裹。

### `Row.topGap`/`bottomGap`

在当前行上方/下方添加间距。
它与行一起可见。
默认情况下使用 `NONE`。
在不相关的设置之间可以使用 `SMALL`。
`MEDIUM` 通常用于组之间，且由 `group()` 方法及类似方法自动设置。

### `Row.visible`/`enabled`

**UI DSL 示例标签**：启用/可见（来源：[`DemoAvailability`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoAvailability.kt)）

设置行的可见/启用状态，包括行注释（参见 `Row.rowComment`）及其所有子元素的递归状态。
如果存在一个不可见/禁用的父元素，该行将不可见/禁用。

### `Row.visibleIf`/`enabledIf`

**UI DSL 示例标签**：启用/可见（来源：[`DemoAvailability`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoAvailability.kt)）

将行的可见/启用状态绑定到提供的谓词。
以下是一个复选框的示例，其启用状态依赖于另一个复选框：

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

**UI DSL 示例标签页**：组（来源：[`DemoGroups`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGroups.kt)）

在行的单元格内创建一个子面板。
该面板包含其自身的行和单元格集合。
例如，可以通过在行内创建多个面板来实现多个列。

## `Cell`

UI DSL 构建器中的每个组件都会被包装在 [`Cell`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Cell.kt) 中。
标准组件不应直接创建，而应通过来自 [`Row`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Row.kt) 的工厂方法（如 `checkBox()`、`button()` 等）创建，因为这些方法提供了额外功能，例如 `textField()` 用于配置列的宽度，单选按钮被放置在单选按钮组中。

### `Cell.component`

`JComponent` 占据单元格。

### `Cell.horizontalAlign`/`verticalAlign`
{#cell-horizontalVerticalAlign}

> 2022.3 版本中已弃用，请使用 [](#cell-align) 代替。

设置单元格内内容的水平/垂直对齐方式。

```kotlin
row("Row:") {
  textField()
    .horizontalAlign(HorizontalAlign.FILL)
}
```

### `Cell.align`
{#cell-align}

<primary-label ref="2022.3"/>

更新单元格内组件的水平和/或垂直对齐方式。
默认对齐方式为 `AlignX.LEFT` 和 `AlignY.CENTER`。

要使内容拉伸以填满整个单元格，请使用 `AlignX.FILL`/`AlignY.FILL`/`Align.FILL`。
若要设置水平和垂直对齐方式，请使用 `Align` 常量或重载的插件操作符（如 `align(AlignX.LEFT + AlignY.TOP)`）。

```kotlin
row("Row:") {
  textField()
    .align(AlignX.FILL)
}
```

### `Cell.resizableColumn`

**UI DSL 示例标签页**：提示（来源：[`DemoExamples`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoExamples.kt)）

标记单元格的某一列可调整大小：该列会占用面板中所有额外的水平空间，并随面板一起改变大小。
可以有多个可调整大小的列，这意味着额外空间会在它们之间共享。
无需为不同行中的单元格设置可调整大小，但在同一列中：这不会产生额外效果。
注意，列中组件的大小和位置由 [](#cell-align)（[](#cell-horizontalVerticalAlign) 用于 2022.3 之前版本）管理。

```kotlin
row("Row") {
  textField()
    .resizableColumn()
  link("Config...") {}
}
```

### `Cell.gap`

**UI DSL 示例标签页**：间隔（来源：[`DemoGaps`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoGaps.kt)）

在当前行中将下一个单元格与 `rightGap` 分隔开。
`RightGap.SMALL` 的间距会在行标签之后由 `Panel.row()` 方法自动设置。

以下是一些应使用 `RightGap.SMALL` 的情况：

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

**UI DSL 示例标签**：启用/可见（来源：[`DemoAvailability`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoAvailability.kt)）

设置单元格及其所有子元素的可见性/启用状态。
如果父元素不可见或禁用，则该单元格也处于不可见或禁用状态。

### `Cell.visibleIf`/`enabledIf`

**UI DSL 示例标签**：启用/可见（来源：[`DemoAvailability`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoAvailability.kt)）

将单元格的可见性/启用状态绑定到提供的谓词。

```kotlin
row {
  val mailCheckBox = checkBox("Use mail:")
                      .gap(RightGap.SMALL)
  textField()
    .enabledIf(mailCheckBox.selected)
}
```

### `Cell.comment`

**UI DSL 示例标签页**：注释（来源：[`DemoComments`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoComments.kt)）

在单元格左侧对齐处添加注释，使用适当的颜色和字体大小（macOS 使用较小的字体）。
注释可包含 HTML 标签，除了 `<html>`，该标签会自动添加。
注释占据可用宽度，直到下一个注释（如果存在）或剩余全部宽度。
单元格的可见性和启用状态也会影响注释。

```kotlin
row("Label:") {
  textField()
    .comment("Comment for textField")
}
```

### `Cell.label`

**UI DSL 展示标签页**：组件标签（来源：[`DemoComponentLabels`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoComponentLabels.kt)）

在指定位置添加标签。
`LabelPosition.TOP` 标签占据可用宽度，直到下一个上层标签（如果存在）或剩余全部宽度。
单元格的可见性和启用状态也会影响标签。

```kotlin
row {
  textField()
    .label("Cell label on top:", LabelPosition.TOP)
}
```

### `Cell.onApply`/`onReset`/`onIsModified`

注册从 `DialogPanel.apply()`/`reset()`/`isModified()` 方法中调用的回调。

## 占位符 {id="placeholder"}

作为布局中的预留单元使用。
可通过 `Row.placeholder()` 方法创建，并通过组件属性后续填充内容，或通过重置为 `null`。

## 绑定 {id="bindings"}

可使用以下方法将组件值绑定到属性。

### `Cell.validationRequestor`

将 `component` 值的变化绑定到属性。
当值改变时属性会更新，且与 `DialogPanel.apply()` 无关。
该方法很少直接使用。
在 [](#cellbind) 中描述了针对特定组件的许多扩展。

> 在 2023.3 版本之前，请使用 `Cell.graphProperty`。

### `Cell.bind`

**UI DSL 示例标签：绑定（来源：[`DemoBinding`](%gh-ic%/plugins/devkit/intellij.devkit.uiDsl/src/showcase/DemoBinding.kt)）**

将由 `componentGet` 和 `componentSet` 方法提供的 `component` 值绑定到指定的绑定属性。
该属性仅在 `DialogPanel.apply()` 被调用时应用。
对于绑定属性，方法 `DialogPanel.isModified()` 和 `DialogPanel.reset()` 也自动支持。

`bind()` 方法很少直接使用。
有许多针对特定组件的扩展，见以下示例：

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
