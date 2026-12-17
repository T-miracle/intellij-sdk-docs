<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 提供实时模板

<link-summary>添加自定义实时模板。</link-summary>

本教程说明如何为 IntelliJ 平台插件添加默认的自定义实时模板，并根据周围代码和文件类型为这些模板指定有效的上下文。
此外，教程还讨论了如何导出现有的实时模板，并将其打包到插件中。
任何可以创建和导出的实时模板，都可以通过遵循模板创建、导出和扩展点注册流程添加到插件中。

本教程使用 SDK 代码示例 [`live_templates`](%gh-sdk-samples-master%/live_templates)。

## 模板创建 {id="template-creation"}

在基于 IntelliJ 平台的 IDE 中，从 [创建一个新的实时模板](https://www.jetbrains.com/idea/help/creating-and-editing-live-templates.html) 开始：
* 添加一个名为 "Markdown" 的新模板组，并在此组下创建一个新的实时模板。
* 将模板缩写设为“**{**”。
* 为模板分配描述 "**SDK: 新的链接引用**"。
* 将以下代码片段粘贴到 <control>Template text</control> 字段中：

```text
[$TEXT$]($LINK$)$END$
```

变量 `$TEXT$` 和 `$LINK$` 可以在 <control>Edit variables</control> 对话框中进一步配置，以重新排序其优先级，并在适当时间绑定到触发自动补全的函数。
在 <control>Edit variables</control> 对话框中，使用下拉框将 <control>Expression</control> 的 `LINK` 设置为 `complete()`。

开发者在实现插件中的任何自定义功能之前，应熟悉许多 [预定义函数](https://www.jetbrains.com/help/idea/template-variables.html#predefined_functions)。

> 考虑在当前编辑器和 Markdown 文件中迭代测试实时模板，以减少后续调试工作。
>

## 导出实时模板 {id="export-the-live-template"}

一旦实时模板生成了预期结果，[导出实时模板](https://www.jetbrains.com/help/idea/sharing-live-templates.html)。
导出生成一个名为 <path>Markdown.xml</path> 的文件，其内容如下：

> 请参阅 [](live_templates_configuration_file.md) 以了解模板 XML 文件结构和元素的详细说明。
>
{style="note"}

```xml
<templateSet group="Markdown">
  <template
      name="{"
      value="[$TEXT$]($LINK$)$END$"
      description="SDK: New link reference"
      toReformat="false"
      toShortenFQNames="false">
    <variable
        name="TEXT"
        expression=""
        defaultValue=""
        alwaysStopAt="true"/>
    <variable
        name="LINK"
        expression="complete()"
        defaultValue=""
        alwaysStopAt="true"/>
  </template>
</templateSet>
```

> 为了 [定位](providing_translations.md) 描述，不再使用 `description` 属性，
> 而是使用 `key` 和 `resource-bundle` 属性，指向 [消息包](internationalization.md#message-bundles) 中的一个键。
> 自 2024.2 版本起，已提供一个提取本地化键的快速修复功能。

将此文件复制到 [插件的资源文件夹](%gh-sdk-samples-master%/live_templates/src/main/resources/liveTemplates) 中。

## 实现 `TemplateContextType` {id="implement-templatecontexttype"}

一个 [`TemplateContextType`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/template/TemplateContextType.java) 告诉 IntelliJ 平台实时模板适用于哪些场景：Markdown 文件。
每个上下文都必须为其定义唯一的 `TemplateContextType`，平台内置了多种上下文类型。
`MarkdownContext` 为 Markdown 文件定义了该上下文。
最终，文件的扩展名决定了适用的 Markdown 上下文。

```java
```
{src="live_templates/src/main/java/org/intellij/sdk/liveTemplates/MarkdownContext.java" include-symbol="MarkdownContext"}

> 在定义了 `MarkdownContext` 之后，请确保将新的上下文类型添加到之前创建的实时模板设置文件中。
>
{style="note"}

在 `<template>...</template>` 元素内的 <path>Markdown.xml</path> [实时模板定义文件](#export-the-live-template) 中，添加以下上下文元素：

```xml
<template>
  <variable ... />
  <context>
    <option name="MARKDOWN" value="true"/>
  </context>
</template>
```

并非总是需要定义自定义 `TemplateContextType`，因为 IntelliJ 平台中已经存在许多预定义的模板上下文。
如果插件扩展了现有领域的语言支持，请考虑复用众多已存在的、继承自 `TemplateContextType` 的模板上下文类型。

## 完成实时模板实现 {id="completing-the-live-template-implementation"}

根据 IntelliJ 平台的版本，完成功能实现的步骤可能有所不同。

<tabs>

<tab title="2022.3+">

使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.defaultLiveTemplates"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.liveTemplateContext"/></include>，将实现注册到 IntelliJ 平台。
<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.defaultLiveTemplates"/></include> 的 `file` 属性指定 <path>src/main/resources</path> 文件夹下的 `path/filename`。

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.liveTemplateContext"/></include> 中指定必填的 `contextId` 属性，无须再使用 [`TemplateContextType`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/template/TemplateContextType.java) 构造函数（现有声明仍然有效）。

```xml
<extensions defaultExtensionNs="com.intellij">
  <defaultLiveTemplates file="/liveTemplates/Markdown.xml"/>
  <liveTemplateContext
          contextId="MARKDOWN"
          implementation="org.intellij.sdk.liveTemplates.MarkdownContext"/>
</extensions>
```

</tab>

<tab title="早期版本">

使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.defaultLiveTemplates"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.liveTemplateContext"/></include>，将实现注册到 IntelliJ 平台。
`file` 属性在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.defaultLiveTemplates"/></include> 中指定了 `path/filename`，位于 <path>src/main/resources</path> 文件夹下。

```xml
<extensions defaultExtensionNs="com.intellij">
  <defaultLiveTemplates file="/liveTemplates/Markdown.xml"/>
  <liveTemplateContext
      implementation="org.intellij.sdk.liveTemplates.MarkdownContext"/>
</extensions>
```

</tab>

</tabs>

## 检查插件 {id="check-plugin"}

现在验证插件是否正常工作。
在开发实例中运行插件，并验证在 <ui-path>Settings | Live Templates | Markdown | \{ (SDK: New link reference)</ui-path> 下出现新的条目。

最后，创建一个新文件 <path>test.md</path>，并通过输入一个 <shortcut>{</shortcut> 字符然后按 <shortcut>Tab</shortcut> 来确认实时模板正常工作。
