<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 代码检查与意图操作

<link-summary>介绍如何分析代码并为发现的问题提供快速修复方案。</link-summary>

<tldr>

**产品帮助**：[代码检查](https://www.jetbrains.com/help/idea/code-inspection.html)，[意图操作](https://www.jetbrains.com/help/idea/intention-actions.html)

**UI 规范**：[](inspections.md)

</tldr>

代码检查会分析代码中可能存在的问题，例如错误、低效代码或代码异味。
代码意图会建议改进和重构，以提升代码的可读性和可维护性。

虽然检查专注于发现问题，但意图操作可提供可选的优化，以改善代码结构。
检查在完整的 PSI 树上运行并报告发现的问题，而意图操作仅在光标所在元素上运行。

## 代码检查 {id="inspections"}

自定义语言的代码检查使用与所有其他代码检查相同的 API，基于 [`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java)。

[`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java) 的功能部分与 [注解器](syntax_highlighting_and_error_highlighting.md#annotator) 的功能重复。

主要区别如下：
- 支持对代码进行批量分析（通过 <ui-path>Code | Inspect Code...</ui-path> 操作）
- 关闭检查的可能性（全局关闭，或在不同层级上抑制检查）
- 可以配置检查选项。

如果不需要上述功能，仅在当前编辑器中运行分析，[注解器](syntax_highlighting_and_error_highlighting.md#annotator) 能提供更好的性能（因为它支持增量分析）以及更灵活的错误高亮。

**示例：**
- [代码检查教程](code_inspections.md)
- 一个 [简单检查](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/codeInspection/TrailingSpacesInPropertyInspection.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)

> 参阅 2024.1 版本中引入的 [高亮运行顺序](syntax_highlighting_and_error_highlighting.md#order-of-running-highlighting) 变更。

### 检查性能 {id="inspections-performance"}
<primary-label ref="2023.3"/>

如果 [自定义语言插件](custom_language_support.md) 提供的检查超过 100 项，可以注册默认的 [`PsiElementVisitor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElementVisitor.java)
为在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.inspection.basicVisitor"/></include> 中的语言优化处理。

## 意图操作 {id="intentions"}

自定义语言的代码意图也使用标准的意图 API。
意图类实现 [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java)
或 [`ModCommandAction`](mod_command.md)，并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.intentionAction"/></include> 注册。

> 使用 [](mod_command.md)API 实现新的意图操作和快速修复，而不是 `IntentionAction` 和 [`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java)。
> 仅在操作需要 UI 或 ModCommandAPI 不支持的修改（例如自定义对话框）时，才使用经典 API。
>
{style="tip"}

**示例：**
- [代码意图教程](code_intentions.md)
- Groovy 的 [简单意图操作](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/intentions/control/SplitIfIntention.java)
- [自定义语言支持教程：快速修复](quick_fix.md)
