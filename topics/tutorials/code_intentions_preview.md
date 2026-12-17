<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 意图操作预览

<link-summary>意图操作和快速修复操作预览的使用指南。</link-summary>
<primary-label ref="2022.3"/>

> [意图操作](code_intentions.md) 预览在大多数情况下应能即开即用。
> 本页为插件开发者提供了在该情况不成立时的指导，并鼓励对意图操作进行彻底的 [测试](writing_tests.md)。


IntelliJ 平台可以在
[`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java)
以及
[`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java).
这意味着当用户显示 [可用的上下文操作](https://www.jetbrains.com/help/idea/intention-actions.html#apply-intention-actions) 时，
一个额外的小弹窗会突出显示当前代码与执行意图操作后代码之间的差异。

底层实现中，此预览是使用当前文件的一个副本在单独的
无头编辑器，其中意图操作被应用以获得结果。
此结果与原始代码之间的差异用于构建预览，其中将要发生的变更会被高亮显示。

IntelliJ 平台为预览提供了默认实现，
在现有意图满足特定要求时，该功能可直接使用，
仅对代码进行局部修改，并且无需额外用户输入。

然而，在某些特定情况下，插件作者需要调整其意图以确保预览的正确显示。
在以下内容中，插件作者可以详细了解意图预览的要求以及 IntelliJ 平台提供的预览替代方案。

## 实现 {id="implementation"}

> 尽管本页重点介绍 `IntentionAction` 的预览，
> `generatePreview()` 方法也适用于 `LocalQuickFix`，且文档中所有讨论的内容对两种使用场景均有效。
>
{style="note"}

> 使用 [](mod_command.md)API 实现的意图和快速修复通常会基于生成的命令构建预览，通常无需实现 `generatePreview()`。
>
{style="tip"}

预览的入口点是 `generatePreview()`，在
[`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java)
以及
[`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java).
默认实现会加载意图或快速修复，并在原始文件的副本上调用其 `invoke()` 或 `applyFix()` 方法。
它返回一个 [`IntentionPreviewInfo`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/preview/IntentionPreviewInfo.java) 的实例。
当成功计算出差异时，它返回 `IntentionPreviewInfo.DIFF`。
当计算失败时，它返回 `IntentionPreviewInfo.EMPTY`。

对于插件开发者而言，首选方式是继续使用现有的意图或快速修复。
仅在默认实现的 `generatePreview()` 无法成功时才修改代码。
后面的页面将详细说明必要的代码变更和要求。
然而，有时可能无法自动为预览创建差异。
在这种情况下，插件开发者可以有多种方式覆盖 `generatePreview()` 并返回不同的 `IntentionPreviewInfo`。
以下选项可供选择，并在下文段落中进行描述：

- 返回一个 `IntentionPreviewInfo.Html` 实例，以显示从可用信息动态生成的自定义消息。
- 返回一个 `IntentionPreviewInfo.CustomDiff` 实例，以提供原始和修改后的文本，用于显示差异。
- 在无法显示任何预览的情况下，返回 `IntentionPreviewInfo.EMPTY`。

参阅 [`IntentionPreviewUtils`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/preview/IntentionPreviewUtils.java) 以获取一系列有用的辅助方法。

### HTML 预览 {id="html-preview"}

为了以动态生成的 HTML 描述作为预览显示，
请从 `generatePreview()` 返回一个 `IntentionPreviewInfo.Html` 实例。
一些重要提示是：

- 使用
  [`HtmlChunk`](%gh-ic%/platform/util/src/com/intellij/openapi/util/text/HtmlChunk.java) API 来构建描述。
  要显示图标，请使用 `HtmlChunk#icon`，但需谨慎，因为通过 `HtmlChunk.raw` 转换为文本再转换回会丢失图标。
  如有必要，请考虑使用 `HtmlChunk.template`。
- 注意，描述区域默认字体的宽度固定为 300px，因此请尽量使描述简洁明了。
- 对描述面板的任何用户交互几乎不可能实现，不应依赖于此。
  其首要原因是预览通常是在用户 <shortcut>Alt+Enter</shortcut> 操作后显示的，而用户往往避免使用鼠标。
  第二，即使使用鼠标，也可能意外地悬停在另一个意图上，
  这将关闭当前预览，使交互变得困难。
  因此，在预览中添加可点击链接或按钮是强烈不推荐的。
- 当可能时，请使用 `IntentionPreviewInfo` 中提供的通用预览方法（例如、`rename()`、`navigate()`、`movePsi()`）。
  它们为常见情况提供了统一的预览。

### 自定义差异预览 {id="custom-diff-preview"}

在意图的变更与当前文件无关的情况下，
可通过从 `generatePreview()` 返回 `IntentionPreviewInfo.CustomDiff` 生成自定义的差异式预览。
差分随后通过比较 `originalText` 与 `modifiedText` 生成。
在许多情况下，`originalText` 可以为空字符串，此时仅显示 `modifiedText` 在预览中。
然而，构造某些 `originalText` 可能是有帮助的，如果：

- 差分应突出显示从 `originalText` 到 `modifiedText` 中实际被修改的部分。
- 代码在多行不相关的行中发生了变更。
  预览可以显示多个部分，且中间不包含未变更的行，从而将各部分清晰分开。

最后，当返回自定义差分时，插件作者应尽可能指定文件名。

## 测试 {id="testing"}

当使用 [`CodeInsightTestFixture`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestFixture.java) 时，
请注意以下有用的方法：

- `checkPreviewAndLaunchAction()` 是 `launchAction()` 的替代方案。
  如果直接调用 `launchAction()`，且该操作应生成与操作执行结果完全相同的差分预览，
  则应使用 `checkPreviewAndLaunchAction()`，并且预览将被检查。
- `checkIntentionPreviewHtml()` 断言 HTML 预览已生成，并且其内容与提供的文本相等。
- `getIntentionPreviewText()` 返回给定操作的预览文本。

如果这些方法不足以满足需求，或者需要自定义框架支持预览测试，
请查看上述方法的实现细节。

当使用
[`LightQuickFixTestCase`](%gh-ic%/java/testFramework/src/com/intellij/codeInsight/daemon/quickFix/LightQuickFixTestCase.java)
或
[`LightQuickFixParameterizedTestCase`](%gh-ic%/java/testFramework/src/com/intellij/codeInsight/daemon/quickFix/LightQuickFixParameterizedTestCase.java)
采用常规设置，即测试输入为 `beforeXyz` 和 `afterXyz` 时，也可以进行预览测试。
在测试数据的注释行末尾添加一个特殊后缀 `-preview` 以测试预览功能。
例如：

<compare type="top-bottom" first-title="修改前的第一行" second-title="修改后的第一行">
<code-block>
// "Replace Arrays.asList().stream() with Stream.of()" "true"
</code-block>
<code-block>
// "Replace Arrays.asList().stream() with Stream.of()" "true-preview"
</code-block>
</compare>

这明确允许预览测试，并验证在非物理文件上由预览生成的文本与实际操作生成的文本是否一致。

为了自定义预览文本或 HTML，创建一个 `previewXyz` 文件（保持原始扩展名），置于 `beforeXyz` 和 `afterXyz` 附近。
现在，预览（无论它是差异对比还是 HTML）都将与该文件的内容进行比较。

最后，
[`IntentionPreviewPopupUpdateProcessor`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/intention/impl/preview/IntentionPreviewPopupUpdateProcessor.kt)
提供了有用的辅助函数。

## 为默认差异预览做准备 {id="preparation-for-the-default-diff-preview"}

为了使现有意图操作支持正常的差异预览，插件作者必须理解底层框架及其工作原理。
本节将提供这些详细信息，并指导开发者了解可能的使用场景。

通常，会向 `generatePreview()` 方法提供文件的非物理副本。
在重写 `generatePreview()` 时，对该文件进行任何修改并返回 `IntentionPreviewInfo.DIFF`。
原始文件内容与修改后文件内容之间的差异将在预览中显示。

`generatePreview()` 的默认实现会进行额外检查以确保操作的安全性。
这些检查包括以下内容：

1. 验证 [`startsInWriteAction()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) 返回 `true`。
2. 验证 [`getElementToMakeWritable()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/FileModifier.java) 返回其参数。
3. 检查类中的所有实例字段是否均已标记为 `@SafeFieldForPreview`（在
   [`FileModifier`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/FileModifier.java)),
   它们的类型被标记为 `@SafeTypeForPreview`，或者已知使用的类型是安全的（原始类型、字符串、枚举、类、这些类型的数组等）
   如果情况属实，那么原始的 `invoke()` 或 `applyFix()` 方法将在一个后台线程中，基于文件的非物理副本，并配合一个模拟编辑器来调用
   ([`IntentionPreviewEditor`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/intention/impl/preview/IntentionPreviewEditor.kt)).

