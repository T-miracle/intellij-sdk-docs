<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 测试概述

<link-summary>插件测试简介。</link-summary>

IntelliJ 平台代码库中的大多数测试都是 *模型级功能测试*。
这意味着以下内容：

* 测试在无头环境中运行，大多数组件使用真实生产实现，除了许多 UI 组件。
* 测试通常测试功能整体，而不是其实现中的个别函数。
* 测试不涉及 Swing UI，而是直接与底层模型交互（另请参阅 [](#integration-and-ui-tests)）。
* 大多数测试以源文件或一组源文件作为 [输入数据](test_project_and_testdata_directories.md)，执行某个功能，并将输出与预期结果进行比较。
  结果可以指定为另一组源文件，[特殊标记](testing_highlighting.md) 在输入文件中，或直接在测试代码中指定。

该测试方法最重要的优势在于，测试非常稳定，一旦编写完成，几乎不需要维护，无论底层实现如何重构或重写。

在一个生命周期超过20年的产品中，历经多次内部重构，我们发现这一优势远远超过了较慢的测试执行速度以及与孤立单元测试相比更困难的故障调试问题。

### 模拟（Mocks） {id="mocks"}

该测试方法的另一个后果是，没有推荐的模拟方法。
IntelliJ 平台代码库中有一些测试使用了 JMock。
然而，通常很难模拟插件类需要与 IntelliJ 平台组件进行的所有交互。
请使用真实组件进行测试。
参阅 [](testing_faq.md#how-to-replace-a-componentservice-in-tests) 和 [](testing_faq.md#how-to-replace-extension-points-in-tests)。

### 集成测试和 UI 测试 {id="integration-and-ui-tests"}

<video src="https://www.youtube.com/watch?v=UJexzfG01Qo"/>

请参阅 [](integration_tests_intro.md) 教程，该教程指导你完成设置过程并编写第一个测试。
有关一个完整的插件 UI 测试示例，该示例会安装构建的分发包并验证工具窗口交互，请参阅 [插件 UI 测试示例](integration_tests_ui.md#plugin-ui-test-example)。

## 主题 {id="topics"}

<snippet id="testSamples">

> 请参阅 [本步骤指南](writing_tests_for_plugins.md)，了解如何编写和运行针对自定义语言插件的自动化测试。
>
> 同时，代码示例
> [比较字符串引用检查](%gh-sdk-samples-master%/comparing_string_references_inspection)
> 和 [条件运算符意图操作](%gh-sdk-samples-master%/conditional_operator_intention) 展示了如何使用测试。
>
{style="note" title="测试教程和代码示例"}

</snippet>

* [](tests_and_fixtures.md)
* [](light_and_heavy_tests.md)
* [](test_project_and_testdata_directories.md)
* [](writing_tests.md)
* [](testing_highlighting.md)
* [](testing_faq.md)

<include from="snippets.topic" element-id="missingContent"/>
