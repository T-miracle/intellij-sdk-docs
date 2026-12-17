<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 安全删除重构

<link-summary>实现安全删除功能，以调整使用被删除元素的代码。</link-summary>

<tldr>

**产品帮助**：[安全删除](https://www.jetbrains.com/help/idea/safe-delete.html)

</tldr>

_安全删除_ 重构也基于与 [](rename_refactoring.md) 相同的 [](find_usages.md) 框架。

此外，为了支持 _安全删除_，插件需要实现两项内容：

* The
   [`RefactoringSupportProvider`](%gh-ic%/platform/refactoring/src/com/intellij/lang/refactoring/RefactoringSupportProvider.java)
   接口，在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.refactoringSupport"/></include> 中注册，以及 `isSafeDeleteAvailable()` 方法，该方法检查特定 PSI 元素是否支持 _Safe Delete_ 重构

* The
   [`PsiElement.delete()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java)
   方法用于该
   [`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java)
   _安全删除_ 可用的子类。
   删除 PSI 元素是通过从 AST 树中删除对应的底层 AST 节点来实现的（这反过来会使得与 AST 节点对应的文本范围从文档中被删除）。

**示例：**
[`delete()`](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/psi/impl/PropertyImpl.java) 在 [属性语言插件](%gh-ic%/plugins/properties) 中的实现

如果需要，可以通过 [`SafeDeleteProcessorDelegate`](%gh-ic%/platform/lang-impl/src/com/intellij/refactoring/safeDelete/SafeDeleteProcessorDelegate.java) 进一步自定义特定元素类型下 _Safe Delete_ 的执行方式（例如如何搜索引用）。

**示例：**
[`SafeDeleteProcessorDelegate`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/refactoring/PropertiesFilesSafeDeleteProcessor.java) 在 [属性语言插件](%gh-ic%/plugins/properties) 中的实现
