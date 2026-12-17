<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 16. 格式化器

<link-summary>Simple 语言格式化器的示例实现。</link-summary>

<tldr>

**引用**: [](code_formatting.md)

**代码**：[`SimpleBlock`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleBlock.java)，
[`SimpleFormattingModelBuilder`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFormattingModelBuilder.java)

**测试**：[](formatter_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

IntelliJ 平台包含一个强大的框架，用于为自定义语言实现格式化。
格式化器可根据代码风格设置自动重新格式化代码。
格式化器控制空格、缩进、换行和对齐。

## 定义一个块 {id="define-a-block"}

格式化模型将文件的格式化结构表示为 [`Block`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Block.java) 对象的树，带有相关的缩进、换行、对齐和间距设置。
目标是使每个 PSI 元素都包含这样的块。
由于每个块会构建其子块，因此它可以生成额外的块或跳过任何 PSI 元素。
基于 [`AbstractBlock`](%gh-ic%/platform/code-style-impl/src/com/intellij/psi/formatter/common/AbstractBlock.java) 定义 [`SimpleBlock`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleBlock.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleBlock.java" include-symbol="SimpleBlock"}

## 定义一个格式化模型构建器 {id="define-a-formatting-model-builder"}

定义一个格式化器，该格式化器会移除除属性分隔符周围单个空格外的所有多余空格：

<compare type="top-bottom">

```properties
foo  =    bar
```

```properties
foo = bar
```
</compare>

通过实现 [`FormattingModelBuilder`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/FormattingModelBuilder.java) 来创建 [`SimpleFormattingModelBuilder`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFormattingModelBuilder.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFormattingModelBuilder.java" include-symbol="SimpleFormattingModelBuilder"}

## 注册格式化器 {id="register-the-formatter"}

``SimpleFormattingModelBuilder` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.formatter"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.formatter
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleFormattingModelBuilder"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

在 IDE 开发实例中打开示例 Simple 语言 [属性文件](lexer_and_parser_definition.md#run-the-project)。
在 `language` 和 `English` 之间的 `=` 分隔符周围添加一些额外的空格。
通过调用 <ui-path>Code | Reformat File...</ui-path> 对话框并选择 <control>Run</control> 来重新格式化代码。

![格式化器](formatter.png)
