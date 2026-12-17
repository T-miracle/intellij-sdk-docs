<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2022.* 中的重要变更

<link-summary>2022 年已知的重要 API 变更列表。</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

## 2022.3

<include from="snippets.topic" element-id="gradlePluginVersion"/>

### IntelliJ 平台 2022.3 {id="intellij-platform-20223"}

意图和快速修复的预览显示
: 意图和快速修复操作现在会显示代码变更的预览。
  请参阅 [本文](code_intentions_preview.md) 以了解该功能的更多详情。

为意图指定语言
: 注册 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.intentionAction"/></include> 时请指定 `<language>`，以免在无关场景中实例化特定语言的意图操作。

“重型”大括号匹配
: 实现 [](additional_minor_features.md#brace-matching) 的替代扩展点，可在后台线程中运行。

注入文本格式化
: 可通过专用的 [扩展点](language_injection.md#formatting) 控制格式化委托。

为操作指定线程
: `AnAction` 的实现需要重写 `getActionUpdateThread()`，详情请参阅 [](action_system.md#principal-implementation-overrides)。

测试中的线程断言
: 所有 [线程处理](threading_model.md) 的规则现在也将在测试中进行检查。

新 UI 图标映射
: 请参阅 [](icons.md#new-ui-icons) 了解如何提供额外图标。

### IntelliJ IDEA 2022.3

解耦插件
: 多个插件（Haml，Jakarta EE：WebSockets，JBoss Seam，Spring WebSocket，Stylus，Tapestry，Vaadin，ZKM-Unscramble）已从内置中移除。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2022.2

### IntelliJ 平台 2022.2 {id="intellij-platform-20222"}

引用高亮
: 通过 [](references_and_resolve.md#additional-highlighting) 自动高亮引用。

## 2022.1

### IntelliJ 平台 2022.1 {id="intellij-platform-20221"}

新项目向导
: <control>New Project</control> 向导已更新，部分基础 [`ModuleBuilder`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilder.java) 实现的 `isAvailable()` 方法返回 `false`。
  如果模块构建器继承了基类且在2022.1向导中被隐藏，请重写该方法以返回 `true`。

外部系统测试框架
: 可在 [](intellij_artifacts.md) 中作为 `com.jetbrains.intellij.platform:external-system-test-framework` 获取，详情请参阅 [](external_system_integration.md#testing)。

### IntelliJ IDEA 2022.1

解耦插件
: 多个插件（Grails，Jakarta EE：批处理应用，Jakarta EE：服务器面（JSF），Jakarta EE：Web服务（JAX-WS），Jetty，Smali支持，Spring Batch，Spring集成模式，Spring Web Services，WebLogic，WebSphere）已从内置中移除。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

### Maven 插件 2022.1 {id="maven-plugin-20221"}

发布的 Maven 测试框架
: 作为 `com.jetbrains.intellij.maven:maven-test-framework` 从 [](intellij_artifacts.md) 可用，另请参阅 `TestFrameworkType.Plugin.Maven` 测试框架从 [](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType-Plugin) 提供。
