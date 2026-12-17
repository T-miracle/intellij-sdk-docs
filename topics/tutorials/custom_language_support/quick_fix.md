<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 19. 快速修复

<link-summary>一个示例实现，为 Java 文件中引用的缺失的 Simple 语言属性添加快速修复。</link-summary>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

<tldr>

**引用**: [](code_inspections_and_intentions.md)

**代码**：[`SimpleElementFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementFactory.java)，
[`SimpleCreatePropertyQuickFix`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCreatePropertyQuickFix.java),
[`SimpleAnnotator`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java)

</tldr>

自定义语言的快速修复支持 IntelliJ 平台基于的 IDE 功能 [意图操作](https://www.jetbrains.com/help/idea/intention-actions.html#apply-intention-actions)。
对于 Simple 语言，本教程添加了一个快速修复，帮助从属性的使用中定义未解析的属性。

## 更新元素工厂 {id="update-the-element-factory"}
[`SimpleElementFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementFactory.java) 被更新，新增两个方法以支持用户选择为 Simple 语言快速修复创建新属性。
新的 `createCRLF()` 方法在添加新属性之前，会在 [`test.simple`](lexer_and_parser_definition.md#run-the-project) 文件末尾添加换行符。
`createProperty()` 的新重载为 Simple 语言创建一个新的 `key`-`value` 对。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementFactory.java" include-symbol="SimpleElementFactory"}

## 定义一个意图操作 {id="define-an-intention-action"}
[`SimpleCreatePropertyQuickFix`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCreatePropertyQuickFix.java) 在用户选择的文件中创建一个属性——在这种情况下，是一个包含 `prefix:key` 的Java文件——并在创建后导航到该属性。
在底层，`SimpleCreatePropertyQuickFix` 是一个意图操作（Intention Action）。
有关意图操作的更深入示例，请参阅 [`conditional_operator_intention`](%gh-sdk-samples-master%/conditional_operator_intention)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCreatePropertyQuickFix.java" include-symbol="SimpleCreatePropertyQuickFix"}

## 更新注解器（Annotator） {id="update-the-annotator"}
当创建一个 `badProperty` 注解时，`badProperty.registerFix()` 方法将被调用
调用 [`SimpleAnnotator`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java)。
此方法调用会将 `SimpleCreatePropertyQuickFix` 注册为IntelliJ平台用于纠正问题的意图操作。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java" include-symbol="SimpleAnnotator"}

## 运行项目 {id="run-the-project"}
安装插件 [运行](creating_plugin_project.md#running-the-plugin)。
打开测试 [Java 文件](annotator.md#run-the-project)。

为了测试 `SimpleCreatePropertyQuickFix`，将 `simple:website` 更改为 `simple:website.url`。
`SimpleAnnotator` 将 `website.url` 键高亮显示为无效键，如下所示。
选择“创建属性”。

![快速修复](quick_fix.png){width="800"}

IDE打开 <path>test.simple</path> 文件，并将 `website.url` 作为新键添加。
为新 `website.url` 键添加新值 `jetbrains.com`。

![新属性](new_property.png)

现在切换回Java文件；新键被高亮显示为有效。
