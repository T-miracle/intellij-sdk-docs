<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2026.* 中的不兼容变更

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

<link-summary>2026.* 版本中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2026.3

### IntelliJ 平台 2026.3 {id="intellij-platform-20263"}

几个模块从核心插件中提取出来，形成独立模块并拥有各自类加载器。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledModule(<moduleName>)`：
* `intellij.platform.debugger`
* `intellij.platform.externalSystem`
* `intellij.platform.remoteServers`
* `intellij.platform.webide.impl`

几个模块已从核心插件迁移到独立的内置插件中。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledPlugin(<pluginId>)`：
* `com.intellij.platform.vcs`（*版本控制*）：`intellij.platform.vcs`, `intellij.platform.vcs.impl`, `intellij.platform.vcs.log`, `intellij.platform.vcs.log.impl`, `intellij.platform.vcs.log.graph`, `intellij.platform.vcs.dvcs`, `intellij.platform.vcs.dvcs.impl`。
  依赖于 `com.intellij.modules.vcs` 插件别名已足够，参阅 [](plugin_compatibility.md#modules-available-in-all-products)。
* `com.intellij.xml`（*XML 和 HTML*）：`intellij.xml.parser`, `intellij.xml.syntax`, `intellij.xml.psi`, `intellij.xml.psi.impl`, `intellij.xml.dom`, `intellij.xml.dom.impl`, `intellij.xml.analysis`, `intellij.xml.analysis.impl`, `intellij.xml.impl`, `intellij.xml.ui.common`, `intellij.xml.structureView`, `intellij.xml.structureView.impl`, `intellij.xml.emmet`, `intellij.xml.emmet.frontend`, `intellij.relaxng`。
  依赖于 `com.intellij.modules.xml` 插件别名已足够，参阅 [](plugin_compatibility.md#modules-available-in-all-products)。
* `com.intellij.platform.tasks`（*任务和上下文*）：`intellij.platform.tasks`, `intellij.platform.tasks.impl`。
  不要与 `com.intellij.tasks`（*问题跟踪器*）插件混淆。
* `com.intellij.problemsView`（*问题视图*）：`intellij.platform.problemsView.shared`，该名称已更改为 `intellij.platform.problemView.shared`。


`com.intellij.openapi.projectRoots.Sdk` interface now extends `com.intellij.openapi.util.UserDataHolderEx` and inherits its abstract method `putUserDataIfAbsent(@NotNull Key<T> key, @NotNull T value)`
: 不要实现 `Sdk`：这是一个不可扩展的接口.

`com.intellij.openapi.projectRoots.Sdk` interface now extends `com.intellij.openapi.util.UserDataHolderEx` and inherits its abstract method `replace(@NotNull Key<T> key, @Nullable T oldValue, @Nullable T newValue)`
: 不要实现 `Sdk`：这是一个不可扩展的接口.

`com.intellij.openapi.actionSystem.LangDataKeys.RUN_PROFILE` field type changed from `DataKey<RunProfile>` to `DataKey<?>`
: 使用 `com.intellij.openapi.actionSystem.ExecutionDataKeys.RUN_PROFILE` 或显式进行类型转换.

`com.intellij.openapi.actionSystem.LangDataKeys.CONSOLE_VIEW` field type changed from `DataKey<ConsoleView>` to `DataKey<?>`
: 使用 `com.intellij.openapi.actionSystem.ExecutionDataKeys.CONSOLE_VIEW` 或显式进行类型转换.

`com.intellij.openapi.actionSystem.LangDataKeys.EXECUTION_ENVIRONMENT` field type changed from `DataKey<ExecutionEnvironment>` to `DataKey<?>`
: 使用 `com.intellij.openapi.actionSystem.ExecutionDataKeys.EXECUTION_ENVIRONMENT` 或显式进行类型转换.

`com.intellij.openapi.actionSystem.LangDataKeys.RUN_CONTENT_DESCRIPTOR` field type changed from `DataKey<RunContentDescriptor>` to `DataKey<?>`
: 使用 `com.intellij.openapi.actionSystem.ExecutionDataKeys.RUN_CONTENT_DESCRIPTOR` 或显式进行类型转换.

`com.intellij.ide.ApplicationLoadListener` class removed
: 接口及其 `com.intellij.ApplicationLoadListener` 扩展点是内部 API，不再向插件开放，即使插件之前使用过它们.
插件可能无法在应用启动早期执行代码。
请使用 [`ProjectActivity`](%gh-ic%/platform/core-api/src/com/intellij/openapi/startup/StartupActivity.kt)，参阅 [](plugin_components.md#project-open)。

#### JNA 库 2026.3 {id="jna-library-20263"}

[JNA](https://github.com/java-native-access/jna) 库不再由核心类加载器加载。
它仍作为内容模块 `intellij.libraries.jna` 内置存在，但插件不再隐式地看到它。
使用 `com.sun.jna.*` 类或 `com.intellij.jna.JnaLoader` 的插件必须显式声明依赖关系。
缺少该依赖，插件在运行时会抛出 `NoClassDefFoundError`。

在 <path>plugin.xml</path> 中添加模块依赖：

```xml
<dependencies>
  <module name="intellij.libraries.jna"/>
</dependencies>
```

并在 <path>build.gradle.kts</path> 中添加依赖：`bundledModule("intellij.libraries.jna")`。
那些自带 JNA JAR 文件的插件不受影响。

这是一个停止使用 JNA 的机会。
针对 2026.2 及以后版本的插件目标 Java 25，其中 [外部函数和内存 API](https://docs.oracle.com/en/java/javase/25/core/foreign-function-and-memory-api.html)（`java.lang.foreign`）为最终常量。
IDE 以 `--enable-native-access=ALL-UNNAMED` 运行，因此插件代码可通过 FFM 调用原生函数而无需警告。
平台本身在 2026.3 版本中将原生绑定从 JNA 迁移至 FFM。

`com.intellij.jna.JnaLoader` 从 `intellij.platform.util` 移动到 `intellij.libraries.jna` 模块，因此也需要上述依赖。
`JnaLoader.load(Logger)` 已被弃用并计划移除；请改用 `JnaLoader.isLoaded()`。

#### OkHttp 库的解包 {id="okhttp-library-unbundling"}

[OkHttp](https://square.github.io/okhttp/) 库不再随 IDE 内置。
内容模块 `intellij.libraries.okhttp` 及其 `okhttp3` 类已从每个产品中移除。
使用内置库的插件在运行时会因 `NoClassDefFoundError` 而失败。

在插件中打包 `com.squareup.okhttp3:okhttp`，或切换至 `java.net.http.HttpClient`。
`com.intellij.util.net.PlatformHttpClient` 返回一个遵循 IDE 代理、证书和用户代理设置的 JDK 客户端。
平台本身在 2026.3 版本中已将所有 OkHttp 用法迁移至 JDK 客户端。
Okio 库（`intellij.libraries.squareup.okio.jvm`）仍保持内置。

`okhttp3` package removed
: 插件中包含 `com.squareup.okhttp3:okhttp`，或通过 `java.net.http.HttpClient` 使用 `com.intellij.util.net.PlatformHttpClient`.

#### 旧版 Kotlin UI DSL 移除 {id="old-kotlin-ui-dsl-removal"}

旧版 Kotlin UI DSL（`com.intellij.ui.layout` DSL 扩展点）已完全移除。
对已移除类的任何访问都将导致编译或运行时错误。
迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md)。

`com.intellij.ui.layout.BaseBuilder` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.CCFlags` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.Cell` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.CellBuilder` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.CellMarker` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.LCFlags` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.LayoutBuilder` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.LayoutBuilderImpl` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.LayoutImplKt` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.LayoutKt` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.Row` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

`com.intellij.ui.layout.RowBuilder` class removed
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

### Java 插件 2026.3 {id="java-plugin-20263"}

`com.intellij.openapi.module.StdModuleTypes` class removed
: 请使用 `com.intellij.openapi.module.JavaModuleType.getModuleType()` 代替.
  尽可能避免对模块类型进行检查。
  详情请参阅 `com.intellij.openapi.module.ModuleType`。

### GitHub 插件 2026.3 {id="github-plugin-20263"}

为提升安全性，移除了直接访问账户凭证（API 访问令牌）的功能：`org.jetbrains.plugins.github.authentication.accounts.GHAccountManager` 和 `org.jetbrains.plugins.github.util.GHCompatibilityUtil` 被标记为内部 API。

今后，应使用 `org.jetbrains.plugins.github.authentication.GHAccountsUtil` 来处理账户，使用 `org.jetbrains.plugins.github.api.GithubApiRequestExecutor.Factory#create(GithubAccount)` 执行 API 调用。

## 2026.2

### IntelliJ 平台 2026.2 {id="intellij-platform-20262"}

几个模块从核心插件中提取出来，形成独立模块并拥有各自类加载器。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledModule(<moduleName>)`：
* `intellij.xml.emmet`
* `intellij.xml.structureView`

几个模块已从核心插件迁移到独立的内置插件中。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledPlugin(<pluginId>)`：
* `com.intellij.bookmarks`（*书签管理器*）：`intellij.platform.bookmarks`
* `com.intellij.platform.serviceView`（*服务视图*）：`intellij.platform.execution.dashboard`
* `com.intellij.modules.jcef`（*Web 浏览器（JCEF）*）：`intellij.platform.ui.jcef`
* `com.intellij.navbar`（*导航栏*）：`intellij.platform.navbar`
* `com.intellij.platform.ssh` (*SSH*): `intellij.platform.ssh.core`, `intellij.platform.ssh`, `intellij.platform.ssh.ui`, `intellij.platform.ssh.attach`
* `com.intellij.structuralSearch`（结构搜索）：`intellij.platform.structuralSearch`
* `com.intellij.structureView`（结构视图）：`intellij.platform.structureView`
* `com.intellij.platform.testRunner`（测试运行器）：`intellij.platform.testRunner`，`intellij.platform.smRunner`
* `com.intellij.todo`（TODO 注释）：`intellij.platform.todo`

在 2026.2 版本中，这些插件使用遵循 `intellij.<name>.plugin` 方案的 ID（例如，`intellij.bookmarks.plugin`）。
从 2026.3 版本开始，插件使用上述 ID，旧 ID 作为插件别名保留以保证向后兼容性。

`com.intellij.codeInspection.LocalQuickFix.from(ModCommandAction, boolean)` method removed
: 重写 `ModCommandAction.availableInBatchMode()` 以排除该操作在批量模式中的执行，并使用 `LocalQuickFix.from(ModCommandAction)` 代替.
详情请参阅 [](mod_command.md#batch-mode)。

#### JCEF 2026.2

使用 [内嵌浏览器（JCEF）](embedded_browser_jcef.md) API 的插件现在必须显式声明对内置 *Web 浏览器（JCEF）* 插件的依赖。
请参阅 [](embedded_browser_jcef.md#plugin-dependency) 以获取所需的 <path>plugin.xml</path> 和 <path>build.gradle.kts</path> 变更以及针对旧版 IDE 的兼容性说明。
#### 错误报告 2026.2 {id="error-reporting-20262"}

[`MessagePool`](%gh-ic%/platform/platform-impl/src/com/intellij/diagnostic/MessagePool.kt) 和 [`MessagePoolListener`](%gh-ic%/platform/platform-impl/src/com/intellij/diagnostic/MessagePoolListener.java) 现在是内部 API，不可供插件使用。
插件不得观察 IDE 中的所有异常和诊断信息。

为了观察插件自身的异常和卡死情况，请使用 [`error report sink`](error_reporting.md#automatic-reporting-with-errorreportsink)。

#### 插件管理 2026.2 {id="plugin-management-20262"}

`PluginManagerCore.enablePlugin()`、`PluginManagerCore.disablePlugin()` 和 `PluginManagerCore.getPlugins()` 现在是内部 API，对插件不可用。
插件不得管理其他插件。

如果插件仅需要了解其他插件的信息，例如 ID、版本、厂商、许可证、模块或依赖项，应使用 [`PluginDetailsService`](%gh-ic%/platform/core-impl/src/com/intellij/ide/plugins/PluginDetails.kt)。

#### PolySymbols 2026.2

`com.intellij.polySymbols.search.PsiSourcedPolySymbol` class renamed to `com.intellij.polySymbols.search.PsiLinkedPolySymbol`
: 请使用 [`PsiLinkedPolySymbol`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/search/PsiLinkedPolySymbol.kt) 代替.
此外，`source` 属性已更名为 `linkedElement`。

`com.intellij.polySymbols.utils.PsiSourcedPolySymbolDelegate` class renamed to `com.intellij.polySymbols.utils.PsiLinkedPolySymbolDelegate`
: 请使用 [`PsiLinkedPolySymbolDelegate`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/utils/PsiLinkedPolySymbolDelegate.kt) 代替.

`com.intellij.polySymbols.refactoring.PsiSourcedPolySymbolRefactoringHelper` class renamed to `com.intellij.polySymbols.refactoring.PsiLinkedPolySymbolRefactoringHelper`
: 请使用 [`PsiLinkedPolySymbolRefactoringHelper`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/refactoring/PsiLinkedPolySymbolRefactoringHelper.kt) 代替.

`com.intellij.polySymbols.refactoring.PsiSourcedPolySymbolRenameHandler` class renamed to `com.intellij.polySymbols.refactoring.PsiLinkedPolySymbolRenameHandler`
: 请使用 [`PsiLinkedPolySymbolRenameHandler`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/refactoring/PsiLinkedPolySymbolRenameHandler.kt) 代替.

`com.intellij.polySymbols.search.PsiSourcedPolySymbolProvider` class renamed to `com.intellij.polySymbols.search.PsiLinkedPolySymbolProvider`
: 请使用 [`PsiLinkedPolySymbolProvider`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolProvider.kt) 代替.

`com.intellij.polySymbols.search.PsiSourcedPolySymbolReference` class renamed to `com.intellij.polySymbols.search.PsiLinkedPolySymbolReference`
: 请使用 [`PsiLinkedPolySymbolReference`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolReference.kt) 代替.

`com.intellij.polySymbols.search.PsiSourcedPolySymbolReferenceSearcher` class renamed to `com.intellij.polySymbols.search.PsiLinkedPolySymbolReferenceSearcher`
: 请使用 [`PsiLinkedPolySymbolReferenceSearcher`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolReferenceSearcher.kt) 代替.

`com.intellij.polySymbols.search.PsiSourcedPolySymbolRequestResultProcessor` class renamed to `com.intellij.polySymbols.search.PsiLinkedPolySymbolRequestResultProcessor`
: 请使用 [`PsiLinkedPolySymbolRequestResultProcessor`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolRequestResultProcessor.kt) 代替.

### Kotlin 插件 2026.2 {id="kotlin-plugin-20262"}

#### K1 插件移除 {id="k1-plugin-removal"}

K1 插件已从分发包中完全移除。
任何对其类或 K1 编译器前端类的访问都将导致运行时错误。
迁移应按照 [迁移指南](https://kotlin.github.io/analysis-api/migrating-from-k1.html) 进行。

`org.jetbrains.kotlin.asJava.classes.KtLightClassForSourceDeclaration` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.asJava.classes.KtLightClassImpl` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.asJava.classes.KtUltraLightClass` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.asJava.elements.KtLightMemberImpl` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.asJava.elements.KtLightPsiLiteral` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.actions.generate.KotlinGenerateMemberActionBase` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.base.projectStructure.moduleInfo.ModuleSourceInfo` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.base.utils.fqname.FqNameUtilKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.project.MultiplatformUtilKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.util.JavaResolutionUtils` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.codeInsight.DescriptorToSourceUtilsIde` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.codeInsight.KtFunctionPsiElementCellRenderer` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.codeInsight.ReferenceVariantsHelper` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.codeInsight.postfix.KtPostfixTemplateProviderKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.ShortenReferences` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.UtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.overrideImplement.GenerateMembersHandler` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.overrideImplement.GenerateMembersHandler.Companion` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.overrideImplement.ImplementMembersHandler` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.core.overrideImplement.OverrideMemberChooserObject` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.gradleJava.compilerPlugin.AbstractCompilerPluginGradleImportHandler` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.imports.ImportsUtils` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.inspections.IntentionBasedInspectionKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.KotlinIntentionActionsFactory` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.KotlinQuickFixAction` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.KotlinSingleIntentionActionFactory` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.QuickFixContributor` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.QuickFixes` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.quickfix.createFromUsage.CreateFromUsageFixBase` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.KotlinRefactoringUtilKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.changeSignature.ChangeSignatureUtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.changeSignature.KotlinChangeInfo` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.changeSignature.KotlinChangeSignatureData` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.changeSignature.KotlinMethodDescriptor` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.memberInfo.MemberInfoUtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.refactoring.safeDelete.KotlinSafeDeleteProcessor` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.search.usagesSearch.SearchHelpersKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.search.usagesSearch.UtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.CallTypeAndReceiver` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.IdeDescriptorRenderers` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.ImportInsertHelper` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.ImportInsertHelper.Companion` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.ModifierListModifactorKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.TypeUtils` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.j2k.UtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.resolve.lazy.BodyResolveMode` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.util.DescriptorUtilsKt` class removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.asJava.KotlinAsJavaSupport.getLightClass(KtClassOrObject)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.analyze$default(KtElement, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.analyze(KtElement, BodyResolveMode)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.getResolutionFacade(KtElement)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveImportReference(KtFile, FqName)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToCall$default(KtElement, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToDescriptorIfAny$default(KtClassOrObject, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToDescriptorIfAny$default(KtDeclaration, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToDescriptorIfAny$default(KtNamedFunction, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToDescriptorIfAny$default(KtProperty, BodyResolveMode, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.caches.resolve.ResolutionUtils.resolveToDescriptorIfAny(KtDeclaration, BodyResolveMode)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.idea.util.CommentSaver.restore$default(CommentSaver, PsiElement, boolean, int, Object)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.js.descriptorUtils.DescriptorUtilsKt.getJetTypeFqName(KotlinType, boolean)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

`org.jetbrains.kotlin.js.descriptorUtils.DescriptorUtilsKt.getNameIfStandardType(KotlinType)` method removed
: [迁移到 K2（分析 API）](https://kotlin.github.io/analysis-api/migrating-from-k1.html).

### CLion 2026.2

基于 `com.intellij.cidr.lang`（CLion Classic）的 C/C++ 语言引擎已不再内置 CLion。
基于 ReSharperC++ 引擎的 CLion Nova 现已成为默认且唯一的内置 C/C++ 引擎。
经典 API 仍可通过 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件（ID `com.intellij.cidr.lang`）访问。
依赖这些 API 的插件必须声明对市场插件中使用 [`plugin("com.intellij.cidr.lang", "<version>")`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#non-bundled-plugin) 的依赖。
请参阅 [C/C++ 语言引擎：Nova 和经典引擎](clion.md#language-engine) 获取设置详情以及 CLion Nova API 的替代方案。

`com.jetbrains.cidr.lang.OCFileType` class removed
: 经典 C/C++ 引擎已不再内置.
  依赖 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件以继续使用它，或迁移到 `com.jetbrains.rider.cpp.fileType.CppFileType`（CLion Nova）。

`com.jetbrains.cidr.lang.OCLanguage` class removed
: 经典 C/C++ 引擎已不再内置.
  依赖 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件以继续使用它，或迁移到 `com.jetbrains.rider.cpp.fileType.CppLanguage`（CLion Nova）。

`com.jetbrains.cidr.lang.psi.OCFile` class removed
: 依赖 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件以继续使用它，或仅在文件级别使用 `com.jetbrains.rider.cpp.fileType.psi.CppFile`（CLion Nova）.

CLion Nova 无前端 PSI，因此剩余的 `com.jetbrains.cidr.lang` 类 —— PSI、符号、类型以及解析/引用 —— 无替代方案；需依赖经典引擎插件以继续使用这些类。

## 2026.1

### IntelliJ 平台 2026.1 {id="intellij-platform-20261"}

AWT 输入事件处理器不再在写意图锁下运行
:
自定义输入处理器（`KeyListener`，`MouseAdapter` 等）不再在 [写意图锁](threading_model.md#read-write-lock) 下执行。
如果 PSI 或其他受写意图保护的数据需要在这些处理器中被访问，请显式使用 [`ReadAction.nonBlocking().submit()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java) 或基于协程的等价方法如 [`readAction {}`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/coroutines.kt) 获取读操作。

#### 语言服务器协议（LSP）2026.1.4 {id="language-server-protocol-lsp-202614"}

在 2026.1.4 版本中，关键的 LSP 类被 [重命名](language_server_protocol.md#lsp-api-refactoring)。
`LspServerManager` 被重命名为 `LspClientManager`，服务仅在新接口下注册。
通过 `project.service<LspServerManager>()` 或类似方法获取 `LspServerManager` 的插件将获得 null。
请使用 `LspClientManager.getInstance(project)`，或使用 `LspServerManager.getInstance(project)` 以支持 2026.4.1 之前的版本。

#### PolySymbols 2026.1

`com.intellij.polySymbols.PolySymbol.getOrigin()` method removed
: 该属性令人困惑，且在许多情况下未被使用.
  Its functionality is replaced by:
: - `framework` property - provide `com.intellij.polySymbols.html.HtmlFrameworkSymbolsSupport.HtmlFrameworkIdProperty` value through `PolySymbol.Property` mechanism
: - `defaultIcon` property - implement `icon` property and return `true` for `PolySymbol.DocHideIconProperty` through `PolySymbol.Property` mechanism
: - `typeSupport` 属性 - 通过 `PolySymbol.Property` 机制提供 `com.intellij.polySymbols.utils.PolySymbolTypeSupport.TypeSupportProperty` 值

`com.intellij.polySymbols.PolySymbolQualifiedKind` class renamed to `com.intellij.polySymbols.PolySymbolKind`
: 此外，`name` 属性已重命名为 `kindName`，并且包内所有 `qualifiedKind` 属性和参数也已重命名为 `kind`

以下类不再实现 [`PsiModificationTracker`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiModificationTracker.java)（此要求令人困惑）：
- [`PolySymbolScope`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolScope.kt)
- [`PolySymbolQueryExecutor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryExecutor.kt)
- [`PolySymbolQueryResultsCustomizer`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryResultsCustomizer.kt)

实现 `PsiModificationTracker` 已被 `modificationTracker` 属性替代，适用于以下类：
- [`PolyContextRulesProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContextRulesProvider.kt)
- [`PolySymbolNamesProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolNamesProvider.kt)
- [`PolySymbolNameConversionRulesProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolNameConversionRulesProvider.kt)

### Java 插件 2026.1 {id="java-plugin-20261"}

Java 插件已拆分为多个模块，每个模块拥有独立的类加载器。
这不应影响使用标准 `<depends>com.intellij.java</depends>` 依赖的插件。
如果插件直接依赖于特定的 Java 插件模块，则应更新依赖项以引用新的模块名称。
