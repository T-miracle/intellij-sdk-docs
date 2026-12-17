<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2023.* 中的重要变更

<link-summary>2023.* 中已知的重要 API 变更列表</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2023.3

### IntelliJ 平台 2023.3 {id="intellij-platform-20233"}

线程模型变更
: 请参阅更新后的 [](threading_model.md)。

索引模式下的外部注解器
: [](syntax_highlighting_and_error_highlighting.md#external-annotator) 现在可以在索引期间运行。

本地检查性能
: 包含大量检查的自定义语言插件应考虑注册默认访问器以提升处理效率，参阅 [](code_inspections_and_intentions.md#inspections-performance)。

### IntelliJ IDEA 2023.3

解耦插件
: 几个插件（Android、Ant、GlassFish、Plugin DevKit）已被移出内置。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2023.2

### IntelliJ 平台 2023.2 {id="intellij-platform-20232"}

语言服务器协议（LSP）API
: 通过使用语言服务器提供自定义语言支持，请参阅 [](language_server_protocol.md)。

检查 JVM 库是否存在
: 使用 [专用 API](psi_cookbook.md#how-do-i-check-the-presence-of-a-jvm-library) 通过类全名或 Maven 坐标检查是否存在。

检查项描述：代码片段高亮
: 内嵌代码以 [语法高亮](code_inspections.md#code-snippets) 形式显示。

无法显示有意义的前后对比预览的意图操作
: 不修改代码的意图操作可在注册时指定 `<skipBeforeAfter>true</skipBeforeAfter>`。

基于 JCEF 的 SVG 查看器
: SVG 图像现在使用 [JCEF](embedded_browser_jcef.md) 显示，而非通过 Apache Batik 库（[详情](https://youtrack.jetbrains.com/issue/IDEA-230850)）进行渲染。

### IntelliJ IDEA 2023.2

解耦插件
: 几个插件（Play 1、Resin、Struts 2、tcServer）已被移出内置。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2023.1

快速文档 API
: 自定义语言可以通过 [](documentation.md) 中介绍的
[`DocumentationTarget`](%gh-ic%/platform/lang-impl/src/com/intellij/platform/backend/documentation/DocumentationTarget.kt)
API 提供快速文档功能（2023.1 及更高版本）。

### IntelliJ 平台 2023.1 {id="intellij-platform-20231"}

声明式检查选项
: [代码检查](code_inspections.md) 可以以 [声明式](inspection_options.md#declarative-inspection-options) 种方式提供额外选项，相比 [UI-based](inspection_options.md#ui-based-inspection-options) 方法具有多个优势。

嵌套索引访问
: ~~现在可以在 [嵌套调用](file_based_indexes.md#nested-index-access) 中访问索引数据。~~
**注意：请勿立即使用** 这在某些条件下已知会引发问题，请关注 [问题](https://youtrack.jetbrains.com/issue/IJPL-265/Nested-index-lookups-still-leads-to-deadlocks)。

文件类型索引主题
: [`FileTypeIndex.IndexChangeListener`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FileTypeIndex.java) 允许监控由 `FileType` 引起的文件添加/删除。

在索引期间运行注解器
: [注解器](syntax_highlighting_and_error_highlighting.md#annotator) 可以实现 `DumbAware` 以在索引期间运行（例如提供额外的语法高亮）。

已弃用 API 状态
: 新引入的 `@ApiStatus.Obsolete` 标记了不应在新代码中使用的 API，请参阅 [](verifying_plugin_compatibility.md#obsolete-api)。
