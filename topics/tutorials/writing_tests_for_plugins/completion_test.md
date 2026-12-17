<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 3. 补全测试

<link-summary>实现并运行代码补全测试，该补全功能作为自定义语言支持教程的一部分实现。</link-summary>

<tldr>

**测试功能**：[](reference_contributor.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义测试数据 {id="define-test-data"}
在 <path>testData</path> 目录中创建 <path>DefaultTestData.simple</path> 文件。
该文件包含用于在测试 Java 文件中补全的 Simple 语言属性，该测试 Java 文件将在本节后面的 `Test` 类中定义。

```properties
```
{src="simple_language_plugin/src/test/testData/DefaultTestData.simple"}

在 <path>testData</path> 目录中创建一个测试输入的 Java 文件 <path>CompleteTestData.java</path>。
该文件在 Java 代码中的 `<caret>`[特殊标记](test_project_and_testdata_directories.md#special-markup) 位置包含一个 Simple 语言引用，表示测试中使用的光标位置。

```java
```
{src="simple_language_plugin/src/test/testData/CompleteTestData.java"}

## 定义一个测试 {id="define-a-test"}
继承 [`LightJavaCodeInsightFixtureTestCase`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase.java) 以创建 `SimpleCodeInsightTest`。
重写 `getTestDataPath()`，并返回从该插件模块根目录到 <path>testData</path> 目录的路径。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="getTestDataPath"}


此时，`SimpleCodeInsightTest` 中仅定义了一个测试：`testCompletion()`。
此方法：
* 使用两个输入文件配置测试。
* 调用基本的补全功能。
  在后台，此方法调用会创建一个用于补全嵌入式 Simple 语言引用的可能元素列表。
* 检查返回的查找字符串列表，以确保其与引用提供的补全变体相匹配。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testCompletion"}


IntelliJ 平台 SDK 中存在一系列相关方法，用于测试补全和查找元素，[`CodeInsightTestFixture`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestFixture.java)，在测试补全变体且仅需一个测试数据文件 `CodeInsightTestFixture.testCompletionVariants()` 时使用 例如

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
