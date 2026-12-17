<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Poly Symbols 框架
<primary-label ref="2025.2"/>

<link-summary>
Poly Symbols 在符号 API 之上提供了一层抽象，使不同语言和技术可以共享符号。
</link-summary>

> 此 API 从 2025.2 起可用，仍在开发中，属于实验性 API。
>
{style="warning"}

> 在 2022.3 至 2025.1 版本中，此 API 称为 Web Symbols。
>
{style="note"}

Poly Symbols 是基于平台 [符号 API](symbols.md) 构建的框架。
它为不同语言和技术提供了共享符号的通用机制。

借助 [符号 API](symbols.md)，可以简化对新语言或框架的支持。
在许多情况下，仅需在平台侧实现声明、引用和代码补全提供者，而符号贡献者则在 Poly Symbols 框架侧实现。
此后，查找用法、显示文档、重命名重构等依赖引用解析的功能就可以直接使用。

## Poly Symbol 查询执行器 {id="poly-symbol-query-executor"}

框架的主要部分是 [`PolySymbolQueryExecutor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryExecutor.kt)，
它支持三种简单的查询：
- 列出符号
- 获取代码补全
- 根据名称匹配符号

它使用通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 提供的范围内的符号。

范围列表的构建方式与代码补全的工作方式类似。
各种贡献者为它们提供的符号范围定义了模式 `PsiElement`。
对于每个 `PolySymbolQueryExecutor` 实例，其作用域列表会根据提供的 PSI 位置重新构建。

在查询执行期间，执行器会从列表中的每个作用域获取符号或补全项，以构建查询结果。
通过 [`PolySymbolQueryResultsCustomizer`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryResultsCustomizer.kt) 可以自定义查询结果，从而以非常稳健的方式过滤或修改任何查询的结果。

`PolySymbolQueryExecutor` 可用于多个位置以提供符号，但该 API 的主要消费者是引用和代码补全提供者。
`PolySymbolQueryExecutor` 通过将实际的符号解析工作委托给 [`PolySymbolScope`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolScope.kt)，简化了引用和代码补全提供者的实现。
执行器还提供了定制化层，并将语言集成与符号源解耦，使得符号可以从多种来源提供（例如 源代码、库代码，或静态符号定义，如 Web Types）。

## 符号模式 {id="symbol-patterns"}

`PolySymbolQueryExecutor` 的主要优势是能够评估符号模式。

许多框架或库都使用自定义语法作为常规语言语法的元语言。
这些例子包括各种 Web 框架（例如 HTML 属性名微语法 - 参阅 [模型查询示例](polysymbols_implementation.md#model-queries-example) 中的Vue指令语法），以及消息包键或在 XML 中定义的插件扩展点。
使用符号模式，相对容易定义这种微语法。
基于该信息的模式评估器能够识别构成另一个符号名称的符号。

对于此类符号，无需或仅需极少自定义，Poly Symbols 框架提供了：
- 代码补全
- 引用解析
- 文档
- 导航
- 语义高亮
- 发现出现位置的高亮
- 查找使用
- 重命名重构

这是可能的，因为引用提供者和补全提供者并不直接使用 `PolySymbolScope`，而是依赖于 `PolySymbolQueryExecutor` 的查询结果。
执行器可以为引用提供者返回一个复合符号，该符号随后被拆分为名称段，每个被识别的符号都有其独立的引用范围。

对于代码补全提供者而言，它可以提供一组补全项，这些补全项是针对给定模式评估所有可能符号名称的结果。
模式评估器也支持多阶段补全，因此可以先补全名称前缀，然后继续补全模式的其余部分。

## 总结 {id="summary"}

总体而言，Poly Symbols 框架可以作为语言支持的基础，也可以在元级别上运行。
为了支持框架或库，这些框架或库为现有语言特性赋予了额外的含义。

目前，IDEs 为以下语言特性提供了内置集成（参阅 [](polysymbols_integration.md)）：
- HTML：元素、属性和属性值
- CSS：属性、自定义属性、函数、类、伪元素、伪类和部分
- JavaScript：字符串字面量、对象属性、对象字面量和符号（在 JavaScript 和 TypeScript 中）

以下章节提供了关于如何为插件实现 Poly Symbols 以及如何通过 JSON 模式静态定义它们的信息：
- [](polysymbols_implementation.md)
- [](polysymbols_web_types.md)

## PolyContext

Poly Symbols 框架提供了一种方便的方式来通过 [`PolyContext` API](polysymbols_context.md) 管理功能的启用。
