<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PSI 元素

<link-summary>PSI 元素简介。</link-summary>

PSI（程序结构接口）文件表示一组 PSI 元素的层次结构（也称为 _PSI 树_）。
一个单个 [PSI 文件](psi_files.md)（本身就是一个 PSI 元素）可能在特定编程语言中暴露多个 PSI 树（参见 [](file_view_providers.md)）。
一个 PSI 元素本身可以拥有子 PSI 元素。

PSI 元素及其在单个 PSI 元素层面的操作被用来探索 IntelliJ 平台解释下的源代码内部结构。
例如，PSI 元素可以用于执行代码分析，如 [代码检查](https://www.jetbrains.com/help/idea/code-inspection.html) 或 [意图操作](https://www.jetbrains.com/idea/help/intention-actions.html)。

[`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 是 PSI 元素的通用基类。

> 针对特定语言的 PSI 类通常以语言前缀开头，例如 [`JsonArray`](%gh-ic%/json/gen/com/intellij/json/psi/JsonArray.java)。
>
> 由于多年前开发时并未计划支持其他语言，Java PSI API 使用了 `Psi` 前缀，例如 [`PsiIdentifier`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiIdentifier.java) 或 [`PsiElementFactory`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiElementFactory.java)。
> 请勿将 Java 与核心 PSI API 混淆。
>
> 要使用 Java PSI API，需在 Java 插件上启用 [添加依赖](plugin_dependencies.md)。

## 我该如何获取一个 PSI 元素？ {id="how-do-i-get-a-psi-element"}

| 上下文                        | API                                                                                                                                                                                                                                                                                                                                                                                                |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [操作](action_system.md)     | <p>[`AnActionEvent.getData(CommonDataKeys.PSI_ELEMENT)`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java)</p><p> 注意：如果当前有一个编辑器打开，且光标所在位置的元素是 [引用](psi_references.md)，那么此方法将返回解析引用的结果。</p>                                                                          |
| [PSI 文件](psi_files.md)       | <p>[`PsiFile.findElementAt(offset)`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java)- 此方法返回指定偏移量处的叶元素，通常是一个词法分析器令牌。请使用 `PsiTreeUtil.getParentOfType()` 来查找特定类型的元素。</p><p>[`PsiRecursiveElementWalkingVisitor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiRecursiveElementWalkingVisitor.java)</p> |
| [参阅](psi_references.md) | [`PsiReference.resolve()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java)                                                                                                                                                                                                                                                                                                       |

## 我可以对 PSI 元素做些什么？ {id="what-can-i-do-with-psi-elements"}

参阅 [](psi_cookbook.md) 和 [](modifying_psi.md)。
