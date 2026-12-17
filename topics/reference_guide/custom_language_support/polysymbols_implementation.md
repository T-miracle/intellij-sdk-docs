<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实现 Poly Symbols
<primary-label ref="2025.2"/>

<link-summary>Poly Symbols API 的实现细节。</link-summary>

框架的核心元素是 [`PolySymbol`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/PolySymbol.kt)。
它通过 `name` 和 `kind` 属性进行识别。
符号可以表示编程语言中的变量、Web 服务器的端点或文件等多种对象。

符号仅在单次读操作内有效。
要在多次读操作之间保留对符号的引用，请使用 `PolySymbol.createPointer()` 创建符号指针。
如果符号仍然有效，解引用指针会返回该符号的新实例。
执行写操作时，提交 PSI 树可能导致符号失效。
因此，建议在提交前创建指针，在提交后解引用该指针。

具有某些共同特征的符号应使用相同的 `kind` 进行分组。
符号 `kind` 包含一个 `namespace`，大致表示该符号所属的语言或框架，
以及一个 `kindName`，大致表示该符号的基本特征。

示例：
- 一个 CSS 属性：`namespace: CSS`, `kindName: properties`
- 一个 Java 类：`namespace: Java`, `kindName: classes`
- 一个插件扩展：`namespace: ij-plugin`, `kindName: extensions`

多态符号可以来源于源代码分析，也可以是通过 [Web 类型](polysymbols_web_types.md)（JSON）或其他自定义格式静态定义的符号。

符号的消费者应避免将 `PolySymbol` 转换为其他特定的接口，
因为这会阻止第三方符号提供者自定义符号或提供额外的符号。
相反，符号应使用 `PolySymbol.Property` 注解来定义属性值获取器
并使用 `PolySymbol.get` 操作符来检索值。

## 通用属性 {id="general-properties"}

`PolySymbol` 拥有若干属性，这些属性被多个 IDE 功能所使用：

{style="full"}
`kind`
: 描述符号属于特定语言或概念（命名空间）中的哪个符号组（kindName）。

`name`
: 符号的名称。
如果符号没有模式，则名称将直接用于匹配。

`icon`
: 与符号关联的可选图标，该图标将在整个 IDE 中使用。
如果未指定，则使用符号的默认图标 `origin`，如果该图标不可用，则使用符号 `namespace` 和 `kind` 的默认图标。

`priority`
: 匹配时，优先级更高的符号将优先于优先级更低的符号。
优先级更高的符号在补全列表中也会显示得更靠前。

`apiStatus`
: 符号的文档 API 状态。
它是 [`PolySymbolApiStatus`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/PolySymbolApiStatus.kt) 的一个子接口：
`Stable`、`Experimental` 或 `Deprecated`。
已弃用的符号在代码编辑器、代码补全和快速文档中会得到适当的高亮显示。

`modifiers`
: 一组符号修饰符。
框架中包含许多来自不同编程语言的修饰符的常量。
然而，实现可以自由使用 `PolySymbolModifier.get` 定义其他修饰符。

: 当在符号序列上进行匹配时，使用 `PolySymbolMatchCustomizer` 来自定义序列中不同符号的修饰符如何合并为最终的 `PolySymbolMatch` 修饰符。

