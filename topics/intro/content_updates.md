<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 内容更新

<link-summary>本文档的显着更新和补充。</link-summary>

本页列出了 SDK 文档和 [](code_samples.md) 的重要新增内容和更新。

请参阅 [GitHub 发布日志](https://github.com/JetBrains/intellij-sdk-docs/commits/main)（[RSS](https://github.com/JetBrains/intellij-sdk-docs/commits/main.atom)）以获取详细变更日志。

<include from="snippets.topic" element-id="subscribeNews"/>

## 2026

### 12月 {id="december-26"}
{#december-26}

ModCommand
: 新增一个关于 [](mod_command.md)API 的页面，介绍如何使用 `ModCommandAction` 实现意图操作和快速修复，使用 `psiUpdate()` 构建命令，支持批处理模式，并迁移现有的意图操作和快速修复。

组件模型
: 新增一个关于 [](component_model.md) 的页面，介绍应用、项目和模块容器，它们如何创建和提供服务、扩展点和监听器，以及在何时释放它们。

查询与查询执行器
: 新增一个关于 [](queries_and_query_executors.md) 的页面，介绍如何运行类似 `ReferencesSearch` 的搜索，并通过查询执行器贡献搜索结果。

差分
: 新增一个关于 [](diff.md)API 的页面，介绍如何显示差分和合并操作，比较文本，并扩展差分查看器。

本地历史记录
: 添加一个关于 [](local_history.md)API 的新页面，描述如何分组变更、添加标签、恢复到标签以及读取早期文件内容。

小型变更与新增内容
:
- 更新 [](vcs_integration_for_plugins.md) 页面：添加关键类的图表和本地变更刷新示意图，列出由 `AbstractVcs` 返回的提供者，描述 `com.intellij.vcs` 扩展点的属性以及针对未版本化和忽略文件的扩展点，修复过时的 API 引用。

### 11月 {id="november-26"}
{#november-26}

如何为 SDK 做出贡献
: 在 [](intellij-sdk-docs-original_CONTRIBUTING.md) 中描述作者工作流程，并扩展 [](sdk_style.md) 以包含标题、版本标签和语气的规则。

小型变更与新增内容
:
- 文档说明如何通过声明式 `com.intellij.colorSettings` 扩展点（自2026.3版本起可用）注册 [颜色设置页面](syntax_highlighting_and_error_highlighting.md#registering-a-color-settings-page)。
- 文档说明设置声明中的 [`beta`](settings_guide.md#table-of-attributes) 属性，该属性替代了已弃用的 `Configurable.Beta`。
- 重写 [](xml_models_dom.md) 页面，并将其拆分为 [](defining_dom_model.md)、[](working_with_dom_elements.md)、[](dom_highlighting_and_resolving.md) 以及已弃用的 [](dom_based_gui.md) 页面。

### 十月 {id="october-26"}
{#october-26}

设置漫游
: 增加一个关于 [](roaming_settings.md) 的新页面，介绍如何通过 _Export Settings_ 和 _Backup and Sync_ 插件共享应用级组件的状态。

### 七月 {id="july-26"}
{#july-26}

创建插件项目
: [](creating_plugin_project.md) 部分已重新设计，以描述使用 IDE 插件生成器的最新插件创建工作流。

错误报告
: 增加一个包含 [](error_reporting.md) 详细信息的新页面。

延迟和批量处理更新
: 增加一个描述 [如何去抖和批量处理事件](debounced_updates.md) 与 [`DebouncedUpdates`](%gh-ic%/platform/ide-core/src/com/intellij/util/ui/update/DebouncedUpdates.kt)——用于防抖/节流更新队列的构建 API 的新页面。

敏感数据的持久化
: 增加关于 [敏感数据的持久化存储](persisting_sensitive_data.md) 的更多信息。

集成测试
: 更新 [](integration_tests.md) 指南，加入新 API、调试方法等内容。

小型变更与新增内容
:
- 文档化 [CLion 经典引擎的弃用及迁移提示](clion.md#language-engine)。
- 关于 sunsetting [Kotlin 笔记本](tools_kotlin_notebook.md) 从 IntelliJ IDEA 2026.2. 的通知。

### 三月 {id="march-26"}
{#march-26}

分离模式（远程开发）
: 增加一个关于 [分离模式与远程开发](split_mode_and_remote_development.md) 的新章节。

顶层通知
: 描述 [通知气泡](notification_balloons.md)，在不打断开发者工作流的情况下展示相关信息。

### 一月 {id="january-26"}
{#january-26}

EDT上的协程与锁
:
从 [](coroutine_edt_and_locks.md) 页面移除了大部分内容。
该方法已过时，因为其问题已在 IntelliJ 平台内部解决。
保留该页面和错误模式，以确认插件无需进行修复。

## 2025

### 11月 {id="november-25"}
{#november-25}

岛屿主题支持
: 增加一个关于 [支持 Islands 主题](supporting_islands_theme.md) 的新章节。

终端 API
: 增加一个关于 [扩展终端功能](embedded_terminal.md) 的新章节。

模块化插件
: 增加一个关于 [](modular_plugins.md) 的新章节，描述如何开发适用于远程开发环境的插件。

Kotlin 笔记本的线程处理
: 链接 [Kotlin 笔记本](threading_model.md#kotlin-notebooks)，解释核心线程模型概念。

小型变更与新增内容
:
- 增加 [](rider.md#using-custom-icons-from-the-dotnet-rider-plugin-part) 章节。
- 更新 [LSP 支持的功能](language_server_protocol.md#supported-features)。

### 十月 {id="october-25"}
{#october-25}

PSI 性能简介
: 说明在使用 PSI 时为何 [缓存 get 方法的返回结果](psi_performance.md#avoid-repeated-calls-of-psi-getters) 很重要。

避免 `idea-version@until-build`
: 增加关于建议 [avoid using `idea-version@until-build`](plugin_configuration_file.md#idea-plugin__idea-version) 给插件的内容。

小型变更与新增内容
:
- [扩展现有主题](themes_customize.md#extending-themes).
- 澄清 [响应关闭非模态对话框](dialog_wrapper.md#displaying-the-dialog)。
- 增加一个 [Qodana 检查的代码示例](https://github.com/JetBrains/intellij-sdk-docs/tree/main/code_samples/code_inspection_qodana)。
- 隐藏 [Kotlin UI DSL 版本 1 部分](kotlin_ui_dsl_old_version.md)，并将 [版本 2](kotlin_ui_dsl.md) 设为内容中的默认版本。
- 在 [](threading_model.md#investigating-ui-freezes) 博客文章中添加链接。

### 九月 {id="september-25"}
{#september-25}

LSP 模块介绍
: 添加关于从 2025.2.1 版本开始指定必需 [依赖 LSP 模块](language_server_protocol.md#pluginxml) 的信息。

### 八月 {id="august-25"}
{#august-25}

小型变更与新增内容
:
- 添加关于从操作中启动协程的 [`currentThreadCoroutineScope`](launching_coroutines.md) 信息。

### 七月 {id="july-25"}
{#july-25}

Kotlin Notebook 集成
: 增加一个关于 [](tools_kotlin_notebook.md) 的新章节。

可访问性指南
: 添加关于使 UI 更 [可访问性](accessibility.md) 的信息。

### 六月 {id="june-25"}
{#june-25}

将 Web Symbol API 替换为 Poly Symbol API
: 用 [](polysymbols.md) 替换 Web Symbol API 的文档。

### 五月 {id="may-25"}
{#may-25}

新项目向导
: 新增关于实现项目向导的章节：[](new_project_wizard.md)。

小型变更与新增内容
:
- 增加 [](editors.md#editors-faq) 章节。
- 扩展点和监听器现在按插件分组，例如 [](intellij_community_plugins_extension_point_list.md#java-plugin)。
- 修订并扩展 [](code_completion.md)、[](icons.md)、[UI 常见问题：图标](ui_faq.md#icons) 部分。
- 增加 [](explore_api.md#debugger-entry-points) 功能，用于识别执行操作所涉及的代码。

### 三月 {id="march"}
{march-25}

集成测试
: 增加新部分 [](integration_tests.md)。

小型变更与新增内容
:
- 文档记录 [](action_system.md#action-id-code-insight) 在 2025.1 版本中新增的内容。

### 二月 {id="february"}
{february-25}

支持渠道更新
:
将支持渠道更新至新的 [JetBrains 平台](https://platform.jetbrains.com) 社区论坛。
请参阅 [JetBrains 平台获得新的社区空间](https://blog.jetbrains.com/platform/2025/02/the-jetbrains-platform-gets-a-new-community-space/) 博客文章以获取更多背景信息。

重新设计线程和执行上下文主题内容
:
重新组织 [线程处理](threading_model.md) 和 [协程](kotlin_coroutines.md) 主题的结构。
在 [](execution_contexts.topic) 中补充自 2024.2 版本以来可用的上下文信息。

### 一月 {id="january"}
{january-25}

EDT上的协程与锁
: 增加 [页面](coroutine_edt_and_locks.md)，描述从协程启动的 EDT 当前隐式锁行为及计划变更与迁移提示。

## 2024

### 12月 {id="december"}
{december-24}

实时模板配置文件
: 增加一页描述 [实时模板配置文件](live_templates_configuration_file.md) 的结构和元素。

### 八月 {id="august"}
{august-24}

工作区模型
: [](workspace_model.md) 代表项目的结构及其所有元素，并取代现有的 [](project_model.md)。

小型变更与新增内容
:
- 更新语言服务器协议（LSP）的 [支持的功能](language_server_protocol.md#supported-features) 列表。

### 七月 {id="july"}
{july-24}

线程模型
:
重写 [线程模型](threading_model.md) 页面（原名为_通用线程规则_），并新增一个描述 [后台任务](background_processes.md) 的页面，包括取消和进度跟踪。

协程读操作
:
增加 FAQ 部分，并解释 [为什么在块内挂起是不允许的](coroutine_read_actions.topic#why-can-t-i-suspend-inside-the-block)。

### 六月 {id="june"}
{june-24}

代码格式化
: 重写 [](code_formatting.md) 页面，扩展说明内容并更新信息。


### 五月 {id="may"}
{may-24}

小型变更与新增内容
:
- 如何在自定义语言中支持由 Grazie 插件提供的 [语法检查](spell_checking.md#grammar-checks)。
- 如何在设置中提供 [代码视图提供者](inlay_hints.md#code-vision-provider) 的名称和描述。
- 如何管理 [Poly Symbols 上下文](polysymbols_context.md) 的检测。

### 四月 {id="april"}
{april-24}

插件国际化
: 增加 [](internationalization.md) 和 [](providing_translations.md) 页面，介绍 IDE 和插件的翻译可能性及最佳实践。

小型变更与新增内容
:
- 如何通过 [](indexing_and_psi_stubs.md#DumbAwareAPI) 标记在索引期间可用的功能。
- 将扩展点和监听器列表移至 _资源_ 部分，并将主 _扩展点和监听器列表_ 分为：_IntelliJ 平台_、_IntelliJ 平台插件_ 和 _Android 插件_。

### 三月 {id="march-24"}
{#march-24}

Kotlin 协程
: 增加 [](kotlin_coroutines.md) 说明如何以命令式风格编写异步代码。

小型变更与新增内容
:
- 增加 [文档](plugin_extension_points.md#error-handling) 说明如何在插件中处理错误和弃用情况。
- 注明 2024.1 版本中高亮显示方式的变更 [执行得更高效](syntax_highlighting_and_error_highlighting.md#order-of-running-highlighting)。

### 二月 {id="february-24"}
{#february-24}

IntelliJ Platform Gradle Plugin 2.x（早期访问预览）
: 增加 [文档](tools_intellij_platform_gradle_plugin.md) 用于下一代 Gradle 工具链在插件开发中的支持。

## 2023

### 12月 {id="december-23"}
{#december-23}

JCEF
: 重写 [JCEF（Java Chromium 嵌入式框架）](embedded_browser_jcef.md) 页面。

用户界面常见问题解答
: 增加 [](ui_faq.md)。

语言服务器协议（LSP）
: 增加 [](language_server_protocol.md)。

### 11月 {id="november-23"}
{#november-23}

小型变更与新增内容
:
- 增加关于 [程序化执行操作](action_system.md#executing-actions-programmatically) 的信息。
- 请参阅 [](tools_gradle_intellij_plugin.md#attaching-sources) 了解如何为 Gradle 插件项目配置 2023.2/3 版本的 IDE。

### 十月 {id="october-23"}
{#october-23}

Kotlin 持久化状态组件
: 添加一个用 Kotlin 实现的持久化状态组件的 [示例](persisting_state_of_components.md#implementing-the-persistentstatecomponent-interface)。

小型变更与新增内容
:
- 添加 [](module.md#storing-a-reference-to-a-module) 部分。

### 九月 {id="september-23"}
{#september-23}

运行配置宏。
: 添加 [](run_configurations.md#macros) 部分，描述如何在运行配置设置中支持动态可展开值。

内联提示
: 更新 [](inlay_hints.md) 页面，添加关于新 API 的信息。

线程模型
: 更新 [](threading_model.md) 以反映 2023.3 平台的变更。

小型变更与新增内容
:
- 添加关于 [快速修复](code_inspections.md#quick-fix-implementation) 和 [意图操作](code_intentions.md#techniques-used) 排序要求的信息。
- 澄清关于 [声明式内联提示](inlay_hints.md#declarative-inlay-hints-provider) 自定义可能性的信息。

### 七月 {id="july-23"}
{#july-23}

运行配置
: 描述 [简化运行配置设置编辑器](run_configurations.md#simplifying-settings-editors) 的技术方法。

### 六月 {id="june-23"}
{#june-23}

执行
: 重写 [](execution.md)、[](run_configurations.md) 和 [](run_configurations_tutorial.md) 页面。

小型变更与新增内容
:
- 澄清 [语法高亮](testing_highlighting.md#syntax-highlighting) 测试文件格式及测试实现的初始方法。
- 澄清在 [](icons.md) 中通过路径和图标持有类常量引用图标的方法。
- 添加关于持久化状态组件需满足的包含要求，以被纳入 [_Settings Sync_ 插件同步机制](roaming_settings.md#backup-and-sync-plugin)。

### 四月 {id="april-23"}
{#april-23}

文档
: 重写 [](documentation.md) 页面，并将其适配到新的 `DocumentationTargetProvider` 框架中。

### 三月 {id="march-23"}
{#march-23}

Poly Symbols 支持
: 增加 [](polysymbols.md) 的文档说明
  这是一个利用 [](symbols.md) API 并支持自定义语法的框架，可简化 Web 技术开发。

开源插件扩展点
: 为与 [IntelliJ IDEA](idea.md) 以及其它 IDE 一起捆绑的插件新增 [](oss_plugins_extension_point_list.md)。



### 二月 {id="february-23"}
{#february-23}

检查选项
: 增加关于 [](inspection_options.md) 的章节，允许根据用户在运行时提供的输入扩展检查行为。

小型变更与新增内容
:
- 增加关于 [](icons.md#new-ui-icons) 的章节。
- 为拼写检查提供文档 [](spell_checking.md#runtimedictionaryprovider) 扩展点。

### 一月 {id="january-23"}
{#january-23}

小型变更与新增内容
:
- 更新 [](verifying_plugin_compatibility.md) 中的 _IDE 支持_ 部分。
- UI 检查器：更新 [](internal_ui_inspector.md#specific-component-properties) 并增加 [](internal_ui_inspector.md#inspecting-settings) 章节。

## 2022

### 12月 {id="december-22"}
{#december-22}

意图预览
: 增加关于如何准备意图以显示 [](code_intentions_preview.md) 的信息。

小型变更与新增内容
:
- 增加关于 Kotlin UI DSL 版本 2 中新 [](kotlin_ui_dsl.md#cell-align) 方法的信息。

### 11月 {id="november-22"}
{#november-22}

插件用户体验
: 增加一个关于如何提升 [插件用户体验](plugin_user_experience.md) 及整体插件质量的新章节。

小型变更与新增内容
:
- 在 [](action_system.md#principal-implementation-overrides) 中增加有关操作中线程使用的说明。

### 十月 {id="october-22"}
{#october-22}

小型变更与新增内容
:
- 增加关于 [共享设置](roaming_settings.md) 在不同 IDE 安装之间差异的说明。

### 九月 {id="september-22"}
{#september-22}

提取“主题”部分
:
所有关于 [主题自定义](theme_structure.md) 以及使用 [DevKit 方法论](developing_themes.md) 创建项目的內容已移至新的 [_Themes_](themes_getting_started.md) 部分。
内容已更新以匹配当前项目和 SDK 向导的实际状态。

拼写检查
: 增加一个 [](spell_checking.md) 章节，并附带一个 [配套教程](spell_checking_strategy.md)，展示如何为自定义语言实现拼写检查。

小型变更与新增内容
:
- 为以下扩展点 [](additional_minor_features.md#prevent-error-highlighting-of-files)、[](additional_minor_features.md#provide-fully-qualified-names-fqn-for-elements)、[](additional_minor_features.md#label-files-as-test-files)、[](additional_minor_features.md#move-statements-up-and-down-in-the-editor) 在 [](additional_minor_features.md) 中增加描述。
- 增加关于 [](ide_infrastructure.md#power-save-mode) 的章节。
- 通过 [](references_and_resolve.md#additional-highlighting) 自动高亮引用。
- 语言注入：控制 [](language_injection.md#formatting)

### 八月 {id="august-22"}
{#august-22}

插件配置页面
: 更新 [](plugin_configuration_file.md) 页面，详细描述所有元素。

源代码链接已从 Upsource 迁移到 GitHub
: 所有源代码链接现在指向 GitHub 而非 Upsource（Upsource 将变为 [日落](https://blog.jetbrains.com/upsource/2022/01/31/upsource-end-of-sales-announcement/)）。

### 七月 {id="july-22"}
{#july-22}

状态栏组件
: 增加一段 [](status_bar_widgets.md)，描述如何实现自定义的状态栏组件。

小型变更与新增内容
:
- 增加对 [](action_system.md#useful-action-base-classes) 的概述。

### 六月 {id="june-22"}
{#june-22}

PHP 类型提供者
: 增加一段 [](php_open_api_php_type_providers.md)，介绍类型提供者，描述在 PhpStorm 中的类型推断机制以及如何实现自定义类型提供者。

后缀补全
: 增加 [](postfix_completion.md) 部分，说明如何在不将光标回退的情况下生成或包装现有代码为额外构造。

Gradle IntelliJ Plugin
: 为 _Tooling_ 增加 [](tools_gradle_intellij_plugin.md) 文档。

插件 API 源码打包
: 增加 [](bundling_plugin_openapi_sources.md) 部分，说明如何向依赖插件的开发者暴露插件 API 源码。

小型变更与新增内容
:
- 在 [](php_open_api.md#utility-classes) 中增加一小节，描述 `PhpFilePathUtils` 工具类。
- 增加关于如何通过程序方式打开补全弹出框的说明到 [](code_completion.md)。
- 在 [](icons.md#animated-icons) 中增加一个描述动画图标的小节。
- 将 [](tools_gradle_grammar_kit_plugin.md) 的文档移至 _工具_ 部分。

### 五月 {id="may-22"}
{#may-22}

导航栏
: 在 [](navbar.md) 中添加一个 [配套教程](structure_aware_navbar.md)，展示如何为自定义语言实现导航栏。

内联提示
: 在 [](inlay_hints.md) 中增加一个描述在编辑器中出现的特殊标记的小节，这些标记提供额外信息，例如被调用方法期望的参数名称。

小型变更与新增内容
:
- 在 [](editor_components.md) 中增加一个小节，描述方便的 `EditorTextField` 子类。
- 在 [](additional_minor_features.md) 中为以下扩展点增加描述：
  [](additional_minor_features.md#recognizing-complex-multi-block-expressions),
  [](additional_minor_features.md#breadcrumbs),
  [](additional_minor_features.md#plain-text-completion),
  [](additional_minor_features.md#splitting-and-joining-list-constructs),
  [](additional_minor_features.md#suggesting-rename-and-change-signature-refactorings),
  [](additional_minor_features.md#reader-mode).
- 在 [](project_view.md#decorating-project-view-nodes) 中增加一个小节，描述如何修改项目视图中节点的表示方式。
- 在 [](rename_refactoring.md) 段落中增加提及 `RenameInputValidator(Ex)` 的内容。

### 四月 {id="april-22"}
{#april-22}

内部 API 迁移
: 被 `@ApiStatus.Internal` 注解的 API 不应用于插件中，请参阅 [](api_internal.md) 以获取对应的 API 替代方案及更多信息。

### 三月 {id="march-22"}
{#march-22}

代码示例构建脚本已迁移到 Kotlin
: 所有 [](code_samples.md) 现在均使用 Kotlin DSL 于其 Gradle 构建脚本中。

Android Studio 发布版本列表
: 增加 [](android_studio_releases_list.md) 部分，包含所有 Android Studio 发布版本的完整列表，并明确指定相应的 IntelliJ IDEA 发布版本。

插件开发的替代方案
: 增加 [](plugin_alternatives.md) 部分，描述在无需实际插件开发的情况下扩展 IDE 功能的替代方法。

### 二月 {id="february-22"}
{#february-22}

参数信息
: 增加 [](parameter_info.md) 部分，说明如何在编辑器中显示函数参数信息。

文件和代码模板
: 添加 [](file_and_code_templates.md) 部分，说明如何实现功能以生成包含重复文本和模式的文件及代码片段。

### 一月 {id="january-22"}
{#january-22}

高亮显示
: 添加 [](syntax_errors.md) 和 [](controlling_highlighting.md) 部分，解释语法高亮的基本原理以及高亮信息的过滤机制。

IDE 基础架构
: 添加 [](ide_infrastructure.md#application-events) 和 [](ide_infrastructure.md#plugin-management) 部分。

## 2021

### 12月 {id="december-21"}
{#december-21}

可信项目
: 可能不安全的功能必须使用 [可信项目 API](trusted_projects.md) 进行保护。

### 11月 {id="november-21"}
{#november-21}

语言注入
: 添加 [](language_injection.md) 部分，说明 IntelliJ 平台如何在同一个源文件中处理不同语言。


### 九月 {id="september-21"}
{#september-21}

IDE 基础架构
: [](ide_infrastructure.md) 负责日志记录、错误报告、运行时信息以及如何提供上下文帮助。

扩展点列表：监听器、弃用状态
: [](intellij_platform_extension_point_list.md) 现在包含列出所有提供的 [监听器](plugin_listeners.md) 主题的章节。
  参阅“产品特定”部分下对应的扩展点列表。
  同时，所有已弃用的 API 现在都有专门的标签。

### 七月 {id="july-21"}
{#july-21}

插件签名
: [](plugin_signing.md) 描述了插件签名流程，解释了如何生成证书、配置 Gradle [`signPlugin`](tools_gradle_intellij_plugin.md#tasks-signplugin) 任务，并介绍了一个独立的命令行工具。

### 六月 {id="june-21"}
{#june-21}

测试常见问题
: [](testing_faq.md) 页面列出了常见问题、有用的类以及编写和维护测试的技术。

文档提供者
: 增加 [](documentation.md) 部分，包含 [配套教程](documentation_provider.md) 内容，展示如何为自定义语言实现 `DocumentationProvider`。

### 五月 {id="may-21"}
{#may-21}

IDE 特定的扩展点列表
: 参阅 _产品特定_。

新指南 - 探索 IntelliJ 平台 API
: 增加一个新部分 [](explore_api.md)，描述插件开发者如何使用 IntelliJ 平台 API 以及他们所使用的工具。

### 三月 {id="march-21"}
{#march-21}

元素模式
: 添加一个关于 [元素模式](element_patterns.md) 的新小节，说明在实现 [补全贡献者](completion_contributor.md) 或 [PSI 引用贡献者](psi_references.md#contributed-references) 时的使用方法。

编辑器 - 文本选择
: 增加一个关于 [文本选择扩展点](text_selection.md) 的新部分，并描述 [`ExtendWordSelectionHandler`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/ExtendWordSelectionHandler.java)。

SDK 设置协助
: 在 SDK 教程中添加了一个代码示例，进一步扩展了 [协助设置 SDK](sdk.md#assisting-in-setting-up-an-sdk)。

统一抽象语法树
: [统一抽象语法树（UAST）](uast.md) 允许提供在所有支持的 JVM 语言（Java、Kotlin、Scala、Groovy）中均能正常工作的功能。

## 2020

### 12月 {id="december-20"}
{#december-20}

IntelliJ Platform Explorer
: 通过 [IntelliJ Platform Explorer](https://jb.gg/ipe) 探索开源插件中 [扩展点](intellij_platform_extension_point_list.md) 的使用方式。

### 11月 {id="november-20"}
{#november-20}

扩展点列表
: 所有 [可在 IntelliJ 平台和 Android 中使用](intellij_platform_extension_point_list.md) 可扩展点现在可以方便地浏览。

### 八月 {id="august-20"}
{#august-20}

代码示例中添加了 README
: 本指南中使用的所有代码示例现在都包含 <path>README</path>，便于浏览。
  它们可以通过 [独立的 GitHub 仓库](%gh-sdk-samples-master%/) 方便地访问。

### 六月 {id="june-20"}
{#june-20}

动态插件更新
: 在 [动态插件](dynamic_plugins.md) 中新增了 _代码_ 和 _故障排除_ 部分。

GitHubIntelliJ 平台插件模板
: 使用 [一键操作](https://github.com/JetBrains/intellij-platform-plugin-template) 创建新插件，包含预配置的项目结构和 CI。

Disposer 与 Disposable
: 添加了关于资源清理/管理的 [引用](disposers.md) 内容。

### 五月 {id="may-20"}
{#may-20}

设置（首选项）
: 在与 IDE 设置对话框集成时，新增了 [指南](settings_guide.md) 和 [教程](settings_tutorial.md)。

UI 检查器
: 使用 [UI 检查器](internal_ui_inspector.md) 检查 Swing 组件及其相关数据（例如 `AnAction` 菜单项）。

### 三月 {id="march-20"}
{#march-20}

JCEF 支持
: 允许在 IDE 中使用 [嵌入式](embedded_browser_jcef.md) 基于 Chromium 的浏览器。

### 二月 {id="february-20"}
{#february-20}

所有代码示例已转换为 Gradle
: [所有示例](https://github.com/JetBrains/intellij-sdk-docs/tree/main/code_samples) 现在使用 [推荐解决方案](creating_plugin_project.md) 来设置插件项目。

### 一月 {id="january-20"}
{#january-20}

自定义语言支持教程已转换为 Gradle
: [对应教程](custom_language_support_tutorial.md) 和 [测试自定义语言插件](writing_tests_for_plugins.md) 已更新并增强。

针对特定 IDE 进行适配
: [产品特定](plugin_compatibility.md) 已大幅扩展，现在也涵盖了每个 IDE 的专属页面。

## 2019

### 12月 {id="december-19"}
{#december-19}

支持动态插件
: 为迁移插件新增了起点 [动态插件](dynamic_plugins.md)（IntelliJ 平台 2020.1 及更高版本）。

插件组件迁移
: 组件为遗留功能，[更新页面](plugin_components.md) 描述了将其迁移到现代替代 API 的过程。

### 十月 {id="october-19"}
{#october-19}

插件仓库已迁移
: 所有内容均已迁移至 [JetBrains 市场中心文档](https://plugins.jetbrains.com/docs/marketplace/)。

### 七月 {id="july-19"}
{#july-19}

新页面：优化性能
: 在 [工作于 PSI](psi_performance.md)、[在索引期间](indexing_and_psi_stubs.md#improving-indexing-performance) 和 [](threading_model.md#avoiding-ui-freezes) 中优化性能。

### 五月 {id="may-19"}
{#may-19}

新页面：Kotlin UI DSL
: [描述推荐方式](kotlin_ui_dsl_old_version.md) 用于在 IntelliJ 平台 2019.2 及更高版本中构建 UI/对话框。
