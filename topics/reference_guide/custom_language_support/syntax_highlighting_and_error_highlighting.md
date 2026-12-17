<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 语法和错误高亮

<link-summary>在多个层次上对语法和语义代码错误进行高亮显示。</link-summary>

<tldr>

**产品帮助**：[颜色和字体](https://www.jetbrains.com/help/idea/configuring-colors-and-fonts.html)

**UI 规范**：[](inspections.md)

</tldr>

语法和错误高亮是在多个层次上进行的：[词法分析器](#lexer)，[解析器](#parser)，和 [注解器](#annotator)/[外部注解器](#external-annotator)。

## 文本属性键 {id="text-attributes-key"}

某一段文本如何被高亮是通过 [`TextAttributesKey`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/colors/TextAttributesKey.java) 定义的。
对于每一种需要高亮的项目类型（关键字、数字、字符串字面量等），都会创建一个此类实例。

`TextAttributesKey` 定义了对应类型项目所应用的默认属性（例如，关键字为粗体，数字为蓝色，字符串字面量为粗体且绿色）。
多个 `TextAttributesKey` 项的高亮可以分层叠加——例如，一个键定义项目的粗体效果，另一个键定义其颜色。

> 为编辑器中光标位置元素检查已应用的 `TextAttributesKey`(s)，请使用 <ui-path>Jump to Colors and Fonts</ui-path> 操作。
>
> 在 <ui-path>Settings | Editor | Color Scheme</ui-path> 中项目所使用的 `TextAttributeKey` 的外部名称可通过 [UI 检查器](internal_ui_inspector.md#inspecting-settings) 检查。
>
{title="查找现有的 TextAttributeKey"}

## 颜色设置 {id="color-settings"}

`TextAttributesKey` 到编辑器中特定属性的映射由 [`EditorColorsScheme`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/colors/EditorColorsScheme.java) 定义。
用户可通过 <ui-path>Settings | Editor | Color Scheme</ui-path> 进行配置，提供 [`ColorSettingsPage`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/options/colors/ColorSettingsPage.java) 的实现。

要在 IDE 中查找设置的外部名称，请使用 [UI 检查器](internal_ui_inspector.md#inspecting-settings)。

<ui-path>File | Export | Files or Selection to HTML</ui-path> 功能使用与编辑器相同的语法高亮机制。
因此，它将自动适用于提供语法高亮器的自定义语言。

**示例：**

- [`ColorSettingsPage`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/PropertiesColorsPage.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)
- [`DebuggerColorsPage`](%gh-ic%/platform/xdebugger-impl/ui/src/com/intellij/xdebugger/impl/ui/DebuggerColorsPage.java) 及其 [`com.intellij.colorSettings` declaration](%gh-ic-master%/platform/xdebugger-impl/ui/resources/intellij.platform.debugger.impl.ui.xml)（带本地化名称）
- [自定义语言支持教程：颜色设置页面](syntax_highlighter_and_color_settings_page.md)

> 参阅关于语言默认设置及额外颜色方案支持的说明（在 [](color_scheme_management.md) 中）。
>
{style="note"}

### 注册颜色设置页面 {id="registering-a-color-settings-page"}

所使用的扩展点取决于插件目标的 IntelliJ 平台版本。

<tabs>
<tab title="2026.3+">

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.colorSettings"/></include> 中注册颜色设置页面：

```xml
<extensions defaultExtensionNs="com.intellij">
  <colorSettings
      implementation="com.example.MyColorSettingsPage"
      displayName="My Language"/>
</extensions>
```

对于本地化页面名称，使用 `key` 和 `bundle` 属性代替 `displayName`：

```xml
<extensions defaultExtensionNs="com.intellij">
  <colorSettings
      implementation="com.example.MyColorSettingsPage"
      bundle="messages.MyBundle"
      key="color.settings.my.language.name"/>
</extensions>
```

页面类仍实现 `ColorSettingsPage`。
声明中的值必须与页面类返回的值一致，因为 IDE 会使用声明中的值在设置树中显示，并且也使用页面类本身返回的值。

[`ColorSettingsPageEP`](%gh-ic-master%/platform/platform-impl/src/com/intellij/application/options/colors/ColorSettingsPageEP.java) 组件支持以下属性：

| 属性          | 必填    | 说明                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `implementation`   | **是**     | `ColorSettingsPage` 实现的全限定名称（FQN）。                                                                                                                                                                                                                                                                                                                                                                                                              |
| `displayName`      | **是**（1） | <p>非本地化的页面名称。它必须匹配 `getDisplayName()`.</p><p>。对于本地化名称，省略 `displayName`，并使用 `key` 和 `bundle`。</p>                                                                                                                                                                                                                                                                                                            |
| `key` 和 `bundle` | **是**（1） | <p>页面名称的 [本地化](internationalization.md#message-bundles) 键和资源包（bundle）。解析后的名称必须匹配 `getDisplayName()`.</p><p>。如果省略 `bundle`，则使用插件的 [`<resource-bundle>`](plugin_configuration_file.md#idea-plugin__resource-bundle)。</p>                                                                                                                                                                  |
| `pageId`           | 否          | <p>页面的 ID。默认值是 `implementation`，这也是 `getId()` 默认返回的值。</p><p> 仅当页面类重写了 `getId()` 时才指定，并使用相同的值。</p><p> 扩展的常见 [`id`](plugin_configuration_file.md#idea-plugin__extensions__-) 属性不设置页面 ID。</p>                                                                                                              |
| `priority`         | 否          | <p>页面在颜色方案树中的分组，作为一个 [`DisplayPriority`](%gh-ic%/platform/lang-api/src/com/intellij/psi/codeStyle/DisplayPriority.java) 值，例如 `COMMON_SETTINGS`。默认值是 `LANGUAGE_SETTINGS`。</p><p> 如果页面类实现了 [`DisplayPrioritySortable`](%gh-ic%/platform/lang-api/src/com/intellij/psi/codeStyle/DisplayPrioritySortable.java)，则指定该值，并使用 `getPriority()` 返回的值。</p> |
| `keyLanguageIn`    | 否          | <p>一个由逗号分隔的 [平台前缀](%gh-ic%/platform/core-api/src/com/intellij/util/PlatformUtils.java) 产品列表，这些产品中该页面属于 `KEY_LANGUAGE_SETTINGS` 组，例如，`keyLanguageIn="WebStorm,PhpStorm"`。在其他所有产品中，页面使用 `priority` 值。</p><p> 如果 `getPriority()` 返回的值依赖于产品，则请使用它。</p>                                                   |
| `groupWeight`      | 否          | <p>该页面在其 `priority` 组内的顺序。权重较高的页面优先显示，权重相等的页面按名称排序。默认值为 0。</p><p> 如果页面类实现了 `DisplayPrioritySortable.getWeight()`，请指定它，并使用相同的值。</p>                                                                                                                                                                                 |
| `beta`             | 否          | `true` 会在设置树中的页面名称旁边添加一个 <control>Beta</control> 标签。                                                                                                                                                                                                                                                                                                                                                                     |

(1) 根据页面名称是否本地化，必须指定 `displayName` 或 `key` 和 `bundle`。
如果声明中未指定名称，IDE 会报错。

</tab>

<tab title="早期版本">

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.colorSettingsPage"/></include> 中注册颜色设置页面：

```xml
<extensions defaultExtensionNs="com.intellij">
  <colorSettingsPage
      implementation="com.example.MyColorSettingsPage"/>
</extensions>
```

> `com.intellij.colorSettingsPage` 扩展点自 2026.3 版本起已被弃用，但仍然有效。
> 如果插件的 [`since-build`](plugin_configuration_file.md#idea-plugin__idea-version) 版本为 263 或更高版本，请使用 `com.intellij.colorSettings`。
>
> 同时支持早期版本的插件可以同时注册页面类到两个扩展点。
> 2026.3 及更高版本使用 `com.intellij.colorSettings` 声明，并忽略 `com.intellij.colorSettingsPage` 的声明。
> 更早版本会忽略未知 `com.intellij.colorSettings` 声明，但这些版本中插件将无法加载或卸载 [无需重启](dynamic_plugins.md)。
> 如果这很重要，请仅注册 `com.intellij.colorSettingsPage`，直到插件停止支持早于 2026.3 版本。
>
{style="warning" title="已弃用的扩展点"}

</tab>
</tabs>

## 词法分析器 {id="lexer"}

第一个语法高亮层级基于词法分析器输出，并通过 [`SyntaxHighlighter`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/fileTypes/SyntaxHighlighter.java) 提供。
语法高亮器为每个需要特殊高亮的标记类型返回 `TextAttributesKey` 实例。
用于高亮词法分析错误，请使用 [`HighlighterColors.BAD_CHARACTER`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/HighlighterColors.java)。

**示例：**

- [`SyntaxHighlighter`](%gh-ic%/plugins/properties/properties-psi-api/src/com/intellij/lang/properties/PropertiesHighlighter.java) 在 [属性语言插件](%gh-ic%/plugins/properties) 中的实现
- [自定义语言支持教程：语法高亮器](syntax_highlighter_and_color_settings_page.md)

> 使用 [`HtmlSyntaxInfoUtil`](%gh-ic%/platform/lang-impl/src/com/intellij/openapi/editor/richcopy/HtmlSyntaxInfoUtil.java) 创建基于词法分析器的高亮代码示例，例如用于文档中。
>
{title="创建带语法高亮的代码示例"}

### 语义高亮 {id="semantic-highlighting"}

[语义高亮](https://www.jetbrains.com/help/idea/configuring-colors-and-fonts.html#semantic-highlighting) 提供了一个额外的着色层，以增强多个相关项（例如、方法参数、局部变量）的视觉区分度。

注册 [`RainbowVisitor`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/daemon/RainbowVisitor.java)
到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.highlightVisitor"/></include>。
该 [颜色设置页面](#color-settings) 必须额外实现 [`RainbowColorSettingsPage`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/options/colors/RainbowColorSettingsPage.java)。

## 解析器 {id="parser"}

第二层级的错误高亮发生在解析阶段。
如果根据语言的语法，某个词法单元序列是无效的，[`PsiBuilder.error()`](%gh-ic%/platform/core-api/src/com/intellij/lang/PsiBuilder.java) 方法可以高亮显示这些无效词法单元，并显示一条错误消息，说明它们为何无效。

请参阅 [](syntax_errors.md) 以了解如何在特定上下文中通过程序方式抑制这些错误。

## 注解器 {id="annotator"}

第三层高亮是通过 [`Annotator`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/Annotator.java) 完成的。
插件可以在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include> 中注册一个或多个注解器，这些注解器在后台高亮处理过程中被调用，用于处理自定义语言 PSI 树中的元素。
属性 `language` 应设置为该注解器适用的语言 ID。
如果高亮数据需要调用外部工具，则应使用 [外部注解器](#external-annotator)。

注解器可以利用 PSI 分析不仅语法，还能分析语义，因此可以提供更复杂的语法和错误高亮逻辑。
注解器还可以为检测到的问题提供快速修复建议。
当文件发生变化时，注解器会增量调用，仅处理 PSI 树中变更的部分元素。

不需要从 [索引](indexing_and_psi_stubs.md) 获取信息的注解器可以标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)，以便在索引期间运行（例如用于额外的 [语法高亮](#syntax)）。（2023.1+）

> 参阅 [代码检查](code_inspections_and_intentions.md)，它提供了更精细的控制以及一些额外功能。
>
{style="note"}

### 错误/警告 {id="errorswarning"}

参阅 UI 指南中的 [](inspections.md) 主题，了解如何编写用于高亮/快速修复的消息文本。

为了将文本的某区域标记为警告或错误：

```java
holder.newAnnotation(HighlightSeverity.WARNING, "Invalid code") // or HighlightSeverity.ERROR
    .withFix(new MyFix(psiElement))
    .create();
```

### 语法 {id="syntax"}

为了应用额外的语法高亮：

```java
holder.newSilentAnnotation(HighlightSeverity.INFORMATION)
    .range(rangeToHighlight)
    .textAttributes(MyHighlighter.EXTRA_HIGHLIGHT_ATTRIBUTE)
    .create();
```

**示例：**

- [`Annotator`](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/PropertiesAnnotator.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)
- [自定义语言支持教程：注解器](annotator.md)

## 外部注解器 {id="external-annotator"}

如果自定义语言使用外部工具来验证语言文件（例如，使用 Xerces 库进行 XML 模式验证），
它可以提供一个实现
[`ExternalAnnotator`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/ExternalAnnotator.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.externalAnnotator"/></include> 中注册（必须指定 `language` 属性）。

`ExternalAnnotator` 的高亮显示优先级最低，并且仅在所有其他后台处理完成后被调用。
它使用相同的 [`AnnotationHolder`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/AnnotationHolder.java) 将外部工具的输出转换为编辑器高亮显示。

为了跳过为特定文件运行特定 `ExternalAnnotator`，需注册一个
[`ExternalAnnotatorsFilter`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/ExternalAnnotatorsFilter.java)
扩展位于 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.daemon.externalAnnotatorsFilter"/></include>。

为了在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 的索引过程中启用运行 `ExternalAnnotator`，可以将其标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)（2023.3）。

## 控制高亮显示 {id="controlling-highlighting"}

在某些上下文中可通过程序方式抑制现有高亮显示，参阅 [](controlling_highlighting.md)。

为强制重新高亮所有打开的文件或特定文件（例如在更改插件特定设置后），请使用
[`DaemonCodeAnalyzer.restart()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/daemon/DaemonCodeAnalyzer.java).

## 高亮运行顺序 {id="order-of-running-highlighting"}
<primary-label ref="2024.1"/>

[代码检查](code_inspections_and_intentions.md) 和 [注解器](#annotator) 不再在每个 `PsiElement` 上依次运行。
相反，它们现在在所有相关 PSI 上并行运行，具有以下后果。

**独立注解器**

[注解器](#annotator) 彼此独立运行：如果一个注解器发现错误，它不再停止对 `PsiElement` 父节点的注解。
实际上，现在高亮范围更广了。

**高亮范围**

生成高亮必须尽可能靠近相关的 `PsiElement`。
例如，代替

```text
annotate(PsiFile) {
  <<highlight all relevant identifiers>>
}
```

应该采用以下方法：

```text
annotate(PsiIdentifier) {
  <<highlight this identifier if it's relevant>>
}
```

后者版本：
- 实现更快的高亮——它不需要等待其他标识符被访问完成
- 更快地移除过时的高亮——在标识符被访问后，且注解器不再生成高亮时

