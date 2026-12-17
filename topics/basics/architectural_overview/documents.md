<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 编辑器文档（Document）

<link-summary>文档简介 - 一个可编辑的 Unicode 字符序列，通常用于存储虚拟文件的内容。</link-summary>

一个 [`Document`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/Document.java) 是一个可编辑的 Unicode 字符序列，通常对应于一个 [虚拟文件](virtual_file.md) 的文本内容。

文档中的换行符始终被规范化为 `\n`。
IntelliJ 平台在加载和保存文档时，透明地处理编码和换行符转换。

## 如何获取一个 `Document`？ {id="how-do-i-get-a-document"}

| 上下文                         | API                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [操作](action_system.md)      | [`AnActionEvent.getData(CommonDataKeys.EDITOR).getDocument()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java)                                                                                                                                                                                                                                                                             |
| [PSI 文件](psi_files.md)        | [`PsiDocumentManager.getDocument()`/`getCachedDocument()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDocumentManager.java)                                                                                                                                                                                                                                                                                                  |
| [虚拟文件](virtual_file.md) | <p>[`FileDocumentManager.getDocument()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileEditor/FileDocumentManager.java)（如果之前未加载，则强制从磁盘加载文档内容）</p><p>[`FileDocumentManager.getCachedDocument()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileEditor/FileDocumentManager.java)（仅当打开或可能被修改的文档相关时使用）</p> |

## 我可以对一个 `Document` 做什么？ {id="what-can-i-do-with-a-document"}

它支持任何在“纯文本”级别访问或修改文件内容的操作（作为字符序列，而不是 [PSI](psi.md) 元素的树结构）。

## 一个 `Document` 从哪里来？ {id="where-does-a-document-come-from"}

`Document` 实例在某些操作需要访问文件内容时被创建（特别是，这需要用于为文件构建 PSI）。
此外，未与任何 [虚拟文件](virtual_file.md) 关联的文档实例也可以临时创建，例如表示对话框中文本编辑器字段的内容。

## `Document` 会持续多长时间？ {id="how-long-does-a-document-persist"}

文档实例从 `VirtualFile` 实例处被弱引用。
因此，如果一个 `Document` 实例未被修改且无人引用，它就可以被垃圾回收；如果之后再次访问文档内容，将创建一个新的实例。

> 将 `Document` 引用存储在插件的长期数据结构中会导致内存泄漏。
>
{style="warning"}

## 如何创建一个 `Document`？ {id="how-do-i-create-a-document"}

对于在磁盘上创建新文件，不要创建 `Document`，而是创建 PSI 文件并获取其 `Document`（参阅 [](psi_files.md#how-do-i-create-a-psi-file)）。
要创建一个未绑定任何内容的 `Document` 实例，请使用 [`EditorFactory.createDocument()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/EditorFactory.java)。

## 我该如何在文档发生变化时收到通知？ {id="how-do-i-get-notified-when-documents-change"}

* `Document.addDocumentListener()` 允许接收关于特定 `Document` 实例内容变化的通知。
* `EditorFactory.getEventMulticaster().addDocumentListener()` 允许接收关于所有打开文档内容变化的通知。
* 注册一个 [`FileDocumentManagerListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileEditor/FileDocumentManagerListener.java)[监听器](plugin_listeners.md) 或订阅 `AppTopics.FILE_DOCUMENT_SYNC` 到任意层级的总线，以在 `Document` 被保存或从磁盘重新加载时接收通知。

## 文档操作有哪些规则？ {id="what-are-the-rules-of-working-with-documents"}

通用 [读/写操作规则](threading_model.md#read-write-lock) 规则适用。
此外，任何修改文档内容的操作都必须被封装在命令（[`CommandProcessor.executeCommand()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/command/CommandProcessor.java)）中。
`executeCommand()` 调用可以嵌套，最外层的 `executeCommand()` 调用会被添加到撤销栈中。
如果在命令内同时修改多个文档，撤销该命令时，默认会向用户显示确认对话框。

如果对应于 `Document` 的文件是只读的（例如，未从版本控制系统检出），则文档修改将失败。
因此，在修改 `Document` 之前，必须调用 [`ReadonlyStatusHandler.ensureFilesWritable()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/ReadonlyStatusHandler.java) 来检出该文件。

所有传递给 `Document` 修改方法（`setText()`、`insertString()`、`replaceString()`）的文本字符串必须仅使用 `\n` 作为行分隔符。

参阅 [文本操作](working_with_text.md#safely-replacing-selected-text-in-the-document) 在“编辑器基础”教程中的说明。

## 是否有可用于处理文档的工具类？ {id="are-there-any-utilities-available-for-working-with-documents"}

[`DocumentUtil`](%gh-ic%/platform/core-impl/src/com/intellij/util/DocumentUtil.java) 包含用于 `Document` 处理的实用方法。
它们提供诸如特定行文本偏移量等信息。
这对于获取给定 `PsiElement` 的文本位置/偏移信息尤其有用。

## 如何标记一个区域为只读？ {id="how-can-i-mark-a-region-as-read-only"}

使用 `Document.createGuardedBlock()`。

[`EditorActionManager.setReadonlyFragmentModificationHandler()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionManager.java) 可用于自定义当用户尝试修改只读区域时的行为。
