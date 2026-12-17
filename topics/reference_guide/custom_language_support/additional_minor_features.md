<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 其他辅助功能

<link-summary>为自定义语言添加的额外次要功能。</link-summary>

以下格式列出了若干常用次要功能：

_EP: `fully.qualified.extensionPointName`_ — 扩展点名称（必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中指定）。
点击以浏览开源插件现有实现中的使用情况。

_`com.extensionPoint.class`_ _描述文本_ — 提供功能的扩展点类/接口

> 参阅 [](intellij_platform_extension_point_list.md) 以发现更多与语言相关的扩展点，以及通用指南 [](explore_api.md)。
>
{title="查找更多语言相关的扩展点"}

## 编辑 {id="editing"}

### 大括号匹配 {id="brace-matching"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.lang.braceMatcher"/></include>

[`PairedBraceMatcher`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/PairedBraceMatcher.java)
返回一个大括号对数组（[`BracePair`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/BracePair.java)），指定开闭括号的字符以及这些字符对应的词法分析器标记类型。
（原则上，可以返回多字符标记，例如 "begin" 和 "end"，作为一对大括号的起始和结束标记。
IDE 会匹配这些大括号，但它们的高亮显示可能不完全正确。

某些类型的大括号可以被标记为结构型。
结构型大括号的优先级高于普通大括号：即使它们之间存在未匹配的其他类型大括号，它们也会相互匹配。
如果一个非结构型开括号位于一对匹配的结构型大括号内部，而另一个闭括号位于外部，则该开括号不会与该闭括号匹配。
参阅 [](#recognizing-complex-multi-block-expressions)。

#### “重型”大括号匹配 {id="heavy-brace-matching"}

<primary-label ref="2022.3"/>

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.heavyBracesHighlighter"/></include>

如果括号匹配逻辑“过于复杂”且不应在 [EDT](threading_model.md) 中执行，请实现
[`HeavyBraceHighlighter`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/highlighting/HeavyBraceHighlighter.java).

### 引号处理 {id="quote-handling"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.lang.quoteHandler"/></include>

为了支持 <control>Insert pair quote</control> 功能，需提供 [`QuoteHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/QuoteHandler.java)。
在大多数情况下，[`SimpleTokenSetQuoteHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/SimpleTokenSetQuoteHandler.java) 的基础实现是合适的。

### 注释代码 {id="comment-code"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.lang.commenter"/></include>

[`Commenter`](%gh-ic%/platform/core-api/src/com/intellij/lang/Commenter.java) 返回行注释的前缀，以及如果语言支持，则返回块注释的前缀和后缀。
对于更复杂的逻辑，使用 [`SelfManagingCommenter`](%gh-ic%/platform/core-api/src/com/intellij/codeInsight/generation/SelfManagingCommenter.java)。

- [自定义语言支持教程：Commenter](commenter.md)

### 代码折叠 {id="code-folding"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.lang.foldingBuilder"/></include>

[`FoldingBuilder`](%gh-ic%/platform/core-api/src/com/intellij/lang/folding/FoldingBuilder.java) 返回可折叠文本范围的列表（作为 [`FoldingDescriptor`](%gh-ic%/platform/core-api/src/com/intellij/lang/folding/FoldingDescriptor.java) 对象的数组），每个范围折叠时显示的替换文本，以及每个折叠区域的默认状态（折叠或展开）。

- [自定义语言支持教程：Folding Builder](folding_builder.md)

### 合并行 {id="join-lines"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.joinLinesHandler"/></include>

[`JoinLinesHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/JoinLinesHandlerDelegate.java) 允许扩展对智能/语义化 <ui-path>Edit | Join Lines</ui-path>（例如字符串字面量在多行上拆分）的支持。

### 智能回车 {id="smart-enter"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.lang.smartEnterProcessor"/></include>

[`SmartEnterProcessor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/smartEnter/SmartEnterProcessor.java) 处理 <ui-path>Edit | Complete Statement</ui-path>（例如自动补全缺失的分号/括号）。

### 移动元素左/右 {id="move-element-leftright"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.moveLeftRightHandler"/></include>

从 [`MoveElementLeftRightHandler`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/moveLeftRight/MoveElementLeftRightHandler.java) 中返回给定元素的子元素，用于 <ui-path>Code | Move Element Left|Right</ui-path>、例如、方法调用参数。
另一种方式是在 PSI 元素中实现 [`PsiListLikeElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiListLikeElement.java)。

### 在编辑器中上移和下移语句 {id="move-statements-up-and-down-in-the-editor"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.statementUpDownMover"/></include>

[`StatementUpDownMover`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/moveUpDown/StatementUpDownMover.java)
允许自定义将语句向上和向下移动的行为。
可用于在编辑器中移动代码时保持代码语法正确，例如特别是在移动变量声明时。

### 列表构造的拆分与合并 {id="splitting-and-joining-list-constructs"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.listSplitJoinContext"/></include>

[`ListSplitJoinContext`](%gh-ic%/platform/lang-impl/src/com/intellij/openapi/editor/actions/lists/ListSplitJoinContext.kt)
需要实现以定义语言中列表类构造的拆分和合并的具体行为。
界面将在适当位置显示该扩展点的实现作为 [意图操作](https://www.jetbrains.com/help/idea/intention-actions.html)。
开发者可以使用中的抽象类
[`DefaultListSplitJoinContext`](%gh-ic%/platform/lang-impl/src/com/intellij/openapi/editor/actions/lists/DefaultListSplitJoinContext.kt)
用于其实现。

- [`XmlAttributesSplitJoinContext`](%gh-ic%/xml/impl/src/com/intellij/codeInsight/intentions/XmlAttributesSplitJoinContext.kt)

### 识别复杂多块表达式 {id="recognizing-complex-multi-block-expressions"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.codeBlockSupportHandler"/></include>

[`CodeBlockSupportHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/highlighting/CodeBlockSupportHandler.java)
允许为更复杂的代码块（如，例如）提供文本范围，例如在 `if`/`elsif`/`else` 块中。
用于在光标位于其下时突出显示标记和关键字，并用于导航到块的开始/结束位置。
参阅 [](#brace-matching)。

## 高亮显示 {id="highlighting"}

### 引用注入 {id="reference-injection"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.referenceInjector"/></include>

[`ReferenceInjector`](%gh-ic%/platform/analysis-api/src/com/intellij/psi/injection/ReferenceInjector.java) 允许用户将预定义的引用（例如"编码"，"文件引用"）注入到 `PsiLanguageInjectionHost` 元素中（IntelliLang 插件需要）。

### 防止文件错误高亮 {id="prevent-error-highlighting-of-files"}

扩展点：<include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.problemHighlightFilter"/></include>，<include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.problemFileHighlightFilter"/></include>

[`ProblemHighlightFilter`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/daemon/ProblemHighlightFilter.java)
以及 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.problemFileHighlightFilter"/></include>
（实现 [`Condition<VirtualFile>`](%gh-ic%/platform/util/src/com/intellij/openapi/util/Condition.java)）
用于排除不应高亮显示错误的文件，例如当前项目作用域之外的文件。
这些过滤器应尽量宽松，只排除确定在作用域之外的文件。

### 语义高亮用法 {id="semantic-highlight-usages"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.highlightUsagesHandlerFactory"/></include>

[`HighlightUsagesHandlerFactory`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/highlighting/HighlightUsagesHandlerFactory.java) 允许高亮 例如、退出点或异常。
可以在 [](indexing_and_psi_stubs.md#DumbAwareAPI) 中启用（2024.3+）。

## 导航 {id="navigation"}

### 上下文信息 {id="context-info"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.declarationRangeHandler"/></include>

[`DeclarationRangeHandler`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hint/DeclarationRangeHandler.java) 为基于 [`TreeBasedStructureViewBuilder`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/TreeBasedStructureViewBuilder.java) 的自定义语言提供 <ui-path>View | Context Info</ui-path>。

### 路径面包屑 {id="breadcrumbs"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.breadcrumbsInfoProvider"/></include>

[`BreadcrumbsProvider`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ui/breadcrumbs/BreadcrumbsProvider.java)
支持语言特定的 [面包屑](https://www.jetbrains.com/help/idea/navigating-through-the-source-code.html#editor_breadcrumbs)。
[粘性行](https://www.jetbrains.com/help/idea/sticky-lines.html) 功能也使用这些数据。

## IDE 集成 {id="ide-integration"}

### 待办事项视图 {id="todo-view"}

[`ParserDefinition.getCommentTokens()`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java) 必须返回被视为注释的标记集合，以填充 <control>TODO</control> 工具窗口。

### 颜色预览/选择器 {id="color-previewchooser"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.colorProvider"/></include>

[`ElementColorProvider`](%gh-ic%/platform/lang-api/src/com/intellij/openapi/editor/ElementColorProvider.java) 为包含颜色信息的元素渲染一个边栏图标。

### 文件包含 {id="file-includes"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.include.provider"/></include>

[`FileIncludeProvider`](%gh-ic%/platform/lang-api/src/com/intellij/psi/impl/include/FileIncludeProvider.java) 提供关于解析为文件的_include_语句的信息（例如 XML 中的 `<xi:include>`）。
包含/被包含的文件可通过 [`FileIncludeManager`](%gh-ic%/platform/lang-api/src/com/intellij/psi/impl/include/FileIncludeManager.java) 获取。

### 纯文本补全 {id="plain-text-completion"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.completion.plainTextSymbol"/></include>

[`PlainTextSymbolCompletionContributor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/completion/PlainTextSymbolCompletionContributor.java)
提供一种简单方式，从文件中提取查找元素，以便用户在 例如、纯文本编辑器（如 VCS 提交信息）中获得补全功能。

### 阅读模式 {id="reader-mode"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.readerModeMatcher"/></include>

[`ReaderModeMatcher`](%gh-ic%/platform/editor-ui-api/src/com/intellij/codeInsight/actions/ReaderModeMatcher.kt)
提供一种方式，决定文件是以正确模式显示：阅读模式还是正常编辑模式。
请参阅 [文档说明](https://www.jetbrains.com/help/idea/reader-mode.html) 以熟悉阅读模式。

### 为元素提供完全限定名称（FQN） {id="provide-fully-qualified-names-fqn-for-elements"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.qualifiedNameProvider"/></include>

[`QualifiedNameProvider`](%gh-ic%/platform/refactoring/src/com/intellij/ide/actions/QualifiedNameProvider.java)
提供复制和粘贴 FQN 引用的功能，例如 例如、类、函数或方法。
因此，`QualifiedNameProvider` 的实现需要提供从 FQN 转换为 FQN 以及反之的逻辑。

### 自定义“复制路径” {id="customized-copy-path"}

继承自 [`CopyPathProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/CopyPathProvider.kt)
[操作](action_system.md)（或 `DumbAwareCopyPathProvider` 如果 [无需索引](indexing_and_psi_stubs.md#DumbAwareAPI)）
并返回一个自定义（语言特定）的路径，来自 `getPathToElement()`。
将该操作注册到弹出菜单组 `<add-to-group group-id="CopyReferencePopupGroup"/>` 中。

- [`CopyRepositoryRootPathProvider`](%gh-ic%/plugins/git4idea/backend/src/actions/CopyRepositoryRootPathProvider.kt)

### 标记文件为测试文件 {id="label-files-as-test-files"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.testSourcesFilter"/></include>

[`TestSourcesFilter`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/TestSourcesFilter.java)
允许 IDE 识别某个文件为测试文件，即使它不在标记为测试根目录的目录中。
这在测试文件位于源文件旁边时非常有用。
如果这些文件可以通过文件名或内容与源文件区分开来，实现此扩展点将使 IDE 将它们标记为测试文件。

## 重构 {id="refactoring"}

### 命名建议 {id="naming-suggestions"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.nameSuggestionProvider"/></include>

[`NameSuggestionProvider`](%gh-ic%/platform/refactoring/src/com/intellij/refactoring/rename/NameSuggestionProvider.java) 为给定元素提供名称建议，例如针对 [重命名重构](rename_refactoring.md)。

### 建议重命名和修改签名的重构 {id="suggesting-rename-and-change-signature-refactorings"}

EP: <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.suggestedRefactoringSupport"/></include>

[`SuggestedRefactoringSupport`](%gh-ic%/platform/lang-api/src/com/intellij/refactoring/suggested/SuggestedRefactoringSupport.kt)
为自定义语言提供建议重命名和修改签名重构的功能。

<include from="snippets.topic" element-id="missingContent"/>
