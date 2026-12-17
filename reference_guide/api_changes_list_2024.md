<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2024.* 中的不兼容变更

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

<link-summary>2024.* 中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2024.3

### IntelliJ 平台 2024.3 {id="intellij-platform-20243"}

`com.intellij.psi.stubs.StubElement.getChildrenStubs()` method return type changed from `List<StubElement>` to `List<StubElement<?>>`
: 原始类型已更改为正确参数化的类型.
  这是一个二进制兼容的变更，但可能导致编译错误。
  在大多数情况下，只需在使用位置添加 `<?>` 即可修复该问题。

Unbundled JUnit library
: 在插件项目中添加显式依赖.

`com.intellij.openapi.actionSystem.impl.MoreActionGroup(boolean, int, DefaultConstructorMarker)` constructor removed
: 使用其他构造函数代替.

`ai.grazie.nlp.stemmer` package removed
: 如果需要，请显式添加对 NLP 平台的依赖.

`com.intellij.openapi.externalSystem.model.task.event.ExternalSystemStartEventImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.ExternalSystemStartEvent`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.TaskOperationDescriptorImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.TaskOperationDescriptor`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.DefaultOperationResult` class renamed to `com.intellij.openapi.externalSystem.model.task.event.OperationResult`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.FailureResultImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.FailureResult`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.SkippedResultImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.SkippedResult`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.SuccessResultImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.SuccessResult`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.ExternalSystemStatusEventImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.ExternalSystemStatusEvent`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.FailureImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.Failure`
: 使用新类

`com.intellij.openapi.externalSystem.model.task.event.ExternalSystemFinishEventImpl` class renamed to `com.intellij.openapi.externalSystem.model.task.event.ExternalSystemFinishEvent`
: 使用新类

Interface `com.intellij.openapi.externalSystem.model.task.event.TaskOperationDescriptor` changed to class
: 使用新类重新编译插件

`com.intellij.openapi.externalSystem.importing.AbstractOpenProjectProvider.linkToExistingProjectAsync(VirtualFile arg0, Project arg1, Continuation arg2)` method marked final
: 重写方法 `com.intellij.openapi.externalSystem.importing.AbstractOpenProjectProvider#linkProject` 代替



### JSON 插件（新）2024.3 {id="json-plugin-new-20243"}

