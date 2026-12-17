<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 提供翻译

<link-summary>翻译 IDE 和插件在 UI、检查、文件模板及其他元素中使用的文本</link-summary>

IntelliJ 平台产品和插件的翻译可以通过两种方式提供：
- [](#language-packs)
- [](#bundled-translations)

<video src="https://www.youtube.com/watch?v=36BPMPBFCG4"/>

本演讲介绍如何在 JetBrains 插件中实现本地化。
虽然 JetBrains IDE 支持简体中文、日语和韩语，但大多数插件仍仅提供英文。
Joachim 展示了如何轻松本地化插件中的各种元素，如消息、设置、检查和文件模板。
会议还提供了关于如何本地化插件描述以用于 Marketplace、网站或手册的建议。

## 语言包 {id="language-packs"}

IDE 的本地化是通过提供语言包（参阅 [语言包](https://plugins.jetbrains.com/search?tags=Language%20Pack) 由 JetBrains 提供）实现的。
语言包是包含 UI 文本翻译的 IntelliJ 平台插件。
官方语言包包含 IDE 以及由 JetBrains 开发的插件中使用的所有 UI 文本翻译。

请注意，语言包旨在实现 IDE 的完整本地化。
如果需要翻译某个插件，请参阅 [](#bundled-translations) 部分。

语言包必须定义其语言。
语言定义在 [`plugin.xml`](plugin_configuration_file.md) 文件中以 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageBundle"/></include> 提供，例如：

```xml
<extensions defaultExtensionNs="com.intellij">
  <languageBundle locale="zh-CN"/>
</extensions>
```

`locale` 属性在两个层级上定义翻译语言：
- 区域层级，例如：`zh-CN` – 简体中文，`zh-TW` – 台湾中文
- 语言层级，例如：`ja` – 日语

> 请注意 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageBundle"/></include> 为内部使用，仅由 JetBrains 使用。
>
{style="warning"}

### 语言选择 {id="language-selection"}

<tabs>
<tab title="2024.2+">

在 2024.2 及更高版本中，语言包已集成到 IDE 分发包中。
选择 IDE 语言，请参阅 [IntelliJ IDEA Web 帮助](https://www.jetbrains.com/help/idea/language-and-region.html#language)。

</tab>
<tab title="2024.2 之前版本">

在 2024.1 及更早版本中，IDE 中没有语言选择器，语言包作为 IDE 的“语言切换器”使用。
安装语言包会将 IDE 语言更改为由 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageBundle"/></include> 定义的语言。
同时只能安装一个语言包，且需要重启才能使翻译生效。

</tab>
</tabs>

### 程序中获取当前区域设置 {id="getting-the-current-locale-programmatically"}

为了获取 IDE 中当前设置的 UI 语言，请使用 [`DynamicBundle.getLocale()`](%gh-ic%/platform/core-api/src/com/intellij/DynamicBundle.java)。

### 语言包翻译结构 {id="language-pack-translations-structure"}

请参阅 [已翻译元素](#translated-elements) 列表，了解可翻译的元素。
所有元素必须位于其 JAR 文件原始位置完全相同的路径中。

例如，如果消息包的原始位置是 <path>\$PLUGIN_JAR\$/messages/AbcBundle.properties</path>，则必须位于 <path>\$LANGUAGE_PACK_JAR\$/messages/AbcBundle.properties</path>。

若有疑问，建议检查现有语言包的内容。

## 内置翻译 {id="bundled-translations"}

<primary-label ref="2024.1"/>

IntelliJ 平台部分支持将翻译直接内置在 IDE 或插件中。
请参阅 [已翻译元素](#translated-elements) 列表，了解可翻译的元素。

一个 IDE 模块或插件可以在单个分发中提供多种语言翻译，例如 `zh-CN` 和 `ja`。
运行时将根据 [IDE 语言](#language-selection) 使用适当的本地化文件。

### 内置翻译结构 {id="bundled-translations-structure"}

某种语言的翻译可以按以下两种方式组织。
正确的目录结构/文件名后缀是翻译能够正常工作的唯一要求。
无需执行额外操作，如注册扩展点。

#### 语言目录 {id="language-directory"}

翻译资源存储在专用的目录结构中。

<path>/localization/\$LANGUAGE_CODE\$/\$REGION_CODE\$</path>（`$REGION_CODE$` 级为可选）。

示例：
  - 原始模板描述：

    <path>/fileTemplates/code/JavaDoc Class.java.html</path>
  - 翻译后的模板描述：<path></path>

    <path>/localization/zh/CN/fileTemplates/code/JavaDoc Class.java.html</path>

#### 文件名中的本地化后缀 {id="localization-suffix-in-filename"}

翻译资源存储在具有专用文件名的文件中。

<path>/intentionDescriptions/QuickEditAction/description_\$LANGUAGE_CODE\$_\$REGION_CODE\$.html</path>

示例：
  - 原始模板描述：

    <path>/intentionDescriptions/QuickEditAction/description.html</path>
  - 翻译后的模板描述：<path></path>

    <path>/intentionDescriptions/QuickEditAction/description_zh_CN.html</path>

## 翻译元素 {id="translated-elements"}

下表列出了可能的翻译元素及其在语言包和 IDE/插件中的支持情况。

| 元素                                                                                                                                                                     | 语言包 | 内置翻译                                                                     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------|
| [消息包](internationalization.md#message-bundles)<p>（<path>*.properties</path> 文件）</p>                                                                          | 是           | 自 2024.1<p>_使用 [`DynamicBundle`](internationalization.md#message-bundle-class)_</p> |
| [检查描述](code_inspections.md#inspection-description)<p>（<path>*.html</path> 文件在 <path>/inspectionDescriptions</path> 目录中）</p>                   | 是           | 自 2024.1                                                                             |
| [意图操作描述](code_intentions.md#about-intention-actions)<p>（<path>*.html</path> 文件在 <path>/intentionDescriptions</path> 目录中）</p>                     | 是           | 自 2024.1                                                                             |
| [文件模板描述](providing_file_templates.md#creating-file-template-description)<p>（<path>*.html</path> 文件在 <path>/fileTemplates</path> 目录中）</p> | 是           | 自 2024.2                                                                             |
| [后缀模板描述](postfix_templates.md#postfix-template-description)<p>（<path>*.xml</path> 文件在 <path>/postfixTemplates</path> 目录中）</p>              | 是           | 自 2024.2                                                                             |
| 今日提示 <p>（<path>*.html</path> 个文件在 <path>tips</path> 目录中）</p>                                                                                            | 是           | 自 2024.2                                                                             |

请参阅 [IntelliJ 平台 UI 设计指南 | 文本](capitalization.md) 部分，了解编写 UI 文本的良好实践。

## 翻译查找顺序 {id="translation-lookup-order"}

翻译可以在三个不同层级上提供：
- 区域特定翻译
- 语言特定翻译
- 默认翻译（英文）

此外，翻译可以被 [按目录组织或使用文件后缀命名](#bundled-translations-structure)，且同一翻译可由 [语言包](#language-packs) 或 [IDE/插件](#bundled-translations) 提供。

所有这些条件共同决定了运行时单个翻译如何被解析。
查找顺序如下：

1. 来自语言包的翻译文件。
2. 区域级别（例如，`zh_CN`，`zh_TW`）本地化文件：
    1. 位于 IDE 或插件的 <path>localization</path> 目录中
    2. 通过文件后缀在 IDE 或插件中提供

    {type="alpha-lower"}
3. 语言级别（例如，`zh`）本地化文件：
    1. 位于 IDE 或插件的 <path>localization</path> 目录中
    2. 通过文件后缀在 IDE 或插件中提供

   {type="alpha-lower"}
4. 默认文件（无后缀）在 IDE 或插件中（原始英文消息）。

   {type="alpha-lower"}

### 示例 {id="example"}

假设当前 IDE 的语言设置为简体中文（`zh_CN`）。
为了找到该语言的示例 <path>messages/MyBundle.properties</path> 消息包，将按以下顺序搜索位置：
1. <path>messages/MyBundle.properties</path>（在所选语言包插件中）
2. <path>localization/zh/CN/messages/MyBundle.properties</path>（区域级别）
3. <path>messages/MyBundle_zh_CN.properties</path>（区域级别）
4. <path>localization/zh/messages/MyBundle.properties</path>（语言级别）
5. <path>messages/MyBundle_zh.properties</path>（语言级别）
6. <path>messages/MyBundle.properties</path>（默认）

<include from="snippets.topic" element-id="missingContent"/>
