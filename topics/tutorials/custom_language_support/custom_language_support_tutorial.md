<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 自定义语言支持教程

<link-summary>创建类似 .properties 的自定义语言的教程。</link-summary>

本教程为 [.properties](https://en.wikipedia.org/wiki/.properties) 语言及其在 Java 代码中的使用添加支持。

> IntelliJ 平台对自定义语言的支持在 [自定义语言支持](custom_language_support.md) 部分中有更深入的讨论。
> 本教程每页顶部的 **参考资料** 部分都提供了相关章节的链接。
>
> **代码** 部分列出本页新增或修改的所有相关代码的链接。
>
> 配套的 [](writing_tests_for_plugins.md) 教程介绍如何测试这些功能。请在 **测试** 部分查看对应章节。
>
{title="如何阅读本教程"}

> 本教程中使用的完整且可运行的示例插件是 [`simple_language_plugin`](%gh-sdk-samples-master%/simple_language_plugin) 代码示例。
>
> 请参阅 [](code_samples.md) 了解如何构建和运行它。
>
{title="获取示例代码" style="note"}

这是一个逐步教程，必须按顺序完成每一步：

* [](prerequisites.md)
* [](folding_builder.md)
* [](language_and_filetype.md)
* [](go_to_symbol_contributor.md)
* [](grammar_and_parser.md)
* [](structure_view_factory.md)
* [](lexer_and_parser_definition.md)
* [](structure_aware_navbar.md)
* [](syntax_highlighter_and_color_settings_page.md)
* [](formatter.md)
* [](psi_helper_and_utilities.md)
* [](code_style_settings.md)
* [](annotator.md)
* [](commenter.md)
* [](line_marker_provider.md)
* [](quick_fix.md)
* [](completion_contributor.md)
* [](documentation_provider.md)
* [](reference_contributor.md)
* [](spell_checking_strategy.md)
* [](find_usages_provider.md)
* {columns="2"}

<include from="snippets.topic" element-id="missingContent"/>

<seealso style="cards">
    <category ref="related">
        <a href="custom_language_support.md"/>
        <a href="writing_tests_for_plugins.md"/>
    </category>
</seealso>
