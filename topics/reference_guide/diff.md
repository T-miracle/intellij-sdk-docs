<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 差异比较

<web-summary>
使用 Diff API 在基于 IntelliJ 平台的 IDE 中显示文件、文档和文本之间的差异，显示合并对话框，程序化比较文本，并通过插件扩展差异查看器。
</web-summary>

<link-summary>了解如何比较文本、显示差异、合并更改和扩展差异查看器。</link-summary>

<tldr>

**产品帮助**：[比较文件、文件夹和文本源](https://www.jetbrains.com/help/idea/comparing-files-and-folders.html)，[差异查看器](https://www.jetbrains.com/help/idea/differences-viewer.html)，[解决冲突](https://www.jetbrains.com/help/idea/resolve-conflicts.html)

</tldr>

差异查看器显示两个或三个文本、文档或文件版本之间的差异。
IntelliJ 平台使用它来处理 [版本控制系统](vcs_integration_for_plugins.md) 的本地变更和提交，_Compare With_ 操作，[](local_history.md) 以及许多其他功能。

插件使用 Diff API 来显示其内容之间的差异，例如生成文件与其上一版本之间的差异，
以便用户在合并对话框中解决冲突，或在不显示任何 UI 的情况下计算文本之间的差异。
插件还可以扩展现有的差异查看器，或为其自身内容类型提供新的查看器。

## 差异模型 {id="diff-model"}

Diff API 通过 _diff 请求_ 描述了需要比较的内容，该请求包含 _diff 内容_。
多个请求，例如某个提交中所有文件的请求，构成一个 _diff 请求链_。
为了显示某个请求，IntelliJ 平台会选择一个支持该请求的 _diff 工具_ 并创建一个查看器：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

interface DiffRequestChain
interface DiffRequestProducer
abstract class DiffRequest
abstract class ContentDiffRequest
class SimpleDiffRequest
interface DiffContent
interface DocumentContent
interface FileContent
class EmptyContent
interface DiffTool
interface FrameDiffTool
interface "FrameDiffTool.DiffViewer" as DiffViewer

DiffRequestChain o-- "*" DiffRequestProducer
DiffRequestProducer --> DiffRequest: creates
DiffRequest <|-- ContentDiffRequest
ContentDiffRequest <|-- SimpleDiffRequest
ContentDiffRequest o-- "2..3" DiffContent
DiffContent <|-- DocumentContent
DiffContent <|-- FileContent
DiffContent <|.. EmptyContent
DiffTool <|-- FrameDiffTool
DiffTool --> DiffRequest: can show
FrameDiffTool --> DiffViewer: creates

@enduml
```

一个 [`DiffRequest`](%gh-ic%/platform/diff-api/src/com/intellij/diff/requests/DiffRequest.java) 代表需要比较的内容。
默认查看器显示一个 [`ContentDiffRequest`](%gh-ic%/platform/diff-api/src/com/intellij/diff/requests/ContentDiffRequest.java)
包含两个内容（之前和之后）或三个内容（左、基和右），具体说明如下。
要创建此类请求，请使用 [`SimpleDiffRequest`](%gh-ic%/platform/diff-api/src/com/intellij/diff/requests/SimpleDiffRequest.java)，
它接受窗口标题、内容以及内容标题，
或使用 [`DiffRequestFactory`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffRequestFactory.java) 的方法，例如 `createFromFiles()`。

一个 [`DiffContent`](%gh-ic%/platform/diff-api/src/com/intellij/diff/contents/DiffContent.java) 代表比较的一侧：
文本在 `DocumentContent` 中，二进制文件在 `FileContent` 中，或在 `EmptyContent` 中的添加或删除操作中缺失的一侧。
使用 [`DiffContentFactory`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffContentFactory.java) 创建内容，例如：

* `create(project, text, fileType)` 用于文本，根据文件类型高亮显示。
* `create(project, document)` 用于 [文档](documents.md)。
* `create(project, virtualFile)` 用于 [虚拟文件](virtual_file.md)。
* `createClipboardContent(project)` 用于剪贴板内容。
* `createEmpty()` 用于缺失的一侧。

一个 [`DiffRequestChain`](%gh-ic%/platform/diff-api/src/com/intellij/diff/chains/DiffRequestChain.java) 是用户在一个差异窗口中导航的一系列请求，
例如，提交的变更文件。
链中包含 [`DiffRequestProducer`](%gh-ic%/platform/diff-api/src/com/intellij/diff/chains/DiffRequestProducer.java) 对象，
在用户选择它们时，将在后台线程中创建请求。

一个 [`DiffTool`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffTool.java) 提供一个查看器，例如并排查看器或统一查看器。
IntelliJ 平台为用户提供了工具，其 `canShow()` 方法接受请求。

以下部分描述了如何使用这些类来 [显示差异](#showing-a-diff) 或一个 [合并](#showing-a-merge)，
以及如何 [扩展差异查看器](#extending-the-diff-viewer)。

## 显示差异 {id="showing-a-diff"}

要显示差异，请创建内容和请求，并将请求传递给
[`DiffManager.showDiff()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffManager.java) 在 [EDT](threading_model.md) 上：

