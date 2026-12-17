<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 11. 文档测试

<link-summary>作为自定义语言支持教程的一部分，实现并运行文档提供者的测试。</link-summary>

<tldr>

**测试功能**：[](documentation_provider.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testDocumentation()` 方法。
该测试使用 <path>testData</path> 目录下的文件 <path>DocumentationTestData.java</path> 和 <path>DocumentationTestData.simple</path> 来构建一个测试项目。
并在编辑器中打开第一个文件，虚拟光标定位在 Simple 语言属性的使用位置。

使用 `DocumentationManager` 检查是否已找到目标文档元素，
然后获取 Simple 语言的文档提供者，为目标元素生成文档字符串。
最后，将文档字符串与预期输出进行比较。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testDocumentation"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
