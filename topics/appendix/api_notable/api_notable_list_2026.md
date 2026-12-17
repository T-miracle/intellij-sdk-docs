<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2026.* 中的重要变更

<link-summary>2026.* 版本中已知的重要 API 变更列表</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2026.3

### IntelliJ 平台 2026.3 {id="intellij-platform-20263"}

带用户同意的插件管理
:
  实验性的 [`PluginPermissionService`](%gh-ic-master%/platform/core-impl/src/com/intellij/ide/plugins/PluginPermissionService.kt) 允许插件请求用户允许在其他插件上执行操作。
  插件将请求和操作传递给 `withPermission()`。
  IDE 在权限对话框中显示请求消息，并且只有在用户允许请求时才会执行该操作。
  如果用户拒绝请求，`withPermission()` 将返回带有 `PluginPermissionNotGrantedException` 的失败结果。
  [`PluginManagementPermissions.kt`](%gh-ic-master%/platform/platform-impl/src/com/intellij/openapi/updateSettings/PluginManagementPermissions.kt) 定义了这些请求：
  - `EnablePluginRequest`、`DisablePluginRequest` 和 `InstallPluginRequest` 为操作提供了 `PluginManagementAction`，其 `apply()` 启动该操作。
  - `AccessPluginClassLoadersRequest` 为操作提供了一个 `ReadPluginDescriptorsAction`，该接口返回所有已安装插件及其类加载器的描述文件。

  每个权限仅适用于一次调用，因此插件必须发送新的请求以重复该操作。
  从插件代码中直接调用 `withPermission()`，因为该服务通过调用类来识别请求的插件。
  Java 代码可以使用 `PluginPermissionJavaShim.withPermission()`，它返回一个 `CompletableFuture`。

  ```kotlin
  val result = PluginPermissionService.getInstance().withPermission(
    DisablePluginRequest(
      pluginId,
      MyBundle.message("disable.conflicting.plugin.reason")
    )
  ) { action -> action.apply() }
  ```

  该 API 取代了以前用于启用和禁用插件的 `PluginManagerCore` 方法，这些方法现已变为内部使用。
  请参阅 [](api_changes_list_2026.md#plugin-management-20262)。

旧的“全局搜索”API 已弃用
:
  位于 [`com.intellij.ide.actions.searcheverywhere`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere) 包中的旧“全局搜索”API 已弃用，推荐使用位于 [`com.intellij.platform.searchEverywhere`](%gh-ic%/platform/searchEverywhere/shared/src) 中的新“全局搜索”API，该 API 自 2026.2 版本起默认启用。
  <br>
  迁移至以下替代方案：
  - **旧版：** [`SearchEverywhereContributor`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereContributor.java)、[`WeightedSearchEverywhereContributor`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/WeightedSearchEverywhereContributor.kt) 和 [`AbstractGotoSEContributor`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/searcheverywhere/AbstractGotoSEContributor.kt)<br>
  **新版：** 实现 [`SeItemsProvider`](%gh-ic%/platform/searchEverywhere/shared/src/SeItemsProvider.kt)
  - **旧版：** [`SearchEverywhereContributorFactory`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereContributorFactory.java) 在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.searchEverywhereContributor"/></include><br> 中注册
  **新功能：** 实现 [`SeItemsProviderFactory`](%gh-ic%/platform/searchEverywhere/shared/src/SeItemsProviderFactory.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.searchEverywhere.itemsProviderFactory"/> 中注册它</include>
  - **旧功能：** [`FoundItemDescriptor`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/FoundItemDescriptor.java)，[`ContributorSearchResult`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/ContributorSearchResult.java)，以及 [`SearchEverywhereFoundElementInfo`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereFoundElementInfo.java)<br>
  **新功能：** 使用 [`SeItem`](%gh-ic%/platform/searchEverywhere/shared/src/SeItem.kt)
  - **旧功能：** [`SearchEverywhereExtendedInfoProvider`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereExtendedInfoProvider.kt) 和 [`ExtendedInfo`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/ExtendedInfo.kt)<br>
  **新功能：** 使用 [`SeItemPresentation.extendedInfo`](%gh-ic%/platform/searchEverywhere/shared/src/presentations/SeItemPresentation.kt) 和 [`SeExtendedInfoCalculator`](%gh-ic-master%/platform/searchEverywhere/shared/src/providers/target/SeExtendedInfoCalculator.kt)
  - **旧功能：** [`SearchEverywherePreview`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/searcheverywhere/SearchEverywherePreview.kt)<br>
  **新版：** 实现 [`SeItemsPreviewProvider`](%gh-ic%/platform/searchEverywhere/shared/src/SeItemsPreviewProvider.kt)
  - **旧功能：** [`SearchEverywhereCommandInfo`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereCommandInfo.java)<br>
  **新功能：** 使用 [`SeCommandInfo`](%gh-ic%/platform/searchEverywhere/shared/src/SeCommandInfo.kt) 和 [`SeCommandInfoFactory`](%gh-ic%/platform/searchEverywhere/shared/src/SeCommandInfo.kt)
  - **旧功能：** 自定义标签页 <br>
  **新功能：** 实现 [`SeTabFactory`](%gh-ic%/platform/searchEverywhere/frontend/src/SeTabFactory.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.searchEverywhere.tabFactory"/> 中注册它</include>

  [`com.intellij.ide.actions.searcheverywhere.remote`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/remote) 类已过时，因为新 API 从设计上支持远程开发。
  新 API 被标记为 `@ApiStatus.Experimental`。
  在 2027.1 版本中，已弃用的 API 将通过注册表键默认禁用。
  在 2027.2 版本中，它将被移除。
  <br>
  在 [JetBrains 平台论坛](https://platform.jetbrains.com) 上报告缺失功能。

声明式颜色设置页面
:
  新的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.colorSettings"/></include> 会与它的名称、ID 和顺序一起注册一个 [`ColorSettingsPage`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/options/colors/ColorSettingsPage.java)。
  IDE 从声明中构建 <ui-path>Settings | Editor | Color Scheme</ui-path> 树，而无需加载页面类，并且仅在用户打开页面时才创建 `ColorSettingsPage` 实例。
  <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.colorSettingsPage"/></include> 已弃用。
  请参阅 [](syntax_highlighting_and_error_highlighting.md#registering-a-color-settings-page) 以了解支持的属性，以及也支持早期版本的插件。

设置 Beta 标签在 XML 中声明
:
  <control>Settings</control> 树不再读取 [`Configurable.Beta`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java) 标记接口，该接口现已弃用并计划移除。
  为了保留 <control>Beta</control> 标签，请在 `com.intellij.applicationConfigurable` 或 `com.intellij.projectConfigurable` 声明中添加 `beta="true"` 属性。
  在 `com.intellij.colorSettings` 中声明的颜色设置页面支持相同的属性。
  请参阅 [](settings_guide.md#table-of-attributes)。

## 2026.2

### IntelliJ 平台 2026.2 {id="intellij-platform-20262"}

异步 `VirtualFile` 内容保存
:
通过 `getOutputStream()` 或 `setBinaryContent()` 的 [`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java) 内容更新现在可以延迟执行——磁盘上的实际文件可能在一段时间后才被修改。
请参阅 [](virtual_file.md#when-are-virtualfile-changes-persisted-on-disk-and-loaded-from-disk-to-vfs) 以获取更多详情。

## 2026.1

### IntelliJ 平台 2026.1 {id="intellij-platform-20261"}

支持后台运行的 VFS 监听器
:
新的 API 允许 VFS 监听器回调在事件分派线程（EDT）之外运行，从而减少在大量文件操作期间的 UI 冻结。
批量监听器可以实现 [`BulkFileListenerBackgroundable`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/newvfs/BulkFileListenerBackgroundable.kt) 标记接口，并订阅 [`VirtualFileManager.VFS_CHANGES_BG`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java) 消息主题（而不是 `VFS_CHANGES`）。
异步监听器可以通过 [`addAsyncFileListenerBackgroundable()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java) 或 `com.intellij.vfs.asyncListenerBackgroundable` 扩展点进行注册。
将无 UI 依赖的线程安全监听器从 `VFS_CHANGES`/[`addAsyncFileListener()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java) 迁移。

新的 LSP API 功能
:
语言服务器协议支持获得范围格式化（`textDocument/rangeFormatting`）、代码光标（`textDocument/codeLens`）以及优化导入（`textDocument/codeAction` 与 `source.organizeImports`）。
同时包含对 LSP 高亮的大幅重写，以提升性能。
请参阅 [](language_server_protocol.md)。

在 EDT 或读锁下使用 `OSProcessHandler.waitFor()` 会记录错误。
:
在事件分派线程上通过 [`OSProcessHandler.waitFor()`](%gh-ic%/platform/platform-util-io/src/com/intellij/execution/process/OSProcessHandler.java) 等待外部进程，或在持有读锁期间等待，现已对所有用户禁止，并记录 `LOG.error`。
此检查自 2019 年起已在内部模式中启用。
将等待进程从 EDT 和读操作中移出，例如移至后台线程或协程中。

非可取消的读操作 API 已弃用
:
[`ReadAction.compute()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java)、[`ReadAction.run()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java) 和 [`runReadAction()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/actions.kt) 已弃用，因为后台线程上的长时间非可取消读操作可能阻塞写操作并导致 UI 冻结。
迁移至可取消的基于协程的 API：Kotlin 中的 [`readAction {}`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 或 [`smartReadAction {}`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt)，或 Java 中的 [`ReadAction.nonBlocking().submit()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java)/[`.executeSynchronously()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java)。
作为最后手段，[`ReadAction.computeBlocking()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java) 和 [`runReadActionBlocking()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 可用，但仅应在模态进度下使用。

新增了 `AnActionEvent.coroutineScope`
:
[`AnActionEvent`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java) 现在提供了一个 `coroutineScope` 属性，方便在 `actionPerformed` 中访问 `CoroutineScope`，同时保持同步的 EDT 执行契约。

### 终端插件 2026.1 {id="terminal-plugin-20261"}

`TerminalUtil.hasRunningCommands()` 不得在 EDT 上调用
:
[`TerminalUtil.hasRunningCommands()`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/TerminalUtil.java) 现在通过 `ThreadingAssertions.assertBackgroundThread` 断言其未在事件分派线程上被调用，并在违反时记录 `LOG.error`。
在事件分派线程（EDT）上调用此方法可能导致界面冻结，因为它会查询外部进程状态。
将调用移至后台线程或协程中。
