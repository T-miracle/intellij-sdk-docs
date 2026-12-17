<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 8. 查找用法测试

<link-summary>实现并运行测试，以验证“查找使用”功能（作为自定义语言支持教程的一部分）。</link-summary>

<tldr>

**测试功能**：[](find_usages_provider.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义测试数据 {id="define-the-test-data"}
在 <path>testData</path> 目录中创建 <path>FindUsagesTestData.simple</path> 文件。

```properties
```
{src="simple_language_plugin/src/test/testData/FindUsagesTestData.simple"}

创建测试文件 <path>FindUsagesTestData.java</path>，其中包含一个嵌入的 Simple 语言前缀和键。

```java
```
{src="simple_language_plugin/src/test/testData/FindUsagesTestData.java"}

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testFindUsages()` 方法。
该测试验证“查找使用”功能能够识别“带空格的键”。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testFindUsages"}


## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
