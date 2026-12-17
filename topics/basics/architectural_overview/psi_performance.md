<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PSI 性能

<link-summary>使用 PSI 时的性能提示。</link-summary>

参阅 [](threading_model.md#avoiding-ui-freezes) 和 [](indexing_and_psi_stubs.md#improving-indexing-performance)。

> [IDE 性能](https://plugins.jetbrains.com/plugin/15104-ide-perf) 插件提供了实时性能诊断工具，包括用于 [`CachedValue`](#cache-results-of-heavy-computations) 指标的专用视图。

## 避免重复调用 PSI 获取方法 {id="avoid-repeated-calls-of-psi-getters"}

PSI 存在大量时间与空间的权衡。
IDE 内存中存在大量 PSI 元素，因此 IntelliJ 平台和语言插件努力将其保持紧凑，内部存储的数据极少。
因此，每次调用 `PsiElement` 及其子类的 getter 方法时，许多内容都会被重新计算。
它们不会存储在 `PsiElement` 的字段中。

例如，考虑以下 Java 表达式：

```java
String.format("Hello, %s!", name);
```

它的（简化版）PSI 如下所示：

```text
PsiMethodCallExpression:String.format("Hello, %s!", name)
  PsiReferenceExpression:String.format
  PsiExpressionList
    PsiJavaToken:LPARENTH
    PsiLiteralExpression:"Hello, %s!"
    PsiJavaToken:COMMA
    PsiReferenceExpression:name
    PsiJavaToken:RPARENTH
```

假设插件代码接收到了 `PsiMethodCallExpression call`，并需要获取此方法调用传入的第一个和最后一个表达式。
这可以通过 `methodCall.getArgumentList().getExpressions()` 完成，其操作如下：
1. `getArgumentList()` 遍历子元素的链表，查找类型匹配的元素（在此情况下为 `PsiExpressionList`）
2. `getExpressions()` 遍历子节点以查找所有表达式（`PsiExpression` 中的元素），然后分配一个目标大小的数组，再遍历子节点一次以填充该数组。

这些 `get*()` 方法并非简单地返回一个可直接获取的值——在使用 PSI 时请牢记这一点。

通常应避免连续调用相同方法。
更好的做法是将结果存储在局部变量中。

查找方法调用中传入的第一个和最后一个表达式参数可以这样实现：

<compare type="top-bottom" first-title="低效实现" second-title="优化后">

```java
PsiExpression first = call.getArgumentList().getExpressions()[0];
int lastIndex = call.getArgumentList().getExpressionCount() - 1;
PsiExpression last = call.getArgumentList().getExpressions()[lastIndex];
```

```java
PsiExpression[] expressions = call.getArgumentList().getExpressions();
PsiExpression first = expressions[0];
PsiExpression last = expressions[expressions.length - 1];
```

</compare>

## 避免 `PsiElement` 的昂贵方法 {id="avoid-expensive-methods-of-psielement"}

避免 `PsiElement` 中在深层树结构下性能较差的方法。

`getText()` 会遍历给定元素下的整个树并拼接字符串，请改用 `textMatches()`。

`getTextRange()`、`getContainingFile()` 和 `getProject()` 会从当前节点向上遍历到文件根节点，而在极度嵌套的树结构中可能耗时较长。
如果只需要 PSI 元素的长度，则使用 `getTextLength()`。

`getContainingFile()` 和 `getProject()` 通常可以在每个任务中计算一次，并存储在字段中或通过参数传递。

此外，诸如 `getText()`、`getNode()` 或 `getTextRange()` 这样的方法需要 AST，而访问 AST 可能是一项昂贵的操作，详情请参阅下一部分。

## 避免使用多个 PSI 树/文档 {id="avoid-using-many-psi-treesdocuments"}

避免同时将过多解析的树或文档加载到内存中。
理想情况下，内存中仅应包含编辑器中打开的文件的 AST 节点。
解析或高亮所需的其他内容都可以通过 PSI 接口访问。底层实现应 [使用存根](stub_indexes.md)，以减少 CPU 和内存开销。

如果所需信息量很大、很少用到，或者插件无法控制目标语言的 PSI 实现，存根可能并不适用。此时可以创建 [自定义索引或文件摘要（Gist）](indexing_and_psi_stubs.md)。

为确保 AST 不被意外加载，在生产环境中使用 [`AstLoadingFilter`](%gh-ic%/platform/core-api/src/com/intellij/util/AstLoadingFilter.java)，在测试中使用 `PsiManagerEx.setAssertOnFileLoadingFilter()`。

这同样适用于文档：仅应加载在编辑器中打开的文档。
通常情况下，文档内容不应被需要（因为大多数信息均可从 PSI 获取）。
如果确实需要文档内容，考虑将信息保存到一个 [自定义索引或文件摘要（Gist）](indexing_and_psi_stubs.md) 中，以便后续更高效地获取。
如果仍然需要文档内容，则至少确保它们逐个加载，而不是通过强引用持有，以便垃圾回收器能尽快释放内存。

## 缓存重型计算的结果 {id="cache-results-of-heavy-computations"}

如 `PsiElement.getReference()`（以及 `getReferences()`）、`PsiReference.resolve()`（以及 `multiResolve()` 和其他等效形式）或表达式类型计算、类型推断结果、控制流图等方法调用可能代价高昂。
为了避免多次支付此类开销，可以将这些计算结果进行缓存并复用。
通常，使用 [`CachedValuesManager`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/CachedValuesManager.java) 创建的 [`CachedValue`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/CachedValue.java) 适用于此目的。

如果缓存信息仅依赖于当前 PSI 元素的子树（且不依赖其他内容：如解析结果或其他文件），则应在 `PsiElement` 的实现中以字段形式缓存，并在 `ASTDelegatePsiElement.subtreeChanged()` 的重写中清除缓存。

### 将 `ProjectRootManager` 作为依赖项使用
{id="projectRootManagerDependency"}

<primary-label ref="2024.1"/>

平台不再在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 完成时递增根变更修改跟踪器。
如果缓存值使用了 [`ProjectRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectRootManager.java) 作为依赖项
（在没有 [`PsiModificationTracker`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiModificationTracker.java) 的情况下）
并且同时依赖于 [索引](indexing_and_psi_stubs.md)，必须添加对
[`DumbService`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbService.kt) 必须添加。