如果上述情况未显示预览，可能存在以下类型的进一步问题：

1. 存在安全的字段但未标记为 `@SafeFieldForPreview`。
   安全字段是那些在 [不持有对真实 PSI 元素的引用](dynamic_plugins.md#do-not-store-psi) 中被处理的字段。
   而如果确实有预览，这些引用仅用于读取。
2. 存在字段实际持有对物理 `PsiElement` 的引用，并且这些字段会由操作/修复进行修改。
   尝试通过从 [`ProblemDescriptor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemDescriptor.java) 中提取必要的 PSI 来消除它们
   或者使用 `PsiFile.getElementAt()` 结合编辑器光标位置。
   另一个选项是重写 `getFileModifierForPreview(target)`。
   在此方法中，使用 `PsiTreeUtil.findSameElementInCopy()` 将所有 PSI 元素映射到目标文件（即源文件的副本）
   并创建一个新的操作/修复实例。
   示例：[`DeleteMultiCatchFix.getFileModifierForPreview()`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/daemon/impl/quickfix/DeleteMultiCatchFix.java)
   注意，可能存在子类。
   更安全的做法是将操作/修复类声明为 final。
3. `invoke()`/`applyFix()` 启动一个写操作。
   如果 `startsInWriteAction()` 返回 `true`，则此操作是多余的，可以移除写操作。
4. `invoke()`/`applyFix()` 断言（直接或间接）其在分发线程或写操作内部被调用（另参见 [](threading_model.md)）。
   预览在后台线程中执行，且不涉及写操作，因为它作用于非物理元素。
   考虑移除这些断言，或者仅在预览未激活时保留它们（使用 `IntentionPreviewUtils.isIntentionPreviewActive()`）。
5. `PsiDocumentManager.getDocument(psiFile)` 被使用，但不支持在非物理 `psiFile` 上使用。
   相反，请使用 `psiFile.getViewProvider().getDocument()`。
6. 正在使用 `PsiDocumentManager.commitAllDocuments()`。
   这个调用很可能不需要，而且可能会减慢操作的执行速度。
   相反，仅通过 `PsiDocumentManager.commitDocument()` 提交当前文档。
7. 使用 `FileEditorManager.openTextEditor()` 或 `FileEditorManager.getSelectedEditor()` 来访问当前编辑器（例如用于启动模板、定位光标、添加高亮）。
   相反，请使用 `FileEditorManager.getSelectedTextEditor()`，它在预览中也能正常工作，并会指向一个虚拟编辑器（其中模板可以正常运行）。
   另一种方案是根据 `IntentionPreviewUtils.isIntentionPreviewActive()` 进行分支判断，并跳过所有与编辑器相关的操作，因为这些操作对预览本身没有影响。
8. 正在使用 `Application.invokeLater()`。
   当前在预览中是被禁止的，且会抛出异常。
   在 `IntentionPreviewUtils.isIntentionPreviewActive()` 上分支，并避免在预览中执行此操作，或如上所述生成自定义预览。
   同时，请注意列表下方段落中的提示。
9. 使用了当前在模拟编辑器中未实现的复杂编辑操作。
   许多操作被模拟，但并非全部。
   E.g., `getFoldingModel()` 目前不支持。
   避免在非物理文件或 `IntentionPreviewEditor` 上使用这些操作。
10. 该操作会在当前文件之外产生副作用。
    例如，尝试修改其他 PSI 元素、更改项目或 IDE 设置，或启动外部进程的操作。
    在这种情况下，`startsInWriteAction()` 返回 `true` 和/或 `getElementToMakeWritable()` 返回其参数是错误的。
    正确重写这些方法，并 [创建自定义预览](#custom-diff-preview)。
11. 该操作为某些目的使用了非物理元素，并在 `PsiElement.isPhysical()` 处已进行分支，因此在预览模式下，该分支会被错误地选择。
    相反，请使用 `IntentionPreviewUtils.isPreviewElement()`。
12. 该操作修改了 `ReferencesSearch.search(declaration)` 的结果，而这些结果始终属于原始物理文件，无论传入的声明是副本还是原始文件本身。
    如果所有需要更新的结果都预期属于当前文件，则应遍历文件（`PsiTreeUtil.processElements()`、`SyntaxTraverser.psiTraverser()` 等）。
    另一种方案是使用 `PsiTreeUtil.findSameElementInCopy()` 将搜索结果映射到文件副本上。
    如果需要更新的内容位于当前文件之外，则单文件预览根本无法满足需求。
    要么避免在预览中更新元素，要么创建一个自定义预览。

如果该操作从 `startsInWriteAction()` 返回 `false`，则应重写 `generatePreview()`，并提供自定义的差异或 HTML 预览。
然而，在某些情况下，`generatePreview()` 的默认实现仍然可以正常工作。
以下是两种常见场景：

1. 该操作会显示一个额外的弹出窗口或对话框，但在之后仅对当前文件进行修改。
   一种解决方案是显示预览，假设用户在 UI 中选择了默认选项，并将实际的修改委托给一个在 UI 显示后被调用的方法，该方法提供默认选项。
2. 该操作会修改当前文件中的声明，然后更新所有调用位置/重写位置/引用（可能涉及耗时的搜索操作）。
   一种解决方案是仅在预览中显示被修改的声明，忽略所有更新的调用位置，或将其限制在当前文件内。
   使用 `IntentionPreviewUtils.isIntentionPreviewActive()` 在预览时限制搜索范围。
