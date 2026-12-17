<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2022.* 中的不兼容变更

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

<link-summary>2022.* 版本中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2022.3

### IntelliJ 平台 2022.3 {id="intellij-platform-20223"}

`com.intellij.openapi.externalSystem.dependency.analyzer.DependencyAnalyzerExtension.isApplicable(ProjectSystemId)` abstract method added
: 必须实现.

`com.intellij.openapi.externalSystem.dependency.analyzer.DependencyAnalyzerExtension.createContributor(Project, Disposable)` method parameter `ProjectSystemId` removed
: 调整代码.

`com.intellij.openapi.externalSystem.dependency.analyzer.DependencyAnalyzerExtension.createContributor(Project, Disposable)` method return type changed from `DependencyAnalyzerContributor?` to `DependencyAnalyzerContributor`
: 请改用 `isApplicable()` 实现.

`com.intellij.openapi.editor.EditorCopyPasteHelper.getSelectionTransferable(Editor editor, EditorCopyPasteHelper.CopyPasteOptions options)` abstract method added
: 必须实现并优先于 `com.intellij.openapi.editor.EditorCopyPasteHelper.copySelectionToClipboard(Editor)`，而该方法现在会委托到新方法上.

`com.intellij.codeInsight.template.TemplateContextType.EP_NAME` field removed
: 使用 `com.intellij.codeInsight.template.impl.TemplateContextTypes` 获取 `TemplateContextType` 扩展.

`com.intellij.ide.actions.searcheverywhere.FoundItemDescriptor(I, int, int)` constructor removed
: 请使用 `FoundItemDescriptor(I, int)` 代替.

### 数据库插件 2022.3 {id="database-plugin-20223"}

`com.intellij.database.dataSource.url.TypesRegistry.ParamEditor` class removed
: 请使用 `com.intellij.database.dataSource.url.TypeDescriptor.ParamEditor` 代替.

`com.intellij.database.dataSource.url.TypesRegistry.BaseTypeDescriptor.createFieldImpl(String caption, String configuration, DataInterchange interchange)` abstract method added
: 必须实现.

`com.intellij.database.psi.DbDataSourceImpl.getDelegate()` method return type changed from `DatabaseSystem` to `RawDataSource`
: 优先使用 `com.intellij.database.psi.DbDataSource.getDelegateDataSource()`.

`com.intellij.database.psi.DbPsiFacadeImpl.createDataSourceWrapperElement(DasDataSource, DataSourceManager)` method parameter type changed from `DasDataSource` to `RawDataSource`
: 避免手动包装数据源.

`com.intellij.database.vfs.DatabaseElementVirtualFileImpl.setBusy(boolean)` method removed
: 该方法是内部方法.

`com.intellij.database.util.TreePatternNode.Group(ObjectKind, TreePatternNode[], TreePatternNode)` constructor removed
: 不要操作 TreePatternNodes.
  使用 `TreePatternUtils` 来操作 `TreePatterns`。

`com.intellij.database.util.TreePatternNode.NegativeNaming(ObjectName[])` constructor removed
: 不要操作 TreePatternNodes.
  使用 `TreePatternUtils` 来操作 `TreePatterns`。

`com.intellij.database.dataSource.DataSourceConfigurable.getDataSource()` method return type changed from `DasDataSource` to `RawDataSource`
: 更严格的泛型边界.

### TextMate 插件 2022.3 {id="textmate-plugin-20223"}

`org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistry` class now interface
: 构造并修改 `org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistryImpl` 代替.

`org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistry.fillFromPList(CharSequence, Plist)` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistryImpl.fillFromPList(CharSequence, Plist)` 代替.

`org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistry.clear()` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistryImpl.clear()` 代替.

`org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistry()` constructor removed
: 实例化 `org.jetbrains.plugins.textmate.language.preferences.PreferencesRegistryImpl` 代替.

`org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistry` class now interface
: 构造并修改 `org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistryImpl` 代替.

`org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistry.fillVariablesFromPlist(CharSequence, Plist)` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistryImpl.fillVariablesFromPlist(CharSequence, Plist)` 代替.

`org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistry.clear()` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistryImpl.clear()` 代替.

`org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistry()` constructor removed
: 实例化 `org.jetbrains.plugins.textmate.language.preferences.ShellVariablesRegistryImpl` 代替.

