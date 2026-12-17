<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 前端、后端和共享 API

<primary-label ref="2026.1"/>

<link-summary>IntelliJ 平台常见的 API，通常属于拆分插件的前端、后端或共享部分。</link-summary>

本页列出通常指示插件代码在分离架构中应放置位置的API：
- [前端API](#frontend-apis)
- [后端API](#backend-apis)
- [共享API](#shared-apis)

列表是故意保守的。
将它们视为布局默认值，而非完整的类型系统。
如果某个功能需要不同的布局，请检查特定 API 的行为，并在 [分离模式](split_mode_and_remote_development.md) 中验证结果。

检查 <ui-path>Plugin DevKit | Code | Inappropriate Frontend/Backend API usage in module</ui-path> 会突出显示不当的 API 使用。

参阅 [模块化插件](modular_plugins.md) 和 [分离模式插件开发指南](split_mode_feature_development.md)。

## 前端API {id="frontend-apis"}

以下 API 通常属于前端模块：

- [`com.intellij.openapi.wm.ToolWindowFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowFactory.kt)
- [`com.intellij.openapi.wm.ToolWindow`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/wm/ToolWindow.java)
- [`com.intellij.openapi.editor.toolbar.floating.FloatingToolbarProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/editor/toolbar/floating/FloatingToolbarProvider.kt)
- [`com.intellij.openapi.ui.DialogWrapper`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/ui/WindowWrapperBuilder.java)
- [`com.intellij.openapi.fileEditor.FileEditorProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorProvider.java)
- [`com.intellij.openapi.ui.popup.JBPopupFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/popup/JBPopupFactory.java)
- [`com.intellij.codeInsight.editorActions.TypedHandlerDelegate`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/TypedHandlerDelegate.java)
- [`com.intellij.codeInsight.editorActions.enter.EnterHandlerDelegate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/enter/EnterHandlerDelegate.java)
- [`com.intellij.codeInsight.editorActions.enter.EnterHandlerDelegateAdapter`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/editorActions/enter/EnterHandlerDelegateAdapter.java)
- [`com.intellij.codeInsight.highlighting.BraceMatcher`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/highlighting/BraceMatcher.java)
- [`com.intellij.openapi.fileEditor.FileEditorManager.focusedEditor`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManager.kt)
- [`com.intellij.execution.services.ServiceViewContributor`](%gh-ic%/platform/lang-api/src/com/intellij/execution/services/ServiceViewContributor.java)
- [`com.intellij.ui.tree.AsyncTreeModel`](%gh-ic%/platform/ui.tree/src/com/intellij/ui/tree/AsyncTreeModel.java)
- [`com.intellij.ui.jcef.JBCefClient`](%gh-ic%/platform/ui.jcef/jcef/JBCefClient.java)
- [`com.intellij.notification.NotificationGroup`](%gh-ic%/platform/ide-core/src/com/intellij/notification/NotificationGroupManager.java)
- [`com.intellij.openapi.wm.StatusBarWidgetFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/StatusBarWidgetFactory.java)
- [`com.intellij.openapi.options.Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java)
- [`com.intellij.codeInsight.editorActions.CopyPastePostProcessor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/editorActions/CopyPastePostProcessor.java)
- [`com.intellij.openapi.editor.actionSystem.EditorActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionHandler.java)
- [`com.intellij.openapi.editor.event.CaretListener`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/CaretListener.java)
- [`com.intellij.openapi.editor.event.EditorMouseMotionListener`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/EditorMouseMotionListener.java)
- [`com.intellij.openapi.editor.event.EditorMouseListener`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/EditorMouseListener.java)
- [`com.intellij.openapi.editor.event.SelectionListener`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/SelectionListener.java)
- [`com.intellij.openapi.editor.event.VisibleAreaListener`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/VisibleAreaListener.java)
- [`com.intellij.openapi.editor.ex.FoldingListener`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/editor/ex/FoldingListener.java)
- [`com.intellij.openapi.ui.popup.JBPopupListener`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/ui/popup/JBPopupListener.java)
- [`com.intellij.openapi.actionSystem.CommonDataKeys.EDITOR`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/CommonDataKeys.java)
- [`com.intellij.openapi.actionSystem.PlatformDataKeys.TOOL_WINDOW`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/PlatformDataKeys.java)
- [`com.intellij.openapi.actionSystem.PlatformCoreDataKeys.SELECTED_ITEM`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/PlatformCoreDataKeys.java)
- [`com.intellij.openapi.actionSystem.PlatformCoreDataKeys.SELECTED_ITEMS`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/PlatformCoreDataKeys.java)
- [`com.intellij.openapi.actionSystem.PlatformCoreDataKeys.CONTEXT_COMPONENT`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/PlatformCoreDataKeys.java)

## 后端API {id="backend-apis"}

以下 API 通常属于后端模块：

- [`com.intellij.openapi.vfs.VirtualFileManager`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileManager.java)
- [`com.intellij.openapi.vfs.VfsUtil`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/vfs/VfsUtil.java)
- [`com.intellij.psi.stubs.StubIndex`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/StubIndexKey.java)
- [`com.intellij.util.indexing.IndexExtension`](%gh-ic%/platform/util/src/com/intellij/util/indexing/IndexExtension.java)
- [`com.intellij.execution.configurations.ConfigurationType`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationType.java)
- [`com.intellij.psi.search.searches.ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java)
- [`com.intellij.model.search.SearchService`](%gh-ic%/platform/indexing-api/src/com/intellij/model/search/SearchService.kt)
- [`com.intellij.util.Query`](%gh-ic%/platform/core-api/src/com/intellij/util/Query.kt)
- [`com.intellij.ide.FileIconProvider`](%gh-ic%/platform/core-api/src/com/intellij/ide/FileIconProvider.java)
- [`com.intellij.codeInsight.hints.InlayHintsProvider`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/InlayParameterHintsProvider.java)
- [`com.intellij.codeInsight.hints.declarative.InlayHintsProvider`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/declarative/InlayHintsProvider.kt)
- [`com.intellij.codeInsight.daemon.LineMarkerProvider`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/LineMarkerProvider.java)
- [`com.intellij.codeInspection.LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/CleanupLocalInspectionTool.java)
- [`com.intellij.psi.PsiReferenceContributor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReferenceContributor.java)
- [`com.intellij.codeInsight.completion.CompletionContributor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionItemContributor.java)
- [`com.jetbrains.jsonSchema.extension.JsonSchemaProviderFactory`](%gh-ic%/json/backend/src/com/jetbrains/jsonSchema/extension/JsonSchemaProviderFactory.java)
- [`com.intellij.execution.actions.RunConfigurationProducer`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/actions/CompatibleRunConfigurationProducer.java)
- [`com.intellij.ide.structureView.StructureViewBuilder`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureViewBuilderProvider.java)
- [`com.intellij.openapi.vfs.AsyncFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/AsyncFileListener.java)
- [`com.intellij.openapi.vfs.VirtualFileListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFileListener.java)
- [`com.intellij.platform.backend.workspace.WorkspaceModelChangeListener`](%gh-ic%/platform/backend/workspace/src/WorkspaceModelTopics.kt)
- [`com.intellij.openapi.project.ProjectManagerListener`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManagerListener.java)
- [`com.intellij.execution.process.ProcessHandler`](%gh-ic%/platform/util/src/com/intellij/execution/process/ProcessHandler.java)
- [`com.intellij.openapi.actionSystem.CommonDataKeys.SYMBOLS`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/CommonDataKeys.java)
- [`com.intellij.openapi.actionSystem.PlatformCoreDataKeys.MODULE`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/PlatformCoreDataKeys.java)
- [`com.intellij.openapi.actionSystem.LangDataKeys.MODULE_CONTEXT`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/actionSystem/LangDataKeys.java)
- [`com.intellij.openapi.actionSystem.LangDataKeys.MODIFIABLE_MODULE_MODEL`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/actionSystem/LangDataKeys.java)

## 共享API {id="shared-apis"}


以下 API **可以** 在前端和后端模块中使用。

本列表目前包含两类 API：
- 与语言支持相关的扩展
- 项目/应用生命周期监听器

语言支持应实现于共享模块，以便 PSI 可在两边使用。
前端从语言支持扩展中受益，因为它们能够提供快速的本地编辑体验，并使在这些基础上构建功能成为可能。
例如，一个输入处理程序自然属于前端，且需要 PSI 来支持其文件类型。
后端同样从语言支持中受益，因为后端特定的扩展也依赖于它。
例如，一个自然属于后端的检查需要 PSI 来遍历文件。

另一类是应用和项目生命周期监听器。
由于其实现可能产生任意副作用，是否将这些效果运行在后端或前端，由插件开发者自行决定。
例如，如果一个插件需要在项目加载后安装并运行外部工具，它应该在后端注册。
如果需要在用户更改注册表键后显示一个调查 UI 以及反馈表单，它应该在前端运行。

- [`com.intellij.lang.ParserDefinition`](%gh-ic%/platform/core-api/src/com/intellij/lang/ParserDefinition.java)
- [`com.intellij.openapi.util.registry.RegistryValueListener`](%gh-ic%/platform/util/src/com/intellij/openapi/util/registry/RegistryValueListener.java)
- [`com.intellij.openapi.application.ApplicationListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ApplicationListener.java)
- [`com.intellij.openapi.project.ProjectCloseListener`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectCloseListener.kt)
- [`com.intellij.openapi.project.ProjectManagerListener`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManagerListener.java)
- [`com.intellij.openapi.project.VetoableProjectManagerListener`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/VetoableProjectManagerListener.java)
- [`com.intellij.ide.plugins.DynamicPluginListener`](%gh-ic%/platform/core-api/src/com/intellij/ide/plugins/DynamicPluginListener.kt)
- [`com.intellij.openapi.fileEditor.FileEditorManagerListener`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManagerListener.java)
- [`com.intellij.openapi.editor.event.DocumentListener`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/event/DocumentListener.java)

共享代码应保持轻量级。
如果共享逻辑开始依赖前端专用或后端专用 API，通常应属于一个专门的内容模块。

<include from="snippets.topic" element-id="missingContent"/>
