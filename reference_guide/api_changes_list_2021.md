<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2021.* 中的不兼容变更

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

<link-summary>2021.* 版本中已知的破坏性 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

## 2021.3

### IntelliJ 平台 2021.3 {id="intellij-platform-20213"}

Running tests fails with `jarFiles is not set for [...]` or `Created extension classloader is not equal to plugin's one`
: 设置系统属性 `idea.force.use.core.classloader` 为 `true`.

Running tests fails using Gradle setup
: 请使用 [临时解决方案](https://youtrack.jetbrains.com/issue/IDEA-278926#focus=Comments-27-5561012.0-0).

`com.intellij.ui.mac.MacMessages.showMessageDialog(String, String, String[], boolean, Window, int, int, DialogWrapper.DoNotAskOption)` method removed
: 请使用 `com.intellij.ui.mac.MacMessages.showMessageDialog(String, String, String[], boolean, Window, int, int,  DoNotAskOption)` 代替.

`com.intellij.openapi.ui.MessageDialogBuilder.doNotAsk(DialogWrapper.DoNotAskOption)` method removed
: 请使用 `com.intellij.openapi.ui.MessageDialogBuilder.doNotAsk(DoNotAskOption)` 代替.

`com.intellij.ide.util.projectWizard.WizardContext.getWizard()` method removed
: 请使用 `com.intellij.ide.util.projectWizard.WizardContext.getUserData(AbstractWizard.KEY)` 代替.

`com.intellij.openapi.ui.TextComponentAccessor.TEXT_FIELD_WITH_HISTORY_WHOLE_TEXT` field removed
: 请使用 `com.intellij.openapi.ui.TextComponentAccessors.TEXT_FIELD_WITH_HISTORY_WHOLE_TEXT` 代替.

`com.intellij.execution.process.ColoredOutputTypeRegistry.getAnsiColorKey(int)` method removed
: 请使用 `com.intellij.execution.process.ColoredOutputTypeRegistryImpl.getAnsiColorKey(int)` 代替.

`com.intellij.diagnostic.PerformanceWatcher.Snapshot` class now interface
: 重新编译依赖代码或使用 `com.intellij.diagnostic.PerformanceWatcherImpl.SnapshotImpl` 代替.

`com.intellij.openapi.fileEditor.impl.EditorTabPresentationUtil.getEditorTabTitle(Project, VirtualFile, EditorWindow)` method parameter `EditorWindow` removed
: 该参数从未被使用，但导致了代码耦合.

`com.intellij.openapi.fileEditor.impl.EditorTabPresentationUtil.getUniqueEditorTabTitle(Project, VirtualFile, EditorWindow)` method parameter `EditorWindow` removed
: 该参数从未被使用，但导致了代码耦合.

`com.intellij.openapi.fileEditor.impl.EditorTabTitleProvider.getEditorTabTitle(Project, VirtualFile, EditorWindow)` method parameter `EditorWindow` removed
: 该参数从未被使用，但导致了代码耦合.

Constructor `com.intellij.codeInsight.hints.settings.InlayProviderSettingsModel` changed
: 增加了 `Language` 参数.

`com.intellij.codeInsight.hints.settings.InlayProviderSettingsModel.getDescription()` abstract method added
: 提供简短描述.

`com.intellij.codeInsight.hints.settings.InlayProviderSettingsModel.getCaseDescription(ImmediateConfigurable.Case)` abstract method added
: 针对给定情况提供描述文本.

`com.intellij.codeInsight.hints.settings.InlayProviderSettingsModel.getCasePreview(ImmediateConfigurable.Case)` abstract method added
: 针对给定情况提供预览文本.

`com.intellij.openapi.wm.ToolWindow.getEmptyText()` method removed
: 请安全强制转换并使用 `com.intellij.openapi.wm.ex.ToolWindowEx.getEmptyText()`.

`com.intellij.openapi.actionSystem.ex.CustomComponentAction#createCustomComponent(Presentation, String, DataContext)` method removed
: 请使用 `createCustomComponent(Presentation, String)`，不应依赖于 `dataContext`.

`com.intellij.ui.EditorTextField.addNotify()` method marked final
: 请使用 `addSettingsProvider(EditorSettingsProvider)` 来配置 `Editor`，因为编辑器创建现在可能会被延迟.

### VCS 日志 2021.3 {id="vcs-log-20213"}

`com.intellij.vcs.log.ui.frame.CommitPanel` class removed
: 移除了不必要的继承.

### Git 插件 2021.3 {id="git-plugin-20213"}

`git4idea.ui.branch.GitBranchActionsUtilKt.checkoutOrReset(Project, List, String, GitNewBranchOptions)` method removed
: 方法被移除以避免支持过时的行为.

`git4idea.ui.branch.GitBranchActionsUtilKt.createNewBranch(Project, List, String, GitNewBranchOptions)` method removed
: 方法被移除以避免支持过时的行为.

### Python 插件 2021.3 {id="python-plugin-20213"}

`com.jetbrains.python.console.PydevConsoleRunnerImpl(Project, Sdk, PyConsoleType, String, Map<String, String>, PyConsoleOptions.PyConsoleSettings, Consumer<? super String>, String[])` constructor parameter type `com.intellij.util.Consumer<? super String>` removed
: 无需将 Restart 操作作为构造函数参数传递，它应在 `com.jetbrains.python.console.PydevConsoleRunnerImpl#createRerunAction` 方法内部创建

### IntelliJ IDEA 终极版 2021.3 {id="intellij-idea-ultimate-20213"}

#### 其他事项 {id="miscellaneous"}

`com.intellij.util.JavaeeIcons` class renamed to `com.intellij.javaee.JavaeeIcons`
: 为了支持动态插件.

`icons.RestClientIcons` class renamed to `com.intellij.httpClient.RestClientIcons`
: 为了支持动态插件.

#### 表达式语言（EL）/ JSP {id="expression-language-el-jsp"}

表达式语言（EL）已从 `com.intellij.jsp`（_"Java Server Pages (JSP)"_）插件中提取到新的 `com.intellij.javaee.el`（_Java EE: 表达式语言（EL）_）插件中。
`com.intellij.jsp` 对 `com.intellij.javaee.el` 有强制依赖关系。
10 多个终极版插件（Spring、Java EE、框架）现在对 `com.intellij.javaee.el` 插件有可选依赖（对 `com.intellij.jsp` 的强制依赖已被移除）。

`com.intellij.jsp.el.impl.ELResolveUtil.VariableInfoData` class renamed to `com.intellij.jsp.el.impl.JspELResolveUtil.VariableInfoData`
: 为了支持动态插件.

`com.intellij.jsp.el.impl.ELResolveUtil` class renamed to `com.intellij.javaee.el.util.ELResolveUtil`
: 请使用来自 `com.intellij.javaee.el` 插件的新类，而不是来自 `com.intellij.jsp` 插片的 `com.intellij.jsp.el.impl.JspELResolveUtil` 类.

`com.intellij.jsp.el.impl.ELElementProcessor` class renamed to `com.intellij.javaee.el.ELElementProcessor`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ELElementTypes` class renamed to `com.intellij.javaee.el.psi.ELElementTypes`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ELLiteralExpression` class renamed to `com.intellij.javaee.el.psi.ELLiteralExpression`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ELElementType` class renamed to `com.intellij.javaee.el.psi.ELElementType`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ELExpressionHolder` class renamed to `com.intellij.javaee.el.psi.ELExpressionHolder`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.jsp.el.impl.ElVariablesProvider` class renamed to `com.intellij.javaee.el.providers.ElVariablesProvider`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ELVariable` class renamed to `com.intellij.javaee.el.psi.ELVariable`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.el.ElLiteralCustomReferenceProvider` class renamed to `com.intellij.javaee.el.psi.ElLiteralCustomReferenceProvider`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

`com.intellij.psi.jsp.JspImplicitVariable` class renamed to `com.intellij.javaee.el.util.ELImplicitVariable`
: 请使用来自 `com.intellij.javaee.el` 插件的新类.

#### 持久化 {id="persistence"}

Package `com.intellij.javaee.model.xml.persistence` renamed to `com.intellij.jpa.model.xml.persistence`
: 为了支持动态插件.

#### 应用服务器 {id="application-servers"}

多个包重命名以支持动态插件

| 旧包名                            | 新包名                                       |
|---------------------------------------------|--------------------------------------------------------|
| `com.intellij.javaee.serverInstances`       | `com.intellij.javaee.appServers.serverInstances`       |
| `com.intellij.javaee.appServerIntegrations` | `com.intellij.javaee.appServers.appServerIntegrations` |
| `com.intellij.javaee.deployment`            | `com.intellij.javaee.appServers.deployment`            |
| `com.intellij.javaee.run`                   | `com.intellij.javaee.appServers.run`                   |

`com.intellij.javaee.deployment.DeploymentModel` class renamed to `com.intellij.javaee.appServers.deployment.DeploymentModel`
: 为了支持动态插件.

`com.intellij.javaee.deployment.DeploymentSource` class renamed to `com.intellij.javaee.appServers.deployment.DeploymentSource`
: 为了支持动态插件.

`com.intellij.javaee.deployment.DeploymentProvider` class renamed to `com.intellij.javaee.appServers.deployment.DeploymentProvider`
: 为了支持动态插件.

`com.intellij.javaee.openapi.ex.AppServerIntegrationsManager` class renamed to `com.intellij.javaee.appServers.openapi.ex.AppServerIntegrationsManager`
: 为了支持动态插件.

`com.intellij.javaee.appServerIntegrations.AppServerIntegration` class renamed to `com.intellij.javaee.appServers.appServerIntegrations.AppServerIntegration`
: 为了支持动态插件.

`com.intellij.javaee.appServerIntegrations.ApplicationServerPersistentData` class renamed to `com.intellij.javaee.appServers.appServerIntegrations.ApplicationServerPersistentData`
: 为了支持动态插件.

`com.intellij.javaee.facet.JavaeeFrameworkSupportInfoCollector` class renamed to `com.intellij.javaee.appServers.facet.JavaeeFrameworkSupportInfoCollector`
: 为了支持动态插件.

`com.intellij.javaee.appServerIntegrations.ApplicationServer` class renamed to `com.intellij.javaee.appServers.appServerIntegrations.ApplicationServer`
: 为了支持动态插件.

`com.intellij.javaee.appServerIntegrations.ApplicationServerHelper` class renamed to `com.intellij.javaee.appServers.appServerIntegrations.ApplicationServerHelper`
: 为了支持动态插件.

`com.intellij.javaee.serverInstances.J2EEServerInstance` class renamed to `com.intellij.javaee.appServers.serverInstances.J2EEServerInstance`
: 为了支持动态插件.

`com.intellij.javaee.run.configuration.CommonModel` class renamed to `com.intellij.javaee.appServers.run.configuration.CommonModel`
: 为了支持动态插件.

`com.intellij.javaee.run.localRun.ExecutableObjectStartupPolicy` class renamed to `com.intellij.javaee.appServers.run.localRun.ExecutableObjectStartupPolicy`
: 为了支持动态插件.

### 数据库插件 2021.3 {id="database-plugin-20213"}

`com.intellij.database.model.ModelLightCopierUtils` class removed
: 内部类，不应由第三方使用.


## 2021.2

### IntelliJ 平台 2021.2 {id="intellij-platform-20212"}

`com.intellij.openapi.editor.impl.event.DocumentEventImpl.translateLineViaDiff(int)` method removed
: 使用持久化范围标记器代替，参阅 `com.intellij.openapi.editor.Document.createRangeMarker(int, int, boolean)` 与 `surviveOnExternalChange=true`.

`com.intellij.openapi.editor.impl.event.DocumentEventImpl.translateLineViaDiffStrict(int)` method removed
: 使用持久化范围标记器代替，参阅 `com.intellij.openapi.editor.Document.createRangeMarker(int, int, boolean)` 与 `surviveOnExternalChange=true`.

`com.intellij.openapi.file.exclude.EnforcedPlainTextFileType` class removed
: 请使用 `com.intellij.openapi.fileTypes.PlainTextFileType` 代替.

`com.intellij.openapi.updateSettings.impl.CheckForUpdateResult` class removed
: 请使用 `com.intellij.openapi.updateSettings.impl.PlatformUpdates` 代替.

`com.intellij.openapi.updateSettings.impl.UpdateStrategy.checkForUpdates()` method return type changed from `com.intellij.openapi.updateSettings.impl.CheckForUpdateResult` to `com.intellij.openapi.updateSettings.impl.PlatformUpdates`
: 使用 `com.intellij.openapi.updateSettings.impl.PlatformUpdates` 代替 `com.intellij.openapi.updateSettings.impl.CheckForUpdateResult`.

`com.intellij.openapi.updateSettings.impl.pluginsAdvertisement.PluginsAdvertiser.Plugin` class removed
: 请使用 `com.intellij.ide.plugins.advertiser.PluginData` 代替.

`com.intellij.ide.plugins.DisabledPluginsState.disablePlugin(PluginId)` method removed
: 使用 `com.intellij.ide.plugins.PluginManagerCore.disablePlugin(PluginId)` 或 `com.intellij.ide.plugins.PluginEnabler.disablePlugins(Collection)` 之一代替.

`com.intellij.ide.plugins.PluginManagerMain.suggestToEnableInstalledDependantPlugins(PluginEnabler, List)` method parameter type changed from `com.intellij.ide.plugins.PluginManagerMain.PluginEnabler` to `com.intellij.ide.plugins.PluginEnabler`
: `com.intellij.ide.plugins.PluginManagerMain.PluginEnabler` 已重命名为 `com.intellij.ide.plugins.PluginEnabler`.

`com.intellij.ssh.ui.unified.SshConfigConfigurable.Visibility` class removed
: 请使用 `com.intellij.ssh.ui.unified.SshConfigVisibility` 代替.

`com.intellij.ssh.ui.unified.SshConfigComboBox.reload(PresentableId, SshConfigConfigurable.Visibility)` method parameter type changed from `com.intellij.ssh.ui.unified.SshConfigConfigurable.Visibility` to `com.intellij.ssh.ui.unified.SshConfigVisibility`
: `SshConfigConfigurable.Visibility` 已重命名为 `SshConfigVisibility`.

`com.intellij.ssh.ui.unified.SshConfigComboBox(Project, Disposable, SshConfigConfigurable.Visibility)` constructor parameter type changed from `com.intellij.ssh.ui.unified.SshConfigConfigurable.Visibility` to `com.intellij.ssh.ui.unified.SshConfigVisibility`
: `SshConfigConfigurable.Visibility` 已重命名为 `SshConfigVisibility`.

`org.jetbrains.uast.UAnnotated.getAnnotations()` method removed
: 请使用 `org.jetbrains.uast.UAnnotated.getUAnnotations()` 代替.

`org.jetbrains.uast.UAnnotated.getUAnnotations()` marked abstract
: 之前该处存在对 `org.jetbrains.uast.UAnnotated.getAnnotations()` 的循环引用，现已移除.

`com.intellij.openapi.actionSystem.ActionPlaces.isMainMenuOrShortcut(String)` method removed
: 请使用 `isMainMenuOrActionSearch(String)` 方法代替.

Add implementation for `com.intellij.openapi.fileEditor.FileEditor.getFile()`
: 实现应返回非空的 `VirtualFile` 实例.

### 性能测试插件 2021.2 {id="performance-testing-plugin-20212"}

`com.jetbrains.performancePlugin.CommandProvider.getCommands()` method return type changed from `java.util.List` to `java.util.Map`
: 使用 `java.util.List` 代替 `java.util.Map`.

### 数据库插件 2021.2 {id="database-plugin-20212"}

`com.intellij.database.dataSource.DatabaseCredentialsAuthProvider.UserWidget` class removed
: 请使用 `com.intellij.database.dataSource.DatabaseCredentialsAuthProviderUi.UserWidget` 代替.

`com.intellij.database.actions.DdlActions.DeleteProvider1` class removed
: 请使用 `com.intellij.database.actions.DbDeleteProvider.getDeleteProvider()` 代替.

`com.intellij.database.model.RawConnectionConfig.getEffectiveUrl(Project)` method removed
: 请使用 `com.intellij.database.model.RawConnectionConfig.getUrl()` 代替.
  或使用 `com.intellij.database.dataSource.DatabaseConnectionEstablisher.processInterceptors()`。

### GitHub 插件 2021.2 {id="github-plugin-20212"}

`org.jetbrains.plugins.github.util.GithubAuthData` class removed
: 请使用 `org.jetbrains.plugins.github.authentication.GithubAuthenticationManager` 代替.

`org.jetbrains.plugins.github.util.GithubAuthData$BasicAuth` class removed
: 请使用 `org.jetbrains.plugins.github.authentication.GithubAuthenticationManager` 代替.

`org.jetbrains.plugins.github.util.GithubSettings.getAuthData(GithubAuthData)` method removed
: 请使用 `org.jetbrains.plugins.github.authentication.GithubAuthenticationManager` 代替.

`org.jetbrains.plugins.github.util.GithubSettings.getLogin` method removed
: 请使用 `org.jetbrains.plugins.github.authentication.GithubAuthenticationManager` 代替.

`org.jetbrains.plugins.github.util.GithubSettings.isAuthConfigured` method removed
: 请使用 `org.jetbrains.plugins.github.authentication.GithubAuthenticationManager` 代替.

### Spring 插件 2021.2 {id="spring-plugin-20212"}

`icons.SpringApiIcons` class moved to package `com.intellij.spring`
: 请使用 `com.intellij.spring.SpringApiIcons` 代替.

`icons.SpringApiIcons.Gutter` class moved to package `com.intellij.spring`
: 请使用 `com.intellij.spring.SpringApiIcons.Gutter` 代替.

### Python 插件 2021.2.1 {id="python-plugin-202121"}

`com.jetbrains.python.psi.types.PyTypedDictType.Companion.match(PyTypedDictType, PyDictLiteralExpression, TypeEvalContext)` method removed
: 由于旨在修复 [PY-48799](https://youtrack.jetbrains.com/issue/PY-48799) 的重构，Python 插件现在对仅包含字符串键的字典字面量推断出 `PyTypedDictType`，因此无需匹配字典字面量与 `TypedDict`.
  新增了一种用于比较推断出的 `TypedDict` 与给定值的方法：`com.jetbrains.python.psi.types.PyTypedDictType.Companion.match(PyType, PyTypedDictType, TypeEvalContext)`。

## 2021.1

### IntelliJ 平台 2021.1 {id="intellij-platform-20211"}

`com.intellij.util.io.PersistentHashMap.isCorrupted` method removed
: 存储会自动检查损坏情况，无需额外的显式检查.

`com.intellij.lang.StdLanguages.JSPX` field removed
: 添加对 `com.intellij.jsp` 插件的依赖，并将引用替换为 `com.intellij.lang.jspx.JspxLanguageImpl.INSTANCE`.

`com.intellij.lang.StdLanguages.JSP` field removed
: 添加对 `com.intellij.jsp` 插件的依赖，并将引用替换为 `com.intellij.lang.jsp.NewJspLanguage.getInstance()`.

`com.intellij.ide.actions.searcheverywhere.SEResultsEqualityProvider.compareItems(alreadyFoundItem)` method parameter type changed from `SearchEverywhereFoundElementInfo` to `List<SearchEverywhereFoundElementInfo>`
: 新 API 更加抽象，允许在做出“去重”决策前审查所有已发现的项目.
  也请考虑实现 `com.intellij.ide.actions.searcheverywhere.AbstractEqualityProvider` 而非 `com.intellij.ide.actions.searcheverywhere.SEResultsEqualityProvider`。

`com.intellij.ide.actions.searcheverywhere.SEResultsEqualityProvider.SEEqualElementsActionType.SKIP` field removed
: 枚举类 `SEEqualElementsActionType` 已转换为同名的密封类.

`com.intellij.ide.actions.searcheverywhere.SEResultsEqualityProvider.SEEqualElementsActionType.DO_NOTHING` field removed
: 枚举类 `SEEqualElementsActionType` 已转换为同名的密封类.

`com.intellij.ide.actions.searcheverywhere.SEResultsEqualityProvider.SEEqualElementsActionType.Replace` field removed
: 枚举类 `SEEqualElementsActionType` 已转换为同名的密封类.

`org.sqlite.SQLiteConfig.setBusyTimeout(String)` method parameter type changed from `String` to `int`
: 请使用更新的 sqlite-jdbc API.

`com.intellij.usages.impl.rules.UsageTypeProvider.getUsageType` method `PsiElement` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.jetbrains.performancePlugin.CommandProvider.getCommands(Project)` method parameter `Project` removed
: 项目现在仅可通过 `com.intellij.openapi.ui.playback.PlaybackContext.getProject()` 访问，因为其可能在脚本执行期间发生变化.

JSON Widget suppressor <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.json.jsonWidgetSuppressor"/></include>
: 为在 [EDT](threading_model.md) 中快速检查，需重写新方法 [`JsonWidgetSuppressor.isCandidateForSuppress(VirtualFile, Project)`](%gh-ic%/json/backend/src/com/jetbrains/jsonSchema/extension/JsonWidgetSuppressor.java)，在后台线程调用 `suppressSwitcherWidget()` 之前执行.

### HTTP 客户端插件 2021.1 {id="http-client-plugin-20211"}

`com.intellij.ws.rest.client` package removed
: 在 HTTP 客户端插件中已被 `com.intellij.httpClient.execution` 替代.

`com.intellij.ws.actions` package removed
: 在 HTTP 客户端插件中已被 `com.intellij.httpClient.actions` 替代.

`com.intellij.ws.converters` package removed
: 在 HTTP 客户端插件中已被 `com.intellij.httpClient.converters` 替代.

`com.intellij.ws.http.request` package removed
: 在 HTTP 客户端插件中已被 `com.intellij.httpClient.http.request` 替代.

### Java UML 插件 2021.1 {id="java-uml-plugin-20211"}

包名已重命名为 `.java.` 特定变体

| 旧包名           | 新包名                |
|----------------------------|---------------------------------|
| `com.intellij.uml.utils`   | `com.intellij.uml.java.utils`   |
| `com.intellij.uml.project` | `com.intellij.uml.java.project` |
| `com.intellij.uml.jigsaw`  | `com.intellij.uml.java.jigsaw`  |

### Kotlin 插件 2021.1 {id="kotlin-plugin-20211"}

`org.jetbrains.kotlin.idea.refactoring.changeSignature.KotlinChangeInfo(KotlinMethodDescriptor, String, KotlinTypeInfo, Visibility, List, KotlinParameterInfo, PsiElement, Collection)` constructor parameter type changed from `org.jetbrains.kotlin.descriptors.Visibility` to `org.jetbrains.kotlin.descriptors.DescriptorVisibility`
: `Visibility` 已重命名为 `DescriptorVisibility`.

### Go 插件 2021.1 {id="go-plugin-20211"}

`com.goide.sdk.combobox.GoSdkChooserCombo.getSdk` method moved to the superclass
: 重新编译依赖代码.

### CoffeeScript 插件 2021.1 {id="coffeescript-plugin-20211"}

`icons.CoffeescriptIcons` class renamed to `org.coffeescript.CoffeescriptIcons`
: 为了支持动态插件.