`org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistry` class now interface
: 构造并修改 `org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistryImpl` 代替.

`org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistry.register(TextMateSnippet)` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistryImpl.register(TextMateSnippet)` 代替.

`org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistry.clear()` method removed
: 请使用 `org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistryImpl.clear()` 代替.

`org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistry()` constructor removed
: 实例化 `org.jetbrains.plugins.textmate.language.preferences.SnippetsRegistryImpl()` 代替.

### HTTP 客户端插件 2022.3 {id="http-client-plugin-20223"}

`com.intellij.httpClient.http.request.HttpRequestVariableSubstitutor` class now interface
: 使用 `com.intellij.httpClient.http.request.HttpRequestVariableSubstitutorImpl.create(Project, HttpRequestEnvironment)` 来构造实例.

### JavaScript 插件 2022.3 {id="javascript-plugin-20223"}

`com.intellij.lang.javascript.buildTools.webpack.WebPackConfigManager` class moved to package `com.intellij.webpack`
: 请使用 `com.intellij.webpack.WebpackConfigManager` 代替.

`com.intellij.lang.javascript.buildTools.webpack.WebPackConfigManager.Companion` class moved to package `com.intellij.webpack`
: 请使用 `com.intellij.webpack.WebpackConfigManager.Companion` 代替.

### 微服务插件 2022.3 {id="microservices-plugin-20223"}

`com.intellij.microservices.url.inlay.UrlPathInlayAction.isAvailable(file: PsiFile, urlPathContext: UrlPathContext)` method parameter type changed from `com.intellij.microservices.url.references.UrlPathContext` to `com.intellij.microservices.url.inlay.UrlPathInlayHint`
: 使用 `com.intellij.microservices.url.inlay.UrlPathInlayHint.getContext` 获取相应的 `UrlPathContext` 实例.

### 远程开发网关插件 2022.3 {id="remote-development-gateway-plugin-20223"}

`com.jetbrains.gateway.ssh.SshMultistagePanelContext.getSshConfig()` method removed
: 请使用 `com.jetbrains.gateway.ssh.SshMultistagePanelContext.getConfig()` 代替.

`com.jetbrains.gateway.ssh.SshMultistagePanelContext.setSshConfig(SshConfig)` method removed
: 请使用 `com.jetbrains.gateway.ssh.SshMultistagePanelContext.setConfig(SshConfig)` 代替.

### YAML 插件 2022.3 {id="yaml-plugin-20223"}

org.jetbrains.yaml.YAMLParserDefinition no longer implements `org.jetbrains.yaml.YAMLElementTypes`.
: 直接使用 `org.jetbrains.yaml.YAMLElementTypes` 字段.

### Terraform 插件 2022.3 {id="terraform-plugin-20223"}

Terraform `org.intellij.plugins.hcl` 和 `org.intellij.plugins.hil` 的顶层包已移至单个 `org.intellij.terraform` 中。

## 2022.2

### IntelliJ 平台 2022.2 {id="intellij-platform-20222"}

`com.intellij.openapi.actionSystem.TypeSafeDataProvider` class removed
: 使用 `com.intellij.openapi.actionSystem.DataProvider` 类代替.

`com.intellij.openapi.actionSystem.DataSink` class removed
: 随 `com.intellij.openapi.actionSystem.TypeSafeDataProvider` 一起移除.

`com.intellij.openapi.vcs.changes.ui.ChangesBrowser` class removed
: 请使用 `com.intellij.openapi.vcs.changes.ui.ChangesBrowserBase` 或 `com.intellij.openapi.vcs.changes.ui.SimpleChangesBrowser` 代替.

`com.intellij.openapi.vcs.changes.ui.ChangesBrowser.MyUseCase` class removed
: 随 `com.intellij.openapi.vcs.changes.ui.ChangesBrowser` 一起移除.

`com.intellij.openapi.vcs.changes.ui.ChangesTreeList` class removed
: 请使用 `com.intellij.openapi.vcs.changes.ui.ChangesTree` 或 `com.intellij.openapi.vcs.changes.ui.ChangesTreeImpl` 代替.

`com.intellij.ide.IdeEventQueue.unsafeNonblockingExecute(Runnable)` method removed
: 方法已无意义，请参阅 [JBR-4328](https://youtrack.jetbrains.com/issue/JBR-4328).

`com.intellij.vcs.log.VcsLogHighlighter.getStyle(int, VcsShortCommitDetails, boolean)` method removed
: 请使用 `com.intellij.vcs.log.VcsLogHighlighter.getStyle(int, VcsShortCommitDetails, int, boolean)` 代替.

`com.intellij.AbstractBundle.getResourceBundle(java.lang.String, java.lang.ClassLoader)` method removed
: 请使用 `com.intellij.DynamicBundle.getResourceBundle(java.lang.ClassLoader, java.lang.String)` 代替。

### Java 插件 2022.2 {id="java-plugin-20222"}

`com.intellij.codeInspection.javaDoc.JavaDocLocalInspection` class removed
: 请使用 `com.intellij.codeInspection.javaDoc.JavadocDeclarationInspection.ADDITIONAL_TAGS` 字段代替 `JavaDocLocalInspection.myAdditionalJavadocTags`.

### Plugin DevKit 插件 2022.2 {id="plugin-devkit-plugin-20222"}

`icons.DevkitIcons` class renamed to `org.jetbrains.idea.devkit.DevKitIcons`
: 请使用 `org.jetbrains.idea.devkit.DevKitIcons` 代替.

`icons.DevkitIcons.Gutter` class renamed to `org.jetbrains.idea.devkit.DevKitIcons.Gutter`
: 请使用 `org.jetbrains.idea.devkit.DevKitIcons.Gutter` 代替.

### 协作工具 2022.2 {id="collaboration-tools-20222"}

`com.intellij.collaboration.auth.ui.AccountsListModelBase.notifyCredentialsChanged(A account)` method visibility changed from protected to private
: 方法被隐藏以实现更好的封装.

`com.intellij.collaboration.auth.ui.AccountsPanelFactory.INSTANCE` field removed
: 工厂现在是一个工厂.

`com.intellij.collaboration.auth.ui.LoadingAccountsDetailsProvider.DetailsLoadingResult` class removed
: 以 `com.intellij.collaboration.auth.ui.AccountsDetailsLoader` 的形式引入了更好的 API.

`com.intellij.collaboration.auth.ui.LoadingAccountsDetailsProvider` class removed
: 以 `com.intellij.collaboration.auth.ui.AccountsDetailsLoader` 的形式引入了更好的 API.

`com.intellij.collaboration.ui.codereview.avatar.CachingAvatarIconsProvider` class renamed to `com.intellij.collaboration.ui.codereview.avatar.CachingCircleImageIconsProvider`
: 图标提供者实现已改为异步.

### GitHub 2022.2

`org.jetbrains.plugins.github.api.GithubApiRequestExecutorManager.getExecutor(GithubAccount)` method return type changed from `org.jetbrains.plugins.github.api.GithubApiRequestExecutor.WithTokenAuth` to `org.jetbrains.plugins.github.api.GithubApiRequestExecutor`
: 隐藏了实现细节.

`org.jetbrains.plugins.github.api.GithubApiRequestExecutorManager.getExecutor(GithubAccount, Project)` method return type changed from `org.jetbrains.plugins.github.api.GithubApiRequestExecutor.WithTokenAuth` to `org.jetbrains.plugins.github.api.GithubApiRequestExecutor`
: 隐藏了实现细节.

`org.jetbrains.plugins.github.api.GithubApiRequestExecutorManager.getExecutor(GithubAccount, JComponent)` method return type changed from `org.jetbrains.plugins.github.api.GithubApiRequestExecutor.WithTokenAuth` to `org.jetbrains.plugins.github.api.GithubApiRequestExecutor`
: 隐藏了实现细节.

### Grazie 插件 2022.2 {id="grazie-plugin-20222"}

Method `com.intellij.grazie.GrazieBundle.message(key, parameters)` marked static
: 为了缩短 Java 调用者.

### Docker 插件 2022.2 {id="docker-plugin-20222"}

`com.intellij.docker.registry.DockerRegistry` class renamed to `com.intellij.docker.registry.DockerRegistryConfiguration`
: 请更新使用情况.

### JavaScript 插件 2022.2 {id="javascript-plugin-20222"}

`com.intellij.lang.javascript.buildTools.webpack.WebPackConfigManager.setConfig(WebPackConfig)` method moved to the superclass
: 仅应在测试中使用（标记为 `@TestOnly`）.

`com.intellij.lang.javascript.buildTools.webpack.WebPackConfig` class renamed to `com.intellij.lang.javascript.buildTools.bundler.WebBundlerConfig`
: 请使用 `com.intellij.lang.javascript.buildTools.bundler.WebBundlerConfig` 代替.

`com.intellij.lang.javascript.buildTools.webpack.WebPackResolve` class renamed to `com.intellij.lang.javascript.buildTools.bundler.WebBundlerResolve`
: 请使用 `com.intellij.lang.javascript.buildTools.bundler.WebBundlerResolve` 代替.

`com.intellij.lang.javascript.buildTools.webpack.WebPackConfigPath` class removed
: 使用了普通的 String 类.

## 2022.1

### IntelliJ 平台 2022.1 {id="intellij-platform-20221"}

`org.apache.log4j` package removed
: log4j 库已从 IntelliJ 平台移除，请参阅 [博客文章](https://blog.jetbrains.com/platform/2022/02/removing-log4j-from-the-intellij-platform/) 获取迁移说明.

`org.slf4j` package removed
: log4j 库已从 IntelliJ 平台移除，请参阅 [博客文章](https://blog.jetbrains.com/platform/2022/02/removing-log4j-from-the-intellij-platform/) 获取迁移说明.

`com.intellij.openapi.diagnostic.Log4jBasedLogger` class removed
: log4j 库已从 IntelliJ 平台移除，请参阅 [博客文章](https://blog.jetbrains.com/platform/2022/02/removing-log4j-from-the-intellij-platform/) 获取迁移说明.

`com.intellij.platform.DirectoryProjectConfigurator.configureProject(Project, VirtualFile, Ref<Module>, boolean)` marked abstract
: 请改用已实现的替代方案.

`com.intellij.psi.impl.java.stubs.index.JavaStubIndexKeys.CLASS_FQN` field type changed from `StubIndexKey<Integer, PsiClass>` to `StubIndexKey<CharSequence, PsiClass>`
: `JavaFullClassNameIndex` 现在使用 `CharSequence` 而非其 `hashCode`，以支持特定优化.

`com.intellij.psi.impl.java.stubs.index.JavaFullClassNameIndex.getKey` method return type changed from `StubIndexKey<Integer, PsiClass>` to `StubIndexKey<CharSequence, PsiClass>`
: `JavaFullClassNameIndex` 现在使用 `CharSequence` 而非其 `hashCode`，以支持特定优化.

`com.intellij.psi.impl.java.stubs.index.JavaFullClassNameIndex.get(Integer, Project, GlobalSearchScope)` method parameter type changed from `Integer` to `CharSequence`
: `JavaFullClassNameIndex` 现在使用 `CharSequence` 而非其 `hashCode`，以支持特定优化.

`com.jcraft.jsch` package removed
: [JSch 库](https://mvnrepository.com/artifact/com.jcraft/jsch) 已移除，请将它与插件捆绑使用.

`com.intellij.diagnostic.DialogAppender.addFilter(Filter)` method removed
: `DialogAppender` 现在实现了 `java.util.logging.Handler`，请使用 `setFilter` 方法来应用过滤器.

`com.intellij.psi.impl.cache.impl.BaseFilterLexerUtil.ScanContent` class removed
: 任务索引已从索引流程中移除，请改用特定的 `calcIdEntries` 或 `calcTodoEntries` 方法.

`com.intellij.psi.impl.cache.impl.BaseFilterLexerUtil.scanContent(FileContent, IdAndToDoScannerBasedOnFilterLexer)` method removed
: 任务索引已从索引流程中移除，请改用特定的 `calcIdEntries` 或 `calcTodoEntries` 方法.

`com.intellij.util.ui.StartupUiUtil.createStyleSheet(String)` method removed
: 方法已移至 `com.intellij.util.ui.StyleSheetUtil`

### 协作工具 2022.1 {id="collaboration-tools-20221"}

`com.intellij.collaboration.auth.ui.AccountsPanelFactory.accountsPanel(Row, AccountManager, PersistentDefaultAccountHolder, AccountsListModel, AccountsDetailsProvider, Disposable, Icon)` method removed
: 默认账户支持需要签名变更.

### Markdown 插件 2022.1 {id="markdown-plugin-20221"}

`org.intellij.markdown.parser.constraints.MarkdownConstraints.Companion` class removed
: 一些来自伴生对象的方法已移至 `CommonMarkdownConstraints`，并作为 `MarkdownConstraints` 上的扩展函数存在.

`org.intellij.markdown.parser.constraints.MarkdownConstraints.Companion` field removed
: 一些来自伴生对象的方法已移至 `CommonMarkdownConstraints`，并作为 `MarkdownConstraints` 上的扩展函数存在.

`org.intellij.markdown.parser.constraints.MarkdownConstraints` class now interface
: 请使用 `CommonMarkdownConstraints` 来替代默认方法实现.

`org.intellij.markdown.parser.markerblocks.providers.AtxHeaderProvider(boolean)` constructor parameter `boolean` removed
: `AtxHeaderProvider` 现在始终要求在 `#` 与其内容之间至少有一个空格，如 CommonMark 规范所规定.