`com.intellij.json.JsonElementTypes` 类已被移除
:
<snippet id="json-plugin-fix">
在新提取的 JSON 插件（`com.intellij.modules.json`）中添加 [显式依赖](plugin_dependencies.md) 到 `plugin.xml`。<br/> 如果插件是针对 2024.3+ 构建的，还需在 Gradle 构建脚本的 [内置插件](tools_intellij_platform_gradle_plugin_dependencies_extension.md#bundled-plugin) 中添加 `com.intellij.modules.json`。
</snippet>

`com.intellij.json.JsonFileType` class removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.JsonLanguage` class removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.JsonParserDefinition` class removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.JsonTokenType` class removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json` package removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.codeinsight` package removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.highlighting` package removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.intellij.json.psi` package removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

`com.jetbrains.jsonSchema` package removed
: <include from="api_changes_list_2024.md" element-id="json-plugin-fix"/>

### 数据库插件 2024.3 {id="database-plugin-20243"}

`com.intellij.database.datagrid.DataGrid.getFormatterConfig(ModelIndex)` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

### 包检查器插件 2024.3 {id="package-checker-20243"}

`com.intellij.packageChecker.model.Dependency(Package, Set, DataContext)` constructor removed
: 使用其他构造函数代替.

### HTTP 客户端插件 2024.3 {id="http-client-plugin-20243"}

`com.intellij.httpClient.http.request.run.HttpRunRequestInfo` class moved to package `com.intellij.httpClient.http.request.run.info`
: 更新代码使用方式.

### JavaScript 插件 2024.3 {id="javascript-plugin-20243"}

`com.intellij.lang.ecmascript6.JSXHarmonyFileType` class renamed to `com.intellij.lang.javascript.JSXFileType`
: 更新代码使用方式.

Interface `com.intellij.lang.javascript.JSElementTypes` no longer extends `com.intellij.lang.javascript.JSStubElementTypes`
: 更新代码使用方式.

Field `com.intellij.lang.javascript.JavaScriptSupportLoader.ECMA_SCRIPT_L4` moved to `com.intellij.lang.javascript.flex.FlexSupportLoader`
: 更新代码使用方式.

### Kotlin 插件 2024.3 {id="kotlin-plugin-20243"}

`org.jetbrains.kotlin.idea.quickfix.AddAnnotationFix(KtElement, ClassId, AddAnnotationFix.Kind, FqName, SmartPsiElementPointer, int, DefaultConstructorMarker)` constructor parameter type changed from `FqName` to `List<String>`
: 更新代码使用方式.


## 2024.2

### IntelliJ 平台 2024.2 {id="intellij-platform-20242"}

`com.intellij.ui.tabs.TabInfo` 类的构造函数需要非空的 `JComponent` 参数。

`com.intellij.execution.lineMarker.ExecutorAction.Companion.wrap(RunContextAction, Int)` method removed
: 请使用 `com.intellij.execution.lineMarker.ExecutorAction.Companion.wrap(AnAction, Executor, Int)` 代替.

`org.apache.sanselan.util` package removed
: `org.apache.sanselan.util.IOUtils` 兼容性补丁已过时；请改用 JRE 方法或 `org.apache.commons.io.IOUtils`.

`com.intellij.platform.workspace.storage.url.VirtualFileUrlManager.getOrCreateFromUri(String)` method removed
: 请使用 `com.intellij.platform.workspace.storage.url.VirtualFileUrlManager.getOrCreateFromUrl(String)` 代替.

`com.intellij.platform.workspace.jps.entities.DependenciesKt.modifyEntity(MutableEntityStorage, LibraryEntity, Function1)` method removed
: 请使用 `com.intellij.platform.workspace.jps.entities.DependenciesKt.modifyLibraryEntity(MutableEntityStorage, LibraryEntity, Function1)` 代替.

`ai.grazie.nlp.utils.UtilsKt.tokenizeByWhitespace(String)` method removed
: NLP 平台内部组件.

### UML 插件 2024.2 {id="uml-plugin-20242"}

`com.intellij.uml.UmlGraphBuilder(Project, Graph2D, Graph2DView, DiagramDataModel<?>, DiagramPresentationModel)` constructor removed
: 请使用 `com.intellij.uml.UmlGraphBuilder(Project, Graph2D, Graph2DView, DiagramDataModel<?>, GraphThreadingType, DiagramPresentationModel)` 代替.

`com.intellij.openapi.graph.impl.builder.GraphBuilderImpl.addEdge(Object, Object, Object)` method removed
: 请使用 `com.intellij.openapi.graph.impl.builder.GraphBuilderImpl.addEdge(Object, Object, String, Object, Object[], Function<? super E,? extends Edge>)` 代替.

### Python 插件 2024.2 {id="python-plugin-20242"}

`com.jetbrains.python.PyElementTypes.STATEMENT_LIST` field type changed from `PyElementType` to `IElementType`
: 更新代码使用方式.

### Kotlin 插件 2024.2 {id="kotlin-plugin-20242"}

`org.jetbrains.kotlin.analysis.low.level.api.fir.LLFirResolveSessionService.getFirResolveSessionNoCaching(module: KtModule)` method removed
: Kotlin 插件内部组件.

`org.jetbrains.kotlin.analysis.project.structure.ProjectStructureProvider.Companion.getModule(Project, PsiElement, KtModule)` method removed
: 请使用 `org.jetbrains.kotlin.analysis.api.projectStructure.KaModuleProvider.Companion.getModule(Project, PsiElement, KtModule)` 代替.

`org.jetbrains.kotlin.codegen.state.TypeMappingUtil.getJVM_SUPPRESS_WILDCARDS_ANNOTATION_FQ_NAME` method removed
: 请使用 `org.jetbrains.kotlin.name.JvmStandardClassIds.getJVM_SUPPRESS_WILDCARDS_ANNOTATION_FQ_NAME` 代替.

`org.jetbrains.kotlin.fir.types.ConeTypeUtilsKt.renderReadableWithFqNames(ConeKotlinType)` method removed
: Kotlin 编译器内部组件.

`org.jetbrains.kotlin.analysis.project.structure.KtModule` class renamed to `org.jetbrains.kotlin.analysis.api.projectStructure.KaModule`
: 更新代码使用方式.

`org.jetbrains.kotlin.fir.expressions.FirAssignmentOperatorStatement` class removed
: Kotlin 编译器内部组件.


### 数据库插件 2024.2 {id="database-plugin-20242"}

`com.intellij.database.datagrid.DataGrid.getCoroutineScope()` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.getModificationTracker()` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.adaptForNewQuery()` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

### HTTP 客户端插件 2024.2 {id="http-client-plugin-20242"}

`com.intellij.httpClient.http.request.HttpRequestPsiConverter.toRequestConfig(HttpRequest)` method visibility changed from `public` to `private`
: 该方法是实现细节.

### 依赖分析插件 2024.2 {id="dependency-analysis-plugin-20242"}

`com.jetbrains.dependencyAnalysis` package removed
: 包 `com.jetbrains.dependencyAnalysis` 已被移除.
  请更新代码以使用新的包 `com.jetbrains.dependencyAnalysis.core`。

## 2024.1

### IntelliJ 平台 2024.1 {id="intellij-platform-20241"}

`com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages, List<PsiElement> elements)` abstract method added
: 请改用 `com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages)` 和 `com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages, PsiElement primaryElement)`.

`com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages)` method removed
: 请使用 `com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages, List<PsiElement> elements)` 代替.

`com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages, PsiElement primaryElement)` method removed
: 请使用 `com.intellij.refactoring.RefactoringHelper.prepareOperation(UsageInfo [] usages, List<PsiElement> elements)` 代替.

`com.jetbrains.commandInterface.commandLine.psi.CommandLineFile` class moved to package `com.intellij.commandInterface.commandLine.psi`
: 更新代码使用方式.

`com.jetbrains.commandInterface.commandLine.CommandLineLanguage` class moved to package `com.intellij.commandInterface.commandLine`
: 更新代码使用方式.

`com.jetbrains.commandInterface.commandLine.psi.CommandLineArgument` class moved to package `com.intellij.commandInterface.commandLine.psi`
: 更新代码使用方式.

`com.jetbrains.commandInterface.commandLine.psi.CommandLineOption` class moved to package `com.intellij.commandInterface.commandLine.psi`
: 更新代码使用方式.

`com.intellij.application.options.editor.CodeFoldingConfigurable.applyCodeFoldingSettingsChanges()` method removed
: 请使用顶层方法 `CodeFoldingConfigurableKt.applyCodeFoldingSettingsChanges` 代替.

`com.intellij.ide.bookmark.providers.LineBookmarkProvider.Companion` class removed
: 请使用 `com.intellij.ide.bookmark.providers.LineBookmarkProvider.Util` 代替.

`com.intellij.execution.process.mediator.util` package removed
: 该包中唯一的扩展方法 `Deferred<T>.blockingGet()` 是反模式，本不应被暴露出来.
  过程调解器和提升服务现已作为产品模块，不再属于平台部分。

`com.intellij.vcs.log.VcsLogFileHistoryHandler.getSupportedVcs()` abstract method added
: 必须实现.

`com.intellij.vcs.log.VcsLogFileHistoryHandler.getHistoryFast(root: VirtualFile, filePath: FilePath, hash: Hash?, filters: VcsLogFilterCollection, commitCount: Int)` abstract method added
: 增加了参数 `filters: VcsLogFilterCollection` 以提供文件历史记录的过滤功能.
  实现 `com.intellij.vcs.log.VcsLogFileHistoryHandler.getSupportedFilters` 以指定此扩展支持哪些过滤器（目前支持分支过滤器、修订版本过滤器和范围过滤器）。

`com.intellij.vcs.log.VcsLogFileHistoryHandler.collectHistory(root: VirtualFile, filePath: FilePath, hash: Hash?, filters: VcsLogFilterCollection, consumer)` abstract method added
: 增加了参数 `filters: VcsLogFilterCollection` 以提供文件历史记录的过滤功能.
  实现 `com.intellij.vcs.log.VcsLogFileHistoryHandler.getSupportedFilters` 以指定此扩展支持哪些过滤器（目前支持分支过滤器、修订版本过滤器和范围过滤器）。

`org.apache.tools` package removed
: 请在插件分发包中提供所有必要的库.

`com.intellij.openapi.projectRoots.impl.ProjectJdkImpl.readExternal(Element, ProjectJdkTable)` method removed
: 请使用 `com.intellij.openapi.projectRoots.impl.ProjectJdkImpl.readExternal(Element, Function<String, SdkTypeId>)` 代替.

`com.intellij.openapi.projectRoots.impl.SdkConfigurationUtil.createSdk(Collection<Sdk>, String, SdkType, SdkAdditionalData, String)` method return type changed from `ProjectJdkImpl` to `Sdk`
: 更新代码使用方式.

`com.intellij.openapi.projectRoots.impl.SdkConfigurationUtil.createSdk(Collection<Sdk>, VirtualFile, SdkType, SdkAdditionalData, String)` method return type changed from `ProjectJdkImpl` to `Sdk`
: 更新代码使用方式.

Class `com.intellij.diff.editor.DiffVirtualFile` now extends `com.intellij.diff.editor.DiffViewerVirtualFile` and inherits its abstract method `com.intellij.diff.editor.DiffViewerVirtualFile.createViewer(Project)`
: 更新代码使用方式.

`com.intellij.diff.tools.combined.CombinedDiffVirtualFile.getSourceId()` method removed
: 更新代码使用方式.

`com.intellij.diff.tools.combined.CombinedDiffModel` interface removed
: 使用 `com.intellij.diff.tools.combined.CombinedDiffModel` 类代替.

`com.intellij.diff.tools.combined.CombinedDiffVirtualFile.createViewer(Project)` abstract method added
: 必须实现.

`com.intellij.openapi.util.io.NioPathUtil.isAncestor(Path, Path, boolean)` method removed
: 请使用 `Path.startsWith()` 代替.

`com.intellij.util.CachedValueBase.setData(CachedValueBase.Data)` abstract method added
: 必须实现.

`com.intellij.util.CachedValueBase.getRawData()` abstract method added
: 必须实现.

Visibility of class `com.intellij.util.CachedValuesFactory` changed from public to internal
: 该类不应直接使用.

`com.intellij.ui.popup.ActionPopupStep.performAction(AnAction, InputEvent)` method parameter type changed from `AnAction` to `ActionItem`
: 请使用 `com.intellij.ui.popup.ActionPopupStep.performActionItem(ActionItem, InputEvent)` 代替.

`com.intellij.openapi.actionSystem.AnAction.getTemplateText()` method marked final
: 请使用 `AnAction.getTemplatePresentation().setText()` 代替.

`com.intellij.openapi.actionSystem.ActionGroup.isPopup()` method marked final
: 请使用 `ActionGroup.getTemplatePresentation().setPopupGroup(boolean)` 代替.

`com.intellij.webcore.packaging.InstalledPackagesPanel.myInstallButton` field removed
: 请使用 `InstalledPackagesPanel.myInstallEnabled` 代替.

### UML 插件 2024.1 {id="uml-plugin-20241"}

`com.intellij.uml.core.actions.ShowDiagramBase.findProviders(AnActionEvent, DiagramProvider, BiFunction)` method removed
: 请使用 `com.intellij.uml.core.actions.ShowDiagramBase.findProviders(DiagramProvider<?>, BiFunction<? super DiagramProvider<?>,? super DataContext,java.lang.Object>, DataContext)` 代替.

### Java 插件 2024.1 {id="java-plugin-20241"}

`com.intellij.lang.properties.RemovePropertyLocalFix` class removed
: 请使用 `com.intellij.codeInsight.daemon.impl.quickfix.DeleteElementFix` 代替.

### Django 插件 2024.1 {id="django-plugin-20241"}

Package `com.jetbrains.jinja2` renamed to `com.intellij.jinja`
: 更新代码使用方式.

### Restructured Text 插件 2024.1 {id="restructured-text-plugin-20241"}

`com.jetbrains.rest.RestLanguage` class moved to package `com.intellij.python.reStructuredText`
: 更新代码使用方式.

### GitHub 插件 2024.1 {id="github-plugin-20241"}

`org.jetbrains.plugins.github.pullrequest.comment.GHPRDiffReviewSupport` class removed
: 迁移至 MVVM.

`org.jetbrains.plugins.github.pullrequest.comment.GHPRDiffReviewSupport.Companion` class removed
: 迁移至 MVVM.

`org.jetbrains.plugins.github.pullrequest.action.GHPRActionKeys.getPULL_REQUEST_DATA_PROVIDER()` method removed
: 迁移至 MVVM，隐藏实现细节.

### Kotlin 插件 2024.1 {id="kotlin-plugin-20241"}

`org.jetbrains.kotlin.ir.visitors.IrElementVisitor.visitInlinedFunctionBlock(inlinedFunctionBlock: IrInlinedFunctionBlock, data: D)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.visitors.IrElementVisitor.visitReturnableBlock(returnableBlock: IrReturnableBlock, data: D)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.visitors.IrElementVisitorVoid.visitInlinedFunctionBlock(inlinedFunctionBlock: IrInlinedFunctionBlock)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.visitors.IrElementVisitorVoid.visitInlinedFunctionBlock(inlinedFunctionBlock: IrInlinedFunctionBlock, data: Nothing?)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.visitors.IrElementVisitorVoid.visitReturnableBlock(returnableBlock: IrReturnableBlock)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.visitors.IrElementVisitorVoid.visitReturnableBlock(retunrableBlock: IrReturnableBlock, data: Nothing?)` abstract method added
: 更新代码使用方式.

`org.jetbrains.kotlin.fir.expressions.FirConstExpression` class renamed `org.jetbrains.kotlin.fir.expressions.FirLiteralExpression`
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.declarations.IrDeclarationOrigin.DELEGATE` class removed
: `org.jetbrains.kotlin.ir.declarations.IrDeclarationOrigin.Companion.DELEGATE` 应该使用代替.

