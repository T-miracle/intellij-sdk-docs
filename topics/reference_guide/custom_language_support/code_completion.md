<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 代码补全

<link-summary>为自定义语言实现基于上下文的代码补全。</link-summary>

<tldr>

**产品帮助**：[代码补全](https://www.jetbrains.com/help/idea/auto-completing-code.html)

</tldr>

<link-summary>提供引用和泛型代码补全。</link-summary>

自定义语言插件可以提供两种类型的代码补全：引用补全和基于贡献者的补全。

引用补全更容易实现，但仅支持基本的补全操作。

基于贡献者的补全提供更多功能，支持所有补全类型（<ui-path>Code | Code Completion | Basic</ui-path> 和 <ui-path>Type Matching</ui-path>）。
并可以用于，例如实现关键字补全。

## 引用补全 {id="reference-completion"}

为了填充补全列表，IDE 会调用 [`PsiReference.getVariants()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java)，要么在光标位置的引用上，要么在光标位置放置一个虚拟引用。
此方法需要返回一个包含字符串、[`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 实例或 [`LookupElement`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/LookupElement.java) 实例的数组（参阅下文 [查找项](#lookup-items)）。
如果返回的数组中包含 `PsiElement` 实例，则补全列表会显示该元素的图标。

实现 `getVariants()` 的一种常见方式是使用与 [`PsiReference.resolve()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 中树遍历函数相同的函数。
使用一个 [`PsiScopeProcessor`](%gh-ic%/platform/core-api/src/com/intellij/psi/scope/PsiScopeProcessor.java)
它收集传递给其 `execute()` 方法的所有声明，并以数组形式返回，用于填充补全列表。

### 符号引用补全 {id="symbol-reference-completion"}

<primary-label ref="2020.3"/>

> 此 API 目前处于开发阶段，因此仍处于实验性状态。
> 参阅 [](declarations_and_references.md#references)。
>
{style="warning"}

通过一个 `PsiSymbolReference` 实现提供补全变体
[`PsiCompletableReference`](%gh-ic%/platform/analysis-api/src/com/intellij/model/psi/PsiCompletableReference.java).

## 基于贡献者（Contributor）的补全 {id="contributor-based-completion"}

实现 [`CompletionContributor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionContributor.java) 可最大程度控制代码补全的操作行为。
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.completion.contributor"/></include> 中注册，并指定 `language` 属性（除非该补全适用于所有支持的语言）。

> 请注意，该类的 Javadoc 中包含关于实现代码补全的详细常见问题解答。
>
{style="note"}

使用 [`CompletionContributor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionContributor.java) 的核心场景是调用 `extend()` 方法
并传入指定上下文的 [元素模式](element_patterns.md) 以表明该补全变体适用的场景。
[`CompletionProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionProvider.java) 随后将项目添加到补全列表中显示。

请记住，该模式是针对叶级 PSI 元素进行检查的。
若要匹配复合元素，使用 `withParent()` 或 `withSuperParent()` 方法。

如果补全项不依赖索引（如 例如、关键字），可标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

**示例：**

- [`JUnitPropertiesCompletionContributor`](%gh-ic%/plugins/junit/properties/src/com/intellij/junit/properties/JUnitPropertiesCompletionContributor.kt) 用于在 <path>junit-platform.properties</path> 文件中补全属性。
- [自定义语言支持教程：补全贡献者](completion_contributor.md)

## 查找项 {id="lookup-items"}

完成列表中显示的项目由 [`LookupElement`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/LookupElement.java) 实例表示。
这些实例通常通过 [`LookupElementBuilder`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/LookupElementBuilder.java) 创建。

如果仅需显示一个查找项，其行为可通过 [`AutoCompletionPolicy`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/AutoCompletionPolicy.java) 自定义。

### 查找项属性 {id="lookup-item-attributes"}

文本
: 左对齐显示。

文本属性
: 文本颜色/灰色文本，粗体，斜体，下划线，删除线

尾部文本
: 显示在主文本项旁边（不用于前缀匹配）。
可为灰色文本。
示例：方法的参数列表

类型文本
: 在查找列表中右对齐显示。
可为灰色文本。
示例：方法的包含类

图标/类型图标
: 请参阅 [](icons.md)。

插入处理器
: [`InsertHandler`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/InsertHandler.java) 在项目被选中时被调用，并对插入的文本进行额外修改。
它也可以在插入后 [显示补全弹出窗口](#showing-completion-popup-programmatically) 执行。
示例：为方法调用添加括号（[`ParenthesesInsertHandler`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/util/ParenthesesInsertHandler.java)）

### 运行时显示 {id="runtime-presentation"}

项目显示也可以通过（可复用的）[`LookupElementRenderer`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/LookupElementRenderer.java) 来实现。

对于昂贵的计算（例如，项目显示依赖于其他项目时），
使用 `LookupElementBuilder.withExpensiveRenderer()` 在补全列表正在填充的同时，在后台调用渲染器。

### 排序 {id="sorting"}

如果所有查找项都由该 `CompletionContributor` 提供，则使用 [`PrioritizedLookupElement`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/PrioritizedLookupElement.java) 来控制项目排序。

## 补全功能常见问题 {id="code-completion-faq"}

### 跳过补全弹窗 {id="skipping-completion-popup"}

为了在当前上下文中跳过补全弹窗（例如，在注释中），实现 [`CompletionConfidence`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionConfidence.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.completion.confidence"/></include> 中注册。

这也可以用于 _防止_ 其他插件提供的跳过行为，通过返回 `ThreeState.NO` 并使用 `order="first"` 注册扩展。

### 程序化显示补全弹窗 {id="showing-completion-popup-programmatically"}

为了在编辑器中输入特定字符时触发补全，重写
[`TypedHandlerDelegate.checkAutoPopup()`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/TypedHandlerDelegate.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.typedHandler"/></include> 中注册。

如果所有条件都匹配，则调用 [`AutoPopupController.scheduleAutoPopup()`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/AutoPopupController.java) 并返回 `Result.STOP`。

### 补全弹窗事件 {id="completion-popup-events"}

使用 [`LookupListener`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/lookup/LookupListener.java) 来接收关于补全弹窗生命周期事件的通知。
