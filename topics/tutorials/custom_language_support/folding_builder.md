<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 12. 折叠构建器

<link-summary>允许查看 Java 文件中引用的 Simple 语言属性值的示例实现折叠构建器。</link-summary>

<tldr>

**代码**：[`SimpleFoldingBuilder`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFoldingBuilder.java)

**测试**：[](folding_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

折叠构建器用于识别代码中的折叠区域。
在本教程的这一步中，折叠构建器用于识别折叠区域，并将区域替换为特定文本。
与通常使用折叠构建器折叠类、方法或注释以减少行数的做法不同，该折叠构建器会将 Simple 语言键替换为其对应的值。

## 定义一个折叠构建器 {id="define-a-folding-builder"}

[`SimpleFoldingBuilder`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFoldingBuilder.java) 默认会将属性的引用替换为其值。
首先，继承 [`FoldingBuilderEx`](%gh-ic%/platform/core-api/src/com/intellij/lang/folding/FoldingBuilderEx.java)

注意，`SimpleFoldingBuilder` 被标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)，
这意味着该类在索引处于后台更新时允许在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 中运行。

> 折叠构建器必须实现 [`DumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbAware.java) 才能在本教程中正常工作并通过测试。
>
{style="note"}

`buildFoldRegions()` 方法从 `root` 开始向下遍历 PSI 树，以查找所有包含 [简单前缀](annotator.md#define-an-annotator)`simple:` 的字面量表达式。
该字符串的其余部分预期包含一个 Simple 语言键，因此文本范围被存储为 [`FoldingDescriptor`](%gh-ic%/platform/core-api/src/com/intellij/lang/folding/FoldingDescriptor.java)。

`getPlaceholderText()` 方法获取与提供的（ASTNode）关联的键对应的 Simple 语言值。
IntelliJ 平台使用该值在代码折叠时替换键。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFoldingBuilder.java" include-symbol="SimpleFoldingBuilder"}

## 注册折叠构建器 {id="register-the-folding-builder"}

`SimpleFoldingBuilder` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.foldingBuilder"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.foldingBuilder
      language="JAVA"
      implementationClass="org.intellij.sdk.language.SimpleFoldingBuilder"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

现在当打开一个 Java 文件时，编辑器会显示属性的值而不是键。
这是因为 `SimpleFoldingBuilder.isCollapsedByDefault()` 始终返回 `true`。
尝试使用 <ui-path>Code | Folding | Expand All</ui-path> 显示键而不是值。

![折叠](folding.png)