```kotlin
val contentFactory = DiffContentFactory.getInstance()
val request = SimpleDiffRequest(
  MyBundle.message("diff.generated.file.title"),
  contentFactory.create(project, previousText, file.fileType),
  contentFactory.create(project, file),
  MyBundle.message("diff.previous.version"),
  MyBundle.message("diff.current.version")
)
DiffManager.getInstance().showDiff(project, request)
```

默认情况下，差异会在编辑器标签页中打开，或者如果从模态对话框中显示，则在模态窗口中打开。
要选择窗口类型，请传递 [`DiffDialogHints`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffDialogHints.java)，
例如，`DiffDialogHints.MODAL`。
如果用户已配置了外部差异工具，`showDiff()` 可以打开它代替。

要调整查看器，请将 [`DiffUserDataKeys`](%gh-ic%/platform/diff-api/src/com/intellij/diff/util/DiffUserDataKeys.java) 中的键放入
向请求或其内容添加 `putUserData()`，例如，`FORCE_READ_ONLY` 用于防止编辑，或 `SCROLL_TO_LINE` 用于设置初始光标位置。
观察者可以忽略这些提示。

### 多个文件 {id="several-files"}

要在一个窗口中显示多个文件，请传递一个 [`SimpleDiffRequestChain`](%gh-ic%/platform/diff-api/src/com/intellij/diff/chains/SimpleDiffRequestChain.java)
传递给 [`DiffManager.showDiff()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffManager.java)
与 `DiffDialogHints` 一起，例如，`DiffDialogHints.DEFAULT`。
如果加载内容较慢，例如，因为需要从 VCS 读取文件修订版本，
使用 `SimpleDiffRequestChain.fromProducers()` 创建链，并
[`SimpleDiffRequestProducer.create()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/chains/SimpleDiffRequestProducer.java),
使得请求仅在用户选择文件时在后台线程中创建。

