<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 5. 语法高亮和颜色设置页面

<link-summary>一个用于编辑 Simple 语言语法元素颜色的语法高亮和颜色设置页面的示例实现。</link-summary>

<tldr>

**引用**: [](syntax_highlighting_and_error_highlighting.md)

**代码**：[`SimpleSyntaxHighlighter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighter.java)，
[`SimpleSyntaxHighlighterFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighterFactory.java),
[`SimpleColorSettingsPage`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleColorSettingsPage.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

第一层语法高亮基于词法分析器输出，由 `SyntaxHighlighter` 提供。
插件也可以基于 `ColorSettingPage` 定义颜色设置，使用户能够配置高亮颜色。

## 定义一个语法高亮器 {id="define-a-syntax-highlighter"}

[`SimpleSyntaxHighlighter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighter.java) 扩展了 [`SyntaxHighlighterBase`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/fileTypes/SyntaxHighlighterBase.java)。
如 [颜色方案管理](color_scheme_management.md#text-attribute-key-dependency) 中所建议，Simple 语言的高亮文本属性被指定为对IntelliJ平台标准键之一的依赖。
对于 Simple 语言，仅定义一个方案。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighter.java" include-symbol="SimpleSyntaxHighlighter"}

### 定义一个语法高亮器工厂 {id="define-a-syntax-highlighter-factory"}

工厂为IntelliJ平台提供了一种标准方式，用于实例化 Simple 语言文件的语法高亮器。
这里，[`SimpleSyntaxHighlighterFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighterFactory.java)
继承了 [`SyntaxHighlighterFactory`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/fileTypes/SyntaxHighlighterFactory.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSyntaxHighlighterFactory.java" include-symbol="SimpleSyntaxHighlighterFactory"}

### 注册语法高亮工厂 {id="register-the-syntax-highlighter-factory"}

在插件配置文件中使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.syntaxHighlighterFactory"/></include> 将工厂注册到 IntelliJ 平台。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.syntaxHighlighterFactory
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleSyntaxHighlighterFactory"/>
</extensions>
```

### 使用默认颜色运行项目 {id="run-the-project-with-default-colors"}

在 IDE 开发实例中打开示例 Simple Language [属性文件](lexer_and_parser_definition.md#run-the-project) (`test.simple`)。
Simple Language 关键字、分隔符和值的高亮颜色默认采用 IDE _语言默认设置_ 中的关键词、括号、运算符和字符串设置。

![语法高亮器](syntax_highlighter.png)

## 定义一个颜色设置页面 {id="define-a-color-settings-page"}

颜色设置页面使用户能够自定义 Simple Language 文件中高亮的颜色设置。
[`SimpleColorSettingsPage`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleColorSettingsPage.java)
实现 [`ColorSettingsPage`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/options/colors/ColorSettingsPage.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleColorSettingsPage.java" include-symbol="SimpleColorSettingsPage"}

支持通过 `//`、例如 分隔节点来分组相关属性，例如运算符或括号：

```java
AttributesDescriptor[] DESCRIPTORS = new AttributesDescriptor[] {
    new AttributesDescriptor("Operators//Plus", MySyntaxHighlighter.PLUS),
    new AttributesDescriptor("Operators//Minus", MySyntaxHighlighter.MINUS),
    new AttributesDescriptor("Operators//Advanced//Sigma", MySyntaxHighlighter.SIGMA),
    new AttributesDescriptor("Operators//Advanced//Pi", MySyntaxHighlighter.PI),
    //...
};
```

### 注册颜色设置页面 {id="register-the-color-settings-page"}

使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.colorSettingsPage"/></include> 在插件配置文件中将 Simple 语言颜色设置页面注册到 IntelliJ 平台。

```xml
<extensions defaultExtensionNs="com.intellij">
  <colorSettingsPage
      implementation="org.intellij.sdk.language.SimpleColorSettingsPage"/>
</extensions>
```

> Simple 语言示例插件的目标版本早于 2026.3。
> 目标版本为 2026.3 或更高版本的插件应使用 `com.intellij.colorSettings` 扩展点注册该页面。
> 详情请参阅 [](syntax_highlighting_and_error_highlighting.md#registering-a-color-settings-page)。
>
{style="note"}

### 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

在 IDE 开发实例中，打开 Simple 语言高亮设置页面：<ui-path>Settings | Editor | Color Scheme | Simple</ui-path>。
每个颜色最初继承自一个 <control>Language Defaults</control> 值。

![颜色设置页面](color_settings_page.png)
