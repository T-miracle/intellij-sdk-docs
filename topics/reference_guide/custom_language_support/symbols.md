<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 符号
<primary-label ref="2020.3"/>

> 该 API 目前处于开发阶段，因此仍处于实验性状态。
>
{style="warning"}

<link-summary>了解符号、声明和引用在 IntelliJ 平台中的关系。</link-summary>
<p id="excerpt">
符号是某些模型中的语义元素，如 例如、语言或框架模型。
</p>

IntelliJ 平台使用 [`Symbol`](%gh-ic%/platform/core-api/src/com/intellij/model/Symbol.java) 来表示符号，而 `Symbol` 作为平台 API（如导航、查找引用或重命名）之间的连接桥梁。
该 API 允许实现与 [引用与解析](references_and_resolve.md) 机制相同的功能，但是一个更抽象的概念，不仅限于连接 PSI 元素。
平台从 [声明](declarations_and_references.md#declarations) 或通过解析 [引用](declarations_and_references.md#references) 获取目标符号，然后使用该符号执行操作。
[`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 被视为源树中的一个元素（增强的 `ASTNode`）。
`Symbol` 将语义操作与 [PSI](psi.md) 解耦。

一个 `Symbol` 不需要由一个 `PsiElement` 支持，试图从一个 `Symbol` 获取 `PsiElement` 是错误的。
`Symbol` 不需要与 `Project` 绑定，这意味着同一个实例可能被多个 [项目](project.md) 共享。

示例：

- Java 局部变量是 Java 语言模型中的一个符号，它由一个 `PsiVariable` 元素支持。
- 编译后的类是 JVM 模型中的一个符号，它由 JDK 库占位符支持，且不与任何项目绑定。
- Spring Bean 是 [Spring 框架模型](spring_api.md) 中的一个符号，由框架支持动态定义（不依赖于一个 `PsiElement`），并绑定到一个 `Project`。
- 数据库列是数据源定义的一个符号（不依赖于一个 `PsiElement`），且不绑定到一个 `Project`，因为数据库元素可能在多个项目间共享。

参阅 [](polysymbols.md)。

## 生命周期 {id="lifecycle"}

`Symbol` 实例预期在单个 [读操作](threading_model.md) 内保持有效，这意味着可以安全地将该实例传递给不同的 API。
一个 `Symbol` 实例不应在读操作之间被引用。
应在当前读操作中通过 `Symbol.createPointer()` 创建一个指针，然后调用 `Pointer.dereference()` 以在后续读操作中获取一个 `Symbol` 实例。

## 示例插件 {id="sample-plugins"}

- Java: [`StringFormatSymbolReferenceProvider`](%gh-ic%/java/java-impl/src/com/siyeh/ig/format/StringFormatSymbolReferenceProvider.java)
- JVM 语言: [`LoggingArgumentSymbolReferenceProvider`](%gh-ic%/jvm/jvm-analysis-impl/src/com/intellij/analysis/logging/resolve/LoggingArgumentSymbolReferenceProvider.kt)
- Markdown: [`link labels`](%gh-ic%/plugins/markdown/model/src/main/kotlin/org/intellij/plugins/markdown/model/psi/labels)