`org.jetbrains.kotlin.ir.declarations.IrDeclarationOrigin.DELEGATED_MEMBER` class removed
: `org.jetbrains.kotlin.ir.declarations.IrDeclarationOrigin.Companion.DELEGATED_MEMBER` 应该使用代替.

`org.jetbrains.kotlin.config.JvmDefaultMode.DEFAULT` field removed
: 使用 `org.jetbrains.kotlin.config.JvmDefaultMode.DISABLE`.

Method `org.jetbrains.kotlin.backend.common.lower.LocalDeclarationsLoweringKt.getParentsWithSelf(IrDeclaration)` renamed to `org.jetbrains.kotlin.ir.util.IrUtilsKt.getParentsWithSelf`
: 更新代码使用方式.

`org.jetbrains.kotlin.daemon.common.CompileService.Companion.getNO_SESSION()` method removed
: 使用 `org.jetbrains.kotlin.daemon.common.CompileService.NO_SESSION` const 代替.

Class `org.jetbrains.kotlin.ir.declarations.IrDeclarationOriginImpl` made final
: 通过委托创建新的 `IrDeclarationOrigin`.
  参阅 https://github.com/JetBrains/kotlin/blob/a3b55cf758f3a7ceb596f65507c2f61ada5266af/compiler/ir/ir.tree/src/org/jetbrains/kotlin/ir/declarations/IrDeclarationOrigin.kt#L20.

