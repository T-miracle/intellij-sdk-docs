<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 导航

<link-summary>实现对解析符号或其他 PSI 元素的导航。</link-summary>
<primary-label ref="2020.3"/>

> 此 API 目前处于开发阶段，因此仍处于实验性状态。
>
{style="warning"}

<ui-path>Navigate | Declaration or Usages</ui-path> 操作会经过多个步骤完成。

## 直接导航 {id="direct-navigation"}

直接导航是从 `PsiElement` 到另一个 `PsiElement` 的导航，
例如从 `break` 关键字导航到 Java 循环的末尾，且不显示任何弹出窗口。

为了提供 `PsiElement` 直接导航，需实现并注册
[`DirectNavigationProvider`](%gh-ic%/platform/core-api/src/com/intellij/navigation/DirectNavigationProvider.java)
到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.directNavigationProvider"/></include>。

## 符号导航 {id="symbol-navigation"}

如果在光标位置没有可用的直接导航，则 IntelliJ 平台将进行 `Symbol` 导航。
在此步骤中，IntelliJ 平台根据目标符号计算导航目标，
而这些目标符号是通过解析一个 [引用](declarations_and_references.md#references) 获得的。
如果一个符号有多个目标符号或多个导航目标定义，
那么 IDE 会显示导航弹出窗口，询问用户要前往何处。

[`NavigationTarget`](%gh-ic%/platform/core-api/src/com/intellij/platform/backend/navigation/NavigationTarget.java)
它本质上是一对 `Navigatable`
和 [`TargetPresentation`](%gh-ic%/platform/core-api/src/com/intellij/platform/backend/presentation/TargetPresentation.kt)
的实例（前往的位置和弹出窗口中显示的内容）。

通过 `Symbol` 提供导航目标，可以：
- 实现并注册
  [`SymbolNavigationProvider`](%gh-ic%/platform/core-api/src/com/intellij/navigation/SymbolNavigationProvider.java)
  在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.symbolNavigation"/></include> 中；
- 或实现
  [`NavigatableSymbol`](%gh-ic%/platform/core-api/src/com/intellij/navigation/NavigatableSymbol.java)
  在 `Symbol` 中。

## 显示用法 {id="showing-usages"}

如果没有可用的导航目标，IntelliJ 平台会查找目标符号的用法。
目标符号可以通过解析 [引用](declarations_and_references.md#references) 或从 [声明](declarations_and_references.md#declarations) 中获取。

> 上述扩展点的现有实现可以在 [IntelliJ Platform Explorer](explore_api.md#search-the-intellij-platform-explorer) 中找到。
>
{style="note"}
