<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 2. 语言和文件类型

<link-summary>Simple 语言和文件类型的示例实现。</link-summary>

<tldr>

**引用**: [](registering_file_type.md)

**代码**：[`SimpleLanguage`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguage.java)，
[`SimpleIcons`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleIcons.java),
[`SimpleFileType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFileType.java)

</tldr>

<snippet id="custom_language_tutorial_header">

> 本页面是多步 [](custom_language_support_tutorial.md) 的一部分。
> 所有先前步骤必须按顺序执行，代码才能正常工作。

</snippet>

IntelliJ 平台通过检查文件的名称来确定文件类型。
每种语言都有 [语言](%gh-ic%/platform/core-api/src/com/intellij/lang/Language.java) 和 [LanguageFileType](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/LanguageFileType.java) 对象来定义该语言。
在插件配置文件中注册 `LanguageFileType` 至 IntelliJ 平台。

## 定义语言 {id="define-the-language"}

本教程中实现的语言名为 "Simple" —— 注意名称的大小写。
[`SimpleLanguage`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguage.java) 在 `org.intellij.sdk.language` 包的 `simple_language_plugin` 代码示例中被定义：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguage.java" include-symbol="SimpleLanguage"}

## 定义一个图标 {id="define-an-icon"}

Simple 语言的 [图标](%gh-sdk-samples-master%/simple_language_plugin/src/main/resources/icons/jar-gray.png) 由以下方式定义
[`SimpleIcons`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleIcons.java).
请参阅 [](icons.md) 以了解如何定义和使用图标。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleIcons.java" include-symbol="SimpleIcons"}

## 定义一个文件类型 {id="define-a-file-type"}

[`SimpleFileType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFileType.java) 通过继承 [`LanguageFileType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/LanguageFileType.java) 来定义：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFileType.java" include-symbol="SimpleFileType"}

## 注册文件类型 {id="register-the-file-type"}

Simple 语言的文件类型通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileType"/></include> 在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册，并使用 <path>*.simple</path> 扩展点进行注册：

```xml
<extensions defaultExtensionNs="com.intellij">
  <fileType
      name="Simple File"
      implementationClass="org.intellij.sdk.language.SimpleFileType"
      fieldName="INSTANCE"
      language="Simple"
      extensions="simple"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

创建一个扩展名为 <path>.simple</path> 的空文件，IntelliJ IDEA 会自动将其与 Simple 语言关联。
注意在 <control>Project</control> 工具窗口中 <path>test.simple</path> 文件旁边出现的 Simple 语言文件图标，以及文件编辑器标签页。

![文件类型工厂](file_type_factory.png){width="800"}
