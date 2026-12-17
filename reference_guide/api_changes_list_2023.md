<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2023.* 中的不兼容变更

<!--
Before documenting a breaking API change, please make sure that the change cannot be avoided in an alternative way.

APIs marked with @Deprecated(forRemoval=true), @ApiStatus.Experimental, @ApiStatus.Internal, or @ApiStatus.ScheduledForRemoval don't need to be documented.

To document a new incompatible change, add a new line with the problem pattern followed by a 2nd line with ": "-prefixed human-readable description
and recommended fix/action (REQUIRED, please write full sentence ending with '.', see existing entries as reference).
Non-platform changes must be grouped under relevant section for plugin.

The following problem patterns are supported and must be followed EXACTLY (e.g., no '#' instead of '.'):

<package name> package removed

<class name> class removed
<class name> class renamed to <new class name>
<class name> class moved to package <package name>

<class name>.<method name>(<human-readable parameters>) marked abstract
<class name>.<method name>(<human-readable parameters>) abstract method added
<class name>.<method name>(<human-readable parameters>) method removed
<class name>.<method name>(<human-readable parameters>) method moved to the superclass
<class name>.<method name>(<human-readable parameters>) method return type changed from <before> to <after>
<class name>.<method name>(<human-readable parameters>) method visibility changed from <before> to <after>
<class name>.<method name>(<human-readable parameters>) method marked final
<class name>.<method name>(<human-readable parameters>) method parameter <type> removed
<class name>.<method name>(<human-readable parameters>) method parameter type changed from <before> to <after>
<class name>.<method name> method <parameter name> parameter marked @<class name>
<class name> (class|interface) now (extends|implements) <class name> and inherits its final method <method name>(<human-readable parameters>)?
<class name> (class|interface) now (extends|implements) <class name> and inherits its abstract method <method name>(<human-readable parameters>)?
<class name> class now interface

<class name>(<human-readable parameters>) constructor removed
<class name>(<human-readable parameters>) constructor parameter <type> removed
<class name>(<human-readable parameters>) constructor parameter type changed from <before> to <after>
<class name>(<human-readable parameters>) constructor visibility changed from <before> to <after>

<class name>.<field name> field removed
<class name>.<field name> field moved to the superclass
<class name>.<field name> field type changed from <before> to <after>
<class name>.<field name> field visibility changed from <before> to <after>

<property name> property removed from resource bundle <bundle name>

Where the placeholders must be enclosed in code quotes (`name`):

<class name> is a fully-qualified name of the class, e.g. `com.intellij.openapi.actionSystem.AnAction$InnerClass`.
<method name> is the exact method's name. Note that constructors have dedicated patterns.
<human-readable parameters> is a string representing parameters, which are not necessarily fully qualified. They do not affect the parser. For example, instead of (java.lang.Object, java.util.List, int) you are free to write (Object, List<String>, int)
<parameter name> is exact name of the method's parameter
<property name> is a full name of a property from .properties file, like `some.action.description`
<bundle name> is a fully qualified name of the property bundle, which includes its package, like `message.IdeBundle`

NOTE: If a code change you're trying to document doesn't match any of the above patterns, please ask in #plugins-verifier

