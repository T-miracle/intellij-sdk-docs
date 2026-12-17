<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 虚拟文件

<link-summary>虚拟文件表示虚拟文件系统提供的本地或远程文件。</link-summary>

一个 [`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java)（VF）是 IntelliJ 平台对 [虚拟文件系统（VFS）](virtual_file_system.md) 中文件的表示。

大多数情况下，虚拟文件是本地文件系统中的文件。
然而，IntelliJ 平台支持多种可插拔的文件系统实现，因此虚拟文件也可以表示 JAR 文件中的类、从版本控制仓库加载的旧文件版本等。

VFS 层只处理二进制内容。
一个 `VirtualFile` 的内容被当作字节流处理，但编码和行分隔符等概念在更高层级的系统中处理。

## 我如何获取一个虚拟文件？ {id="how-do-i-get-a-virtual-file"}

| 上下文                    | API                                                                                                                                                                                                                                                                                                                                           |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [操作](action_system.md) | <p>[`AnActionEvent.getData(PlatformDataKeys.VIRTUAL_FILE)`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java)</p><p>[`AnActionEvent.getData(PlatformDataKeys.VIRTUAL_FILE_ARRAY)`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java) 用于多选操作</p> |
| [Document](documents.md)   | [`FileDocumentManager.getFile()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileEditor/FileDocumentManager.java)                                                                                                                                                                                                                     |
| [PSI 文件](psi_files.md)   | [`PsiFile.getVirtualFile()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiFile.java)（如果 PSI 文件仅存在于内存中，可能返回 `null`）                                                                                                                                                                                           |
| 文件名                  | [`FilenameIndex.getVirtualFilesByName()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FilenameIndex.java)                                                                                                                                                                                                                       |
| 本地文件系统路径     | <p>[`LocalFileSystem.findFileByIoFile()`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/LocalFileSystem.java)</p><p>[`VirtualFileManager.findFileByNioPath()`/`refreshAndFindFileByNioPath()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java)</p>                                               |

## 我能用它做什么？ {id="what-can-i-do-with-it"}

可用典型文件操作，例如遍历文件系统、获取文件内容、重命名、移动或删除。
递归遍历应使用 `VfsUtilCore.iterateChildrenRecursively()` 来防止因递归符号链接导致的无限循环。

## 它来自哪里？ {id="where-does-it-come-from"}

VFS 是通过从项目根目录开始向上向下扫描文件系统逐步构建的。
VFS _刷新_ 操作会检测文件系统中出现的新文件。
可以通过 `VirtualFileManager.syncRefresh()`/`asyncRefresh()` 或 `VirtualFile.refresh()` 程序化地触发刷新操作。
当文件系统监视器接收到文件系统变更通知时，也会触发 VFS 刷新。

通过 IntelliJ 平台 API 访问由外部工具刚创建的文件时，可能需要执行 VFS 刷新。

## 虚拟文件会持续多久？ {id="how-long-does-a-virtual-file-persist"}

磁盘上的某个特定文件在整个 IDE 进程生命周期内由相等的 `VirtualFile` 实例表示。
可能存在多个对应于同一文件的实例，它们可以被垃圾回收。

该文件是一个 [`UserDataHolder`](%gh-ic%/platform/util/src/com/intellij/openapi/util/UserDataHolder.java)，用户数据在这些相等实例之间共享。
如果文件被删除，其对应的 `VirtualFile` 实例将变为无效（`isValid()` 返回 `false`），相关操作将引发异常。

## 如何创建一个虚拟文件？ {id="how-do-i-create-a-virtual-file"}

通常情况下，无需这样做。
一般而言，文件是通过 [PSI API](psi.md) 或通过常规的 [`java.io.File`](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/io/File.html) API 创建的。

如果需要通过 VFS 创建文件，请使用 `VirtualFile.createChildData()` 创建一个 `VirtualFile` 实例，并使用 `VirtualFile.setBinaryContent()` 向文件中写入一些数据。

## `VirtualFile` 的变更在何时被持久化到磁盘，并从磁盘加载到 VFS 中？ {id="when-are-virtualfile-changes-persisted-on-disk-and-loaded-from-disk-to-vfs"}

自 2026.2 版本起，对 `VirtualFile`（`getOutputStream()` 或 `setBinaryContent()`）的更改可能会与底层文件存在一定延迟——实际的 I/O 操作被推迟并异步执行。

由于内容写入的 I/O 操作被移出外围的写操作，外围的写操作完成得更快，从而减少了 UI 的冻结。
I/O 的推迟对通过 VFS 的访问是不可见的——VFS 会维持更新已完全完成的假象，即使更新仍在进行中。
然而，如果同一个文件通过绕过 VFS 的方式访问，例如直接使用 `java.io`/`java.nio` API 或从外部进程访问，它可能是可见的。
为了确保更改已被强制应用——例如，从外部进程读取新文件内容——请使用 [`ManagingFS.getInstance().flushPendingUpdates()`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/newvfs/ManagingFS.java)（在写操作之外）。

基础文件的更改也会以某种（通常较短）延迟传递到 VFS。
可以使用 `VirtualFile.refresh()` 来确保这些更改被察觉。
这可能会引入显著延迟，因此使用时需谨慎。
关于刷新的更多详情请参阅 [虚拟文件系统（VFS）](virtual_file_system.md#synchronous-and-asynchronous-refreshes)。

## 如何在 VFS 变更时收到通知？ {id="how-do-i-get-notified-when-vfs-changes"}

> 请参阅 [](virtual_file_system.md#virtual-file-system-events) 以获取重要细节。
>
{style="note"}

实现 [`BulkFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/newvfs/BulkFileListener.java) 并订阅 [消息总线](messaging_infrastructure.md) 主题 `VirtualFileManager.VFS_CHANGES`。
例如：