`org.intellij.markdown.html.HtmlGenerator.generateHtml()` method removed
: 请使用 `org.intellij.markdown.html.HtmlGenerator.generateHtml(org.intellij.markdown.html.HtmlGenerator.TagRenderer)` 代替.

`org.intellij.markdown.parser.markerblocks.MarkerBlockProvider.Companion.passSmallIndent(CharSequence)` method removed
: 请使用 `org.intellij.markdown.parser.markerblocks.MarkerBlockProvider.Companion.passSmallIndent(CharSequence, Integer)` 代替.

### 数据库工具和 SQL 插件 2022.1 {id="database-tools-and-sql-plugin-20221"}

`com.intellij.database.datagrid.DataProducer.processRequest(DataRequest)` method parameter type changed from `DataRequest` to `GridDataRequest`
: `GridDataRequest` 是新 API 的一部分，用于异步加载表数据.
  无法保留具有默认实现的旧方法，因为 `DataProducer` 将不再依赖于 `DataRequest`。
  插件需要重新编译以保持字节码兼容性。

`com.intellij.database.datagrid.DataRequest.RawQueryRequest.afterLastRowAdded(DataRequest.Context, int)` method parameter type changed from `DataRequest.Context` to `GridDataRequest.Context`
: 接口 `com.intellij.database.datagrid.DataConsumer` 的方法签名已更改，该接口现在是新 API 的一部分，用于异步加载表数据.
  修改被重写方法的参数类型，并重新编译插件以保持字节码兼容性。

