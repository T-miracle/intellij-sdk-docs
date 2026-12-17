<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2020.* 中的重要变更

<link-summary>2020.* 中已知的重要 API 变更列表</link-summary>

JetBrains 已发布 IntelliJ 平台 2020 年的路线图：[第一部分](https://blog.jetbrains.com/idea/2019/12/intellij-platform-roadmap-for-2020/) [第二部分](https://blog.jetbrains.com/idea/2020/01/intellij-based-ide-features-roadmap-for-2020/)

## 2020.3

### IntelliJ 平台 2020.3 {id="intellij-platform-20203"}

IntelliJ 平台已迁移到 Java 11
: 现在必须使用 Java 11，请参阅 [博客文章](https://blog.jetbrains.com/platform/2020/09/intellij-project-migrates-to-java-11/)。

项目模型的内部变更
: 针对项目模型表示的重大重构进行了内部变更，请参阅 [博客文章](https://blog.jetbrains.com/platform/2020/10/new-implementation-of-project-model-interfaces-in-2020-3/) 以获取详细信息。
  这不应影响任何正确使用 IntelliJ API 且不访问内部类的插件。

`IReparseableLeafElementType` 的重新解析
: 对于其 `IElementType` 实现该接口的元素，平台在对叶元素进行修改前后尝试重新解析，从而避免整个文件的重新解析。

生成 HTML 片段
: 使用 [`HtmlBuilder`](%gh-ic%/platform/util/src/com/intellij/openapi/util/text/HtmlBuilder.java) 生成格式化内容，例如用于 [文档](documentation.md)。

可扩展的 HTML 解析器/解析器
: 实现 [`HtmlEmbeddedContentSupport`](%gh-ic%/xml/xml-parser/src/com/intellij/html/embedding/HtmlEmbeddedContentSupport.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.html.embeddedContentSupport"/></include> 中注册，以将任意标记嵌入到任意标签或属性中。
请注意，来自 `com.intellij.lexer.BaseHtmlLexer` 的旧 API 已不再工作。

操作机制（Action System）
: [](action_system.md) 中的新功能：`<override-text>` 现在也适用于 [`<group>`](plugin_configuration_file.md#idea-plugin__actions__group)，[`<synonym>`](plugin_configuration_file.md#idea-plugin__actions__action__synonym) 在搜索操作时提供替代名称，且可排除分组从搜索结果中。

欢迎页面自定义
: 为了提供额外的自定义标签页，请实现 [`WelcomeTabFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/WelcomeTabFactory.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.welcomeTabFactory"/></include> 中注册。

文件类型与 IDE 的关联
: 为了在操作系统中控制文件类型与 IDE 的关联，请实现 [`OSFileIdeAssociation`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/OSFileIdeAssociation.java)。

阅读模式自定义
: 实现 [`ReaderModeProvider`](%gh-ic%/platform/editor-ui-api/src/com/intellij/codeInsight/actions/ReaderModeProvider.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.readerModeProvider"/></include> 中注册，以对在阅读模式下渲染的文件应用自定义设置。
  提供 `com.intellij.codeInsight.actions.ReaderModeMatcher` 以禁用特定文件集的阅读模式。

文本编辑器自定义
: 实现 [`TextEditorCustomizer`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/fileEditor/impl/text/TextEditorCustomizer.kt) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.textEditorCustomizer"/></include> 中注册，以自定义创建的编辑器。<br/>
**注意：`TextEditorCustomizer` 自 2024.2 版本起已被标记为内部使用。**
请参阅 [替换内容](api_internal.md#intellij-platform)。

### JavaScript 插件 2020.3 {id="javascript-plugin-20203"}

发布了 JavaScript 测试框架
: 这允许使用现有的测试基类，详情请参阅 [WebStorm 插件开发](webstorm.md#javascript-test-framework) 页面。

### CLion/AppCode 2020.3

项目配置中需要的变更
: 针对 2020.3 版本，请参阅 [迁移指南](https://blog.jetbrains.com/clion/2020/12/migration-guide-for-plugins-2020-3/)。


## 2020.2

### IntelliJ 平台 2020.2 {id="intellij-platform-20202"}

在 `Configurable` 中禁止构造函数注入
: 请仅在需要时获取必要组件（现在已记录为 ERROR）。

通过 `Path` 查找 `VirtualFile`
: 增加了 `VirtualFileManager.findFileByNioPath()`/`refreshAndFindFileByNioPath()`。
  参阅 `VirtualFile.toNioPath()`。

图标提示描述
: 通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.iconDescriptionBundle"/></include> 注册资源包，以自动为所有 [`SimpleColoredComponent`](%gh-ic%/platform/platform-api/src/com/intellij/ui/SimpleColoredComponent.java) 渲染器提供提示信息。

指定与模块的不兼容性
: 如果 IDE 包含指定模块，插件可以 [标记自身不兼容](plugin_compatibility.md#declaring-incompatibility-with-module)。

`com.intellij.openapi.editor.markup.MarkupModel` 方法使用 `TextAttributesKey`
: 为支持编辑器实时颜色方案切换，将调用从使用 `TextAttributes` 的方法中更改。

支持 WebP 图像
: 平台现在内置支持 [WebP](https://en.wikipedia.org/wiki/WebP) 格式的图像。

通过 hashbang（`#!`）实现 FileType 映射
: Specify `hashBangs` attribute in <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileType"/></include>.
  [问题](https://youtrack.jetbrains.com/issue/IDEA-175757)

向“关于”对话框中添加信息
: 实现 [`AboutPopupDescriptionProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/AboutPopupDescriptionProvider.kt) 并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.aboutPopupDescriptionProvider"/></include> 中。

意图/快速修复的预览
: 为支持意图弹窗中的预览，必须提供合适的 [`FileModifier`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/FileModifier.java)（默认实现 `FileModifier.getFileModifierForPreview()` 在大多数情况下适用）。

将 Run Anything/Terminal 命令委托给 IDE 功能
: 通过实现 [`TerminalShellCommandHandler`](%gh-ic%/platform/execution-impl/src/com/intellij/terminal/TerminalShellCommandHandler.kt)（<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.terminal.shellCommandHandler"/></include>）切换到匹配的 IDE 功能。
  [博客文章](https://blog.jetbrains.com/idea/2020/07/run-ide-features-from-the-terminal/)

取消使用 JavaFX，改用 JCEF
: JetBrains 建议切换到 [JCEF](embedded_browser_jcef.md)，详情请参阅 [博客文章](https://blog.jetbrains.com/platform/2020/07/javafx-and-jcef-in-the-intellij-platform/)。

ASM 库 8.0.1
: 从 7.0.1 更新。

验证编辑器高亮的词法分析器
: 词法分析器使用 [`ValidatingLexerWrapper`](%gh-ic%/platform/editor-ui-ex/src/com/intellij/openapi/editor/ex/util/ValidatingLexerWrapper.java) 包装以验证其生成连续的标记序列，并且在迭代过程中不会卡住。

### IntelliJ IDEA 2020.2

解耦插件
: 多个插件（ASP、CFML、Flash/Flex、GWT、JBoss Seam Pageflow、JBoss Seam、JBoss jBPM、OSGi、Play Framework、Resin、Seam Navigation、Tapestry、Virgo/dmServer）针对已不再积极维护的技术已被解包。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2020.1

### IntelliJ 平台 2020.1 {id="intellij-platform-20201"}

动态插件
: [兼容插件](dynamic_plugins.md) 可以在无需重启 IDE 的情况下安装、更新和卸载。

[`com.intellij.openapi.application.TransactionGuard`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/TransactionGuard.java) 已弃用
: 使用方式已弃用，大多数情况下可被 `com.intellij.openapi.application.Application.invokeLater()` 替代，请参阅 Javadoc 获取更多详情。

`RecursionManager.assertOnMissedCache()` 在测试中默认启用
: 请参阅 [`RecursionManager.CachingPreventedException`](%gh-ic%/platform/util/src/com/intellij/openapi/util/RecursionManager.java) Javadoc 和 [该问题](https://youtrack.jetbrains.com/issue/IDEA-228809) 获取详细信息。

`ResolveCache` 在测试中使用 `IdempotenceChecker`
: 当同一引用在不同线程中解析出不等价结果时会发出报告，参阅 [`IdempotenceChecker`](%gh-ic%/platform/core-impl/src/com/intellij/util/IdempotenceChecker.java)。

重构对话框：内置的“在编辑器中打开”选项
: 将 `addOpenInEditorCheckbox` 构造函数参数设置为启用自定义 `RefactoringDialog` 实现。

可配置的状态栏组件
: 使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.statusBarWidgetFactory"/></include> 提供可禁用或重新排序的组件，详情参阅 [](status_bar_widgets.md)。

JCEF 支持
: 允许在 IDE 中使用基于 Chromium 的浏览器 [嵌入式](embedded_browser_jcef.md)。

根据菜单上下文动态覆盖操作的文本显示
: 在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中的 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 声明内设置 [`<override-text>`](plugin_configuration_file.md#idea-plugin__actions__action__override-text) 元素。

项目打开/导入中的变更
: **从现有源导入**已从欢迎屏幕移除，仅保留**打开或导入**，该操作调用与之前用于提供“从现有源导入”向导步骤的扩展点不同的扩展点（“从现有源导入”向导仍可在 <control>File</control> 菜单中访问）。
  为支持**打开或导入**，插件必须提供 [`ProjectOpenProcessor`](%gh-ic%/platform/platform-api/src/com/intellij/projectImport/ProjectOpenProcessor.kt)。
  `ProjectOpenProcessor.canOpenProject()` 应仅在确保 `true` 能处理时，为用户选择的文件夹返回 `doOpenProject()`。
  如果有多个匹配的处理器，将显示一个简单的选择对话框。
  如果需要额外的手动配置，可以在 `doOpenProject()` 中显示一个模态对话框；然而，强烈建议完全自动完成所有设置（如 Maven 和 Gradle 插件所做）。

### IntelliJ IDEA 2020.1

JetBrains TFS 插件的 EOL（结束支持）
: 请改用 [Azure DevOps](https://plugins.jetbrains.com/plugin/7981-azure-devops) 插件，详情参阅 [博客文章](https://blog.jetbrains.com/idea/2020/01/end-of-support-for-tfs-2014-and-older/)。

解耦插件
: 几个针对已不再积极维护技术的插件（Cloud Foundry、Google App Engine）已被解包（unbundled）。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。
