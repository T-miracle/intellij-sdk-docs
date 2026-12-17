<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 内部 API 迁移

<web-summary>
列出 IntelliJ 平台和插件中私有 API 及其替代方案。
</web-summary>

<link-summary>列出带有 @ApiStatus.Internal 注解的私有 API 及相应的替代方案。</link-summary>

> 如何解决 **私有 API** 使用违规：
> 1. 查看下方建议的替代方案，相应更新插件，并将新版本上传至 JetBrains Marketplace。
> 2. 关于替换的帮助，请参阅 [创建一个 YouTrack 问题](https://youtrack.jetbrains.com/newIssue?project=IJPL&c=Type%20Task&c=Subsystem%20Internal%20API)。
>   请注意，JetBrains 可能无法迅速提供替代方案，在某些情况下甚至可能完全不可用。
> 3. 关于内部 API 使用的任何其他问题或疑问，请 [创建一个专门的 YouTrack 问题](https://youtrack.jetbrains.com/newIssue?project=IJPL&c=Type%20Task&c=Subsystem%20Internal%20API)。
>

本页列出了常用且标注了 [`@ApiStatus.Internal`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/ApiStatus.java) 的 API，
这表明它是 _私有 API_，不得在 IntelliJ 平台之外使用：

> 表示被注解的元素（类、方法、字段等）**不得被视为公共 API**。
> 它被公开是为了允许在声明库的其他包中使用，
> 但**必须不得在该库之外使用**。
> 这些元素在未来版本中可能会被重命名、修改或移除。
>
{title="ApiStatus.Internal Javadoc"}

这些违规行为由 [](verifying_plugin_compatibility.md#plugin-verifier) 报告，并在 IDE 中以 [专用检查](verifying_plugin_compatibility.md#ide-support) 高亮显示。

每个条目都映射到其对应的 _Replacement_，指向推荐的 API。

<snippet id="notComplete">

> 这些列表不完整，将持续更新。
>
> 遇到本页未列出的 API 时，请检查相应的代码文档。
> 在某些情况下，当前目标平台版本的 IDE 内部可能无法获取相应的文档。
> 请使用 <control>Go to file</control> 在 [intellij-community](%gh-ic%/) GitHub 仓库中浏览最新版本。
>
> 请使用右侧显示的 <control>Feedback</control> 组件报告缺失或不清晰的信息。
>
{style="note"}

</snippet>

## IntelliJ 平台 {id="intellij-platform"}

| 内部 API                                                                  | 替代方案                                                                                                                                                                                                                                                                                                                                                                                |
|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `AnAction.applyTextOverride()`                                                | [](plugin_configuration_file.md#idea-plugin__actions__action__override-text)                                                                                                                                                                                                                                                                                                               |
| `ApplicationLoadListener`                                                     | 参阅 [](plugin_components.md#application-startup)                                                                                                                                                                                                                                                                                                                                           |
| `BuildNumber.currentVersion()`                                                | 使用 `ApplicationInfo.getBuild()`                                                                                                                                                                                                                                                                                                                                                           |
| `CompactVirtualFileSet`                                                       | 使用 `VfsUtilCore.createCompactVirtualFileSet()`                                                                                                                                                                                                                                                                                                                                            |
| `DefaultPicoContainer`                                                        | 使用 [扩展点](plugin_extensions.md) 和 [服务](plugin_services.md)                                                                                                                                                                                                                                                                                                            |
| `ExperimentalUI.isNewUI()`                                                    | 使用 [`NewUI.isEnabled()`](%gh-ic%/platform/platform-api/src/com/intellij/ui/NewUI.java)                                                                                                                                                                                                                                                                                                    |
| `FileTypeIndex.NAME`                                                          | 直接使用 `FileTypeIndex` 中的静态方法                                                                                                                                                                                                                                                                                                                                             |
| `IElementType.getDebugName()`                                                 | 重写/使用 `IElementType.toString()`                                                                                                                                                                                                                                                                                                                                                     |
| `IconLoader.CachedImageIcon`                                                  | 使用 `IconLoader` 中暴露的方法                                                                                                                                                                                                                                                                                                                                                        |
| `IconLoader.LazyIcon`                                                         | 使用 `IconLoader.createLazy()`                                                                                                                                                                                                                                                                                                                                                              |
| `IndexingDataKeys`                                                            | [参阅文档](%gh-ic%/platform/core-impl/src/com/intellij/util/indexing/IndexingDataKeys.java)                                                                                                                                                                                                                                                                                                 |
| `Module.getModuleFile()`                                                      | [参阅文档](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)                                                                                                                                                                                                                                                                                                           |
| `Module.getModuleFilePath()`                                                  | [参阅文档](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)                                                                                                                                                                                                                                                                                                           |
| `Module.getModuleTypeName()`                                                  | [参阅文档](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)                                                                                                                                                                                                                                                                                                           |
| `ModuleTypeManager.registerModuleType()`                                      | 使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.moduleType"/></include> 代替。[`ModuleType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/module/ModuleType.java)                                                                                                                                                                          |
| `PathMacros.setMacro()`                                                       | 使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.pathMacroContributor"/></include>。[`PathMacroContributor`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/PathMacroContributor.java)                                                                                                                                                |
| `PlatformUtils`                                                               | [参阅文档](%gh-ic%/platform/core-api/src/com/intellij/util/PlatformUtils.java)                                                                                                                                                                                                                                                                                                              |
| `PluginClassLoader`                                                           | 转换为 [`PluginAwareClassLoader`](%gh-ic%/platform/extensions/src/com/intellij/ide/plugins/cl/PluginAwareClassLoader.java)                                                                                                                                                                                                                                                                |
| `PluginManager.getLogger()`                                                   | 使用自己的日志记录器，参阅 [](ide_infrastructure.md#logging)                                                                                                                                                                                                                                                                                                                                      |
| `PreloadingActivity`                                                          | 使用 `StartupActivity.Background`（[文档](plugin_components.md#project-open)）配合原子标志，在 IDE 生命周期内仅执行一次                                                                                                                                                                                                                                                         |
| `ProjectLibraryTable`                                                         | 使用 `LibraryTablesRegistrar.getLibraryTable()`                                                                                                                                                                                                                                                                                                                                             |
| `SVGLoader`                                                                   | 使用 `ImageLoader.loadFromResource()`                                                                                                                                                                                                                                                                                                                                                       |
| `ScrollBarPainter`                                                            | [参阅文档](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/ScrollBarPainter.java)                                                                                                                                                                                                                                                                                              |
| `ToolWindowManager.registerToolWindow(String, RegisterToolWindowTaskBuilder)` | 从 [插件验证器](verifying_plugin_compatibility.md) 中获取 [误报](https://youtrack.jetbrains.com/issue/MP-6705)                                                                                                                                                                                                                                                                   |
| `UtilKt.targetPresentation()`                                                 | [参阅文档](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/navigation/util.kt)                                                                                                                                                                                                                                                                                                      |
| `TextEditorCustomizer`                                                        | 使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorFactoryListener"/></include> 并自定义 [`EditorFactoryListener.editorCreated()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/event/EditorFactoryListener.java) 中的编辑器。<br/> 通过 `TextEditorProvider.getTextEditor()` 获取编辑器实例，传入 `event.editor`。 |

## 插件 {id="plugins"}

### 数据库插件 {id="database-plugin"}

| 内部 API                 | 替代方案                                                                                                                                   |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `DbDataSource.getDelegate()` | 连接配置使用 `DbDataSource.getConnectionConfig()`，对于 `LocalDataSource` 使用 `DbImplUtil.getMaybeLocalDataSource(DasDataSource)` |

## 异常 {id="exceptions"}

本表列出的 API 当前（或之前）被标记为 `@ApiStatus.Internal`，但其状态已发生变化（或即将变化）。
因此，任何报告的违规情况均可忽略。

| 内部 API                                                                                                                                            | 注意                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`AnAction.setShortcutSet()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java)                                       | 2023.3 版本中公开                           |
| [`AnimatedIcon.ANIMATION_IN_RENDERER_ALLOWED`](%gh-ic%/platform/ide-core/src/com/intellij/ui/AnimatedIcon.java)                                         | 2021.3 版本中公开                           |
| [`BaseExpirableExecutor.expireWith()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/BaseExpirableExecutor.java)                       | 2023.2 版本中公开                           |
| [`BundleBase`](%gh-ic%/platform/util/src/com/intellij/BundleBase.kt)                                                                                    | 2022.1 版本中公开                           |
| [`CodeVisionPlaceholderCollector`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/codeVision/CodeVisionPlaceholderCollector.kt)                | 2024.2 版本中公开                           |
| [`IdFilter`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/IdFilter.java)                                                                | 2021.2/3 版本中公开                         |
| [`HashingStrategy`](%gh-ic%/platform/util/base/src/com/intellij/util/containers/HashingStrategy.java)                                                   | 2023.1 版本中公开                           |
| [`JsonCustomStructureViewFactory`](%gh-ic%/json/backend/src/com/intellij/json/structureView/JsonCustomStructureViewFactory.java)                        | 2023.2 版本中公开                           |
| [`RunAnythingCommandLineProvider`](%gh-ic%/platform/execution-impl/src/com/intellij/ide/actions/runAnything/activity/RunAnythingCommandLineProvider.kt) | 2021.3 版本中公开                           |
| [`SearchEverywhereFoundElementInfo`](%gh-ic%/platform/lang-api/src/com/intellij/ide/actions/searcheverywhere/SearchEverywhereFoundElementInfo.java)     | 2023.3 版本中公开                           |
| `PhpExpectedFunctionArgument`                                                                                                                           | 2022.1 版本中公开                           |
| `org.jetbrains.yaml.meta.*`                                                                                                                             | YAML 元数据 API 将在 2023.1 版本中公开 |

<include from="api_internal.md" element-id="notComplete"/>