`psiContext`
: 一个 `PsiElement`，即一个文件或元素，可用于大致定位项目中符号的来源，以提供加载额外信息（如类型）的上下文。
如果符号是
[`PsiLinkedPolySymbolProvider`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolProvider.kt)
（参阅 [](#psilinkedpolysymbolprovider)），则 `psiContext` 等于 `linkedElement`（`linkedElement` 名称自 2026.2 版本起存在；此前为 `source`）。

`presentation`
: 返回
[`TargetPresentation`](%gh-ic%/platform/core-api/src/com/intellij/platform/backend/presentation/TargetPresentation.kt)
被
[`SearchTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/find/usages/api/SearchTarget.kt)
以及
[`RenameTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/refactoring/rename/api/RenameTarget.kt).
默认实现的
[`PolySymbolRenameTarget`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/refactoring/PolySymbolRenameTarget.kt)
以及
[`PolySymbolSearchTarget`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/search/PolySymbolSearchTarget.kt)
使用 `presentation` 属性。

`searchTarget`
: 实现以提供符号的使用搜索功能。
在大多数情况下，实现只需调用 `PolySymbolSearchTarget.create`。

: 符号也可以直接实现 `SearchTarget` 并重写其方法，此时 `searchTarget` 属性返回的 `PolySymbolSearchTarget` 将被忽略。
如果返回的目标不是一个 `PolySymbolSearchTarget`，则需要实现一个专用的 `UsageSearcher` 来处理它。

`renameTarget`
: 实现以提供符号的重命名重构功能。
在大多数情况下，实现只需调用 `PolySymbolRenameTarget.create`。

: 符号也可以直接实现 `RenameTarget` 并重写其方法，此时 `renameTarget` 属性返回的 `PolySymbolRenameTarget` 将被忽略。
如果返回的目标不是一个 `PolySymbolRenameTarget`，则需要实现一个专用的 `RenameUsageSearcher` 来处理它。

## 查询相关属性 {id="query-related-properties"}

以下属性与名称匹配和代码补全查询相关：

`queryScope`
: 当模式被评估时，匹配的符号可以为模式提供额外的作用域，用于进一步解析。
默认情况下，`queryScope` 如果实现了 `PolySymbolScope`，则会返回符号本身。

`extension`
: 指定该符号是否为扩展。
当与非扩展符号匹配时，它可以提供或覆盖该符号的某些属性，或者扩展其作用域内容。

## 方法 {id="query-methods"}
{#query-methods}

{style="full"}
`get(property: PolySymbolProperty<T>)`
: 用于访问各种符号属性的访问器。
PolySymbol 框架所支持的所有属性均通过位于 `PolySymbol` 中的 `*Property` 对象定义。
请参阅其文档以获取进一步参考。
总体上，避免重写此方法以提供属性值
并且改为通过使用 `PolySymbol.Property` 注解标注属性、字段或方法来定义属性获取器。

E.g，为了为符号提供自定义呈现，需实现 `PolySymbol.TextAttributesKeyProperty` 的获取器：

```kotlin
  class MySymbol: PolySymbol {

  @PolySymbol.Property(TextAttributesKeyProperty::class)
  private val textAttributesKey: TextAttributesKey
    get() = EditorColors.REFERENCE_HYPERLINK_COLOR

}
```

`getDocumentationTarget(location: PsiElement?)`
: 被 Poly Symbols 框架用于获取 [`DocumentationTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationTarget.kt)，该对象负责符号的文档渲染。
额外的 ` location ` 参数允许计算符号文档中更具体的属性，例如推断的泛型参数。

: 默认情况下，应使用 `PolySymbolDocumentationTarget.create` 方法来构建符号的文档目标。
这允许通过 [`PolySymbolDocumentationCustomizer`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/documentation/PolySymbolDocumentationCustomizer.kt) 进一步自定义文档。

`getNavigationTargets(project: Project)`
: 重写以提供符号的导航目标。
`SymbolNavigationService` 可用于创建导航目标。

`isEquivalentTo(symbol: Symbol)`
: 如果两个符号在解析目的上相同或等价，则返回 true。

`matchContext(context: PolyContext)`
: 允许在上下文不匹配时从查询结果中过滤掉符号。
默认情况下，仅检查 `origin` 属性中的当前符号框架。

`createPointer()`
: 返回指向符号的指针，该指针可在读操作之间保持有效。
解引用后的符号应有效，例如，任何基于 PSI 的属性都应返回有效的 `PsiElement`。

## `PsiLinkedPolySymbolProvider`

> `PsiSourcedPolySymbol` 在 2026.2 版本中更名为 `PsiLinkedPolySymbolProvider`。
> 请参阅 [不兼容变更列表](api_changes_list_2026.md) 以了解相关的不兼容变更。
>
{style="note"}

符号应实现
[`PsiLinkedPolySymbolProvider`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolProvider.kt)
如果其声明是一个常规的 `PsiElement`，例如变量或声明的类型。
一旦符号实现了此接口，它就可以与 PSI 元素声明一起被搜索和重构。
在符号为：
- 一个 `PsiElement` 的部分（例如，作为字符串字面量的一部分）
- 跨多个 PSI 元素
- 与 PSI 元素之间不存在一对一的对应关系

那么，建议使用专门的声明提供者来贡献，而不是实现此接口。

### 属性 {id="psilinkedpolysymbolprovider-properties"}
{#psilinkedpolysymbolprovider-properties}

{style="full"}
`source`
: `PsiElement`，即符号声明。

## `PolySymbolWithPattern`

[`PolySymbolWithPattern`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolWithPattern.kt) 表示一个符号，可能由其他符号组成，并提供一个模式，
以描述其关系。

### 属性 {id="polysymbolwithpattern-properties"}
{#polysymbolwithpattern-properties}

{style="full"}
`pattern`
: 用于匹配名称的模式。
通过模式匹配，将创建一个 [`PolySymbolMatch`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolMatch.kt)。
模式可以指定在其中某部分期望引用其他 Poly Symbols。
对于这些位置，将创建适当的段落并引用 Poly Symbols，且导航、验证和重构支持是原生可用的。

## `CompositePolySymbol`

[`PolySymbolMatch`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolMatch.kt)
且某些特殊符号可以具有一个名称，该名称由其他 Poly 符号组成。

### 属性 {id="compositepolysymbol-properties"}
{#compositepolysymbol-properties}

{style="full"}
`nameSegments`
: 名称列表
[`PolySymbolNameSegment`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/PolySymbolNameSegment.kt).
每个段描述符号名称中的一个范围。
段可以由其他 Poly 符号和/或具有相关匹配问题构成——缺少必需部分、符号名称未知或与其他段重复。
请参阅 [模型查询示例](#model-queries-example) 部分以获取示例。

## `PolySymbolScope`

每个 `PolySymbol` 可以包含其他 Poly 符号，此时它应实现 `PolySymbolScope`。
例如，HTML 元素符号会包含一些 HTML 属性符号，或一个 JavaScript 类符号会包含字段和方法符号。

在配置查询时，由 `PolySymbolScope` 贡献的内容
[`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)
用于给定位置的
[`PolySymbolQueryStack`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryStack.kt)
创建符号解析的初始作用域。
在符号序列的模式匹配过程中，所有匹配符号的查询范围（`PolySymbol.queryScope`）会被添加到栈中，以支持范围匹配的扩展。

### 方法 {id="polysymbolscope-methods"}
{#polysymbolscope-methods}

{style="full"}
`getSymbols()`
: 返回作用域内的符号。
如果提供的 `name` 是 `null`，则不会进行模式评估，而是返回特定种类和特定命名空间的所有符号。

`getCodeCompletions()`
: 返回作用域内符号的代码补全建议。

`isExclusiveFor()`
: 当作用域专属于某个命名空间和类型时，在模式匹配过程中不会继续向下遍历栈。

`createPointer()`
: 返回符号作用域的指针，该指针可在多次读操作之间保持有效。
解引用后的符号作用域应是有效的。

当实现包含大量元素的作用域时，建议扩展
[`PolySymbolScopeWithCache`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/utils/PolySymbolScopeWithCache.kt)。
此结构缓存了符号列表，并使用高效的缓存机制来加快查询速度。
在扩展该类时，只需重写 `initialize()` 并向父构造函数提供参数，以指定结果的缓存策略。

## 模型查询 {id="model-queries"}

Poly Symbol 可以包含模式，因此可以由其他 Poly Symbol 组合而成。
这样的符号应实现 [`PolySymbolWithPattern`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolWithPattern.kt)。

为了找出哪些符号匹配可用的模式，需执行一次匹配查询。
也可以运行一个代码补全查询，该查询将在给定上下文中生成一组有效的补全建议，
或执行一个符号列表查询，以列出所有可用的符号。

为了执行查询，创建一个
[`PolySymbolQueryExecutor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryExecutor.kt)
使用
[`PolySymbolQueryExecutorFactory`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryExecutorFactory.kt).
查询执行器将根据提供的 PSI 上下文，由所有已注册的
[`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)
以及
[`PolySymbolQueryConfigurator`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryConfigurator.kt)
基于提供的 PSI 上下文的扩展。
范围贡献者将提供初始的 Poly Symbol 范围，配置者将提供用于计算 Poly Symbol 上下文的规则，以及符号名称转换的规则。

匹配查询的结果是一个 `PolySymbol` 列表。
其中一些可能是
[`PolySymbolMatch`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolMatch.kt)s。
这些对象在使用模式时代表复杂的匹配。
Poly Symbol 匹配具有 `nameSegments` 属性，它精确描述了名称各部分与引用的 Poly Symbol 之间的关系，以及是否存在解析问题或名称本身的问题。

在进行代码补全时，可以查询代码补全列表。
为了正确计算补全项，需要当前补全文本中的一个位置。
因此，将提供一个
[`PolySymbolCodeCompletionItem`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/completion/PolySymbolCodeCompletionItem.kt)
将提供。

### 示例 {id="model-queries-example"}
{#model-queries-example}

以一个 Vue 指令为例。

它是一个由 Vue 框架在运行时或编译期间处理的特殊 HTML 属性，会在 DOM 元素上附加额外的代码。
其结构如下：

![JavaScript 示例图片](polysymbols_web_types.svg){ width="706"}

在 Web Types 中声明 Vue 指令的一个示例如下。
当在 `v-on:click.once.alt` 上运行匹配查询时，结果是一个
[`PolySymbolMatch`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolMatch.kt)
以下段落：

1. `v-`: Vue 指令模式符号
2. `on`: Vue `on` 指令
3. `:`
4. `click`: DOM `click` 事件符号
5. `.`
6. `once`: Vue `on` 指令 `once` 修饰符
7. `alt`: Vue `on` 指令 `alt` 修饰符

### 模式 {id="patterns"}

通常会使用 Web Types 创建此类元素，但有时也可能需要程序化地创建。

为简化解析并减少歧义，通过取以下模式的静态前缀，选择一个用于匹配的段落。
因此，模式中的符号引用和正则表达式要么必须终止该模式，要么必须后接静态文本。
模式中的正则表达式静态前缀也被视为静态文本。

有七种类型的模式：

1. 字符串匹配：尝试匹配精确文本，匹配为大小写敏感。
2. 正则表达式匹配：尝试匹配正则表达式，匹配可以是不区分大小写的。
3. 符号引用占位符：当到达此模式时，将尝试解析符号引用。
   符号提供者将从包含的复杂模式中进行解析。
   如果没有符号与该段匹配，则该段将报告一个 [`MatchProblem.UNKNOWN_SYMBOL`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/PolySymbolNameSegment.kt) 问题。
   匹配到的符号可能是 [`PolySymbolMatch`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolMatch.kt) 本身，这允许模式嵌套。
4. 模式序列：一系列模式的组合。
   如果某些模式未匹配，将创建一个空段，其包含 `MatchProblem.MISSING_REQUIRED_PART`。
5. 复杂模式：该模式被称为复杂，因为它会实现多个功能：
    - 提供的模式被视为替代项。
    - 它可以包含符号解析器，用于嵌套符号引用占位符模式。
    - 它允许添加额外的作用域到解析栈中。
    - 复杂模式可能是可选的，此时其缺失不会在包含的序列或复杂模式中被报告为错误。
    - 匹配可以重复，且任何重复段可能会有 `MatchProblem.DUPLICATED` 问题集。
    - 它可以覆盖接近性和优先级，而默认情况下，接近性和优先级基于匹配符号的接近性和优先级。

   {style="alpha-lower"}
6. 补全自动弹出：一种特殊模式，仅在补全查询中生效。
   它定义了在创建代码补全项时，模式评估应停止的位置以及 `...` 的添加。
   选择此类项将导致添加前缀部分，然后再次打开代码补全弹出框。
   模式可以是粘性的，这意味着前缀将在嵌套的代码补全列表中显示。
7. 单符号引用（*自 2023.2 版本起*）：尝试将文本与符号名称匹配，但会引用另一个元素。

### 查询上下文 {id="query-context"}

在执行查询时，某些符号应在特定上下文中被排除，而其他符号则应被包含。
例如，在 Angular 项目中，不应出现任何 Vue 组件。
[`PolyContext`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContext.kt)
是使用 [`PolySymbolQueryConfigurator`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryConfigurator.kt) 提供的规则创建的，并增加了自定义功能。
[`PolyContextProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContextProvider.kt).
因此，对于每种上下文，最多只分配一个名称。
`PolyContext` 也可在外部使用
[`PolySymbolQueryExecutor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryExecutor.kt)
作为根据 PSI 或 VFS 上下文决定是否启用或禁用 IDE 中特定功能的高效方式。

### 查询栈 {id="query-stack"}

栈被用作解析符号的范围。
IntelliJ 平台提供的所有作用域
[`PolySymbolQueryConfigurator`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryConfigurator.kt)s
与作为查询参数传递的额外作用域列表一起，创建初始查询栈。
每当一个符号被匹配时，由 `queryScope` 属性返回的列表会被添加到栈中，以供模式中更右侧的后续匹配使用。

## 声明 {id="declarations"}

为提供 Poly Symbols 的声明位置，这些位置并未
[`PsiLinkedPolySymbolProvider`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolProvider.kt)s,
一个专用的
[`PolySymbolDeclarationProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/declarations/PolySymbolDeclarationProvider.kt)
应该注册。
它应返回一个列表的
[`PolySymbolDeclaration`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/declarations/PolySymbolDeclaration.kt)s
在某个特定的 `PsiElement` 中，在某个特定的偏移量处。
符号可以实现 [`PolySymbolDeclaredInPsi`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/utils/PolySymbolDeclaredInPsi.kt)
接口以避免与声明构建相关的样板代码。

## 引用与代码补全 {id="references-and-code-completion"}

通常情况下，提供一个 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 即可满足 [支持的语言特性](polysymbols_integration.md#supported-language-features) 的需求。
然而，在实现语言特性集成时，引用提供者和代码补全需要从头实现。

为了提供引用，需要
[`PsiPolySymbolReferenceProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/references/PsiPolySymbolReferenceProvider.kt)
应该注册。
如果引用解析到单一 `PolySymbol`，即使它可能是复合 `PolySymbol`，也应实现 `getReferencedSymbol` 方法。
如果符号引用位于 `PsiElement` 内部，例如字符串字面量中，也应实现 `getReferencedSymbolNameOffset`。
如果 `PsiElement` 内部存在多个符号引用，且无法使用 [`PolySymbolWithPattern`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolWithPattern.kt) 表示，则应重写 `getOffsetsToReferencedSymbols`。
`PsiPolySymbolReferenceProvider` 应使用 `PolySymbolQueryExecutor` 来生成给定位置的符号列表。

除了引用，还应实现补全提供者。
由于 Poly Symbol 模式的特性，提供者需要独立于引用贡献进行实现。
应注册一个常规的 `CompletionContributor`，该注册项会进一步注册一个用于补全提供者的模式，该模式扩展了 [`PolySymbolsCompletionProviderBase`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/completion/PolySymbolsCompletionProviderBase.kt)。

## 文档、导航、查找使用、重命名重构 {id="documentation-navigation-find-usages-and-rename-refactoring"}

这些平台功能基于引用解析，一旦引用解析为 `PolySymbol`，则由接口的实现来提供特定支持。
重写 `getDocumentationTarget`、`getNavigationTargets` 方法，或 `searchTarget`、`renameTarget` 属性，以告知平台如何使用该符号。
为了通用地自定义符号文档，应实现 [`PolySymbolDocumentationCustomizer`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/documentation/PolySymbolDocumentationCustomizer.kt)。

## 语义高亮 {id="semantic-highlighting"}

Poly Symbols 框架支持符号的语义高亮。
最简单的方法是在请求 `PolySymbol.PROP_IJ_TEXT_ATTRIBUTES_KEY` 属性值时，从 `PolySymbol.get` 方法中返回 `TextAttributesKey` 的名称。
为了更通用的实现方式，可以实现 `PolySymbolHighlightingCustomizer`。
