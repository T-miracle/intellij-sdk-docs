<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 4. 注解器测试

<link-summary>实现并运行作为“自定义语言支持教程”一部分的注解器测试。</link-summary>

<tldr>

**测试功能**：[](annotator.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

## 定义输入测试数据 {id="define-input-test-data"}
该 <path>DefaultTestData.simple</path> 文件在本测试中被重复使用。

在 <path>testData</path> 目录中创建输入测试文件 <path>AnnotatorTestData.java</path>。
该文件包含嵌入在 Java 代码中的两个 Simple 语言实例。
第一个实例是 `simple:` 前缀后接 Simple 语言关键字 `website` 的合法用法。
第二个实例是合法前缀但非法关键字 `websit`，如测试 `<error>`[高亮显示](testing_highlighting.md) 所示。

```java
public class Test {
  public static void main(String[] args) {
    System.out.println("simple:website");
    System.out.println("simple:<error descr="Unresolved property">websit</error>");
  }
}
```

> 查看如何 [生成高亮显示测试数据](testing_highlighting.md#generating-test-data)。

## 定义测试方法 {id="define-a-test-method"}
向 [之前定义的](completion_test.md#define-a-test) `SimpleCodeInsightTest` 类添加 `testAnnotator()` 方法。
再次，该方法通过使用测试文件来配置测试环境。
然后调用 `checkHighlighting()` 方法以验证弱警告。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleCodeInsightTest.java" include-symbol="testAnnotator"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