`org.jetbrains.kotlin.idea.refactoring.introduce.extractFunction.ExtractKotlinFunctionHandlerKt` class removed
: 使用 `com.intellij.lang.refactoring.RefactoringSupportProvider.getExtractMethodHandler` 代替来调用 Kotlin 提取函数重构

### Maven 插件 2024.1 {id="maven-plugin-20241"}

`org.jetbrains.idea.maven.indices.MavenIndex.getUpdateTimestamp()` method removed
: 请使用 `org.jetbrains.idea.maven.indices.MavenIndexImpl.getUpdateTimestamp()` 代替.
  `MavenIndex` 现在是废弃的接口，仅由 `MavenIndexImpl` 实现，建议使用 `MavenGAVIndex` 获取可用的 Maven GAV 坐标信息，或使用 `MavenSearchIndex` 按内容搜索 Maven 构件。

`org.jetbrains.idea.maven.indices.MavenIndex.getFailureMessage()` method removed
: 请使用 `org.jetbrains.idea.maven.indices.MavenIndexImpl.getFailureMessage()` 代替.
  `MavenIndex` 现在是废弃的接口，仅由 `MavenIndexImpl` 实现，建议使用 `MavenGAVIndex` 获取可用的 Maven GAV 坐标信息，或使用 `MavenSearchIndex` 按内容搜索 Maven 构件。

