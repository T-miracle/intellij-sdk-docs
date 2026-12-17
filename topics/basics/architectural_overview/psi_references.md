<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PSI 引用

<link-summary>PSI 引用表示代码中某个元素的使用与对应声明之间的链接。</link-summary>

*PSI 树中的一个引用* 是一个对象，表示代码中某个元素的*使用*与对应的*声明*之间的链接。
*解析* 一个引用意味着找到特定使用所指向的声明。

最常见的引用类型由语言语义定义。
例如，考虑一个简单的 Java 方法：

```java
public void hello(String message) {
  System.out.println(message);
}
```

这个简单的代码片段包含五个引用。
由标识符 `String`、`System`、`out` 和 `println` 创建的引用可以解析到 JDK 中的相应声明：`String` 和 `System` 类，`out` 字段，以及 `println` 方法。
由 `message` 标识符在 `println(message)` 中的第二次出现创建的引用，可以解析到由 `String message` 在方法头部声明的 `message` 参数。

请注意，`String message` 不是引用，无法解析。
相反，它是一个_声明_。
它不指向任何其他地方定义的名称；相反，它自身定义了一个名称。

引用是 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 的一个实例。
请注意，引用与 PSI 元素是不同的。
由 PSI 元素创建的引用，是从 `PsiElement.getReferences()` 返回的，引用的底层 PSI 元素可以从 `PsiReference.getElement()` 获取。

要*解析*引用——即定位被引用的声明——请调用 `PsiReference.resolve()`。
理解 `PsiReference.getElement()` 与 `PsiReference.resolve()` 之间的区别非常重要。
前者方法返回引用的_源_，而后者返回其_目标_。
在上面的例子中，对于 `message` 引用，`getElement()` 将返回片段第二行的 `message` 标识符，而 `resolve()` 将返回第一行（在参数列表内）的 `message` 标识符。

解析引用的过程与解析是分开的，不会同时进行。
此外，该过程并不总是成功。
如果当前在 IDE 中打开的代码无法编译，或者在其他情况下，`PsiReference.resolve()` 返回 `null` 是正常现象——所有参与引用处理的代码都必须准备处理这种情况。

> 请参阅 [](psi_performance.md#cache-results-of-heavy-computations)。
>

## 贡献的引用 {id="contributed-references"}

除了由编程语言语义定义的引用外，IDE 还识别许多由代码中使用的 API 和框架语义决定的引用。
请考虑以下示例：

```java
File file = new File("foo.txt");
```

这里，“foo.txt”从 Java 语法的角度来看没有特殊含义——它只是一个字符串字面量。
然而，如果在 IntelliJ IDEA 中打开此示例，并且在相同目录下有一个名为 “foo.txt” 的文件，那么可以在 “foo.txt” 上执行 <shortcut>Ctrl/Cmd+Click</shortcut> 并导航到该文件。
这之所以可行，是因为 IDE 识别了 `new File(...)` 的语义，并将其作为参数传递给方法的字符串字面量中的引用贡献出来。

通常，引用可以贡献给没有自身引用的元素，例如字符串字面量和注释。
引用也常常被贡献到非代码文件中，例如 XML 或 JSON。

贡献引用是扩展现有语言最常见的方式之一。
例如，插件可以为 Java 代码贡献引用，即使 Java PSI 是平台的一部分，而不是插件中定义的。

Implement [`PsiReferenceContributor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReferenceContributor.java) registered in <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.psi.referenceContributor"/></include>.

属性 `language` 应设置为该贡献者适用的语言 ID。
使用 [元素模式](element_patterns.md) 在对 `PsiReferenceRegistrar.registerReferenceProvider()` 的调用中明确指定贡献引用的具体位置。

参阅 [引用贡献者教程](reference_contributor.md)。

## 具有可选或多个解析结果的引用 {id="references-with-optional-or-multiple-resolve-results"}

在最简单的情况下，引用解析到单个元素，如果解析失败，则说明代码有误，IDE 需要将其标为错误。
然而，存在一些情况是不同的。

第一种情况是 *软引用*。
请参阅上述 `new File("foo.txt")` 示例。
如果 IDE 无法找到文件 "foo.txt"，并不意味着需要标为错误——也许该文件仅在运行时可用。
这些引用返回 `true` 来自 `PsiReference.isSoft()` 方法，然后可以在检查/注解器中完全跳过高亮显示或使用较低的严重性。

第二种情况是 *多变引用*。
考虑一个 JavaScript 程序。
JavaScript 是一种动态类型语言，因此 IDE 无法始终精确确定特定位置调用的是哪个方法。
为处理这种情况，它提供了一种可以解析到多个可能元素的引用。
这些引用实现了 [`PsiPolyVariantReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiPolyVariantReference.java)。

为解析一个 `PsiPolyVariantReference`，调用其 `multiResolve()` 方法。
调用返回一个 [`ResolveResult`](%gh-ic%/platform/core-api/src/com/intellij/psi/ResolveResult.java) 对象数组。
每个对象标识一个 PSI 元素，并指定结果是否有效。
例如，假设有多个 Java 方法重载，而调用的参数与任何重载都不匹配。
在这种情况下，`multiResolve()` 为所有重载返回 `ResolveResult` 对象，而 `isValidResult()` 为它们全部返回 `false`。

## 查找引用 {id="searching-for-references"}

解析引用意味着从使用位置导航到对应的声明位置。
要在相反方向进行导航——从声明到其使用位置——请执行一个 _references search_（引用搜索）。

要使用 [`ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java) 进行搜索，请指定要搜索的元素，可选地指定其他参数，例如引用需要搜索的作用域。
创建的 [`Query`](%gh-ic%/platform/core-api/src/com/intellij/util/Query.kt) 允许一次性获取所有结果，或逐个遍历结果。
后者允许在找到第一个（匹配）结果时立即停止处理。
请参阅 [](queries_and_query_executors.md) 以获取详细信息，并为搜索贡献额外的引用。

## 实现引用 {id="implementing-references"}

请参阅 [指南](references_and_resolve.md) 及相应的 [教程](reference_contributor.md) 以获取更多信息。