NOTE: You are allowed to prettify the pattern using links: [`org.example.Foo`](https://github.com/JetBrains/intellij-community/tree/master/)

NOTE: Entries not starting with code quotes (`name`) can be added to document non-code changes and will be skipped in API verification.
-->

<link-summary>2023.* 版本中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2023.3

### IntelliJ 平台 2023.3 {id="intellij-platform-20233"}

Threading Model changes
: 请参阅更新后的 [](threading_model.md).

Removal of commons-lang2 and commons-collections libraries
: _commons-lang2_ 库将被移除，一个临时兼容层（标记为 `@Deprecated(forRemoval = true)` 以突出其使用情况）已打包内置.
请考虑迁移到 _commons-lang3_ 或 _commons-text_ 库，并将它们打包到插件中。
_commons-collections_ 库将被移除。

JsonPath library unbundled
: 将 [显式地](https://youtrack.jetbrains.com/issue/IDEA-328219) 打包到插件中.

`com.intellij.codeInsight.intention.BaseElementAtCaretIntentionAction.isAvailable` method `Editor` parameter marked `@NotNull`
: 这可能会破坏使用 Kotlin 编写的继承类的源兼容性，如果这些类将其声明为可空类型.

`com.intellij.codeInsight.intention.BaseElementAtCaretIntentionAction.invoke` method `Editor` parameter marked `@NotNull`
: 这可能会破坏使用 Kotlin 编写的继承类的源兼容性，如果这些类将其声明为可空类型.

`com.intellij.openapi.actionSystem.ex.ActionUtil.showDumbModeWarning(Project, AnActionEvent[])` method removed
: 请使用 `showDumbModeWarning(Project project, AnAction action, AnActionEvent @NotNull ... events)` 代替.

`com.intellij.profiler.eventtrace` package removed
: 更新代码使用方式.

`org.jetbrains.plugins.gradle.service.project.GradleProjectResolverUtil.buildDependencies(ProjectResolverContext, Map, Map, DataNode, Collection, DataNode)` method parameter type changed from `Map<String, String>` to `ArtifactMappingService`
: 更新此方法的使用情况.
  将参数 `artifactsMap` 的值更改为 `ArtifactMappingService` 实例。
  可从 `ProjectResolverContext` 获取，或使用 `MapBasedArtifactMappingService` 在原地创建。

`org.jetbrains.plugins.gradle.service.project.GradleProjectResolver.CONFIGURATION_ARTIFACTS` field removed
: 通过该键已无法访问相关的映射信息.
  构件映射数据现在存储在 `ArtifactMappingService` 实例中，可通过 `org.jetbrains.plugins.gradle.service.project.ProjectResolverContext#getArtifactsMap()` 获取。

`com.intellij.ide.plugins.enums.PluginsGroupType.FEATURED` enum renamed to `com.intellij.ide.plugins.enums.PluginsGroupType.STAFF_PICKS`
: 请使用 `com.intellij.ide.plugins.enums.PluginsGroupType.STAFF_PICKS` 代替.

`com.intellij.ide.plugins.newui.SearchWords.ORGANIZATION` enum renamed to `com.intellij.ide.plugins.newui.SearchWords.VENDOR`
: 请使用 `com.intellij.ide.plugins.newui.SearchWords.VENDOR` 代替.

`com.intellij.execution.console.ConsoleHistoryCopyHandler.PROMPT_LENGTH_MARKER` field removed
: 请使用 `com.intellij.execution.console.ConsoleHistoryCopyHandlerKt#PROMPT_LENGTH_MARKER` 代替.

### 协作工具模块 2023.3 {id="collaboration-tools-module-20233"}

`com.intellij.collaboration.ui.codereview.action.CodeReviewCheckoutRemoteBranchAction` class removed
: 操作已移动到视图模型中.

`com.intellij.collaboration.ui.codereview.details.CodeReviewDetailsBranchComponentFactory.create(CoroutineScope, CodeReviewBranchesViewModel, AnAction, DataContext)` method removed
: 操作已移动到视图模型中.

`com.intellij.collaboration.ui.codereview.diff.viewer.DiffEditorUtilKt` class removed
: 已移动至 `com.intellij.collaboration.ui.codereview.editor.EditorComponentInlaysUtilKt.controlInlaysIn`.

`com.intellij.collaboration.ui.toolwindow.ReviewListTabComponentDescriptor` class removed
: 描述符被移除，改用标签类型 `com.intellij.collaboration.ui.toolwindow.ReviewTab`.

`com.intellij.collaboration.ui.toolwindow.ReviewTabsController` class removed
: 控制器被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewToolwindowDataKeys.getREVIEW_TABS_CONTROLLER()` method removed
: 控制器被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectContext` class removed
: 上下文被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewToolwindowViewModel.getProjectVm()` method return type changed from `SharedFlow<C>` to `SharedFlow<PVM>`
: 上下文被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewTabsComponentFactory.createReviewListComponent(CoroutineScope, PVM)` abstract method added
: 上下文被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewTabsComponentFactory.createTabComponent(CoroutineScope, PVM, TVM)` abstract method added
: 上下文被重写为视图模型 `com.intellij.collaboration.ui.toolwindow.ReviewToolwindowProjectViewModel`.

`com.intellij.collaboration.ui.toolwindow.ReviewToolwindowTabsManagerKt.manageReviewToolwindowTabs(CoroutineScope, ToolWindow, ReviewToolwindowViewModel, ReviewTabsController, ReviewTabsComponentFactory, String)` method removed
: 增加了标签视图模型类型.

`com.intellij.collaboration.ui.codereview.timeline.TimelineDiffComponentFactory.createDiffComponent(Project, EditorFactory, PatchHunk, Pair, Pair)` method removed
: 添加了协程作用域以跟踪编辑器生命周期.

`com.intellij.collaboration.ui.codereview.details.model.CodeReviewChangesViewModelBase` class removed
: 移除了错误的 [EDT](threading_model.md) 依赖实现.

`com.intellij.collaboration.async.CoroutineUtilKt.DisposingScope(Disposable, CoroutineContext)` method removed
: 请使用 `com.intellij.collaboration.async.CoroutineUtilKt.disposingScope(CoroutineContext)` 代替.

`com.intellij.collaboration.ui.codereview.details.model.CodeReviewChangesViewModel.getReviewCommits()` method return type changed from `Flow` to `SharedFlow`
: 强制使用具体类型以确保正确行为

`com.intellij.collaboration.ui.codereview.details.model.CodeReviewChangesViewModel.getSelectedCommit()` method return type changed from `Flow` to `SharedFlow`
: 强制使用具体类型以确保正确行为

`com.intellij.collaboration.ui.codereview.details.model.CodeReviewChangesViewModel.getSelectedCommitIndex()` method return type changed from `Flow` to `SharedFlow`
: 强制使用具体类型以确保正确行为

`com.intellij.collaboration.auth.ui.login.LoginTokenGenerator.generateToken(String)` method return type changed from `String` to `void`
: 移除了未使用的返回值

`com.intellij.collaboration.auth.ui.login.TokenLoginDialog(Project, Component, LoginModel, String, DialogPanelSupplier)` constructor parameter type changed from `() -> DialogPanel`  to `CoroutineScope.() -> DialogPanel`
: 允许在对话面板中使用对话作用域

`com.intellij.collaboration.ui.codereview.list.search.ChooserPopupUtil.showAsyncChooserPopup(RelativePoint, Flow<List<T>>, Mapper, ListCellRenderer, PopupConfig)` method parameter type changed from `Flow<List<T>>` to `Flow<Result<List<T>>>`
: 在弹出窗口中处理列表加载错误

`com.intellij.collaboration.ui.codereview.list.search.ChooserPopupUtil.showAsyncChooserPopup(RelativePoint, Flow<List<T>>, Presenter, PopupConfig)` method parameter type changed from `Flow<List<T>>` to `Flow<Result<List<T>>>`
: 在弹出窗口中处理列表加载错误

### Java 插件 2023.3 {id="java-plugin-20233"}

`com.siyeh.ipp.base.Intention` 类已被移除
:
作为迁移到 [](mod_command.md) API 的一部分，该类被完全移除。
它是实现模块的一部分，从未打算被外部插件继承。
考虑直接实现 [`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java)。

`com.intellij.codeInsight.TailTypes` class renamed to `com.intellij.codeInsight.JavaTailTypes`
: 更新代码使用方式.

`com.intellij.unscramble.ThreadDumpParser` class moved to package `com.intellij.threadDumpParser`
: 更新代码使用方式.

### JavaScript 插件 2023.3 {id="javascript-plugin-20233"}

`com.intellij.lang.javascript.buildTools.npm.PackageJsonUtil.createPackageJson(PsiDirectory, boolean)` method removed
: 请使用 `com.intellij.lang.javascript.buildTools.npm.PackageJsonFileTemplate.create(PsiDirectory, boolean, Consumer<PsiFile>)` 代替.

### 外部系统运行配置 2023.3 {id="external-system-run-configuration-20233"}

Property `com.intellij.openapi.externalSystem.service.ui.command.line.CompletionTableInfo.completionInfo` replaced by suspend function `CompletionTableInfo.collectCompletionInfo`
: 实现新函数以支持异步补全收集.

Property `com.intellij.openapi.externalSystem.service.ui.command.line.CompletionTableInfo.tableCompletionInfo` replaced by suspend function `CompletionTableInfo.collectTableCompletionInfo`
: 实现新函数以支持异步补全收集.

Function `com.intellij.openapi.externalSystem.service.ui.completion.TextCompletionField.getCompletionVariants` replaced by property `TextCompletionField.completionCollector`
: 实现新函数以支持异步补全收集.

`com.intellij.openapi.externalSystem.service.execution.configuration.SettingsFragmentsContainer` class renamed to `com.intellij.openapi.externalSystem.service.execution.configuration.fragments.SettingsEditorFragmentContainer`
: 使用新的运行配置片段构建器.

`com.intellij.openapi.externalSystem.service.execution.configuration.SettingsEditorLabeledComponent` class moved to package `com.intellij.openapi.externalSystem.service.execution.configuration.fragments`
: 使用新的运行配置片段构建器.

Parameter type of fragment builder functions from `ExternalSystemRunConfigurationUtil` file changed from `C` to `(Disposable) -> C`
: 使用新的运行配置片段构建器.

Fragment builder functions from `ExternalSystemRunConfigurationUtil` file moved to `SettingsEditorFragmentBuilders` and `ExternalSystemRunConfigurationFragmentBuilders` files
: 使用新的运行配置片段构建器.

### Kotlin 插件 2023.3 {id="kotlin-plugin-20233"}

`org.jetbrains.kotlin.idea.actions.JavaToKotlinAction.Companion` class renamed to `org.jetbrains.kotlin.idea.actions.JavaToKotlinAction.Handler`
: 为了避免在操作实例化时过早加载额外代码.

`org.jetbrains.kotlin.idea.compiler.configuration.KotlinIdePluginVersion.Companion` class removed
: 现在 Kotlin 插件版本不包含编译器版本，因此该类已不再必要.
  使用 `com.intellij.openapi.application.ApplicationInfo` 获取 IntelliJ 版本。

`org.jetbrains.kotlin.idea.compiler.configuration.KotlinIdePluginVersion` class removed
: 现在 Kotlin 插件版本不包含编译器版本，因此该类已不再必要.
  使用 `com.intellij.openapi.application.ApplicationInfo` 获取 IntelliJ 版本。


### Markdown 插件 2023.3 {id="markdown-plugin-20233"}

`org.intellij.plugins.markdown.editor.images` package removed
: 使用 `org.intellij.plugins.markdown.images` 来自 `intellij.markdown.images` 模块.

`org.intellij.plugins.markdown.lang.psi.MarkdownPsiElementFactory.createHtmlBlockWithImage(Project, MarkdownImageData)` method removed
: 请使用 `org.intellij.plugins.markdown.images.editor.ImagePsiElementFactory.createHtmlBlockWithImage` 代替.

`org.intellij.plugins.markdown.lang.psi.MarkdownPsiElementFactory.createHtmlImageTag(Project, MarkdownImageData)` method removed
: 请使用 `org.intellij.plugins.markdown.images.editor.ImagePsiElementFactory.createHtmlImageTag` 代替.

`org.intellij.plugins.markdown.lang.psi.MarkdownPsiElementFactory.createImage(Project, String, String, String)` method removed
: 使用 `org.intellij.plugins.markdown.images.editor.ImagePsiElementFactory.createImage`.

`action.org.intellij.plugins.markdown.ui.actions.styling.InsertImageAction.insert.popup.text` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.browse.image.title` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.convert.to.html.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.description.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.height.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.path.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.screen.reader.text.panel.title` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.title.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.configure.image.dialog.width.label` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

`markdown.insert.image.dialog.title` property removed from resource bundle `messages.MarkdownBundle`
: 请使用 `org.intellij.plugins.markdown.images.MarkdownImagesBundle` 代替.

### Python 插件 2023.3 {id="python-plugin-20233"}

`org.jetbrains.plugins.notebooks.jupyter.variables` package removed
: 现在是独立的 _Jupyter_ 插件的一部分.

`com.jetbrains.python.psi.PyClass.getPropertiesInherited(TypeEvalContext)` abstract method added
: 应实现该方法.

### 数据库插件 2023.3 {id="database-plugin-20233"}

`com.intellij.database.datagrid.DataGrid.getName(ModelIndex<GridColumn>)` method removed
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.setDisplayType(ModelIndex<GridColumn>, DisplayType)` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.getDisplayType(ModelIndex<GridColumn>)` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.getPureDisplayType(ModelIndex<GridColumn>)` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.setBinaryDisplayType(ModelIndex<GridColumn>, BinaryDisplayType)` method removed
: 请使用 `com.intellij.database.datagrid.DataGrid.setDisplayType(ModelIndex<GridColumn>, DisplayType)` 代替.

`com.intellij.database.datagrid.DataGrid.getBinaryDisplayType(ModelIndex<GridColumn>)` method removed
: 请使用 `com.intellij.database.datagrid.DataGrid.getDisplayType(ModelIndex<GridColumn>)` 代替.

`com.intellij.database.datagrid.DataGrid.getPureBinaryDisplayType(ModelIndex<GridColumn>)` method removed
: 请使用 `com.intellij.database.datagrid.DataGrid.getPureDisplayType(ModelIndex<GridColumn>)` 代替.

### 包检查插件 2023.3 {id="package-checker-plugin-20233"}

`com.intellij.packageChecker.maven.MavenSharedDependenciesModel` class renamed to `com.intellij.packageChecker.java.BuildSystemDependenciesModelBase`
: 重命名为更准确且更通用的名称.

## 2023.2

### IntelliJ 平台 2023.2 {id="intellij-platform-20232"}

`com.intellij.openapi.actionSystem.AnActionEvent.getInputEvent()` method return type changed from `InputEvent` to `@Nullable InputEvent`
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

Specify `displayName`/`key` for `Configurable`
: 为提升性能，提供 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationConfigurable"/></include> 或 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectConfigurable"/></include> 中的一项属性（参阅 [](settings_guide.md)）.

`com.intellij.remote.RemoteProcess.setWindowSize(int, int)` abstract method added
: 应实现该方法.

### 数据库插件 2023.2 {id="database-plugin-20232"}

`com.intellij.database.dataSource.DataSourceStorageCore` class removed
: 请使用 `com.intellij.database.dataSource.DataSourceStorage` 代替.

`com.intellij.database.dataSource.DataSourceStorageUtil` class removed
: 请使用 `com.intellij.database.dataSource.DataSourceStorage` 代替.

`com.intellij.database.dataSource.DataSourceStorageCore$Listener` class renamed to `com.intellij.database.dataSource.DataSourceStorage$Listener`
: `Core` 类从层级结构中移除.

`com.intellij.database.datagrid.CoreGrid.showCell(ModelIndex<Row>, ModelIndex<Column>)` method parameter type changed from `ModelIndex<Row>` to `int`
: `ModelIndex` 类用于引用表模型中的数据.
  即使表格滚动到第 _N>1_ 页，表格模型的行索引也从 0 开始。
  参数类型已更改为 `int`，以表明其是数据库表中的绝对索引。

`com.intellij.database.datagrid.DataGrid.getName(ModelIndex<GridColumn>)` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

### Maven 插件 2023.2 {id="maven-plugin-20232"}

`org.jetbrains.idea.maven.server.MavenEmbedderWrapper.customizeForResolve(MavenConsole, MavenProgressIndicator)` method removed
: 请使用 `resolveProject(Collection, MavenExplicitProfiles, ProgressIndicator, MavenSyncConsole, MavenConsole, MavenWorkspaceMap, boolean)` 代替.

`org.jetbrains.idea.maven.server.MavenEmbedderWrapper.execute(VirtualFile, Collection, Collection, List)` method removed
: 请使用 `executeGoal(Collection, String, MavenProgressIndicator, MavenConsole)` 代替.

### Apache Velocity 插件 2023.2 {id="apache-velocity-plugin-20232"}

`com.intellij.velocity.psi.VtlVariable.getPsiType()` method return type changed from `com.intellij.psi.PsiType` to `com.intellij.velocity.psi.VtlVariableType`
: 使用 `com.intellij.velocity.java.reference.VtlPsiType` 将 Java 类型包装以从实现中返回结果.

### JSON Path 插件 2023.2 {id="json-path-plugin-20232"}

Moved package `com.intellij.jsonpath`
: 它现在是独立的 _JSONPath_ 插件的一部分.
  在 `com.intellij.jsonpath` 上使用 [添加依赖](plugin_dependencies.md) 以使用其 API。

## 2023.1

### IntelliJ 平台 2023.1 {id="intellij-platform-20231"}

Apache Batik library unbundled
: 请捆绑并使用 [echosvg](https://github.com/css4j/echosvg) 库代替.

`com.intellij.grazie.text.RuleGroup.Companion.getLITERALS() method removed`
: 已被常量字段 `LITERALS` 替代.

`com.intellij.ui.treeStructure.SimpleNode.doUpdate()` method removed
: 它已被 `doUpdate(PresentationData)` 替代，该方法现在仅应修改其参数的状态.

`com.intellij.ide.ui.laf.darcula.ui.DarculaProgressBarUI.getFinishedColor()` method removed
: 请使用 `getFinishedColor(JComponent c)` 重载代替.

`com.intellij.openapi.externalSystem.view.ExternalSystemNode.setNameAndTooltip(String, String)` method removed
: 请使用 `setNameAndTooltip(PresentationData, String, String)` 重载代替.

`com.intellij.openapi.externalSystem.view.ExternalSystemNode.setNameAndTooltip(String, String, String)` method removed
: 请使用 `setNameAndTooltip(PresentationData, String, String, String)` 重载代替.

`com.intellij.openapi.externalSystem.view.ExternalSystemNode.setNameAndTooltip(String, String, SimpleTextAttributes)` method removed
: 请使用 `setNameAndTooltip(PresentationData, String, String, SimpleTextAttributes)` 重载代替.

`com.intellij.ssh.config.unified.SshConfigManager.register(boolean, String, String, String, String, AuthType, String, String, boolean, boolean, String, String)` method parameter `String` removed
: 本地端口是隧道配置的一部分，而非 SSH 设置.

`com.intellij.openapi.fileEditor.impl.HTMLEditorProvider.Companion.getAFFINITY_KEY()` method removed
: 这是一个意外暴露的内部 API.
  请使用 `HTMLEditorProvider.openEditor()` 方法，或实现一个自定义文件编辑器提供者。

`com.intellij.execution.RunnerAndConfigurationSettings.setFocusToolWindowBeforeRun(boolean)` abstract method added
: 该接口不打算在外部插件中实现.

`com.intellij.execution.RunnerAndConfigurationSettings.getFocusToolWindowBeforeRun()` abstract method added
: 该接口不打算在外部插件中实现.

### 数据库插件 2023.1 {id="database-plugin-20231"}

`com.intellij.database.dataSource.url.TypeDescriptor.ParamEditor` class moved to package `com.intellij.database.dataSource.url`
: 内部接口已移至高层级.

`com.intellij.database.dataSource.url.TypesRegistry.BaseTypeDescriptor` class moved to package `com.intellij.database.dataSource.url.ui`
: UI 从 `TypesRegistry` 提取至 `TypesRegistryUi`.
  使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.database.urlParamEditorProvider"/></include> 注册参数描述符，使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.database.urlParamEditorUiProvider"/></include> 注册参数编辑器描述符。

`com.intellij.database.datagrid.DataGrid.setAnonymousColumnName(String)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewAdditionalRowsCount(int)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewAllowMultilineColumnLabels(boolean)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewPaintHorizontalLines(boolean)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewShowRowNumbers(boolean)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewTransparentHeaderBackground(boolean)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.setResultViewVisibleRowCount(int)` method removed
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.countSortedColumns()` abstract method added
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.getAppearance()` abstract method added
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.getHoveredRowBackground()` abstract method added
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.datagrid.DataGrid.getStripeRowBackground()` abstract method added
: 仅需重新编译实现 `DataGrid` 且委托调用实际 `DataGrid` 实现的类.

`com.intellij.database.plan.ExplainPlanProvider.createRawExplainTask(LocalDataSource dataSource, boolean analyze)` abstract method added
: 应实现该方法.

### JavaScript 插件 2023.1 {id="javascript-plugin-20231"}

`com.intellij.lang.javascript.JavascriptParserDefinition.createFile(FileViewProvider)` method return type changed from `com.intellij.lang.javascript.psi.JSFile` to `com.intellij.psi.PsiFile`
: 需支持 Astro 文件格式.

### JavaScript 调试插件 2023.1 {id="javascript-debugger-plugin-20231"}

`org.jetbrains.wip.WipVm.initDomains()` method return type changed from `void` to `org.jetbrains.concurrency.Promise<*>`
: `initDomains()` 现在是可等待的，以支持 WIP/CDP 域依赖的初始化逻辑.

`org.jetbrains.wip.WipVm.ready()` method return type changed from `void` to `org.jetbrains.concurrency.Promise<*>`
: `ready()` 现在是可等待的，以支持 WIP/CDP 连接依赖的初始化逻辑.

### JetBrains 网关插件 2023.1 {id="jetbrains-gateway-plugin-20231"}

`com.jetbrains.gateway.ssh.HighLevelHostAccessor.isPathPresentOnRemote(String, FileSystemItem)` method parameter type changed from `String` to `com.jetbrains.gateway.ssh.deploy.RemotePath`
: 使用字符串而非路径在跨平台开发中会破坏大量功能，且通常不是一个好主意.
  使用 `com.jetbrains.gateway.ssh.HighLevelHostAccessor.makeRemotePath` 为需要该参数的任何方法准备一个路径。

### PHP 插件 2023.1 {id="php-plugin-20231"}

`com.jetbrains.php.config.library.PhpIncludePathManager.getRoots()` method removed
: 该类不再处理在非运行时 `com.jetbrains.php.config.library.PhpLibraryRootProvider` 中配置的所有路径.
  在 <control>Include Path Settings</control> 中配置的路径可通过 `PhpIncludePathManager.getIncludePaths()` 获取。
  作为通过 `PhpIncludePathManager.getAllIncludedRoots()` 解析的根路径的所有额外路径。