`org.jetbrains.idea.maven.indices.MavenIndex.getRepositoryPathOrUrl()` method removed
: 请使用 `org.jetbrains.idea.maven.indices.MavenRepositoryIndex.getRepository().getUrl()` 代替.
  同时，`MavenRepositoryInfo.getKind()` 也可用于区分本地和远程仓库。

`org.jetbrains.idea.maven.indices.MavenIndicesManager.scheduleUpdateContent(List<MavenIndex>, boolean)` method removed
: 使用 `org.jetbrains.idea.maven.indices.searcher.MavenLuceneIndexer.update(List<MavenRepositoryInfo>, Boolean)` 来更新 Lucene 索引内容.
  GAV 索引无需显式更新。

`org.jetbrains.idea.maven.indices.MavenIndicesManager.scheduleUpdateIndicesList(Consumer<MavenIndex>)` method removed
: 使用 `org.jetbrains.idea.maven.indices.searcher.MavenIndicesManager.scheduleUpdateIndicesList()` 来更新特定项目的索引列表.
  要获取特定项目的全部搜索索引，请使用 `MavenSystemIndicesManager.getClassIndexForRepository()`，并使用 `MavenIndexUtils.getAllRepositories(Project)` 获取所有仓库列表。

### 数据库插件 2024.1 {id="database-plugin-20241"}

