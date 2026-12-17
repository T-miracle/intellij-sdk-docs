<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 用户界面常见问题解答

<link-summary>与 UI 相关的常见问题和工具。</link-summary>

<include from="user_interface_components.md" element-id="inspectingExistingUI"/>

## 有用类 {id="useful-classes"}

- 包 [`com.intellij.ui`](%gh-ic%/platform/util/ui/src/com/intellij/ui/)
- 包 [`com.intellij.util.ui`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/)

## 颜色 {id="colors"}

始终使用 [`JBColor`](%gh-ic%/platform/util/ui/src/com/intellij/ui/JBColor.java) 而非纯 `java.awt.Color`
（通过检查 <control>Plugin DevKit | Code | Use Darcula aware JBColor</control> 高亮显示）。
自定义颜色必须通过当前 [主题](themes_getting_started.md) 设置的 `JBColor.namedColor()` 获取。
请参阅 [](themes_metadata.md) 了解如何暴露相应的元数据。

如果需要在一处获取颜色并在另一处使用，不要仅仅一次性获取并使用该值。
相反，请使用 `JBColor.lazy()` 并传入一个lambda表达式来获取颜色。
该lambda表达式必须足够快速且安全，因为它会在每次获取颜色时被调用，例如用于绘制。
采用这种方式可以确保当颜色在源位置被修改（例如由于主题或方案变更）时，颜色能够被正确更新。

通用UI颜色（例如用于绘制边框）可通过 [`UIUtil`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/UIUtil.java) 访问。
以及 [`JBUI`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/JBUI.java)。
一些硬编码的颜色在 `JBColor`、[`Gray`](%gh-ic%/platform/util/ui/src/com/intellij/ui/Gray.java) 和 [`LightColors`](%gh-ic%/platform/util/ui/src/com/intellij/ui/LightColors.java) 中定义。

[`ColorUtil`](%gh-ic%/platform/util/ui/src/com/intellij/ui/ColorUtil.java) 允许调整现有颜色。

## 文本 {id="text"}

<tldr>

**UI 规范**：[](data_formats.md)

</tldr>

使用 [`NaturalComparator`](%gh-ic%/platform/util/base/src/com/intellij/openapi/util/text/NaturalComparator.java) 实现“自然”排序。

[`StringUtil`](%gh-ic%/platform/util/src/com/intellij/openapi/util/text/StringUtil.java) 包含一系列用于 UI 使用的文本操作方法：

- `unpluralize()/pluralize()` 使用英文规则
- `formatDuration()` 用于格式化持续时间：_2 m 3 s 456 ms_
- `formatFileSize()` 用于格式化文件大小：_1.23 KB_
- `escapeLineBreak()` 以及相关方法用于转义特殊字符
- `shortenTextWithEllipsis()` 和 `shortenPathWithEllipsis()` 用于生成以 '&#8230;' 结尾的简写 UI 文本
- `quote()` 和 `unquoteString()` 用于包装值：_“\$value\$”的使用次数：218 次_

请参阅 [](internationalization.md) 了解插件国际化相关信息。

请参阅 [`NlsMessages`](%gh-ic%/platform/ide-core-impl/src/com/intellij/ide/nls/NlsMessages.java) 以生成本地化消息。

## “最近使用”条目 {id="recently-used-entries"}

用于存储和检索 *最近使用* 条目的值（例如过滤值），请使用
[`RecentsManager`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/RecentsManager.java).

## 当前主题：深色还是亮色？ {id="current-theme-dark-or-bright"}

为了确定当前 [主题](themes_getting_started.md) 的样式，请使用 [`JBColor.isBright()`](%gh-ic%/platform/util/ui/src/com/intellij/ui/JBColor.java)。

## 边框和内边距 {id="borders-and-insets"}

<tldr>

**UI 规范**：[](layout.md)

</tldr>

始终通过来自 [`JBUI.Borders`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/JBUI.java) 和 [`JBUI.Insets`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/JBUI.java) 的工厂方法创建边框和内边距，这些方法会创建 DPI 适配实例。
使用标准的与 DPI 无关的实例（在检查 <ui-path>Plugin DevKit | Code | Use DPI-aware borders</ui-path> 和 <ui-path>Plugin DevKit | Code | Use DPI-aware insets</ui-path> 中报告）可能导致 UI 布局问题。

如果在空边距中使用 DPI 意识到的内边距（`JBUI.Borders.empty()`），那么内边距将自动更新，例如，当因执行 <ui-path>IDE Zoom</ui-path> 操作或任何其他原因更改缩放时。
如果内边距在其他地方被使用，请在组件的 `updateUI()` 方法中手动调用 `JBInsets.update()` 以相应更新内边距。

## 图标 {id="icons"}

### 自定义现有图标 {id="customizing-existing-icons"}

插件可能需要为现有元素覆盖图标，例如，针对与其实现功能相关的 XML/JSON 配置文件。

使用 [`FileIconProvider`](%gh-ic%/platform/core-api/src/com/intellij/ide/FileIconProvider.java)
注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileIconProvider"/> 中</include>
为 [虚拟文件](virtual_file.md) 提供自定义图标。

对于 [PSI 元素](psi.md)，实现 [`IconProvider`](%gh-ic%/platform/core-api/src/com/intellij/ide/IconProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.iconProvider"/></include> 中注册。

### 进度占位符 {id="progress-placeholder"}

[`LoadingDecorator`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/LoadingDecorator.kt) 提供“加载”占位面板。

### 图标的操作 {id="manipulating-icons"}

使用 [`IconUtil`](%gh-ic%/platform/core-ui/src/util/IconUtil.kt) 来缩放/着色/变暗/去饱和化现有的 [图标](icons.md)，以满足需求。

### 图标组合 {id="combining-icons"}

使用 [`RowIcon`](%gh-ic%/platform/core-ui/src/ui/RowIcon.kt) 将图标水平组合（_\$modifier\$_ _\$element\$_）。

要堆叠图标，请使用 [`LayeredIcon`](%gh-ic%/platform/core-ui/src/ui/LayeredIcon.kt)。
[`IconWithOverlay`](%gh-ic%/platform/core-ui/src/ui/icons/IconWithOverlay.java) 还允许控制覆盖图标形状。

<include from="snippets.topic" element-id="missingContent"/>
