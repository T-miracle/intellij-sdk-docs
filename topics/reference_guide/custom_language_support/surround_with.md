<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 环绕代码（Surround With）

<link-summary>使用各种构造方式包围代码片段。</link-summary>

<tldr>

**产品帮助**：[包围代码片段](https://www.jetbrains.com/help/idea/surrounding-blocks-of-code-with-language-constructs.html)

</tldr>

为了支持 _Surround With_ 操作，插件需要注册一个或多个 [`SurroundDescriptor`](%gh-ic%/platform/lang-api/src/com/intellij/lang/surroundWith/SurroundDescriptor.java) 实现
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.surroundDescriptor"/></include> 中。
每个环绕描述符定义了一种可能的代码片段类型，可以被包围——例如，一个环绕描述符可以处理表达式，另一个可以处理语句。
每个环绕描述符本身包含一个 [`Surrounder`](%gh-ic%/platform/lang-api/src/com/intellij/lang/surroundWith/Surrounder.java) 对象数组，定义了可用于包围选定代码片段的特定模板（例如，_以 if 包围_、_以 for 包围_，等等）。

当调用 <ui-path>Code | Surround With...</ui-path> 操作时，IDE 会查询该语言的所有环绕描述符，直到找到一个其 `getElementsToSurround()` 方法返回非空数组的描述符。
然后，它会为该描述符中的每个环绕器调用 [`Surrounder.isApplicable()`](%gh-ic%/platform/lang-api/src/com/intellij/lang/surroundWith/Surrounder.java) 方法，以检查特定模板是否适用于当前上下文。
当用户从弹出菜单中选择特定的环绕器后，会使用 [`Surrounder.surroundElements()`](%gh-ic%/platform/lang-api/src/com/intellij/lang/surroundWith/Surrounder.java) 方法来执行环绕操作。

**示例：**
[`SurroundDescriptor`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/lang/surroundWith/GroovySurroundDescriptor.java) 用于 Groovy 插件

> 请参阅 [](live_templates.md) 和 [](advanced_postfix_templates.md#surround-postfix-templates) 部分，了解如何支持与其他 IDE 功能相关的代码。
>
{style="note"}