`com.intellij.database.datagrid.DataGrid.getLocalFilterState()` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.database.datagrid.DataGrid.getColumnAttributes()` abstract method added
: 仅对实现 `DataGrid` 且将调用委托给实际 `DataGrid` 实现的类需要重新编译.

`com.intellij.sql.psi.SqlTableExpression.getSqlType()` method removed
: 请使用 `getDasType()` 代替。

### HTTP 客户端插件 2024.1 {id="http-client-plugin-20241"}

`com.intellij.httpClient.actions.generation.RequestUrlContextInfo(requestContextData: RequestContextData)` constructor parameter removed
: 使用 `com.intellij.httpClient.actions.generation.RequestBody` 和 `com.intellij.httpClient.actions.generation.HttpRequestUrlPathInfo.Companion.create()` 来描述将在相应请求生成时懒加载计算的请求体.

### Markdown 插件 2024.1 {id="markdown-plugin-20241"}

`org.intellij.plugins.markdown.ui.split` package removed
: 更新代码使用方式.

`org.intellij.plugins.markdown.ui.split.SplitTextEditorProvider` class removed
: 请使用 `com.intellij.openapi.fileEditor.TextEditorWithPreviewProvider` 代替.

### Python 插件 2024.1 {id="python-plugin-20241"}

`com.jetbrains.extensions.ModuleExt` class moved to package `com.jetbrains.python.extensions`
: 更新代码使用方式.

`com.jetbrains.extensions.QualifiedNameExt` class moved to package `com.jetbrains.python.extensions`
: 更新代码使用方式.

`com.jetbrains.extensions.python.PyCallExpressionExt` class moved to package `com.jetbrains.python.extensions.python`
: 更新代码使用方式.

`com.jetbrains.extensions.python.FileChooserDescriptorExtKt` class moved to package `com.jetbrains.python.extensions`
: 更新代码使用方式.

`com.jetbrains.python.module.PythonModuleBuilder` class moved to package `com.intellij.python.community.plugin.java.facet`
: 更新代码使用方式.

`com.jetbrains.python.facet` package removed
: 私有包不再作为 API 提供.

`com.jetbrains.python.debugger.remote` package removed
: 私有包不再作为 API 提供.

`com.jetbrains.django.util.DjangoUtil` class removed
: 私有类不再作为 API 提供.

`com.jetbrains.django.testRunner` package removed
: 私有包不再作为 API 提供.

### JavaScript 插件 2024.1 {id="javascript-plugin-20241"}

`com.intellij.lang.javascript.documentation.JSDocumentationProvider.generateDoc(PsiElement, PsiElement)` method marked final
: 请重写 `com.intellij.lang.javascript.documentation.JSDocumentationProvider.generateDoc(PsiElement, PsiElement, Ref<String>)`

### Rd 框架 2024.1 {id="rd-framework-20241"}

`com.jetbrains.rd.framework.IMarshaller.DefaultImpls.getId(IMarshaller)` method removed
: 由于 `RdId` 变为值类，`getId` 方法在运行时被移除，导致方法调用无法解析.
  在 Java 中使用返回 long 类型的方法，并重新编译 Kotlin 代码。

`com.jetbrains.rd.framework.RdId.write(AbstractBuffer)` method removed
: 由于 `RdId` 变为值类，`getId` 方法在运行时被移除，导致方法调用无法解析.
  在 Java 中使用 `AbstractBuffer.writeLong(long)` 方法，并重新编译 Kotlin 代码。

`org.digma.intellij.plugin.rider.protocol.LensPerObjectId.getRdid()` method removed
: 由于 `RdId` 变为值类，`getId` 方法在运行时被移除，导致方法调用无法解析.
  在 Java 中使用返回 `long` 类型的方法，并重新编译 Kotlin 代码。

`com.jetbrains.rd.framework.RdId.Companion.read(AbstractBuffer)` method removed
: 由于 `RdId` 变为值类，`getId` 方法在运行时被移除，导致方法调用无法解析.
  在 Java 中使用 `AbstractBuffer.readLong()` 方法，并重新编译 Kotlin 代码。

`com.jetbrains.rd.framework.base.RdBindableBaseKt.withId(RdBindableBase, RdId)` method removed
: 由于 `RdId` 变为值类，`getId` 方法在运行时被移除，导致方法调用无法解析.
  在 Java 中使用 `withId(RdBindableBase, long)` 方法，并重新编译 Kotlin 代码。

### 属性插件 2024.1 {id="properties-plugin-20241"}

Added method parameter `Property` to `com.intellij.lang.properties.PropertiesQuickFixFactory.createRemovePropertyLocalFix()`
: 提供该修复应应用的属性.
