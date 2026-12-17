<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 虚拟文件系统

<link-summary>虚拟文件系统是一种抽象，允许对本地、远程或自定义文件存储进行操作。</link-summary>

虚拟文件系统（VFS）是 IntelliJ 平台的一个组件，它封装了平台对以 [虚拟文件](virtual_file.md) 表示的文件进行操作的大部分活动。

它具有以下主要目的：

* 提供一个通用的文件操作 API，无论文件实际位于何处（硬盘上、归档中、HTTP 服务器上等）
* 跟踪文件修改，并在检测到变更时提供文件的旧版和新版内容。
* 提供与 VFS 中文件进行 [关联额外的持久化数据](virtual_file.md#how-can-i-store-additional-metadata-in-files) 的可能性。

为了实现后两个功能，VFS 管理着用户硬盘内容的_持久快照_。
快照仅存储通过 VFS API 至少请求过一次的文件，并异步更新以匹配磁盘上的变更。

快照是应用级别的，而非项目级别的——因此，如果某个文件（例如 JDK 中的类）被多个项目引用，其内容仅会存储一份在 VFS 中。

所有 VFS 访问操作均通过快照进行。

如果通过 VFS API 请求某些信息，而该信息在快照中不可用，则从磁盘加载并存储到快照中。
如果信息在快照中可用，则返回快照数据。
文件内容以及目录中文件列表仅在特定信息被访问时才存储在快照中。
否则，仅存储文件元数据，如名称、长度、时间戳、属性等。

> 这意味着 IntelliJ 平台 UI 中显示的文件系统状态和文件内容来自快照，可能与磁盘的实际内容不一致。
> 例如，在某些情况下，删除的文件可能在 UI 中仍可见一段时间，直到 IntelliJ 平台检测到删除操作。
>
{style="note"}

快照在 _刷新操作_ 中从磁盘更新，这些操作通常异步进行。
通过 VFS 所有写操作都是同步的 - 即内容会立即保存到磁盘。

一次刷新操作会将 VFS 部分状态与磁盘实际内容同步。
刷新操作由 IntelliJ 平台或插件代码显式调用 - 即当文件在 IDE 运行时被磁盘修改，该变更不会立即被 VFS 捕获。
VFS 将在下次刷新操作中更新，该操作包含其作用域内的文件。

IntelliJ 平台在启动时会异步刷新整个项目内容。
默认情况下，当用户从其他应用切换到它时，会触发一次刷新操作。
但用户仍可通过 <ui-path>Settings | Appearance & Behavior | System Settings | Synchronize external changes\[...]</ui-path> 关闭此功能。

在 Windows、Mac 和 Linux 上，会启动一个原生文件监视进程，该进程从文件系统接收文件变更通知，并将这些通知上报给 IntelliJ 平台。
如果存在文件监视器，刷新操作仅检查文件监视器报告为已变更的文件。
如果没有文件监视器存在，刷新操作将遍历刷新作用域内的所有目录和文件。

> 调用 [内部操作](internal_actions_intro.md) <ui-path>Tools | Internal Actions | VFS | Show Watched VFS Roots</ui-path> 可查看当前项目中所有注册的根路径。
>

刷新操作基于文件时间戳进行。
如果文件内容被修改，但时间戳保持不变，IntelliJ 平台将不会检测到内容更新。

目前尚无机制可从快照中移除文件。
如果文件曾被加载过，它将一直保留在其中，除非从磁盘上被删除，且在其父目录上执行过一次刷新操作。

VFS 本身不会遵守在 <ui-path>Settings | Editor | File Types</ui-path> 中列出的忽略文件以及在 <ui-path>Project Structure | Modules | Sources | Excluded</ui-path> 中列出的忽略文件夹和排除文件夹。
如果应用程序代码访问了这些文件，VFS 将加载并返回其内容。
在大多数情况下，被忽略的文件和被排除的文件夹必须由更高层级的代码跳过处理。

在 IntelliJ 平台 IDE 运行实例的生命周期内，多个 `VirtualFile` 实例可能对应同一个磁盘文件。
它们是相等的，具有相同的 `hashCode`，并共享用户数据。

## 同步与异步刷新 {id="synchronous-and-asynchronous-refreshes"}

从调用者的角度来看，刷新操作可以是同步的或异步的。
实际上，刷新操作是根据其自身的线程策略执行的。
同步标志仅表示调用线程将在刷新操作（该操作很可能在另一个线程上运行）完成前被阻塞。

同步和异步刷新都可以从任意线程发起。
如果从后台线程触发刷新操作，调用线程不得持有读锁，否则将导致死锁。
请参阅 [IntelliJ 平台架构概览](threading_model.md) 以了解线程模型和读/写操作的详细信息。

相同的线程要求也适用于如 [`LocalFileSystem.refreshAndFindFileByPath()`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/LocalFileSystem.java) 这样的函数，该函数在快照中未找到指定路径的文件时会执行部分刷新。

在几乎所有情况下，使用异步刷新都是强烈推荐的。
如果有代码需要在刷新完成后执行，应将其作为 `postRunnable` 参数传递给刷新方法之一：

* [`RefreshQueue.createSession()`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/newvfs/RefreshQueue.kt)
* [`VirtualFile.refresh()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java)

在某些情况下，同步刷新可能导致死锁，具体取决于调用刷新操作的线程持有的 [锁](threading_model.md#read-write-lock)。

## 虚拟文件系统事件 {id="virtual-file-system-events"}

在虚拟文件系统中发生的所有变更（无论是由于刷新操作还是由用户行为引起）都会作为 _虚拟文件系统事件_ 报告。
VFS 事件始终在事件分派线程中触发，并在写操作中执行。

监听 VFS 事件最高效的方式是实现 [`BulkFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/newvfs/BulkFileListener.java)，并将其订阅到 [`VirtualFileManager.VFS_CHANGES`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java) 主题上。
也提供了非阻塞版本的 [`AsyncFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/AsyncFileListener.java)。
请参阅 [](virtual_file.md#how-do-i-get-notified-when-vfs-changes) 以获取实现细节。

> VFS 监听器是应用级别的，将接收所有由用户打开的项目中发生的变更事件。
> 监听器可能需要过滤掉与自身任务无关的事件（例如通过 [`ProjectFileIndex.isInContent()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java)）。
>
{style="warning"}

VFS 事件在每次变更前后都会发送，且在“之前”事件中可以访问文件的旧内容。
请注意，由刷新引发的事件是在磁盘上的更改已经发生之后发送的。
因此，当监听器处理 `beforeFileDeletion` 事件时，例如，文件已经从磁盘上被删除了。
然而，它仍然存在于 VFS 快照中，其最后的内容可通过 VFS API 访问。

请注意，刷新操作仅对快照中已加载的文件的更改触发事件。
例如，如果插件访问了一个 `VirtualFile` 目录但从未使用 [`VirtualFile.getChildren()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java) 加载其内容，那么当该目录中创建文件时，它可能不会收到 `fileCreated` 通知。

如果插件仅使用 `VirtualFile.findChild()` 在目录中加载单个文件，它将收到该文件变更的通知，但可能不会收到该目录中其他文件的创建/删除通知。
