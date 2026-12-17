<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 声明与引用
<primary-label ref="2020.3"/>

<link-summary>符号声明与引用概览。</link-summary>

> 该 API 目前处于开发阶段，因此仍处于实验性状态。
>
{style="warning"}

## 声明 {id="declarations"}

每个 [符号](symbols.md) 可能在零个或多个位置声明，例如：

- C# 分部类是具有多个声明的符号；
- 属性键是一个可能在多个文件中同时声明的符号；
- Java 的局部变量是一个具有单个声明的符号；
- 而一个文件是一个没有声明的符号；它只有引用。

PSI 元素中的声明是实现的
[`PsiSymbolDeclaration`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/PsiSymbolDeclaration.java).

为 PSI 元素中的声明报告，可以：

- 实现并注册
  [`PsiSymbolDeclarationProvider`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/PsiSymbolDeclarationProvider.java)
  在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.psi.declarationProvider"/> 中</include>
- 直接在 `PsiElement` 中实现 `PsiSymbolDeclaration`。

## 引用 {id="references"}

从 PSI 元素出发的引用是实现；
[`PsiSymbolReference`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/PsiSymbolReference.java).

`PsiSymbolReference` 的主要方法是 `resolveReference()`，它返回引用指向的符号集合，
加上额外数据。
如果无法解析引用，例如指向未定义的类，则返回空集合。
与 `resolveReference()` 方法相对应的是 `PsiSymbolReference.resolvesTo()`，
用于检查引用是否解析到指定的符号。
此方法仅在元素文本等于引用文本时，才可实现树遍历。

为了方便，如果引用可能仅解析到单个符号且无需额外数据，则可继承自
[`SingleTargetReference`](%gh-ic%/platform/core-api/src/com/intellij/model/SingleTargetReference.java).

### 自身引用 {id="own-references"}

自身引用是 PSI 元素中被语言视为引用的引用。

**示例：**
在 `x * 2`Java 表达式中表示 `x` 的 PSI 元素对本地 Java 变量 例如、`var x = 42` 具有自身引用，
因为这从 Java 语言的角度来看是一个引用，而 Java 语言支持使用它，例如用于代码分析。

为了由 `PsiElement` 提供自己的引用，请实现；
[`PsiElement.getOwnReferences()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 在 `PsiElement` 中的实现。
对于单个引用，使用 `Collections.singletonList()`。

### 外部引用 {id="external-references"}

外部引用是不被主机语言视为引用的引用。
语言支持不应依赖其存在或缺失，因为它们可能由其他插件提供。

**示例：**
从 Java 语言角度，表示 `"users.txt"` 在 `new File("users.txt")`Java 表达式中的 PSI 元素是一个字符串字面量，
但有一个插件知道这个字面量引用的是一个文件名，并提供了这样的引用。

外部引用可能被贡献给 PSI 元素
实现 [`PsiExternalReferenceHost`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/PsiExternalReferenceHost.java)。
为了允许其他插件贡献 `PsiElement` 的引用，请在 `PsiElement` 中实现 `PsiExternalReferenceHost`。
为了向现有的 `PsiExternalReferenceHost` 贡献外部引用，请实现并注册
[`PsiSymbolReferenceProvider`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/PsiSymbolReferenceProvider.java).

### 隐式引用 {id="implicit-references"}

隐式引用允许从引用定位到目标，但不支持反向操作。
从目标发起查找用法或重命名时，不会找到或修改这些引用。

**示例：**
在 Java 声明 `var x = new Person()` 中，关键字 `var` 隐式引用了推断出的类型。查找该类的用法时，无须把这个关键字列为一处用法。

同时，也是可能的：

- 通过 <shortcut>Ctrl-Click</shortcut> 在 `var` 上导航到类；
- 从当前引用的目标类启动重构（例如重命名）；
- 查看当前引用目标类的文档。

为提供隐式引用，需实现并注册
[`ImplicitReferenceProvider`](%gh-ic%/platform/core-api/src/com/intellij/model/psi/ImplicitReferenceProvider.java)
到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.psi.implicitReferenceProvider"/></include>。
