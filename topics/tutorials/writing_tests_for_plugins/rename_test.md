<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 6. 重命名测试

<link-summary>实现并运行重命名功能的测试，该功能是自定义语言支持教程的一部分。</link-summary>

<tldr>

**测试功能**：[](reference_contributor.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义输入测试数据 {id="define-input-test-data"}
在 <path>testData</path> 目录中创建 <path>RenameTestData.simple</path> 属性文件。

```properties
```
{src="simple_language_plugin/src/test/testData/RenameTestData.simple"}

在 <path>testData</path> 目录中创建文件 <path>RenameTestData.java</path>。
该文件包含一个嵌入在 Java 中的 Simple 语言引用，其中 [光标位置](test_project_and_testdata_directories.md#special-markup) 位于 Simple 语言键之后。

```java
```
{src="simple_language_plugin/src/test/testData/RenameTestData.java"}

## 创建输出测试数据 {id="create-output-test-data"}
在 <path>testData</path> 目录中创建 <path>RenameTestDataAfter.simple</path> 文件。
该文件包含测试的预期结果。
注意 <path>RenameTestData.simple</path> 中的 `website =` 应被测试重命名为 `websiteUrl =`。

```properties
```
{src="simple_language_plugin/src/test/testData/RenameTestDataAfter.simple"}

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testRename()` 方法。
* 再次，该方法通过使用测试文件来配置测试环境。
* 测试夹具 然后将光标位置处的 Simple 语言元素重命名为 <path>RenameTestData.java</path>。
* 然后它会比较输入和输出文件，忽略空白字符。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testRename"}


## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