```java
project.getMessageBus().connect().subscribe(
    VirtualFileManager.VFS_CHANGES,
    new BulkFileListener() {
      @Override
      public void after(@NotNull List<? extends VFileEvent> events) {
        // handle the events
      }
    });
```

请参阅 [消息基础设施](messaging_infrastructure.md) 和 [插件监听器](plugin_listeners.md) 以获取更多详情。

对于非阻塞的替代方案，请参阅 [`AsyncFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/AsyncFileListener.java)。

## 是否有用于分析和操作虚拟文件的工具？ {id="are-there-any-utilities-for-analyzing-and-manipulating-virtual-files"}

[`VfsUtil`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/VfsUtil.java) 和 [`VfsUtilCore`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VfsUtilCore.java) 提供了用于分析虚拟文件系统中文件的工具方法。

为了存储大量虚拟文件，请使用专用的 `VfsUtilCore.createCompactVirtualFileSet()` 方法。

使用 [`ProjectLocator`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/ProjectLocator.kt) 来查找包含给定虚拟文件的项目。

## 如何扩展 VFS？ {id="how-do-i-extend-vfs"}

为了提供替代的文件系统实现（例如 FTP 文件系统），请实现 [`VirtualFileSystem`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileSystem.java)（很可能还需配合 `VirtualFile`），
并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.virtualFileSystem"/></include> 注册该实现。

为了参与本地文件系统中操作的处理（例如，在开发版本控制系统集成时需要自定义重命名/移动处理），请实现 [`LocalFileOperationsHandler`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/LocalFileOperationsHandler.java) 并通过 `LocalFileSystem.registerAuxiliaryFileOperationsHandler()` 注册它。

## 使用 VFS 时有哪些规则？ {id="what-are-the-rules-for-working-with-vfs"}

请参阅 [](virtual_file_system.md) 以获取 VFS 架构和使用指南的详细说明。

## 如何在文件中存储额外的元数据？ {id="how-can-i-store-additional-metadata-in-files"}

参阅：
- [`FilePropertyPusher`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/impl/FilePropertyPusher.java)
- [`FileAttribute`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/newvfs/FileAttribute.java)
