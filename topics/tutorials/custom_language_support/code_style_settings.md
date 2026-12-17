<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 17. 代码样式设置

<link-summary>代码风格设置的示例实现，允许配置 Simple 语言格式化器。</link-summary>

<tldr>

**引用**: [](code_formatting.md#code-style-settings)

**代码**：[`SimpleCodeStyleSettings`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettings.java)，
[`SimpleCodeStyleSettingsProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettingsProvider.java),
[`SimpleLanguageCodeStyleSettingsProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguageCodeStyleSettingsProvider.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

代码风格设置可定义格式化选项。
代码风格设置提供者创建设置实例，并在设置中创建选项页面。
本示例创建一个设置页面，使用默认语言代码风格设置，并通过语言代码风格设置提供者进行定制。

## 定义代码风格设置 {id="define-code-style-settings"}

定义 [`SimpleCodeStyleSettings`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettings.java)
通过继承 [`CustomCodeStyleSettings`](%gh-ic%/platform/code-style-api/src/com/intellij/psi/codeStyle/CustomCodeStyleSettings.java) 实现 Simple 语言。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettings.java" include-symbol="SimpleCodeStyleSettings"}

## 定义代码风格设置提供者 {id="define-code-style-settings-provider"}

代码风格设置提供者为 IntelliJ 平台提供一种标准方式来实例化 `CustomCodeStyleSettings` 用于 Simple 语言。

定义 [`SimpleCodeStyleSettingsProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettingsProvider.java)
通过继承 [`CodeStyleSettingsProvider`](%gh-ic%/platform/lang-api/src/com/intellij/psi/codeStyle/CodeStyleSettingsProvider.java) 实现 Simple 语言。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCodeStyleSettingsProvider.java" include-symbol="SimpleCodeStyleSettingsProvider"}

## 注册代码风格设置提供者 {id="register-the-code-style-settings-provider"}

`SimpleCodeStyleSettingsProvider` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.codeStyleSettingsProvider"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <codeStyleSettingsProvider
      implementation="org.intellij.sdk.language.SimpleCodeStyleSettingsProvider"/>
</extensions>
```

## 定义语言代码风格设置提供者 {id="define-the-language-code-style-settings-provider"}

为 Simple Language 定义 [`SimpleLanguageCodeStyleSettingsProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguageCodeStyleSettingsProvider.java)，使其继承 [`LanguageCodeStyleSettingsProvider`](%gh-ic%/platform/lang-api/src/com/intellij/psi/codeStyle/LanguageCodeStyleSettingsProvider.java)。后者为特定语言提供通用代码样式设置。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLanguageCodeStyleSettingsProvider.java" include-symbol="SimpleLanguageCodeStyleSettingsProvider"}

## 注册语言代码风格设置提供者 {id="register-the-language-code-style-settings-provider"}

``SimpleLanguageCodeStyleSettingsProvider` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.langCodeStyleSettingsProvider"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <langCodeStyleSettingsProvider
      implementation="org.intellij.sdk.language.SimpleLanguageCodeStyleSettingsProvider"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

在 IDE 开发实例中，打开 Simple 语言代码格式化页面：<ui-path>Settings | Editor | Code Style | Simple</ui-path>。

![代码样式设置](code_style_settings.png)