要显示 VCS [变更](vcs_integration_for_plugins.md#change) 的差异，使用
[`ShowDiffAction.showDiffForChange()`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/changes/actions/diff/ShowDiffAction.java).

### 嵌入差异查看器 {id="embedding-a-diff-viewer"}

要在插件自身的 UI 中显示差异，例如在对话框或工具窗口中，创建一个
[`DiffRequestPanel`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffRequestPanel.java)
使用 [`DiffManager.createRequestPanel()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffManager.java)。
将由 `getComponent()` 返回的组件添加到 UI 中，并调用 `setRequest()` 来显示或替换请求。
该面板与传递给 `createRequestPanel()` 的 [父级可释放对象](disposers.md) 一起被释放。

## 显示合并 {id="showing-a-merge"}

为了使用户能够解决文本的三个版本之间的冲突，请创建一个合并请求。
[`DiffRequestFactory.createMergeRequest()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffRequestFactory.java),
以及使用 [`DiffManager.showMerge()`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffManager.java) 显示它。
该合并请求接收输出文档、左版本、基版本和右版本的文本及其标题。

合并查看器将结果写入输出文档。
当用户关闭合并窗口时，IntelliJ 平台会调用传递给 `createMergeRequest()` 的回调函数。
[`MergeResult`](%gh-ic%/platform/diff-api/src/com/intellij/diff/merge/MergeResult.java):
如果用户解决了冲突，则调用 `RESOLVED`；如果用户整体接受其中一个版本，则调用 `LEFT` 或 `RIGHT`；
如果用户取消了合并，则调用 `CANCEL`，此时请求会恢复输出文档的原始内容。

## 文本比较 {id="comparing-text"}

为了在不显示差异的情况下计算两个文本之间的差异，请使用
[`ComparisonManager`](%gh-ic%/platform/diff-api/src/com/intellij/diff/comparison/ComparisonManager.java):

* `compareLines()` 返回更改的行范围作为
  [`LineFragment`](%gh-ic%/platform/util/diff/src/com/intellij/diff/fragments/LineFragment.kt) 对象。
* `compareLinesInner()` 还会按单词比较更改的行，并以 `LineFragment.innerFragments` 形式返回结果。
* `compareWords()` 和 `compareChars()` 返回更细粒度的更改范围。

所有方法都接受一个 [`ComparisonPolicy`](%gh-ic%/platform/util/diff/src/com/intellij/diff/comparison/ComparisonPolicy.kt)，
用于指定是否忽略空白字符，以及一个 `ProgressIndicator` 用于取消操作。
文本必须使用 `\n` 作为行分隔符。
对于过大无法比较的文本，方法会抛出
[`DiffTooBigException`](%gh-ic%/platform/util/diff/src/com/intellij/diff/comparison/DiffTooBigException.kt).

## 扩展差异查看器 {id="extending-the-diff-viewer"}

以下扩展点可自定义现有查看器或添加新的查看器。

### 自定义现有查看器 {id="customizing-existing-viewers"}

为了自定义任何差异工具创建的查看器，例如添加监听器到查看器或将其连接到插件自身的 UI，
实现 [`DiffExtension`](%gh-ic%/platform/diff-api/src/com/intellij/diff/DiffExtension.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.diff.DiffExtension"/></include> 中注册它。
IntelliJ 平台会为每个新查看器调用 `onViewerCreated()`。

**示例：**
* [`ExtractMethodDiffViewerCustomizer`](%gh-ic%/java/java-impl-refactorings/src/com/intellij/refactoring/extractMethod/preview/ExtractMethodDiffViewerCustomizer.java) - 将查看器连接到 _提取方法_ 重构的预览

### 提供一个差异查看器 {id="providing-a-diff-viewer"}

为了显示一种自定义请求，或提供默认请求的替代视图，
实现 [`FrameDiffTool`](%gh-ic%/platform/diff-api/src/com/intellij/diff/FrameDiffTool.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.diff.DiffTool"/></include> 中注册它：

* `canShow()` 返回工具是否支持该请求。
  对于自定义的比较类型，创建 `DiffRequest` 的子类，并仅接受其实例。
* `createComponent()` 创建 `FrameDiffTool.DiffViewer` 以显示该请求。

为了在该工具支持请求时隐藏其他工具，例如替换默认的图像二进制查看器，
也需实现 [`SuppressiveDiffTool`](%gh-ic%/platform/diff-api/src/com/intellij/diff/SuppressiveDiffTool.java)
并从 `getSuppressedTools()` 返回被隐藏工具的类。

为了提供合并查看器，实现 [`MergeTool`](%gh-ic%/platform/diff-api/src/com/intellij/diff/merge/MergeTool.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.diff.merge.MergeTool"/></include> 中注册它。
为了在其他应用程序中显示某些合并请求，实现
[`AutomaticExternalMergeTool`](%gh-ic%/platform/diff-api/src/com/intellij/diff/merge/external/AutomaticExternalMergeTool.java) 并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.diff.merge.external.AutomaticExternalMergeTool"/></include> 中。

**示例：**
* [`SvnPropertiesDiffTool`](%gh-ic%/plugins/svn4idea/src/org/jetbrains/idea/svn/difftool/properties/SvnPropertiesDiffTool.java)- 显示自定义内容
  [`SvnPropertiesDiffRequest`](%gh-ic%/plugins/svn4idea/src/org/jetbrains/idea/svn/difftool/properties/SvnPropertiesDiffRequest.java)
* [`ApplyPatchMergeTool`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/changes/patch/tool/ApplyPatchMergeTool.java)- 显示应用补丁时的冲突

### 忽略语言特定变更 {id="ignoring-language-specific-changes"}

文本查看器具有 <control>Ignore formatting</control> 选项。
为定义该选项忽略的范围（例如空白字符和导入语句），对于某种语言，
实现 [`DiffIgnoredRangeProvider`](%gh-ic%/platform/diff-impl/src/com/intellij/diff/lang/DiffIgnoredRangeProvider.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.diff.lang.DiffIgnoredRangeProvider"/></include> 中注册它。
`getDescription()` 返回的文本替换查看器中该选项的名称。
对于基于 PSI 的语言，扩展 [`LangDiffIgnoredRangeProvider`](%gh-ic%/platform/diff-impl/src/com/intellij/diff/lang/LangDiffIgnoredRangeProvider.java)。

**示例：**
* [`JavaDiffIgnoredRangeProvider`](%gh-ic%/java/java-impl/src/com/intellij/diff/lang/JavaDiffIgnoredRangeProvider.java)- 忽略 Java 代码中的空白字符和导入语句

### 为 VCS 变更提供差异显示 {id="providing-diffs-for-vcs-changes"}

为某些 VCS [变更](vcs_integration_for_plugins.md#change) 显示自定义差异，例如针对 VCS 特有的变更类型，
实现 [`ChangeDiffRequestProvider`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/changes/actions/diff/ChangeDiffRequestProvider.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.openapi.vcs.changes.actions.diff.ChangeDiffRequestProvider"/></include> 中注册它。
`canCreate()` 返回该提供者是否处理该变更，而 `process()` 在后台线程中创建请求。

**示例：**
* [`SvnTreeConflictDiffRequestProvider`](%gh-ic%/plugins/svn4idea/src/org/jetbrains/idea/svn/difftool/SvnTreeConflictDiffRequestProvider.java)- 使用自定义请求和差异工具显示 Subversion 树冲突
