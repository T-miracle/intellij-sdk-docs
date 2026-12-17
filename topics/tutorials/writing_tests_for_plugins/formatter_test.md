<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 5. 格式化测试

<link-summary>实现并运行格式化器测试，该格式化器是自定义语言支持教程的一部分。</link-summary>

<tldr>

**测试功能**：[](formatter.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

参阅 [`FormatterTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/psi/formatter/FormatterTestCase.java) 作为便捷的基类。

## 定义测试数据 {id="define-test-data"}
在 <path>testData</path> 目录中创建 <path>FormatterTestData.simple</path> 文件。

```properties
```
{src="simple_language_plugin/src/test/testData/FormatterTestData.simple"}

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testFormatter()` 方法。
* 再次，该方法通过使用测试文件来配置测试环境。
* 设置了代码风格“Simple 语言”中关于空格和空行的选项。
* 然后根据这些设置对文件进行格式化。
* 将格式化后的文件与基准文件 <path>DefaultTestData.simple</path> 中的预期结果进行比较。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testFormatter"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
