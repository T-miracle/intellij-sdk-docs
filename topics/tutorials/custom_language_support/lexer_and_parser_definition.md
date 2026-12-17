<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 4. 词法分析器与解析器定义

<link-summary>Simple 语言词法分析器和语法分析器的示例实现。</link-summary>

<tldr>

**引用**: [](implementing_lexer.md)

**代码**：[`Simple.flex`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/Simple.flex)，
[`SimpleLexerAdapter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLexerAdapter.java),
[`SimpleFile`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleFile.java),
[`SimpleTokenSets`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenSets.java),
[`SimpleParserDefinition`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleParserDefinition.java)

**测试**：[](parsing_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

词法分析器定义了文件内容如何被分解为标记（tokens），这是支持自定义语言功能的基础。
创建词法分析器最简单的方法是使用 [JFlex](https://jflex.de/)。

## 定义一个词法分析器 {id="define-a-lexer"}

在包 `org.intellij.sdk.language` 中定义一个 [`Simple.flex`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/Simple.flex) 文件，用于 Simple 语言词法分析器的规则。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/Simple.flex"}

## 生成词法分析器类 {id="generate-a-lexer-class"}

现在通过 <ui-path>Run JFlex Generator</ui-path> 从 <path>Simple.flex</path> 文件的右键菜单生成词法分析器类。

> 中国用户请参阅 [重要配置](https://github.com/JetBrains/Grammar-Kit/issues/300#issuecomment-1476498645)。

语法套件插件使用 JFlex 进行词法分析器生成。
首次运行时，JFlex 会提示选择下载 JFlex 库和骨架文件的目标文件夹。
选择项目根目录，例如 <path>code_samples/simple_language_plugin</path>。

之后，IDE 会在 <path>gen</path> 目录下生成词法分析器，例如在 <path>simple_language_plugin/src/main/gen/org/intellij/sdk/language/SimpleLexer</path> 中。

> [](tools_gradle_grammar_kit_plugin.md) 也可以作为替代方案使用。
>

## 定义一个词法分析器适配器 {id="define-a-lexer-adapter"}

JFlex 词法分析器需要适应 IntelliJ 平台词法分析器 API。
通过继承 [`FlexAdapter`](%gh-ic%/platform/core-impl/src/com/intellij/lexer/FlexAdapter.java) 来实现 [`SimpleLexerAdapter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLexerAdapter.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLexerAdapter.java" include-symbol="SimpleLexerAdapter"}

## 定义一个根文件 {id="define-a-root-file"}

[`SimpleFile`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleFile.java) 的实现是 [tree of `PsiElements`](implementing_parser_and_psi.md) 在 Simple 语言文件中的顶层节点。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleFile.java" include-symbol="SimpleFile"}

## 定义标记集 {id="define-token-sets"}

在 [`SimpleTokenSets`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenSets.java) 中定义来自 `SimpleTypes` 的所有相关标记类型集合。

```java

```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenSets.java" include-symbol="SimpleTokenSets"}

## 定义一个解析器 {id="define-a-parser"}

Simple 语言解析器通过继承 [`ParserDefinition`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 在 [`SimpleParserDefinition`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleParserDefinition.java) 中定义。
为了避免在初始化扩展点实现时出现不必要的类加载，所有 `TokenSet` 的返回值都应使用专用 `$Language$TokenSets` 类中的常量。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleParserDefinition.java" include-symbol="SimpleParserDefinition"}

## 注册解析器定义 {id="register-the-parser-definition"}

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中注册解析器定义，使其对 IntelliJ 平台可见。
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.parserDefinition"/></include> 进行注册。
例如，请参阅 <path>simple_language_plugin/src/main/resources/META-INF/plugin.xml</path>。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.parserDefinition
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleParserDefinition"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

创建一个 <path>test.simple</path> 文件，内容如下：

```properties
# You are reading the ".properties" entry.
! The exclamation mark can also mark text as comments.
website = https://en.wikipedia.org/
language = English
# The backslash below tells the application to continue reading
# the value onto the next line.
message = Welcome to \
          Wikipedia!
# Add spaces to the key
key\ with\ spaces = This is the value that could be looked up with the key "key with spaces".
# Unicode
tab : \u0009
```

使用 [PsiViewer 插件或内置的 PSI 查看器](explore_api.md#internalMode) 并检查解析器如何将文件内容分解为标记（tokens），
并且解析器如何将这些标记转换为 PSI 元素。

![PSI 元素](psi_elements.png)
