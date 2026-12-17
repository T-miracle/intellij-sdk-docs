<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 10. 引用测试

<link-summary>实现并运行用于解析元素的测试，该元素是自定义语言支持教程的一部分。</link-summary>

<tldr>

**测试功能**：[](reference_contributor.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义测试数据 {id="define-test-data"}
该测试复用 Simple Language 文件 <path>DefaultTestData.simple</path>。

在 <path>testData</path> 目录中创建测试文件 <path>ReferenceTestData.java</path>。
该文件包含一个 Simple Language 前缀和键，光标位于键之后。

```java
```
{src="simple_language_plugin/src/test/testData/ReferenceTestData.java"}

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testReference()` 方法。
该测试由测试文件配置。
测试夹具 获取光标位置处的 `PsiReference`，并断言解析出的 `SimpleProperty.value()` 与该键的已知值相匹配。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testReference"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
