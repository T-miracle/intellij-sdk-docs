<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2019.* 中的重要变更

<link-summary>2019.* 版本中已知的重要 API 变更列表</link-summary>

## 2019.3

### IntelliJ 平台 2019.3 {id="intellij-platform-20193"}

`PlatformTestCase` 已重命名为 `HeavyPlatformTestCase`
: 现在体现了其“重型测试”特性（参阅 [轻量级与重型测试](light_and_heavy_tests.md)）。

支持传递性可选插件依赖
: [Optional <path>plugin.xml</path> configuration files](plugin_configuration_file.md#additional-plugin-configuration-files) 现在可以指定 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends)。[问题](https://youtrack.jetbrains.com/issue/IDEA-209769)

主题/键盘映射插件无需重启
: 安装或卸载、启用或禁用 [主题](themes_getting_started.md) 或 [快捷键映射](https://plugins.jetbrains.com/search?tags=Keymap) 插件不再需要 IDE 重启。

任务单次运行（每个项目）
: 使用 `com.intellij.ide.util.RunOnceUtil` 来为应用或每个项目运行任务一次。

平文编辑器中的符号补全（VCS 提交信息）
: 通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.completion.plainTextSymbol"/></include> 贡献符号名称（类、方法等）（[`PlainTextSymbolCompletionContributor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/completion/PlainTextSymbolCompletionContributor.java)）。

用户可自定义日期/时间格式
: 使用 `com.intellij.util.text.JBDateFormat#getFormatter()` 来使用来自 <ui-path>Settings | Appearance & Behavior | System Settings | Date Formats</ui-path> 的配置格式。

### IntelliJ IDEA 2019.3

解耦插件
: 几个插件（Heroku 集成、RubyMotion 支持、Java 小应用程序支持）针对已不再积极维护的技术已被移至 [独立仓库](https://github.com/JetBrains/intellij-obsolete-plugins/)。
如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2019.2

### IntelliJ 平台 2019.2 {id="intellij-platform-20192"}

为文件级通知提供快速修复
: 与其他快速修复一致，菜单现在显示修复的名称，而非问题本身的名称。[问题](https://youtrack.jetbrains.com/issue/IDEA-216731)

创建代码的 HTML 表示形式
: 使用 `com.intellij.openapi.editor.richcopy.HtmlSyntaxInfoUtil` 创建基于词法分析器的高亮代码示例，例如用于文档中。

<ui-path>View | Appearance | Details in Tree Views</ui-path>
: 切换显示 UI 中的额外细节（例如 项目视图中的修改时间戳）参阅 `UISettings.getShowInplaceComments()`。

新的编辑器内联提示 API
: 支持多种呈现方式（包括自定义绘图）、鼠标事件处理以及在 <ui-path>Settings | Editor | Inlay Hints</ui-path> 中暴露设置。
  请参阅 `com.intellij.codeInsight.hints.InlayHintsProvider`。

`com.intellij.openapi.vfs.AsyncFileListener`
: `com.intellij.openapi.vfs.newvfs.BulkFileListener` 的非阻塞变体。

`com.intellij.openapi.util.ColoredItem`
: 为所有 Trees、Lists 和 ComboBoxes 提供背景颜色。

`com.intellij.openapi.startup.StartupActivity` 背景变体
: 使用新的专用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.backgroundPostStartupActivity"/></include>（请参阅 `StartupActivity#BACKGROUND_POST_STARTUP_ACTIVITY` 的 Javadoc）。

`com.intellij.codeHighlighting.TextEditorHighlightingPassFactory` 注册
: 使用新的专用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.highlightingPassFactory"/></include>。

`com.intellij.openapi.fileTypes.FileTypeFactory` 已弃用
: 当通过文件扩展名、模式或精确文件名匹配注册文件类型时，请使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileType"/></include> 代替（请参阅 [示例](language_and_filetype.md#register-the-file-type)）。

`@org.jetbrains.annotations.ApiStatus.NonExtendable`
: 表示注解的 API 类、接口或方法不得被外部插件扩展、实现或重写，只能通过类和接口获取或实例化，或对方法进行调用。

`@org.jetbrains.annotations.ApiStatus.OverrideOnly`
: 表示注解的方法属于 SPI（服务提供者接口），意在仅被实现或重写，而绝不能被外部插件调用。

`com.intellij.util.Query.forEach`
: 默认为线程安全，以防止客户端使用未同步集合时出现问题。

`com.intellij.openapi.projectRoots.SdkType#getInvalidHomeMessage`
: 当选择无效的 SDK 路径时，返回专用消息（例如JRE 而非 JDK）。

### IntelliJ IDEA 2019.2

Java 功能已提取为一个插件。
: 如果插件依赖 Java，现在必须明确指定；详情请参阅 [](plugin_compatibility.md#java)。

解耦插件
: 几个不再积极维护的技术插件（J2ME，JsTestDriver，Struts 1.x）已移至 [独立仓库](https://github.com/JetBrains/intellij-obsolete-plugins/)。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2019.1

### IntelliJ 平台 2019.1 {id="intellij-platform-20191"}

`com.intellij.testFramework.InspectionTestCase` 已更改为轻量级测试。
: 请使用专用的 `ProjectDescriptor`，或在 `tearDown()` 中回滚项目设置更改（请参阅 [轻量级与重型测试](light_and_heavy_tests.md)）。

`@org.jetbrains.annotations.ApiStatus.AvailableSince`
: IntelliJ 平台的外部注解会自动生成并附加到插件项目中（取代 `@since` 的 Javadoc）。

`@org.jetbrains.annotations.ApiStatus.ScheduledForRemoval`
: IntelliJ 平台的外部注解会自动生成并附加到插件项目中。
  这使得可以高亮显示在较新平台版本中已移除的 API。

`@org.jetbrains.annotations.ApiStatus.Internal`
: 表示注解的元素不应被视为公共 API。
  不要在 IntelliJ 平台之外使用，参阅 [](api_internal.md)。

`PsiReferenceProvider` 断言底层元素
: 断言为给定底层 `PsiElement` 创建了引用。 [问题](https://youtrack.jetbrains.com/issue/IDEA-203954)

`CachedValue` 更严格的断言
: 在测试和 EAP/内部模式中启用，参阅 [`CachedValueStabilityChecker`](%gh-ic%/platform/core-impl/src/com/intellij/util/CachedValueStabilityChecker.java) Javadoc。
