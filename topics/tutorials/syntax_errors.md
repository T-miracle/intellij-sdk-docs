<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 语法错误

<link-summary>通过程序方式在编辑器中抑制语法错误。</link-summary>

IntelliJ 平台提供了一种分析 PSI 树并默认突出显示语法错误的机制。

在构建代码的 PSI 树时，一个 [解析器](implementing_parser_and_psi.md) 会根据语言语法尝试消耗标记。
当遇到语法错误，例如意外的标记时，会创建一个 [`PsiErrorElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiErrorElement.java) 并将其添加到 PSI 树中，同时附带适当的错误描述。
在代码分析守护进程中，IDE 会遍历树中的每个 PSI 元素，当遇到 `PsiErrorElement` 时，会收集相关信息，并在编辑器中高亮显示代码。

> 也可以通过 [注解器](syntax_highlighting_and_error_highlighting.md#syntax) 或检查（Inspections）添加额外的高亮显示，参阅 [控制高亮显示](controlling_highlighting.md) 了解如何抑制。

## 控制语法错误高亮 {id="controlling-syntax-errors-highlighting"}

在某些情况下，仅高亮语法错误可能不够充分，甚至没有必要：
- 可以以更易理解的方式向用户展示错误。
- 实际的错误原因位于代码的其他位置，而在查看语法错误时难以直接发现。
- 在给定上下文中，错误可以安全忽略，例如在 Markdown 代码块中注入的不完整代码片段。
- 语法错误并非关键问题，可被视为警告，甚至信息。

IntelliJ 平台允许插件禁用特定语法错误的高亮显示。
这些错误可由额外的 Annotator 或 [代码检查](code_inspections.md) 在需要时处理。

为了控制哪些 `PsiErrorElement` 应被报告，哪些可被忽略，插件必须提供 [`HighlightErrorFilter`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/highlighting/HighlightErrorFilter.java) 的实现。
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.highlightErrorFilter"/></include> 中注册它。
它包含一个单一的抽象方法 `shouldHighlightErrorElement()`，该方法应返回 `false`，如果给定的 `PsiErrorElement` 不应在编辑器中高亮显示。

**示例：**
- [`HtmlClosingTagErrorFilter`](%gh-ic%/xml/xml-analysis-impl/src/com/intellij/codeInsight/highlighting/HtmlClosingTagErrorFilter.java) 忽略 HTML 文件中未匹配的闭合标签
- [`MarkdownCodeFenceErrorHighlightingIntention`](%gh-ic%/plugins/markdown/core/src/org/intellij/plugins/markdown/injection/MarkdownCodeFenceErrorHighlightingIntention.kt) 忽略 Markdown 代码块中注入的全部语法错误

**另请参阅：**
- [控制高亮显示](controlling_highlighting.md)
