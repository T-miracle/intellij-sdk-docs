<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 自定义语言支持

<link-summary>支持自定义语言概览。</link-summary>

IntelliJ 平台是一个强大的平台，可用于构建面向*任何*语言的开发工具。
IntelliJ 平台的大多数 IDE 功能由语言无关部分（由平台提供）和语言特定部分组成。
为新语言支持特定功能只需少量工作：
插件只需实现语言特定部分。

## 参阅 {id="reference"}

本文档介绍了 *语言 API* 的主要概念，并详细说明了开发自定义语言插件通常需要的步骤序列。
关于 *语言 API* 的更多信息，请参阅 *语言 API* 类的 Javadoc 注释，以及 Properties 语言支持源代码，该代码是 [IntelliJ 平台](%gh-ic%/README.md) 源代码的一部分。

## 演示教程 {id="tutorial"}

若需完整示例而非本节提供的详细描述，请参阅如何为 _Simple Language_ 创建自定义语言支持的逐步教程：
[](custom_language_support_tutorial.md).
教程中的对应步骤在本参考文档每页的“**示例**”部分中均有链接。

网络研讨会 [我们如何在 IntelliJ 平台构建 Raku 语言的 IDE——Comma](https://blog.jetbrains.com/platform/2020/01/webinar-recording-how-we-built-comma-the-raku-ide-on-the-intellij-platform/) 也提供了极佳的入门介绍。

<video src="https://www.youtube.com/watch?v=zDP9uUMYrvs" title="我们如何在 IntelliJ 平台构建 Raku 语言的 IDE——Comma"/>

## 主题 {id="topics"}

### 初始设置 {id="initial-setup"}

* [](registering_file_type.md)
* [](implementing_parser_and_psi.md)
* [](implementing_lexer.md)
* [](syntax_highlighting_and_error_highlighting.md)
* {columns="2"}

### 解析与补全 {id="resolving-and-completion"}

* [](references_and_resolve.md)
    * [](symbols.md)
    * [](declarations_and_references.md)
    * [](polysymbols.md)
* [](navigation.md)
* [](code_completion.md)
* {columns="2"}

### 重构 {id="refactoring"}

* [](find_usages.md)
* [](safe_delete_refactoring.md)
* [](rename_refactoring.md)
* {columns="2"}

### 编辑器和 IDE 功能 {id="editor-and-ide-features"}

* [](code_formatting.md)
* [](go_to_class_and_go_to_symbol.md)
* [](code_inspections_and_intentions.md)
* [](documentation.md)
* [](structure_view.md)
* [](parameter_info.md)
* [](navbar.md)
* [](inlay_hints.md)
* 代码层级结构
* [](spell_checking.md)
* [](surround_with.md)
* [](additional_minor_features.md)
* {columns="2"}

请参阅 [](language_server_protocol.md) 了解支持的语言服务器。

<include from="snippets.topic" element-id="missingContent"/>
