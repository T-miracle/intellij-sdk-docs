<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 7. 折叠测试

<link-summary>实现并运行测试，以验证折叠构建器（作为自定义语言支持教程的一部分）。</link-summary>

<tldr>

**测试功能**：[](folding_builder.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

> 折叠构建器必须实现 [`DumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbAware.java) 才能通过测试。
> 请参阅 [](folding_builder.md#define-a-folding-builder) 以获取更多信息。
>
{style="note"}

## 定义测试数据 {id="define-test-data"}
在 <path>testData</path> 目录中创建文件 <path>FoldingTestData.java</path>。
该 Java 文件包含三种不同代码折叠情况的标记指令。

```java
```
{src="simple_language_plugin/src/test/testData/FoldingTestData.java"}

## 定义一个测试 {id="define-a-test"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testFolding()` 方法。
该测试方法重用 <path>DefaultTestData.simple</path> Simple 文件。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testFolding"}


## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
