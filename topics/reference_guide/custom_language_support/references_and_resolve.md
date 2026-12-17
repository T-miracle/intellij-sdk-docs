<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 引用与解析

<link-summary>PSI 引用可将符号使用解析到其声明处。</link-summary>

在实现自定义语言 PSI 时，引用解析是最重要的部分，也是最棘手的部分。
解析引用使用户能够从 PSI 元素的使用处（如访问变量、调用方法等）导航到该元素的声明处（如变量的定义、方法声明等）。

此功能是支持由 <ui-path>Navigate | Declaration or Usages</ui-path> 操作触发的 <shortcut>Ctrl/Cmd+B</shortcut> 或在按住 <shortcut>Ctrl/Cmd</shortcut> 键的同时点击鼠标按钮所必需的，同时也是实现 [查找用法](find_usages.md)、[重命名重构](rename_refactoring.md) 和 [代码补全](code_completion.md) 的前提条件。

<ui-path>View | Quick Definition</ui-path> 操作基于相同的机制，因此对于所有可被语言插件解析的引用，该操作将自动可用。
为了自定义在弹出窗口中显示的精确文档范围（例如包括“周围”代码或注释），请提供
[`ImplementationTextSelectioner`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hint/ImplementationTextSelectioner.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.implementationTextSelectioner"/></include> 中注册。

## PSI 引用 {id="psi-references"}

所有作为引用工作的 PSI 元素（对于这些元素，<ui-path>Navigate | Declaration or Usages</ui-path> 操作适用）需要实现
[`PsiElement.getReference()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 方法，并从该方法返回一个 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 实现。
`PsiReference` 可以由与 `PsiElement` 相同的类实现，也可以由不同的类实现。
一个元素也可以包含多个引用（例如，一个字符串字面量可以包含多个子字符串，这些子字符串是有效的全限定类名），在这种情况下，它可实现 `PsiElement.getReferences()` 并以数组形式返回引用。
为优化 `PsiElement.getReferences()` 的性能，可考虑实现 [`HintedReferenceHost`](%gh-ic%/platform/core-api/src/com/intellij/psi/HintedReferenceHost.java) 以提供额外提示。

[`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 的主要方法是 `resolve()`。
它返回引用指向的元素，或在无法将引用解析到有效元素时返回 `null`（例如，指向未定义的类）。
解析后的元素应实现 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)。
为启用更高级的功能，尽可能优先实现 [`PsiNameIdentifierOwner`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNameIdentifierOwner.java) 而非 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)。

> 虽然引用元素和被引用元素都可能有名称，但只有引入该名称的元素（例如定义 `int x = 42`）需要实现 `PsiNamedElement`。
> 在使用点处的引用元素（例如表达式 `x + 1` 中的 `x`）不应实现 `PsiNamedElement`，因为它并不_拥有_名称。
>
{style="note"}

与 `resolve()` 方法相对应的是 `isReferenceTo()`，用于检查引用是否解析到指定元素。
后者方法可以通过调用 `resolve()` 并将结果与传入的 PSI 元素进行比较来实现。
仍然，可以进行额外的优化（例如，仅在元素文本与引用文本相等时才执行树遍历）。

**示例：**

- [参阅](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/ResourceBundleReference.java) 到 ResourceBundle 在 [属性语言插件](%gh-ic%/plugins/properties) 中
- [自定义语言支持教程：参考贡献者](reference_contributor.md)

## 实现解析逻辑 {id="implementing-resolve-logic"}

存在一组接口，可用于实现解析支持的基础，即 [`PsiScopeProcessor`](%gh-ic%/platform/core-api/src/com/intellij/psi/scope/PsiScopeProcessor.java) 和 [`PsiElement.processDeclarations()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 方法。
这些接口具有若干额外的复杂性，对于大多数自定义语言来说是不必要的（例如对 Java 通用类型替换的支持）。
但如果自定义语言需要引用 Java 代码，则仍需使用这些接口。
如果不需要 Java 互操作性，插件可以放弃标准接口，自行提供一种不同的解析实现。

参阅 [](psi_performance.md#cache-results-of-heavy-computations)。

基于标准辅助类实现的解析包含以下组件：

* 一个类实现 [`PsiScopeProcessor`](%gh-ic%/platform/core-api/src/com/intellij/psi/scope/PsiScopeProcessor.java)，该类收集引用的可能声明，并在成功完成时终止解析过程。
  需要实现的主要方法是 `execute()`，它在解析过程中遇到每个声明时被调用，并在需要继续解析时返回 `true`，或在找到声明时返回 `false`。
  方法 `getHint()` 和 `handleEvent()` 用于内部优化，对于自定义语言的 `PsiScopeProcessor` 实现可以留空。
* 一个从引用位置向上遍历 PSI 树的函数，直到解析成功完成或达到解析作用域的末尾。
  如果引用的目标位于不同文件中，可以通过以下方式定位文件：
  [`FilenameIndex.getFilesByName()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FilenameIndex.java)
  （如果已知文件名）或者通过遍历项目中的所有自定义语言文件（`iterateContent()` 在
  [`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java)
  从获取到
  [`ProjectRootManager.getFileIndex()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectRootManager.java)).
* 在 PSI 树遍历过程中，调用 `processDeclarations()` 方法所涉及的各个 PSI 元素。
  如果一个 PSI 元素是声明，则将其自身传递给传入的 `PsiScopeProcessor` 的 `execute()` 方法。
  根据语言作用域规则，如果需要，一个 PSI 元素也可以将其 `PsiScopeProcessor` 传递给其子元素。

## 解析到多个目标 {id="resolving-to-multiple-targets"}

[`PsiPolyVariantReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiPolyVariantReference.java) 是 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 的扩展，允许引用解析到多个目标。
引用解析的目标由 `multiResolve()` 方法返回。
对于此类引用的 <ui-path>Navigate | Declaration or Usages</ui-path> 操作，允许用户在弹出菜单中选择一个导航目标。
`multiResolve()` 的实现也可以基于 [`PsiScopeProcessor`](%gh-ic%/platform/core-api/src/com/intellij/psi/scope/PsiScopeProcessor.java)，并收集引用的所有有效目标，而不是在找到第一个有效目标时停止。

> 考虑将 [`PsiPolyVariantReferenceBase`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiPolyVariantReferenceBase.java) 作为 `PsiPolyVariantReference` 实现的基类。

## 额外高亮 {id="additional-highlighting"}
<primary-label ref="2022.2"/>

实现 [`HighlightedReference`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/highlighting/HighlightedReference.java) 以在非显眼位置（如 例如字符串字面量内部）添加额外高亮。
这些引用将自动使用 <control>String | Highlighted reference</control> 的文本属性从 <ui-path>Settings | Editor | Color Scheme | Language Defaults</ui-path> 进行高亮。
