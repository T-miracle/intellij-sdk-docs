<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 跳转到类和跳转到符号

<link-summary>“跳转到类/符号”贡献者可实现快速搜索和导航到类与符号。</link-summary>

<tldr>

**产品帮助**：[全局搜索](https://www.jetbrains.com/help/idea/searching-everywhere.html)

</tldr>

自定义语言插件可以将其菜单项添加到用户选择 <ui-path>Navigate | Class</ui-path> 或 <ui-path>Navigate | Symbol</ui-path> 操作时显示的列表中。

提供 [`ChooseByNameContributorEx`](%gh-ic%/platform/lang-impl/src/com/intellij/navigation/ChooseByNameContributorEx.java) 的实现（分别需要为 <control>Class</control> 和 <control>Symbol</control> 提供独立实现），
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.gotoClassContributor"/></include> 或 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.gotoSymbolContributor"/></include> 中注册它们。

每个 `ChooseByNameContributorEx` 实现必须提供以下方法：
* `processNames(@NotNull Processor<? super String> processor, @NotNull GlobalSearchScope scope, @Nullable IdFilter filter)`

  向处理器提供指定作用域内所有可用名称的完整列表，IDE 将根据用户在对话框中输入的文本对该列表进行过滤。
  使用 [索引](indexing_and_psi_stubs.md) 获取匹配候选项被强烈推荐，以提升性能。
* `processElementsWithName(String name, Processor<? super NavigationItem> processor, FindSymbolParameters parameters)`

  为处理器提供一组 [`NavigationItem`](%gh-ic%/platform/core-api/src/com/intellij/navigation/NavigationItem.java) 实例（通常为 [`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java)）列表，这些实例匹配给定的名称和参数。
  处理的 `NavigationItem` 指定了当从列表中选择特定项目时应跳转的目标位置。

**示例：**
- [自定义语言支持教程：跳转到符号贡献者](go_to_symbol_contributor.md)
