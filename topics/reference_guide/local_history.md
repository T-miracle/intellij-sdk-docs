<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 本地历史记录

<web-summary>
在 IntelliJ 平台插件中使用 Local History API 将文件变更分组为命名条目，为历史记录中的关键点添加标签，将文件还原到某个标签，以及读取文件的早期内容。
</web-summary>

<link-summary>使用 Local History API 对文件变更进行分组、添加标签、将文件还原到指定点，以及读取文件早期内容。</link-summary>

<tldr>

**产品帮助**：[本地历史记录](https://www.jetbrains.com/help/idea/local-history.html)

</tldr>

Local History 记录文件变更，与任何版本控制系统无关，因此用户可以在 <control>Local History</control> 视图中查看并还原这些变更。
IntelliJ 平台会自动记录插件所作的变更。
插件使用 Local History API 将其变更呈现为一个命名条目，标记操作前后历史中的关键点，将文件还原到该点，或读取文件在早期时间点的内容。

该 API 由 [`LocalHistory`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt) 提供，是一个通过 `LocalHistory.getInstance()` 可用的应用服务。

## 记录的变更 {id="recorded-changes"}

本地历史监听 [虚拟文件系统](virtual_file_system.md) 事件，并将变更存储为 _变更集_。
在一个 [命令](documents.md) 中执行的变更会被归入一个以命令命名的变更集，而由 VFS 刷新检测到的变更则被归为外部变更。
本地历史在操作开始或结束，或标签被添加时，也会存储尚未保存的文档内容。

本地历史跟踪来自本地文件系统的以下文件：

* 开启项目中内容或库根目录下的文件，除非被排除或忽略。
* 所有打开项目之外的文件，例如临时文件，除非匹配被忽略的文件模式。

本地历史不跟踪 <path>.class</path>、<path>workspace.xml</path> 和 <path>.iws</path> 文件，并且仅记录非二进制文件类型和临时文件的内容变更。
为了检查文件是否被跟踪，请调用 [`LocalHistory.isUnderControl()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt)。

默认情况下，其他虚拟文件系统的文件不会被跟踪。
自定义虚拟文件系统通过实现
[`VersionManagingFileSystem`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VersionManagingFileSystem.java)
并从 `getVersioningType()` 返回一个 `VersioningType`：

* `DISABLED` 会将文件排除在本地历史之外。
* `LOCAL` 如果文件是本地文件，则会跟踪该文件，这是默认行为。
* `ENFORCED_NON_LOCAL` 即使文件不是本地文件，也会对其进行跟踪。

本地历史仅保留更改一段时间，默认为五天，之后会将更改及其标签一并清除。

## 更改分组 {id="grouping-changes"}

为了将操作的更改以一个有意义的名称呈现为一个条目，请用 [`LocalHistory.startAction()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt) 包裹该操作。
它返回一个 [`LocalHistoryAction`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistoryAction.java)，
并且在调用 `LocalHistoryAction.finish()` 之前所作的所有文件更改都会被合并在一起。
始终在 `finally` 块中调用 `finish()`，因为未平衡的操作会破坏后续变更的分组：

```kotlin
val action = LocalHistory.getInstance().startAction(MyBundle.message("local.history.generate.sources"))
try {
  // modify files, or refresh the VFS to pick up changes made by an external tool
}
finally {
  action.finish()
}
```

名称在用户界面中显示，因此必须是本地化字符串（参阅 [](internationalization.md)）。
启动一个操作会结束当前的变更集，因此该操作的变更不会与之前的变更混合。
如果操作在命令内部运行，变更集将继承最外层命令的名称。
若要将变更集名称设置为操作名称，应将操作置于命令外部启动。

例如，[`PatchApplier`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/diff/impl/patch/formove/PatchApplier.java)
启动一个操作，然后在其中运行应用补丁的命令。

## 标签 {id="labels"}

标签标记项目本地历史中的一个点。
在修改大量文件的操作前（如代码生成或版本控制系统更新）添加标签，以便用户可以找到操作前的状态并将其恢复。

要添加一个标签，请调用 [`LocalHistory.putSystemLabel()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt)，传入项目和本地化的标签名称。
可选地，传递由 `java.awt.Color.getRGB()` 返回的颜色。
系统标签是否显示取决于 <control>Local History</control> 视图的设置。
例如，[`VcsUpdateTask`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/update/VcsUpdateTask.kt) 在从 VCS 更新项目前后会添加标签。

为了标记一个用户在历史中预期看到的 IDE 事件（例如提交），请调用 `LocalHistory.putEventLabel()`。
它需要一个在 [](#activity-presentation) 中描述的 [`ActivityId`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/ActivityId.kt)。

这些方法返回一个 [`Label`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/Label.kt)，
或者在本地历史不可用时返回 `Label.NULL_INSTANCE`。

### 恢复到标签 {id="reverting-to-a-label"}

<tabs>

<tab title="2026.2+">

要将文件或目录及其所有内容恢复到某个标签所表示的状态，请调用挂起的 [`LocalHistory.revertToLabel()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt) 函数，传入由 `Label.id` 返回的标签 ID。
因为本地历史会清除旧的变更，请先使用 `LocalHistory.isLabelValid()` 检查该标签是否仍然存在：

```kotlin
val localHistory = LocalHistory.getInstance()
if (localHistory.isLabelValid(project, labelId)) {
  localHistory.revertToLabel(project, labelId, directory)
}
```

`revertToLabel()` 在本地历史不可用或回滚失败时抛出 [`LocalHistoryException`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistoryException.java)。

</tab>

<tab title="2026.2 之前">

要将文件或目录及其所有子项回滚到标签所表示的状态，调用 `Label.revert()`，传入项目和文件或目录。
如果回滚失败，则抛出 [`LocalHistoryException`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistoryException.java)。

```kotlin
val label = LocalHistory.getInstance().putSystemLabel(project, labelName)
// ...
label.revert(project, directory)
```

`Label.revert()` 自2026.2版本起已过时。

</tab>

</tabs>

## 读取早期文件内容 {id="reading-earlier-file-content"}

为了获取文件在早期时间点的内容，应在后台线程中调用 [`LocalHistory.getByteContent()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt)。
它接受一个 [`FileRevisionTimestampComparator`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/FileRevisionTimestampComparator.java)
并返回最近一次修订的内容，该修订满足 `isSuitable()` 返回 `true`。
如果文件未被跟踪、没有匹配的版本，或内容不可用，则该方法返回 `null`。

例如，[`LineHistoryMapper`](%gh-ic%/plugins/coverage-common/src/com/intellij/coverage/LineHistoryMapper.java) 获取覆盖运行时文件的内容，以便将覆盖数据映射到当前行。

## 活动展示 {id="activity-presentation"}

> `ActivityId` 和 `ActivityPresentationProvider` 被标记为 `@ApiStatus.Experimental`。
>
{style="note"}

一个 [`ActivityId`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/ActivityId.kt) 标识了创建变更集或标签的 IDE 活动，并自定义其在 <control>Local History</control> 视图中的呈现方式。
它由一个呈现提供者的 ID 和一个由提供者解释的 `kind` 组成。
传递给 [`LocalHistory.startAction()`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/LocalHistory.kt) 或 `LocalHistory.putEventLabel()`。

为插件的活动提供图标，需实现 [`ActivityPresentationProvider`](%gh-ic%/platform/lvcs-api/src/com/intellij/history/ActivityPresentationProvider.kt)。
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.history.activityPresentationProvider"/></include> 中注册它。
其 `id` 必须与插件的 `ActivityId` 对象的提供者 ID 匹配，且 `getIcon()` 返回 `kind` 的图标。

例如，[`VcsActivityPresentationProvider`](%gh-ic%/platform/vcs-impl/src/com/intellij/vcs/VcsActivityPresentationProvider.kt) 定义了 VCS 活动（如提交和更新）及其图标。
