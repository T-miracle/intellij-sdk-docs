<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 版本控制系统

<web-summary>
将版本控制系统集成到基于 IntelliJ 平台的 IDE 中：核心 VCS 概念、AbstractVcs 扩展点，以及使用 ChangeProvider 跟踪本地变更。
</web-summary>

<link-summary>版本控制集成 API 概述，用于实现自定义版本控制系统支持。</link-summary>

<tldr>

**示例插件**：[开源插件提供 VCS 功能](https://jb.gg/ipe?extensions=com.intellij.vcs)

**VCS 扩展点**：[](intellij_platform_extension_point_list.md#version-control)

**内置 VCS 插件扩展点**：[](intellij_community_plugins_extension_point_list.md#vcs-plugins)

</tldr>

IntelliJ 平台为版本控制系统（VCS）提供了通用的 UI 和基础设施，例如 <control>Commit</control> 工具窗口、本地变更列表、差异、文件历史记录和注释。
添加 VCS 支持的插件实现版本控制集成 API，IntelliJ 平台使用该实现来获取其显示的数据以及执行 VCS 操作。

内置的 VCS 插件，如 Git、Mercurial 和 Subversion，是此类实现的完整示例。

## 核心概念 {id="key-concepts"}

版本控制集成 API 通过以下类描述文件、修订版本和变更，这些类在 [](#plugin-components) 中描述的各个组件中被广泛使用。
变更列表将变更分组，每个变更包含变更前后的文件修订版本。
下面各节从上至下描述这些类：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

interface ChangeList
abstract class LocalChangeList
interface CommittedChangeList
class Change
interface FileStatus
interface ContentRevision
interface ByteBackedContentRevision
interface BinaryContentRevision
class CurrentContentRevision
interface FilePath
interface VcsRevisionNumber

ChangeList <|.. LocalChangeList
ChangeList <|-- CommittedChangeList
ChangeList o-- "*" Change

Change --> "1..2" ContentRevision: before / after
Change --> "1" FileStatus

ContentRevision <|-- ByteBackedContentRevision
ByteBackedContentRevision <|-- BinaryContentRevision
ByteBackedContentRevision <|.. CurrentContentRevision

ContentRevision --> "1" FilePath
ContentRevision --> "1" VcsRevisionNumber

@enduml
```

### `ChangeList`

一个 [`ChangeList`](%gh-ic%/platform/vcs-api/shared/src/com/intellij/openapi/vcs/changes/ChangeList.java) 表示一个命名的相关 [变更](#change) 组。
变更列表主要有两种类型：

* [`LocalChangeList`](%gh-ic%/platform/vcs-api/shared/src/com/intellij/openapi/vcs/changes/LocalChangeList.java) 表示用户本地完成的一组修改。
  如果版本控制系统也支持变更列表的概念（例如 Perforce），则版本控制插件可以将 IDE 的本地变更列表结构与版本控制系统中的变更列表结构同步。
  否则，本地变更列表只是用户检出或修改的文件的一个子集。
* [`CommittedChangeList`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/versionBrowser/CommittedChangeList.java) 代表一组已提交到 VCS 仓库的修改。
  对于支持原子提交的 VCS，每个已提交的版本都由一个 `CommittedChangeList` 表示。
  对于使用按文件提交的 VCS（如 CVS），插件可以使用启发式方法将一系列单独的文件提交合并为一个 `CommittedChangeList`。

> <control>Unversioned Files</control>、<control>Ignored Files</control> 及其他类似节点在 <control>Changes</control> 视图中并非变更列表，
> 且这些节点下的文件并不由 `ChangeList` 对象表示。
>
{style="note"}

### `Change`

一个 [`Change`](%gh-ic%/platform/vcs-api/vcs-api-core/src/com/intellij/openapi/vcs/changes/Change.java) 从 VCS 的角度表示单个文件操作（创建、修改、移动/重命名或删除）。
一个 `Change` 可以表示用户已本地执行但尚未提交的修改，已提交的修改，
或其他类型的修改，例如已搁置的变更或两个任意版本之间的差异。

一个 `Change` 本质上由两个 [内容修订](#contentrevision) 组成：

* 修订前（`null` 如果 `Change` 表示文件创建）
* 修订后（`null` 如果 `Change` 表示文件删除）

移动或重命名由一个 `Change` 表示，其中修订前和修订后的文件路径不同。

如果 `Change` 表示文件的非标准修改，例如文件合并时出现冲突，
将自定义的 [文件状态](#filestatus) 传递给 `Change(ContentRevision, ContentRevision, FileStatus)` 构造函数。
否则，`Change` 从变更类型计算状态。

### `FileStatus`

一个 [`FileStatus`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/vcs/FileStatus.java) 表示文件相对于 VCS 的状态（未版本化、未更改、已添加、已修改等）。
它决定了文件名称在 UI 中显示时使用的颜色。

### `ContentRevision`

一个 [`ContentRevision`](%gh-ic%/platform/vcs-api/vcs-api-core/src/com/intellij/openapi/vcs/changes/ContentRevision.java) 表示文件的特定版本，该版本存在于本地或 VCS 仓库中。
它有三个主要属性，其中前两个属性在以下部分中进行了描述：

* [`FilePath`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/vcs/FilePath.java) 指定该修订版本所属的文件路径。
  如果本地存在该文件的某个版本，此路径应为本地路径。
* [`VcsRevisionNumber`](%gh-ic%/platform/vcs-api/vcs-api-core/src/com/intellij/openapi/vcs/history/VcsRevisionNumber.java) 指定该修订版本的修订号，
  或者 `VcsRevisionNumber.NULL`，如果修订号不适用，例如仅存在于本地的修订版本。
  除了 `VcsRevisionNumber.NULL` 之外，具有相同文件路径和修订号的修订版本必须具有相同的内容。
* 修订版本的内容，由 `getContent()` 返回。
  如果路径表示目录或无法获取内容，则返回 `null`。

`getContent()` 以字符串形式返回内容，VCS 插件负责将文件内容转换为正确的编码。
根据 IDE 中文件的编码和字节顺序标记解码内容时，使用
[`ContentRevisionCache.getAsString()`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/impl/ContentRevisionCache.java)
带有 `null` 字符集的。
如果获取内容开销较大，例如需要连接到 VCS 服务器，则首次调用时懒加载。

同时实现 [`ByteBackedContentRevision`](%gh-ic%/platform/vcs-api/vcs-api-core/src/com/intellij/openapi/vcs/changes/ByteBackedContentRevision.java)，
该接口通过 `getContentAsBytes()` 提供原始内容，以便 IntelliJ 平台无需将字符串内容重新编码为字节。
将二进制文件的版本表示为 [`BinaryContentRevision`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/BinaryContentRevision.java)。
对于二进制版本，`getContent()` 的结果是未定义的，而 `getBinaryContent()` 返回内容为字节数组。

用于表示文件当前磁盘版本时，使用 [`CurrentContentRevision`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/CurrentContentRevision.java)。

### `VcsRevisionNumber`

一个 [`VcsRevisionNumber`](%gh-ic%/platform/vcs-api/vcs-api-core/src/com/intellij/openapi/vcs/history/VcsRevisionNumber.java) 表示文件的版本号。
如果 VCS 将版本号存储为简单数字，则使用标准的 `VcsRevisionNumber.Int` 或 `VcsRevisionNumber.Long` 实现。
如果 VCS 使用更复杂的修订号格式（例如，提交哈希值或用点号分隔的一系列数字），插件将提供自定义实现。

### `FilePath`

一个 [`FilePath`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/vcs/FilePath.java) 表示磁盘上或 VCS 仓库中的文件或目录路径。
与 [虚拟文件](virtual_file.md) 不同，`FilePath` 可以表示一个在磁盘上不存在的文件路径。
`FilePath` 与 [`java.io.File`](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/io/File.html) 之间的主要区别在于，本地 `FilePath` 会缓存对应路径的 `VirtualFile`，因此无需进行 VFS 搜索即可获取。

要创建 `FilePath` 的实例，请使用以下方法：
[`VcsContextFactory`](%gh-ic%/platform/vcs-api/shared/src/com/intellij/openapi/vcs/actions/VcsContextFactory.java),
例如，`createFilePath()`。

要创建表示 VCS 仓库路径而非本地路径的 `FilePath`，请使用 `VcsContextFactory.createFilePathOnNonLocal()`。
`FilePath.isNonLocal()` 对于此类路径会返回 `true`。

## 插件组件 {id="plugin-components"}

本节描述了 VCS 集成插件的组件，大致按照应实现的顺序进行说明。

### `AbstractVcs`

[`AbstractVcs`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/AbstractVcs.java) 是VCS插件的主要入口点，IntelliJ 平台通过它获取插件提供的所有其他服务。
在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.vcs"/></include> 注册 `AbstractVcs` 的实现。
例如，Subversion插件注册其实现如下：

```xml
<extensions defaultExtensionNs="com.intellij">
  <vcs
      name="svn"
      vcsClass="org.jetbrains.idea.svn.SvnVcs"
      displayName="Subversion"
      administrativeAreaName=".svn, _svn"/>
</extensions>
```

属性如下：

* `name`：VCS的唯一内部名称。
  它必须与传递给 `AbstractVcs` 构造函数的名称相匹配，该名称由 `AbstractVcs.getName()` 返回。
* `vcsClass`：实现类。
* `displayName`：在 UI 中显示的VCS名称。
* `administrativeAreaName`：VCS存储其元数据的目录的逗号分隔名称列表。
  IntelliJ 平台使用这些名称来检测可能处于该VCS下的目录。

插件支持的每个VCS功能，均由 `AbstractVcs` 的某个getter方法返回的独立对象提供。
默认实现返回 `null`，这意味着 VCS 不支持该功能。
主要的获取方法包括：

* `getChangeProvider()`: [`ChangeProvider`](#changeprovider) 跟踪工作副本中的本地更改。
* `getCheckinEnvironment()`: [`CheckinEnvironment`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/checkin/CheckinEnvironment.java) 提交更改。
* `getRollbackEnvironment()`: [`RollbackEnvironment`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/rollback/RollbackEnvironment.java) 撤销本地更改。
* `getDiffProvider()`: [`DiffProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/diff/DiffProvider.java) 为文件提供当前版本和最新版本以进行对比。
* `getVcsHistoryProvider()`: [`VcsHistoryProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/history/VcsHistoryProvider.java) 为文件提供版本历史记录。
* `getAnnotationProvider()`: [`AnnotationProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/annotate/AnnotationProvider.java) 为文件提供逐行修改信息，例如 `git blame`。
* `getUpdateEnvironment()`: [`UpdateEnvironment`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/update/UpdateEnvironment.java) 从仓库更新工作副本。
* `getCommittedChangesProvider()`: [`CommittedChangesProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/CommittedChangesProvider.java) 从仓库加载已提交的变更列表。
* `getEditFileProvider()`: [`EditFileProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/EditFileProvider.java) 在具有显式检出模型的 VCS 中检出文件用于编辑。

其他功能（如提交和回滚）基于 `ChangeProvider` 报告的本地更改操作，因此应首先实现它。

### `ChangeProvider`

[`ChangeProvider`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/ChangeProvider.java) 负责跟踪用户对工作副本的修改，并将这些修改报告给 IntelliJ 平台。
该接口的实现由 [`AbstractVcs.getChangeProvider()`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/AbstractVcs.java) 返回。

`ChangeProvider` 与
[`VcsDirtyScopeManager`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/VcsDirtyScopeManager.java),
共同工作，该组件负责维护脏作用域：即 VCS 文件状态可能已过时的文件集合。
文件被添加到脏状态作用域中，要么是当它们在磁盘上被修改时，要么是当插件使其 VCS 状态失效时。
通过调用 `VcsDirtyScopeManager.fileDirty()` 或 `VcsDirtyScopeManager.dirDirtyRecursively()`。
在插件期望某些文件的版本控制状态已更改时，请调用这些方法，以便再次调用 `ChangeProvider`。

在一些文件被添加到脏作用域后，IntelliJ 平台会在后台线程中调用 `ChangeProvider.getChanges()`。
它通过了 [`VcsDirtyScope`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/VcsDirtyScope.java)
以及一个 [`ChangelistBuilder`](%gh-ic%/platform/vcs-api/src/com/intellij/openapi/vcs/changes/ChangelistBuilder.java)，
作为数据接收端，接收 `ChangeProvider` 关于已更改文件的数据。
IntelliJ 平台随后从报告的数据中更新本地变更列表和 <control>Changes</control> 视图。

以下图表展示了插件标记文件为脏后的一次刷新：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14

participant "Plugin" as Plugin
participant "VcsDirtyScopeManager" as Manager
participant "IntelliJ Platform\n(ChangeListManager)" as Platform
participant "ChangeProvider" as Provider
participant "ChangelistBuilder" as Builder

Plugin -> Manager: fileDirty(file)
note over Plugin, Manager: or the file is modified on disk
Manager -> Platform: schedule update

== Background thread ==

Platform -> Provider: getChanges(dirtyScope, builder, ...)
Provider -> Provider: query the VCS for the\nstatus of the dirty scope
Provider -> Builder: processChange(change, vcsKey)
Provider -> Builder: processUnversionedFile(filePath)
Provider --> Platform
Platform -> Platform: update local changelists\nand the Changes view

@enduml
```

`ChangeProvider` 使用 `VcsDirtyScope.getDirtyFiles()` 和 `VcsDirtyScope.getRecursivelyDirtyDirectories()` 获取脏作用域的内容。
如果 VCS 可以一次报告多个文件的本地变更，请通过单次 VCS 调用请求整个作用域的状态，而不是逐个查询文件，
因为这在大型工作区中表现更佳。
对脏作用域之外的变更将被忽略。

`ChangeProvider` 通过以下方法将数据报告给 `ChangelistBuilder`：

* `processChange()` 会在已检出（或在版本控制系统不使用显式检出模型时已修改）的文件、计划添加或删除的文件、已移动或重命名的文件上被调用。
  若要将更改放入特定的变更列表中，例如与版本控制系统变更列表同步的列表，请调用 `processChangeInList()`。
* `processUnversionedFile()` 会在磁盘上存在但未被版本控制系统管理、未计划添加且未被忽略的文件上被调用。
* `processLocallyDeletedFile()` 会在版本控制系统仓库中存在但磁盘上不存在且未计划删除的文件上被调用。
* `processIgnoredFile()` 会在未被版本控制系统管理且被忽略的文件或目录上被调用，例如通过 Subversion 的 `svn:ignore` 属性设置忽略。
* `processSwitchedFile()` 会在工作副本与父目录工作副本对应的不同分支的文件或目录上被调用。
  被标记为 `processChange()` 的文件也可能被标记为已切换。

如果获取未版本化或被忽略的文件比获取已修改文件慢得多，请将它们单独加载，
以避免延迟本地变更的刷新。
为此，请为它们提供 <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.vcs.unversionedFilesHolder"/></include>
和 <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.vcs.ignoredFilesHolder"/></include> 扩展点，
如 Git 插件所做。
在这种情况下，`ChangeProvider` 不会报告这些文件，
而文件变更由持有者自行跟踪，因为 `VcsDirtyScopeManager` 仅提供 `ChangeProvider`。
