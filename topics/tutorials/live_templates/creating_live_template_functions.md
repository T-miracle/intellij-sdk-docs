<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 为实时模板创建新函数

<link-summary>为实时模板添加新函数。</link-summary>

[预定义函数](https://www.jetbrains.com/help/idea/template-variables.html#predefined_functions) 是创建 [参数化模板和包围模板](https://www.jetbrains.com/help/idea/using-live-templates.html#live_templates_types) 的构建模块。
然而，有时预定义函数并不足够。

本教程说明了如何为 IntelliJ 平台插件添加自定义函数，并使其可用于实时模板。
以一个示例，创建一个将选中文本转换为标题格式的函数。
请参阅 SDK 示例代码 [`live_templates`](%gh-sdk-samples-master%/live_templates)。

## 实现一个新函数 {id="implementing-a-new-function"}

在底层，实时模板中的预定义函数被称为 _宏_。
在 `TitleCaseMacro` 中实现了一个用于实时模板的自定义函数，该函数扩展了 [`MacroBase`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/macro/MacroBase.java)。
三个 `TitleCaseMacro` 方法特别值得关注：
* `TitleCaseMacro()` 构造函数将宏的名称和描述传递给父类构造函数。
* `isAcceptableInContext()` 方法测试宏是否在当前上下文中可用。
  该测试依赖于 [`MarkdownContext`](providing_live_templates.md#implement-templatecontexttype) 在 `live_templates` 插件中之前定义的内容。
* `calculateResult()` 方法在使用 titleCase 函数于实时模板时被调用。
  需要大写的文本从实时模板中获取，并转换为标题格式。

```java
```
{src="live_templates/src/main/java/org/intellij/sdk/liveTemplates/TitleCaseMacro.java" include-symbol="TitleCaseMacro"}

## 添加实时模板 {id="adding-a-live-template"}

使用之前讨论的 [模板创建](providing_live_templates.md#template-creation) 和 [导出实时模板](providing_live_templates.md#export-the-live-template) 的步骤，为插件的 [Markdown.xml](%gh-sdk-samples-master%/live_templates/src/main/resources/liveTemplates) 文件添加一个实时模板。
下面列出了使用新 `titleCase` 函数的一个示例实时模板的 XML 表示。

只有一个变量，`TITLE`。
`TITLE` 的表达式评估为插件提供的 `titleCase` 函数。
`titleCase` 函数的参数是 `SELECTION`，这告诉 IntelliJ 平台对当前选择内容进行操作。

```xml
<template
    name="mc"
    value="$TITLE$"
    description="SDK: Convert to title case"
    toReformat="true"
    toShortenFQNames="false">
  <variable
      name="TITLE"
      expression="titleCase(SELECTION)"
      defaultValue="the quick brown fox"
      alwaysStopAt="true"/>
  <context>
    <option name="MARKDOWN" value="true"/>
  </context>
</template>
```

## 注册扩展点 {id="register-extension-point"}

使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.liveTemplateMacro"/></include>，将实现注册到 IntelliJ 平台。

```xml
<extensions defaultExtensionNs="com.intellij">
  <liveTemplateMacro
      implementation="org.intellij.sdk.liveTemplates.TitleCaseMacro"/>
</extensions>
```

## 检查插件 {id="check-plugin"}

现在验证插件是否正常工作。
* 在开发实例中运行插件。
* 创建一个新文件 `testing.md`，并输入若干小写字母组成的单词。
* 选中文本，输入 invoke <ui-path>Code | Surround With...</ui-path> 以打开 <control>Surround With</control> 弹出窗口。
  确认 <control>SDK: Convert to title case</control> 在弹出窗口中可用，并选择它。
* 选中的文本将变为每个单词首字母大写。
