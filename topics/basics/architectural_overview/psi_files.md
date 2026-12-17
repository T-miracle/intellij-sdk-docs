<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PSI 文件

<link-summary>PSI 文件以特定编程语言的元素层次结构表示文件内容。</link-summary>

PSI（程序结构接口）文件是表示文件内容为特定编程语言元素层次结构的结构的根节点。

[`PsiFile`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java) 是所有 PSI 文件的通用基类，而特定语言的文件通常由其子类表示。
例如，[`PsiJavaFile`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiJavaFile.java) 表示一个 Java 文件，而 [`XmlFile`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlFile.java) 表示一个 XML 文件。

与 [虚拟文件](virtual_file.md) 和 [文档](documents.md) 不同，后者具有应用范围（即使打开多个项目，每个文件也由同一个
[`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java) 实例表示），PSI 具有 [项目](project.md) 范围：
如果一个文件属于多个同时打开的项目，则该文件由多个 `PsiFile` 实例表示。

## 如何获取一个 PSI 文件？ {id="how-do-i-get-a-psi-file"}

| 上下文                         | API                                                                                                                                                                                                                                                                                                                                    |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [操作](action_system.md)      | [`AnActionEvent.getData(CommonDataKeys.PSI_FILE)`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java)                                                                                                                                                                                            |
| [Document](documents.md)        | [`PsiDocumentManager.getPsiFile()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDocumentManager.java)                                                                                                                                                                                                                            |
| [PSI 元素](psi_elements.md)  | [`PsiElement.getContainingFile()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java)（如果 PSI 元素不在文件中，则可能返回 `null`）                                                                                                                                                                   |
| [虚拟文件](virtual_file.md) | [`PsiManager.findFile()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiManager.java), [`PsiUtilCore.toPsiFiles()`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiUtilCore.java)                                                                                                                                          |
| 文件名                       | 通过 [`FilenameIndex.getVirtualFilesByName()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FilenameIndex.java) 和 [`PsiManager.findFile()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiManager.java) 或 [`PsiUtilCore.toPsiFiles()`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiUtilCore.java) 定位 |

## 我可以对 PSI 文件做什么？ {id="what-can-i-do-with-a-psi-file"}

大多数有趣的操作修改都是在单个 PSI 元素层面进行的，而不是对整个文件进行操作。

要遍历文件中的元素，请使用

```java
psiFile.accept(new PsiRecursiveElementWalkingVisitor() {
  // visitor implementation ...
});
```

参阅 [](navigating_psi.md)。

## PSI 文件从哪里来？ {id="where-does-a-psi-file-come-from"}

由于 PSI 是语言相关的，PSI 文件是通过 [`Language`](%gh-ic%/platform/core-api/src/com/intellij/lang/Language.java) 实例创建的：

```java
LanguageParserDefinitions.INSTANCE
    .forLanguage(MyLanguage.INSTANCE)
    .createFile(fileViewProvider);
```

与 [文档](documents.md) 类似，PSI 文件在访问特定文件的 PSI 时按需创建。

## PSI 文件会持续多长时间？ {id="how-long-do-psi-files-persist"}

与文档类似，PSI 文件从相应的 `VirtualFile` 实例中弱引用，如果无人引用，则可以被垃圾回收。

## 如何创建一个 PSI 文件？ {id="how-do-i-create-a-psi-file"}

[`PsiFileFactory.createFileFromText()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFileFactory.java) 会创建一个包含指定内容的内存中的 PSI 文件。

要将 PSI 文件保存到磁盘，请使用其父目录的 [`PsiDirectory.add()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDirectory.java)。

## 如何在 PSI 文件发生变化时收到通知？ {id="how-do-i-get-notified-when-psi-files-change"}

使用 `PsiManager.addPsiTreeChangeListener()` 来接收关于项目 PSI 树所有变更的通知。
另一种方式是注册 [`PsiTreeChangeListener`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiTreeChangeListener.java)
到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.psi.treeChangeListener"/></include>。

> 请参阅 [`PsiTreeChangeEvent`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiTreeChangeEvent.java) Javadoc 以了解处理 PSI 事件时的常见问题。
>
{style="note"}

## 如何扩展 PSI？ {id="how-do-i-extend-psi"}

PSI 可通过自定义语言插件扩展以支持额外语言。
有关开发自定义语言插件的详细信息，请参阅 [](custom_language_support.md) 参考指南。

## 使用 PSI 时有哪些规则？ {id="what-are-the-rules-for-working-with-psi"}

对 PSI 文件内容的任何修改都会反映在文档中，因此所有 [处理文档的规则](documents.md#what-are-the-rules-of-working-with-documents)（读/写操作、命令、只读状态处理）均生效。
