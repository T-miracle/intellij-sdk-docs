<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实现分离模式下的功能

<primary-label ref="2026.1"/>

<link-summary>重构现有插件功能或设计新功能，使其在分离模式和单体 IDE 中均表现良好。</link-summary>

<tldr>

**代码**：[IntelliJ 平台模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template)

</tldr>

本页面描述了一种实际流程，用于实现新功能或重构现有功能，使其原生支持 [分离模式](split_mode_and_remote_development.md)，并在单体 IDE 中表现一致。
以上步骤既适用于迁移现有插件，也适用于设计新插件：

1. [**模块结构**](#1-identify-or-create-necessary-plugin-modules) — 确保存在共享模块、前端模块和后端模块。
2. [**代码分发**](#2-put-the-existing-or-newly-written-code-into-appropriate-module-types) — 验证代码在共享模块、前端模块和后端模块之间正确分布。
3. [**数据序列化**](#3-create-dto-classes-required-for-data-exchange-between-the-frontend-ui-and-backend-logic) — 确保共享数据是可序列化的。
4. [**数据传输**](#4-add-the-transport-layer-to-connect-the-ui-to-the-backend-model) — 实现远程过程调用（RPC）以进行数据交换。
5. [**功能行为**](#5-verify-and-polish) — 在单体模式和分离模式下验证正确性。
6. [**优化**](#6-review-common-issues) — 解决空状态和大状态加载相关的问题。
7. [**测试**](#7-add-tests) — 使用常规单元测试和集成 UI 测试覆盖功能，并在单体模式和分离模式下运行。

## 1. 识别或创建必要的插件模块 {id="1-identify-or-create-necessary-plugin-modules"}

1. 参阅 [模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template) 了解模块结构及必要的依赖关系，以及 [模块化插件](modular_plugins.md) 对模块化插件概念的描述。
2. 创建至少以下三个模块：
   - `<MyPlugin>.Shared`– 尽可能减少依赖项
   - `<MyPlugin>.Backend`- 带有 `intellij.platform.backend` 依赖
   - `<MyPlugin>.Frontend`- 带有 `intellij.platform.frontend` 依赖
3. 确保依赖项在构建脚本中被正确描述——再次参考插件模板。
4. 将 <path>plugin.xml</path> 文件放入根插件模块的 <path>resources/META-INF</path> 目录中。
5. 将 <path>&lt;MyPlugin>.&lt;ModuleType>.xml</path> 文件直接放入所有三个新创建模块的 <path>resources</path> 目录中。
6. 在根 <path>plugin.xml</path> 文件中引用内容模块。

**预期结果**<br>
插件至少包含三个模块，即前端、后端和共享模块，再加上可能存在于根插件模块或其他子模块中的现有代码。

## 2. 将现有或新编写的代码放入合适的模块类型中 {id="2-put-the-existing-or-newly-written-code-into-appropriate-module-types"}

1. 确定插件中哪些功能占主导地位：
   1. 通过参考 [前端/后端/共享 API 列表](frontend_backend_shared_apis.md) 来查看其使用哪些API，以及这些API属于哪种模块类型。
   2. 如果插件中主要是后端扩展，请将其归类为后端功能；否则，归类为前端功能。
2. 将分析出的功能提取到上一步确定的模块类型中。
3. 如果某些 API 仍在错误的模块类型中被使用，这是预期的，将在后续步骤中解决。
4. 继续以更高粒度将代码在模块间迁移：

   示例：考虑一个插件提供一个工具窗口，该工具窗口从外部 CLI 工具接收数据以进行显示，而该 CLI 工具分析项目。
   操作步骤：
   1. 将工具窗口的实现迁移到前端，并在其 XML 描述文件中注册。
   2. 将负责外部进程启动和读取其输出的代码提取到后端模块中。
   3. 确保没有更多 API 被报告为在不合适的模块类型中被使用。

**预期结果**<br>
由于 UI 现在完全与业务逻辑分离，插件无法正常工作。
尽管如此，代码已正确分布在各个模块中，且这些模块目前尚未相互通信。
根插件模块仅在其 <path>resources</path> 文件夹中包含一个 <path>plugin.xml</path> 描述文件。
其所有代码均已提取到其中一个新创建的模块中。

## 3. 创建用于前端 UI 与后端逻辑之间数据交换的 DTO 类 {id="3-create-dto-classes-required-for-data-exchange-between-the-frontend-ui-and-backend-logic"}

1. 调查提取出的 UI 组件所需的信息，但这些信息仅在后端侧已知。
2. 创建表示数据的类，并使用 `@Serializable` 进行注解。
3. 考虑将其中一个基本类型用作 DTO 属性，或使用带有适当自定义序列化实现的自定义结构（参阅 [](remote_procedure_calls.md#data-transfer-objects)）。
4. 如有必要，考虑使用某些主要平台基本类型的可序列化形式（参阅 [](remote_procedure_calls.md#id-types)）。

**预期结果**<br>
在共享模块中存在可序列化（按 `kotlinx.serialization` 框架定义）的 DTO 类，用于表示通过 RPC 调用传输的数据。

## 4. 添加传输层以连接 UI 与后端模型 {id="4-add-the-transport-layer-to-connect-the-ui-to-the-backend-model"}

> 关于 RPC 的更多详情，请参阅 [RPC 指南](remote_procedure_calls.md)。

1. 在共享插件模块中引入一个 RPC 接口。<br>
   RPC 接口 **必须**：
   - 使用 `@Rpc` 进行注解
   - 实现 [`RemoteApi<Unit>`](%gh-ic%/fleet/rpc/srcCommonMain/fleet/rpc/FleetApi.kt)
   - 仅包含 `suspend` 个函数
   - 仅使用 `@Serializable`DTO 类作为函数参数和返回类型
2. 在后端插件模块中引入 RPC 实现。<br>
   RPC 实现 **必须**：
   - 实现相应的 RPC 接口
   - 通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.rpc.backend.remoteApiProvider"/> 在后端模块的 XML 描述文件中注册</include>
3. 使用在 [步骤 3](#3-create-dto-classes-required-for-data-exchange-between-the-frontend-ui-and-backend-logic) 中创建的 DTO 作为输入参数和返回值。
   如果某些数据缺失，则返回步骤 3。
4. 调用需要后端数据的 RPC。
   - 一个关键细节是，RPC 调用始终是挂起的。
     在前端功能的某个特定位置可能无法使用挂起代码，要么是因为该实现是用 Java 编写的旧版本，根本无法支持挂起函数，要么是因为数据必须立即可用，否则会导致用户体验差甚至界面冻结。
     请记住，良好的用户体验是启动整个拆分过程的主要原因之一，参阅 [split-mode 引入](split_mode_and_remote_development.md)。
   - 无法在 [EDT](threading_model.md) 上调用 RPC。
     除非绝对必要且后果明确，否则请避免将其包装在 `runBlockingCancellable` 中，即阻塞调用线程、破坏结构化并发以及中断挂起 API 的概念。
   - 可以参考现有的平台抽象来实现共享状态：[`FlowWithHistory`](%gh-ic%/platform/lang-impl/src/com/intellij/build/FlowWithHistory.kt)。
5. RPC 是由前端发起的，这意味着用户始终会与前端自然所属的一个 IDE UI 组件进行交互。
   然而在某些情况下，需要从后端代码中启动某些 UI 显示。
   例如，一个长时间运行的后端进程可能希望在完成之后显示一个通知。
   在这种情况下，请考虑使用远程主题 API：
   - 通过在共享插件模块中使用 [`ProjectRemoteTopic`](%gh-ic%/platform/remote-topics/shared/src/com/intellij/platform/rpc/topics/ProjectRemoteTopic.kt) 或 [`ApplicationRemoteTopic`](%gh-ic%/platform/remote-topics/shared/src/com/intellij/platform/rpc/topics/ApplicationRemoteTopic.kt) 分别声明项目级或应用级主题。
   - 通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.rpc.applicationRemoteTopicListener"/></include> 在前端插件模块中订阅主题 – 此处可以调用显示所需通知的代码
   - 在后端插件模块中必要的地方将可序列化的 DTO 类推送到主题中 – 一旦 DTO 被传递，前端主题监听器就会执行其功能
   - 示例：[`FrameNotificationRemoteTopicListener`](%gh-ic%/platform/xdebugger-impl/frontend/src/com/intellij/platform/debugger/impl/frontend/frame/FrameNotificationRemoteTopicListener.kt)

**预期结果**<br>
前端 UI 通过 RPC 或 RemoteTopicAPI 与后端进行可序列化数据交换。

## 5. 验证与优化 {id="5-verify-and-polish"}

在所有基础设施实现完成后，需要验证功能行为并进行优化。
参阅 [Split Mode / 远程开发简介](split_mode_and_remote_development.md) 了解如何手动测试 Split Mode，并检查单体 IDE 的行为 – 两者的行为应完全一致。

**预期结果**<br>
从本指南的角度看，代码是有效的，且该功能在 Split Mode 和单体 IDE 中均按预期工作。

## 6. 查看常见问题 {id="6-review-common-issues"}

现在通用功能已按预期工作，建议审查常见问题及其建议解决方案列表。
调整代码的必要性取决于功能的具体实现。

1. 处理重连：将 RPC 调用包装在 [`durable {}`](%gh-ic%/fleet/rpc/srcCommonMain/fleet/rpc/client/Durable.kt) 中；该包装器在发生网络错误时会重新发起调用。
   注意持久块内部代码可能产生的副作用——理想情况下应避免这些副作用。
  示例：[`RecentFileModelSynchronizer`](%gh-ic%/platform/recentFiles/frontend/src/com/intellij/platform/recentFiles/frontend/model/RecentFileModelSynchronizer.kt)
2. 在正确的插件模块中注册操作
   1. 如果可能，应在前端侧注册操作。
      这种可能性由操作的 update 方法决定：如果操作需要后端实体，则该操作应位于后端。
      否则，应位于前端。
   2. 前端操作会立即渲染，且在显示上下文菜单、弹出窗口或工具栏时不会引入延迟。
      如果前端操作决定在 `AnAction.actionPerformed` 方法中访问后端实体，直接在该方法中调用 RPC 是完全可行的。
   3. (***高级***) 在某些复杂场景下，`action.update()` 方法可能需要前端和后端实体同时可用。
      这类情况必须根据具体功能描述单独处理。
      IntelliJ 平台代码库中存在共享且最终一致状态的实现示例，例如在 [Recent Files 实现](%gh-ic%/platform/recentFiles) 中。
      在那里，实现了最终一致的可变共享状态，使得可以在前端和后端访问数据模型，而无需通过 RPC 调用进行访问。
   4. 考虑在 [JetBrains 平台论坛](https://platform.jetbrains.com) 上提问，讨论特定场景下可以采取的方案。
3. 显示空状态：UI 必须在无需等待后端响应的情况下渲染；显示占位符，并逐步填充数据。
4. 加载大型状态：避免“一次性发送全部内容”的 RPC 实现；使用分页/懒加载，并仅请求 UI 当前需要的数据。
   示例：`scheduleApplyChanges()` 在 [`RecentFileEventsModel`](%gh-ic%/platform/recentFiles/shared/src/com/intellij/platform/recentFiles/shared/RecentFileEventsModel.kt) 中
5. 不要过于频繁地加载数据：避免频繁的 RPC 调用（每输入一个字符、每次滚动）。
   批量请求、缓存结果、对 UI 事件进行防抖。
   示例：[`RecentFilesEditorTypingListener`](%gh-ic%/platform/recentFiles/frontend/src/com/intellij/platform/recentFiles/frontend/RecentFilesEditorTypingListener.kt)

**预期结果**<br>
已知问题已得到缓解，插件质量现已足够良好。

## 7. 增加测试 {id="7-add-tests"}

通过单元测试和集成测试修复拆分功能的行为和质量，如果之前未采用 TDD 方法。
参阅 [](split_mode_and_remote_development.md#running-tests-in-split-mode) 部分。

注意以下几点：

- 数据转换：正确的（反）序列化
- 数据一致性：在复杂特性中，正确处理后端/前端状态最终一致性的数据合并问题
- 延迟情况下的正确行为：测试实现中的后端服务引入人工延迟不会导致冻结或用户体验崩溃

**预期结果**<br>
特性实现包含覆盖其在远程和本地场景下正确行为的测试。

## 获取帮助 {id="getting-help"}

如果对拆分过程有任何疑问或不确定，请在 [JetBrains 平台论坛](https://platform.jetbrains.com) 上提出问题。
JetBrains 会尽可能提供帮助，并针对意外情况重新评估和调整。

<include from="snippets.topic" element-id="missingContent"/>
