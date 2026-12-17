<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 9. 注释器测试

<link-summary>实现并运行评论器测试，该评论器作为自定义语言支持教程的一部分实现。</link-summary>

<tldr>

**测试功能**：[](commenter.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testCommenter()` 方法。
该测试构建一个包含单行的 Simple 语言属性文件，虚拟光标定位在该行的开头。
测试调用评论器在光标位置插入注释字符，然后验证结果。
再次调用行注释操作以移除注释字符，并验证结果。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testCommenter"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
