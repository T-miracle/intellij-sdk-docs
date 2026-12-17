<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 修改 PSI

<link-summary>创建、删除和修改 PSI 元素。</link-summary>

PSI 是源代码的读写表示，以元素树的形式对应源文件的结构。
PSI 可通过 *添加*、*替换* 和 *删除* PSI 元素进行修改。

为执行这些操作，可使用诸如 `PsiElement.add()`、`PsiElement.delete()`、`PsiElement.replace()` 等方法，或支持一次性处理多个元素的方法，以及指定元素在树中精确添加位置的方法。

与文档操作类似，PSI 修改必须在写操作和命令中包装（且只能在事件分派线程中执行）。
请参阅 [文章《Documents》](documents.md#what-are-the-rules-of-working-with-documents) 以了解命令和写操作的更多信息。

## 创建新的 PSI {id="creating-the-new-psi"}

要添加到树结构中或替换现有 PSI 元素的 PSI 元素，通常是从文本*创建*的。
大多数情况下，流程如下：

1. 使用 [`PsiFileFactory.createFileFromText()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFileFactory.java) 创建一个包含需要添加到树中或用于替换现有元素的代码结构的新文件。
   参阅 [](psi_files.md#how-do-i-create-a-psi-file)。
2. 遍历生成的树以定位所需元素，然后将其传递给 `add()` 或 `replace()`。

大多数语言提供了创建特定代码结构的工厂方法，以更方便地实现，例如：

* [`PsiJavaParserFacade`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiJavaParserFacade.java) 包含诸如 `createMethodFromText()` 等方法，该方法从给定文本创建 Java 方法
* [`SimpleElementFactory.createProperty()`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementFactory.java) 用于创建简单语言属性

在实现重构、[意图操作](code_intentions.md) 或与现有代码交互的 [快速修复](code_inspections_and_intentions.md) 检查时，传递给各种 `createFromText()` 方法的文本将结合硬编码片段和从现有文件中提取的代码片段。
对于小型代码片段（单个标识符），将现有代码中的文本追加到正在构建的代码片段文本中。
在这种情况下，请确保生成的文本在语法上是正确的。
否则，`createFromText()` 方法将抛出异常。

对于较大的代码片段，最好分步骤进行修改：

* 从文本创建一个替换树片段，为用户代码片段保留占位符；
* 将占位符替换为用户代码片段；
* 将原始源文件中的元素替换为替换树。

这样可以确保用户代码的格式得以保留，并且修改不会引入任何不必要的空白字符变化。
就像 IntelliJ 平台 API 中的其他地方一样，传递给 `createFileFromText()` 和其他 `createFromText()` 方法的文本必须仅使用 `\n` 作为行分隔符。

作为这种做法的一个示例，请参阅 `ComparingStringReferencesInspection` [示例](code_inspections.md) 中的快速修复：

```java
```
{src="comparing_string_references_inspection/src/main/java/org/intellij/sdk/codeInspection/ComparingStringReferencesInspection.java" include-symbol="applyFix"}

## 保持树结构一致性 {id="maintaining-tree-structure-consistency"}

PSI 修改方法不会限制最终树结构的构建方式。

例如，在处理 Java 类时，可以将一个 `for` 语句作为 `PsiMethod` 元素的直接子元素添加，即使 Java 解析器永远不会生成这种结构（`for` 语句始终是 `PsiCodeBlock` 的子元素），表示方法体。

会产生错误树结构的修改可能在初期看似有效，但最终会导致问题和异常。
因此，始终确保使用 PSI 修改操作构建的结构与解析创建代码时解析器所产生的结构完全一致。

为确保不引入不一致，应在修改 PSI 的操作测试中使用 `PsiTestUtil.checkFileStructure()`。
此方法确保构建的结构与解析器生成的结构相同。

## 空格和导入语句 {id="whitespaces-and-imports"}

在使用 PSI 修改函数时，不要从文本中单独创建空格节点（空格或换行符）。
相反，所有空格修改均由格式化器完成，其遵循用户选择的代码风格设置。
格式化在每次命令结束时自动执行，如需也可手动使用 [`CodeStyleManager.reformat(PsiElement)`](%gh-ic%/platform/core-api/src/com/intellij/psi/codeStyle/CodeStyleManager.java) 进行格式化。

同时，在处理 Java 代码（或具有类似导入机制的其他语言代码，如 Groovy 或 Python）时，请不要手动创建导入语句。
取而代之的是，在生成的代码中使用完全限定名，然后调用 [`JavaCodeStyleManager.shortenClassReferences()`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/codeStyle/JavaCodeStyleManager.java)（或对应代码语言的等效 API）。
这样可以确保导入语句根据用户的代码风格设置生成，并正确插入到文件的适当位置。

## PSI 与文档修改的结合 {id="combining-psi-and-document-modifications"}

在某些情况下，修改 PSI 后，需要对修改后的文档执行某个操作（例如，启动 [实时模板](live_templates.md)）。
为完成基于 PSI 的后续处理（如格式化）并提交文档更改，调用 [`PsiDocumentManager.doPostponedOperationsAndUnblockDocument()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDocumentManager.java)。
