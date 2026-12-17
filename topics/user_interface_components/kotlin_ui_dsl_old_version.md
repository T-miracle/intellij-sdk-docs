<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 移除旧版 Kotlin UI DSL
<primary-label ref="Obsolete"/>

<link-summary>移除旧版 Kotlin UI DSL 并将其用法迁移到当前 Kotlin UI DSL。</link-summary>

<tldr>

**UI 规范**：[](layout.md)

</tldr>

> 本页所描述的旧版 Kotlin UI DSL 在 2021.3 版本中被弃用，自 2025.1 版本起其使用已构成错误。
> 该版本于 2026.3 版本从 IntelliJ 平台中移除。
>
> 请使用 [](kotlin_ui_dsl.md)，参阅 [](#migration)。
>
{style="warning" title="已移除的 API"}

## 与当前 Kotlin UI DSL 的对比 {id="comparison-with-current-kotlin-ui-dsl"}

[当前 Kotlin UI DSL](kotlin_ui_dsl.md) 修复了旧版本的一些关键问题。
请参阅 [](#migration) 了解如何将现有 UI DSL 代码从旧版本迁移到当前版本。

以下重大变更已实施：

- 减少了 API，使得 API 的设计更简单、更快速。
  示例：旧版本中有五个重载方法 `Cell.checkBox()`，现在仅剩一个方法。
  属性绑定功能被提取到 `Cell<T>.bindSelected()` 方法中。
- UI DSL 更加严格，因此每个上下文中的可用 API 都显著减少。
  示例：像 `row { row {` 这样的代码现在被禁止。
- 结构化 API 主要基于接口，因为分组方法更易于学习 API。
  API 中只有小部分以扩展形式实现。
- KDoc 被广泛使用。
- MIG 布局已完全从新 UI DSL 中移除，并由 `GridLayout` 替代。
  由于 MIG 布局是外部库，其内部 bug 难以修复（例如当组件变为不可见时会出现布局问题），且难以扩展其功能。
  修复了焦点环裁剪问题：当组件靠近面板边框时，如果面板内边距未指定足够的空间，焦点环可能会被裁剪。
- 实现了 [占位符](kotlin_ui_dsl.md#placeholder)，允许在内容显示后运行时替换组件。

### 迁移 {id="migration"}

当前 API 与旧版本非常相似，并覆盖了几乎所有的功能，因此可以快速迁移到当前版本。

旧版本位于 `com.intellij.ui.layout` 包中。

当前版本位于 `com.intellij.ui.dsl.builder` 包中。

<procedure title="迁移步骤">

1. 拥有初始组件布局的截图或实时版本可以有所帮助。
2. 移除以 `com.intellij.ui.layout` 开头的旧 UI DSL 导入。
3. 前往面板创建的位置，并导入当前 UI DSL`com.intellij.ui.dsl.builder`，由 IntelliJ IDEA 建议。
4. 根据以下表格更新无法编译的代码。

</procedure>

| 旧版 Kotlin UI DSL                                 | Kotlin UI DSL                                                         |
|---------------------------------------------------|-----------------------------------------------------------------------|
| `row { row {`                                     | `indent { row {`                                                      |
| `row { cell(isFullWidth = true)`                  | `row {`                                                               |
| `fullRow {`                                       | `row {`                                                               |
| `titledRow(…) {`                                  | `group(…) {`                                                          |
| `hideableRow`                                     | `collapsibleGroup`                                                    |
| `cell` 用作子网格                           | `row { panel { … } }`                                                 |
| `component(…)` 或通过 `()` 调用         | `cell(…)`                                                             |
| `enableIf`                                        | `enabledIf`                                                           |
| `checkBox(text, bindOptions)`                     | `checkBox(text).bindSelected(bindOptions)`                            |
| `radioButton(text, bindOptions)`                  | `radioButton(text).bindSelected(bindOptions)`                         |
| `comboBox(…, bindOptions)`                        | `comboBox(text).bindItem(bindOptions)`                                |
| `textField(bindOptions, columns)`                 | `textField().bindText(bindOptions).columns(columns)`                  |
| `scrollableTextArea(bindOptions, rows, columns)`  | `textArea().bindText(bindOptions).rows(rows).columns(columns)`        |
| `intTextField(bindOptions, columns, range, step)` | `intTextField(range, step).bindIntText(bindOptions).columns(columns)` |
| `textFieldWithBrowseButton(bindOptions, …)`       | `textFieldWithBrowseButton(…).bindText(bindOptions)`                  |
| `.growPolicy(GrowPolicy.SHORT_TEXT)`              | `.columns(COLUMNS_SHORT)`                                             |
| `.growPolicy(GrowPolicy.MEDIUM_TEXT)`             | `.columns(COLUMNS_MEDIUM)`                                            |
| `label(…, bold = true)`                           | `label(…).bold()`                                                     |
| `withLeftGap()`                                   | 用于前一单元格时使用 `Cell.gap(SMALL)`                          |
| `withLeftGap(gapLeft)`                            | 尽量不要使用自定义间距                                    |
| `withLargeLeftGap()`                              | 无需使用，该间距默认设置                                |
| `withValidationOnInput`                           | `validationOnInput`                                                   |
| `withValidationOnApply`                           | `validationOnApply`                                                   |
| `withErrorOnApplyIf`                              | `errorOnApply`                                                        |
| `withBinding`                                     | `bind`                                                                |
