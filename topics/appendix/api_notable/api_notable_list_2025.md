<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2025.* 中的重要变更

<link-summary>2025.* 中已知的重要 API 变更列表</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2025.3

### IntelliJ 平台 2025.3 {id="intellij-platform-20253"}

线程模型变更
:
  几个写操作现在在后台线程中运行，而不是在 EDT 上运行：
  - VFS 刷新
  - 文档提交（PSI 重新解析）
  - 框架失活时的文档保存

  API 的变更与新增：
  - [`Dispatchers.UI`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt)—— 为 UI 线程新增一个协程调度器，**不**获取写意图锁；适用于不需要读/写锁保护的纯 UI 操作（与 `Dispatchers.EDT` 相对，后者为兼容旧模型访问而获取写意图锁）。
  - [`backgroundWriteAction()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 和 [`readAndBackgroundWriteAction()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt)—— 为在后台线程上执行写操作而稳定化的挂起函数。
  - 编辑器模型数据（文档、光标、选择、折叠）在 EDT 上访问时不再需要读锁。
  - 依赖于轮询 AWT 事件队列来等待写操作的测试可能会挂起；请改用 [`PlatformTestUtil.dispatchAllInvocationEventsInIdeEventQueue()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java)，它已适配等待后台写操作。

`IdeProductMode`：检测前端/后端/单体模式
:
[`IdeProductMode`](%gh-ic%/platform/platform-api/src/com/intellij/platform/ide/productMode/IdeProductMode.kt)（实验性）允许插件在运行时确定当前应用程序模式：
- `IdeProductMode.isBackend`— IDE 作为远程开发后端主机运行
- `IdeProductMode.isFrontend`— IDE 作为前端（JetBrains 客户端）连接到远程主机运行
- `IdeProductMode.isMonolith`— IDE 作为标准本地（单体）实例运行

  使用此 API 实现模式特定行为，例如在作为后端运行时跳过与 UI 相关的功能。

LSP API 更新
:
新增 LSP 功能已默认启用，可通过 `LspServerDescriptor.lspCustomization` 进行控制：
- 服务器发起的进度（`$/progress`）
- 高亮文件中的引用（`textDocument/documentHighlight`）
- 跳转到符号（`workspace/symbol`）
- 文件结构、面包屑和固定行（`textDocument/documentSymbol`）
- 参数信息（`textDocument/signatureHelp`）

  请参阅 [](language_server_protocol.md#supported-features) 获取完整列表。

Islands UI 主题现已默认启用
:
Islands 主题现为默认 UI 主题。
自定义主题需更新以支持该主题。
请参阅 [](supporting_islands_theme.md) 获取迁移步骤，包括设置父主题、调整背景颜色、边框颜色以及选中标签页的颜色。

全局搜索：新增与远程开发兼容的 API
:
全局搜索架构已重新设计，通过将数据/逻辑与 UI 呈现分离，支持远程开发，使结果可序列化并跨进程传输。
新 API 组件：
- [`SeItemsProvider`](%gh-ic%/platform/searchEverywhere/shared/src/SeItemsProvider.kt) 替代 `SearchEverywhereContributor` 作为提供搜索结果的主要接口。
  它可在后端和前端运行，并返回包含可序列化呈现数据的项。
- [`SeItemsProviderFactory`](%gh-ic%/platform/searchEverywhere/shared/src/SeItemsProviderFactory.kt) 是注册结果源的新扩展点。
- [`SeTab`](%gh-ic%/platform/searchEverywhere/frontend/src/SeTab.kt) 和 [`SeTabFactory`](%gh-ic%/platform/searchEverywhere/frontend/src/SeTabFactory.kt) 表示全局搜索对话框中仅限前端的标签页抽象。
- [`SeLegacyItemPresentationProvider`](%gh-ic%/platform/searchEverywhere/shared/src/SeLegacyItemPresentationProvider.kt) 为迁移现有 `SearchEverywhereContributor` 实现提供了临时适配器。

  现有插件通过适配器在本地（单体）环境中继续正常工作。
  新 API 在远程开发中默认启用。
  建议现在开始迁移；旧 API 将在 2026.2 版本中被弃用。
  详情请参阅 [博客文章](https://blog.jetbrains.com/platform/2025/12/major-architectural-update-introducing-the-new-search-everywhere-api-built-for-remote-development/)。

## 2025.2

### IntelliJ 平台 2025.2 {id="intellij-platform-20252"}

LSP 和模板语言 API 对免费用户开放。
: [](language_server_protocol.md) 和模板语言 API 在 IntelliJ IDEA 中不再需要付费订阅。
  尽管 LSP 实现属于闭源，但在 IntelliJ IDEA 中仍会保持启用，即使没有有效的付费订阅。
  尽管是闭源，LSP 实现将免费向第三方插件提供完整访问权限。
  请参阅 [](language_server_protocol.md#lsp-plugin-setup) 获取更新后的设置说明。

线程模型变更
: 多个 API 已稳定，其中一个已被弃用：
- [`runBlockingCancellable()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt)、[`currentThreadCoroutineScope()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 和 [`coroutineToIndicator()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 已提升为稳定版本。
- [`blockingContext()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/coroutines.kt) 现在是空操作且已弃用（[IJPL-445](https://youtrack.jetbrains.com/issue/IJPL-445)）。
  平台会自动管理线程上下文；请移除所有相关使用。
- 在读写锁获取过程中被阻塞的线程现在会响应取消并抛出 `CancellationException`，而不是继续执行。

## 2025.1

### IntelliJ 平台 2025.1 {id="intellij-platform-20251"}

线程模型变更
: `SwingUtilities.invokeLater()` 和 `SwingUtilities.invokeAndWait()` 再也不自动将回调包装在写意图锁（[IJPL-149317](https://youtrack.jetbrains.com/issue/IJPL-149317)）中。
  在这些回调中访问 PSI/VFS 模型的代码现在必须显式使用读或写操作。
  仅涉及 UI 的操作无需任何更改。
  类似地，在 `Dispatchers.Main` 上启动的协程不再获取写意图锁（[IJPL-178581](https://youtrack.jetbrains.com/issue/IJPL-178581)）。
  使用 [`Dispatchers.EDT`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 以保留之前的行径，或将模型访问移至 `Dispatchers.Default` 并显式使用 `readAction`/`writeAction`。
  引入 [`edtWriteAction()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 作为 `writeAction()` 的稳定、明确命名的替代方案，用于必须在 EDT 上执行的写操作。

使用 [`ContainerUtil`](%gh-ic%/platform/util/src/com/intellij/util/containers/ContainerUtil.java) 时使用不可变集合
: 标记为 [`@Unmodifiable`](%gh-java-annotations%/java8/src/main/java/org/jetbrains/annotations/Unmodifiable.java) 的方法现在确实返回不可修改的集合（目前仅在 [内部](enabling_internal.md)/测试模式下有效）。
