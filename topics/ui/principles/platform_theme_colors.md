<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 平台主题颜色

<link-summary>关于主题使用的指南。</link-summary>

有两个默认颜色主题：IntelliJ Light 和 Darcula。

![](01_default_themes.png){width=689}

在默认主题中保持颜色的一致性。
为此，请遵循以下指南：

* [图标](icons.md)
* UI 组件
* 编辑器方案 未定
* 图表 未定

## UI 组件 {id="ui-components"}

UI 组件的颜色通过 **颜色键** 指定。
一个颜色键是某个组件中的颜色属性名称，例如`ComboBox.background`，或者是多个组件共用的通用颜色属性，例如`Component.borderColor`。

![](02_keys_naming.png){width=735}

*组合框的颜色键*

每个键有两个默认颜色值：一个用于 IntelliJ Light，另一个用于 Darcula。
例如，`ComboBox.background` 在 IntelliJ Light 主题中的值为 #FFFFFF，在 Darcula 主题中的值为 #3C3F41。

键允许创建 [自定义颜色主题](themes_getting_started.md)。
自定义主题是默认主题加上一个在 JSON 文件中定义的新颜色键值集合。
示例：高对比度主题是基于 Darcula 的自定义主题。
新的颜色值存储在 [`HighContrast.theme.json`](%gh-ic%/platform/platform-resources/src/themes/HighContrast.theme.json)JSON 文件中。

请参阅 [JetBrains Marketplace](https://plugins.jetbrains.com/search?tags=Theme) 仓库中的自定义主题。

请参阅颜色键组成部分含义的 [键名命名方案](themes_metadata.md#key-naming-scheme)。

请参阅 JSON 文件中完整的键值及其说明列表：[`IntelliJPlatform.themeMetadata.json`](%gh-ic%/platform/platform-resources/src/themes/metadata/IntelliJPlatform.themeMetadata.json)，[`JDK.themeMetadata.json`](%gh-ic%/platform/platform-resources/src/themes/metadata/JDK.themeMetadata.json)。

请参阅当前所选主题的颜色值在 <control>LaF Defaults</control> 对话框中的显示：

> 为在主题切换时保存颜色值，请使用一个临时 <path>*.theme.json</path> 文件。
> 这在实现颜色前进行测试时可能很有用。
> 请参阅 [主题 JSON 结构](themes_customize.md#defining-named-colors) 的设计指南。

* 该对话框可在 [内部模式](enabling_internal.md) 中找到。
  请参阅主菜单中的 <ui-path>Tools | Internal Actions | UI</ui-path>，或通过 <control>Help | Find Action</control> 查找。
* 一些颜色键默认不会在对话框中显示，因为它们在运行时通过对应的 UI 组件加载。
  打开该组件的 UI 以在对话框中查看这些键。
* 在对话框中编辑颜色以在 IDE 中预览。
  编辑后的颜色值会一直保存，直到切换主题为止。

![](03_LaF_Defaults.png){width=641}

> 对于 IntelliJ 设计师：
> * 在设计规范中提供颜色键，以确保使用正确的键。
> * 当实现新键时，请检查 [`IntelliJPlatform.themeMetadata.json`](%gh-ic%/platform/platform-resources/src/themes/metadata/IntelliJPlatform.themeMetadata.json) 是否已包含新的键，并带有 `since` 参数和描述，同时确认旧键已弃用。
>
{style="note"}

如果需要一种颜色：

1. 为所有默认主题选择颜色值：

* 首先尝试复用现有的颜色。
  使用 LaF 默认设置对话框查看现有颜色。
* 如果都不符合，选择两个新的颜色值，使其在色相和对比度上与 IntelliJ 浅色和 Darcula 配色方案保持一致。

2. 如果组件没有颜色键，请选择一个颜色键：

* 如果现有颜色键在语义上匹配，请使用该键。
  否则，UI 组件在自定义颜色主题中可能会显示意外的颜色。
* 如果没有现有的键在语义上匹配，请创建一个新的键。
  遵循命名规范。

**示例**

<format color="Red" style="bold">错误：</format> 一个具有浅蓝色背景的新组件复用了 `Focus.borderColor`，而后者在默认主题中具有浅蓝色。
主题作者决定需要一个明亮的焦点边框，并修改了 `Focus.borderColor` 的颜色值。
因此，新组件具有明亮的背景，文字在背景上无法阅读。

<format color="Green" style="bold">正确：</format> 一个具有浅蓝色背景的新组件拥有自己的颜色键 <code>ComponentName.background</code>。


**实现**
使用 `JBColor.namedColor` 设置颜色键和默认颜色值：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val SELECTED_BACKGROUND_COLOR: Color =
    JBColor.namedColor(
        "CompletionPopup.selectionBackground",
        JBColor(0xc5dffc, 0x113a5c)
    )
```

</tab>
<tab title="Java" group-key="java">

```java
private static final Color SELECTED_BACKGROUND_COLOR =
    JBColor.namedColor(
        "CompletionPopup.selectionBackground",
        new JBColor(0xc5dffc, 0x113a5c)
    );
```

</tab>
</tabs>