`com.intellij.database.datagrid.DataConsumer.addRows(DataRequest.Context, List<DataConsumer.Row>)` method parameter type changed from `DataRequest.Context` to `GridDataRequest.Context`
: 接口 `com.intellij.database.datagrid.DataConsumer` 的方法签名已更改，该接口现在是新 API 的一部分，用于异步加载表数据.
  修改被重写方法的参数类型，并重新编译插件以保持字节码兼容性。

`com.intellij.database.datagrid.DataConsumer.addRows(DataRequest.Context, List<DataConsumer.Row>)` method parameter type changed from `List<DataConsumer.Row>` to `List<? extends GridRow>`
: 接口 `com.intellij.database.datagrid.DataConsumer` 的方法签名已更改，该接口现在是新 API 的一部分，用于异步加载表数据.
  修改被重写方法的参数类型，并重新编译插件以保持字节码兼容性。

`com.intellij.database.extractors.ObjectFormatter.getPlainValue(Object, DataConsumer.Column, Dbms)` method removed
: 方法已被移除，因为表格编辑器 API 经过重构.
  它将不再依赖 Dbms。
  请使用 `ObjectFormatter.objectToString` 代替。

`com.intellij.database.DatabaseDataKeys.DATA_SOURCE_KEY` field removed
: `DatabaseDataKeys` 不再继承 `DatabaseDataKeysCore`，因为 `DatabaseDataKeys` 已被移至表格编辑器的独立模块中.
  `DATA_SOURCE_KEY` 现在必须通过 `DatabaseDataKeysCore` 直接访问。

`com.intellij.database.extractors.ObjectFormatter` class now interface
: 方法已被移除，因为表格编辑器 API 经过重构.
  新 API 将允许在其他产品中使用表格编辑器，并实现完全自定义。
