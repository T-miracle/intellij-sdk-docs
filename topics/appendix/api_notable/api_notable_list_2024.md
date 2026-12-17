<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2024.* 中的重要变更

<link-summary>2024.* 版本中已知的重要 API 变更列表</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2024.3

### IntelliJ 平台 2024.3 {id="intellij-platform-20243"}

带索引感知的“高亮使用”
: [](additional_minor_features.md#semantic-highlight-usages) 可标记为 [](indexing_and_psi_stubs.md#DumbAwareAPI)。

`ParsingTestCase`：稳定的 PSI 检查
: [`ParsingTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/ParsingTestCase.java) 验证重解析不会导致变更（解析器 Bug）。

性能测试类和方法已重命名为 _Benchmark_
:
- [`PerformanceTestInfo`](%gh-ic-242-master%/platform/testFramework/src/com/intellij/testFramework/PerformanceTestInfo.java) 已重命名为 [`BenchmarkTestInfo`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/BenchmarkTestInfo.java)
- [`PlatformTestUtil.newPerformanceTest*()`](%gh-ic-242-master%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java) 方法已重命名为 [`PlatformTestUtil.newBenchmark*()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java)

测试：`Logger.error()` 行为
: 测试中不再抛出异常，详情请参阅 [问题](https://youtrack.jetbrains.com/issue/IJPL-453)。

### IntelliJ IDEA 2024.3

内置的 _Swing UI Designer_ 插件已移除
: [安装](https://plugins.jetbrains.com/plugin/25304-swing-ui-designer) 来自 JetBrains Marketplace。
建议使用 [](kotlin_ui_dsl.md) 来创建表单。

## 2024.2

### IntelliJ 平台 2024.2 {id="intellij-platform-20242"}

带索引感知的意图操作和快速修复
: 在索引过程中标记实现为启用，详情请参阅 [](indexing_and_psi_stubs.md#DumbAwareAPI)。

工作区模型 API
: [](workspace_model.md) 代表项目的结构及其所有元素，并取代现有的 [](project_model.md)。

测试：`ProjectActivity`
: 测试中现在异步执行，参阅 [](testing_faq.md#how-to-handle-projectactivity)。

测试：索引
: 索引现在在测试中异步构建，参阅 [](testing_faq.md#how-to-handle-indexing)。

`ToggleAction` 在弹出窗口中
: 不再关闭弹出窗口，参阅 [](action_system.md#toggleActionPopupMenus)

### Kotlin 插件 {id="kotlin-plugin"}

依赖 K1 API
: 使用 K1 API 类的插件必须调整其使用方式，参阅 [将你的 IntelliJ IDEA Kotlin 插件迁移到 K2 模式](https://blog.jetbrains.com/platform/2024/09/migrating-your-kotlin-plugin-to-k2-mode/)。

### PyCharm 2024.2

项目配置
: 当目标为 PyCharm 专业版时，请注意 [项目配置的变更](pycharm.md#python242)。

## 2024.1

### IntelliJ 平台 2024.1 {id="intellij-platform-20241"}

内置本地化
: 初始插件 [本地化](providing_translations.md#translated-elements) 功能。

使用协程
: 现在建议使用 [](kotlin_coroutines.md) 来处理异步代码。

高亮运行
: 高亮现在执行得更高效，请参阅 [](syntax_highlighting_and_error_highlighting.md#order-of-running-highlighting)。

LSP 服务器的状态栏组件
: 使用 LSP 的语言插件现在可以为其提供状态给 [](language_server_protocol.md#status-bar-integration)。

缓存值与索引模式
: 关于 [](psi_performance.md#projectRootManagerDependency) 的注意事项变更。

在后台线程中保存设置
: 保存项目/应用 [设置](settings.md) 不再在 [EDT](threading_model.md) 上执行，以避免卡顿。
  [问题](https://youtrack.jetbrains.com/issue/IJPL-127/Save-project-application-settings-on-background-thread)

### IntelliJ IDEA 2024.1

解耦插件
: 几个插件（Cucumber Groovy、Cucumber Java）已从内置中移除。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。
