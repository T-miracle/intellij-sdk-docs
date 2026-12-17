<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 文件视图提供者

<link-summary>在单个文件中处理多种语言的 PSI 树。</link-summary>

文件视图提供者（[`FileViewProvider`](%gh-ic%/platform/core-api/src/com/intellij/psi/FileViewProvider.java)）管理对单个文件中多个 PSI 树的访问。

例如，JSPX 页面包含其 Java 代码的独立 PSI 树（`PsiJavaFile`），XML 代码的独立树（`XmlFile`），以及整个 JSP 的独立树（[`JspFile`](%gh-ic%/java/jsp-openapi/src/com/intellij/psi/jsp/JspFile.java)）。

每个 PSI 树覆盖文件的全部内容，并在不同语言内容所在位置包含特殊的“外层语言元素”。

一个 `FileViewProvider` 实例对应一个 `VirtualFile`，一个 `Document`，并且可以检索多个 `PsiFile` 实例。

## 如何获取一个 `FileViewProvider`？ {id="how-do-i-get-a-fileviewprovider"}

| 上下文                         | API                                                                                                                    |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------|
| [PSI 文件](psi_files.md)        | [`PsiFile.getViewProvider()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java)                             |
| [虚拟文件](virtual_file.md) | [`PsiManager.getInstance(project).findViewProvider()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiManager.java) |

## 我可以对一个 `FileViewProvider` 做什么？ {id="what-can-i-do-with-a-fileviewprovider"}

* 要获取文件中存在 PSI 树的所有语言集合：`fileViewProvider.getLanguages()`
* 要获取特定语言的 PSI 树：`fileViewProvider.getPsi(language)`。
  例如，要获取 XML 的 PSI 树，使用 `fileViewProvider.getPsi(XMLLanguage.INSTANCE)`。
* 要在文件指定偏移位置找到特定语言的元素：`fileViewProvider.findElementAt(offset, language)`

## 我该如何扩展 `FileViewProvider`？ {id="how-do-i-extend-the-fileviewprovider"}

要创建一个具有多种嵌入式树（不同语言）的文件类型，插件必须包含对 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileType.fileViewProviderFactory"/></include> 的扩展。

实现 [`FileViewProviderFactory`](%gh-ic%/platform/core-api/src/com/intellij/psi/FileViewProviderFactory.java) 并从 `createFileViewProvider()` 方法返回自定义 `FileViewProvider` 实现。

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册如下：

```xml
<extensions defaultExtensionNs="com.intellij">
  <fileType.fileViewProviderFactory
      filetype="$FILE_TYPE$"
      implementationClass="com.example.MyFileViewProviderFactory"/>
</extensions>
```

其中 `$FILE_TYPE$` 指向正在创建的文件类型（例如，“JSF”）。
