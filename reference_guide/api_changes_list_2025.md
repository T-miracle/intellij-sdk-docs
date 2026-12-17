<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2025.* 中的不兼容变更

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

<link-summary>2025.* 中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 2025.3

### IntelliJ 平台 2025.3 {id="intellij-platform-20253"}

几个模块从核心插件中提取出来，形成独立模块并拥有各自类加载器。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledModule(<moduleName>)`：
* `intellij.platform.collaborationTools.auth.base`
* `intellij.platform.collaborationTools.auth`
* `intellij.platform.scriptDebugger.backend`
* `intellij.platform.scriptDebugger.protocolReaderRuntime`
* `intellij.platform.scriptDebugger.ui`
* `intellij.platform.vcs.dvcs`
* `intellij.platform.vcs.log`
* `intellij.platform.vcs.log.graph`

The annotation `com.intellij.openapi.components.Storage` cannot be used at top-level
: 实际上，它从未是正确的.
该注解只能用于 [`@State.storages`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/State.java) 中。
详情请参阅 [IJPL-207245](https://youtrack.jetbrains.com/issue/IJPL-207245)。

The `org.intellij.intelliLang` plugin requires Gradle dependency on bundled module `intellij.platform.langInjection`
: 在 Gradle 构建脚本中将 `bundledPlugin("org.intellij.intelliLang")` 更改为 `bundledModule("intellij.platform.langInjection")`.

Write-Intent lock acquisition was removed during processing of input events in Swing and AWT
: 考虑在输入事件监听器中显式调用 `com.intellij.openapi.application.WriteIntentReadAction#run`.
  详情请参阅 [IJPL-219144](https://youtrack.jetbrains.com/issue/IJPL-219144)。

com.intellij.openapi.application.Application.acquireReadActionLock() method removed
: 考虑使用如 `com.intellij.openapi.application.Application#runReadAction` 这样的高阶函数.

com.intellij.openapi.application.Application.acquireWriteActionLock() method removed
: 考虑使用如 `com.intellij.openapi.application.Application#runWriteAction` 这样的高阶函数.

com.intellij.openapi.application.WriteAction.start() method removed
: 考虑使用如 `com.intellij.openapi.application.Application#runWriteAction` 这样的高阶函数.

com.intellij.openapi.application.WriteIntentReadAction.compute(com.intellij.openapi.util.ThrowableComputable) method removed
: 使用 `com.intellij.openapi.application.WriteIntentReadAction.computeThrowable`。详情请参阅 [IJPL-221464](https://youtrack.jetbrains.com/issue/IJPL-221464).

com.intellij.openapi.application.WriteIntentReadAction.run(com.intellij.openapi.util.ThrowableRunnable) method removed
: 使用 `com.intellij.openapi.application.WriteIntentReadAction.runThrowable`。详情请参阅 [IJPL-221464](https://youtrack.jetbrains.com/issue/IJPL-221464).

### Cucumber for Java 2025.3 {id="cucumber-for-java-20253"}

`org.jetbrains.plugins.cucumber.java.steps.JavaStep1xDefinition` class removed
: 使用 `org.jetbrains.plugins.cucumber.java.steps.JavaAnnotatedStepDefinition`.

`org.jetbrains.plugins.cucumber.java.steps.JavaStep2xDefinition` class removed
: 使用 `org.jetbrains.plugins.cucumber.java.steps.JavaAnnotatedStepDefinition`.

`org.jetbrains.plugins.cucumber.java.steps.factory.JavaStepDefinitionFactory` abstract class removed
: 直接创建 `org.jetbrains.plugins.cucumber.java.steps.JavaAnnotatedStepDefinition` 或 `org.jetbrains.plugins.cucumber.java.steps.Java8StepDefinition` 的实例.

`org.jetbrains.plugins.cucumber.java.steps.factory.JavaStep1xDefinitionFactory` class removed
: 直接创建 `org.jetbrains.plugins.cucumber.java.steps.JavaAnnotatedStepDefinition` 或 `org.jetbrains.plugins.cucumber.java.steps.Java8StepDefinition` 的实例.

`org.jetbrains.plugins.cucumber.java.steps.factory.JavaStep2xDefinitionFactory` class removed
: 直接创建 `org.jetbrains.plugins.cucumber.java.steps.JavaAnnotatedStepDefinition` 或 `org.jetbrains.plugins.cucumber.java.steps.Java8StepDefinition` 的实例.

### JSON KMP 兼容解析器 2025.3 {id="json-kmp-compatible-parser-20253"}

`com.intellij.json.JsonParserDefinition.createParser(Project)` method removed
: 直接实例化 `com.intellij.json.JsonParser`.

在将 JSON 解析器迁移到语法 API 后，创建 `com.intellij.lang.PsiParser` 的 `com.intellij.json.JsonParserDefinition.createParser(Project)` 已变得过时。
`com.intellij.json.JsonFileElementTypesKt#JSON_FILE` 已重构以使用语法 API 解析 JSON 文件，但仍可以实例化旧版 `com.intellij.json.JsonParser`。
`createParser` 方法无法从 `com.intellij.lang.ParserDefinition` 接口移除，因此为防止意外使用该方法，现在会抛出 `UnsupportedOperationException`。
这些变更不应影响那些自行实现 `ParserDefinition` 或以其他方式直接调用 `JsonParser` 的插件。
然而，如果插件在非 JSON 文件上使用 `com.intellij.psi.tree.IFileElementType(JsonLanguage.INSTANCE)`，可能会导致异常抛出。
为了避免这种情况，应直接实例化 `JsonParser`，或考虑改用 `com.intellij.platform.syntax.psi.SyntaxGrammarKitFileElementType(JsonLanguage.INSTANCE)`。

## 2025.2

### IntelliJ 平台 2025.2 {id="intellij-platform-20252"}

几个模块从核心插件中提取出来，形成独立模块并拥有各自类加载器。
这不应影响二进制兼容性，但如果插件使用了这些模块的 API，应在 `build.gradle.kts` 中显式添加依赖项，使用 `bundledModule(<moduleName>)`：
* `intellij.platform.tasks`
* `intellij.spellchecker`
* `intellij.relaxng`

`icons.JavaUltimateIcons` class moved to package `com.intellij.java.ultimate.icons`
: 更新代码使用方式，并确保插件在 Java 插件上实现了 [依赖](plugin_dependencies.md).

`com.intellij.psi.xml.HtmlFileElementType.getHtmlStubVersion()` method removed
: 请使用 `com.intellij.xml.HtmlLanguageStubVersionUtil.getHtmlStubVersion()` 代替.

`com.intellij.openapi.actionSystem.ActionGroup.getChildren(AnActionEvent, ActionManager)` method removed
: 避免手动展开操作组

`com.intellij.openapi.actionSystem.DefaultActionGroup.getChildren(AnActionEvent, ActionManager)` method removed
: 避免手动展开操作组，或使用 `DefaultActionGroup.getChildren(ActionManager)`

`com.intellij.diff.util.ThreeSide.map(Function)` method parameter type changed from `com.intellij.util.Function` to `kotlin.jvm.functions.Function1`
: 将 `kotlin.jvm.functions.Function1` 作为参数使用.

The `com.intellij.webSymbols` package together with all the classes and extension points has been renamed to `com.intellij.polySymbols`.
: 类按 `WebSymbol[s]?(.*)` → `PolySymbol$1` 的规则重命名.
  Some classes have also been moved to more specific packages.
: 其他显著变更包括：
1. `PolySymbol` 接口不再继承 `PolySymbolScope`
2. `PolySymbol` 接口不再包含与文档相关的属性（`description`、`docUrl`、`sections` 和 `defaultValue`）
   instead `getDocumentationTarget` 方法应被重写
   以及用于懒加载符号文档的新的 `PolySymbolDocumentationTarget.create` 方法
3. `PolySymbol` 不再具有 `abstract`、`required` 和 `virtual` 属性。
   它们已被一个更通用的 `modifiers` 属性替代
4. `PolySymbol` 不再具有 `properties` 属性，该属性返回属性映射。
   已由 `get` 方法替代，该方法应返回请求属性的值。
5. `PolySymbol` 方法不再包含 `attributeValue` 属性，
   取而代之的是应重写 `get` 方法以返回 `com.intellij.polySymbols.html.PROP_HTML_ATTRIBUTE_VALUE` 属性的值。
6. `WebSymbolsQueryConfigurator$getScope` 已被移除，改用基于模式的 `PolySymbolQueryScopeContributor` API 替代。
7. `PolySymbolDelegate` 和 `PsiSourcePolySymbolDelegate` 现在是接口。
8. 所有 API 已重构，改用 `PolySymbolQualifiedKind` 而非独立参数 `namespace` 和 `kind`。
9. 多个类中引入了构建器模式，
   like `PolySymbolQueryExecutor`, `PolySymbolQueryParams`, or `PolySymbolDocumentation` instead of now removed Kotlin methods with default parameters.
: 请注意，该模块正处于积极开发中，未来版本中仍可能有重大 API 变更.

### 包检查器 2025.2 {id="package-checker-20252"}

`com.intellij.packageChecker.api.PackageDeclaration(Package)` method parameter type changed from `org.jetbrains.security.package.Package` to `com.intellij.packageChecker.model.Package`
: 将 `com.intellij.packageChecker.model.Package` 作为参数使用.

`com.intellij.packageChecker.api.PackageDeclaration(Package, PsiElement, TextRange)` method parameter type changed from `org.jetbrains.security.package.Package` to `com.intellij.packageChecker.model.Package`
: 将 `com.intellij.packageChecker.model.Package` 作为参数使用.

`com.intellij.packageChecker.api.PackageDeclaration.getPkg()` method return type changed from `org.jetbrains.security.package.Package` to `com.intellij.packageChecker.model.Package`
: 更新代码使用方式.

`com.intellij.packageChecker.PackagesInterner.intern(Package)` method parameter type changed from `org.jetbrains.security.package.Package` to `com.intellij.packageChecker.model.Package`
: 将 `com.intellij.packageChecker.model.Package` 作为参数使用.

`com.intellij.packageChecker.PackagesInterner.intern(Package)` method return type changed from `org.jetbrains.security.package.Package` to `com.intellij.packageChecker.model.Package`
: 更新代码使用方式.

### JavaScript 和 TypeScript 插件 2025.2 {id="javascript-and-typescript-plugin-20252"}

`com.intellij.lang.javascript.JSStubElementTypes.DEFINITION_EXPRESSION` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.XML_ATTRIBUTE` field type changed from `com.intellij.psi.stubs.IStubElementType` to `com.intellij.psi.tree.IElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.XML_JS_SCRIPT` field type changed from `com.intellij.psi.tree.IElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.ES6_EMBEDDED_CONTENT` field type changed from `com.intellij.psi.tree.IElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.VARIABLE` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.LITERAL_EXPRESSION` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.EMBEDDED_EXPRESSION` field type changed from `com.intellij.psi.tree.IElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.typescript.TypeScriptStubElementTypes.TYPESCRIPT_VARIABLE` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.ARRAY_LITERAL_EXPRESSION` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.CALL_EXPRESSION` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.ecmascript6.ES6StubElementTypes.FIELD_STATEMENT` field type changed from `com.intellij.lang.javascript.psi.JSStubElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`com.intellij.lang.javascript.JSStubElementTypes.EMBEDDED_CONTENT` field type changed from `com.intellij.psi.tree.IElementType` to `com.intellij.lang.javascript.psi.JSElementType`
: 重新编译代码使用情况.

`org.jetbrains.vuejs.lang.expr.VueJSLanguage.Companion` class removed
: 请使用 `org.jetbrains.vuejs.lang.expr.VueJSLanguage` 代替.

### Kubernetes 插件 2025.2 {id="kubernetes-plugin-20252"}

`com.intellij.kubernetes.api.KubernetesApiProvider.getInstance(Project)` method return type changed from `com.intellij.kubernetes.api.KubernetesApiProvider` to `com.intellij.kubernetes.api.KubernetesApiProviderInterface`
: 更新代码使用方式.

`com.intellij.kubernetes.api.KubernetesApiProvider.State`class renamed to `com.intellij.kubernetes.api.KubernetesApiProviderInterface.KubeconfigState`
: 更新代码使用方式.

## 2025.1

### IntelliJ 平台 2025.1 {id="intellij-platform-20251"}

Code scheduled with `SwingUtilities.invokeLater` and `SwingUtilities.invokeAndWait` does not hold the write-intent lock
: 考虑使用显式的 [`ReadAction.compute()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ReadAction.java) 或 [`WriteAction.run(ThrowableRunnable<E>)`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/WriteAction.java) 包装.
请参阅 [](threading_model.md)。

Coroutines running under `Dispatchers.Main` do not hold the write-intent lock
: 为恢复旧行为，可考虑使用 `Dispatchers.EDT`.
请参阅 [](threading_model.md)。

`com.intellij.psi.xml.XmlTokenType` class now interface
: 直接使用 `XmlTokenType` 常量.

Class `com.intellij.psi.xml.XmlElementType` no longer extends `com.intellij.psi.xml.XmlTokenType`
: 更新代码使用方式.

`filetype.xml.description` property removed from resource bundle `messages.XmlPsiBundle`
: 从资源包 `messages.XmlParserBundle` 中使用属性

`xml.parsing.closing.tag.matches.nothing` property removed from resource bundle `messages.XmlPsiBundle`
: 从资源包 `messages.XmlParserBundle` 中使用属性

`xml.parsing.unclosed.attribute.value` property removed from resource bundle `messages.XmlPsiBundle`
: 从资源包 `messages.XmlParserBundle` 中使用属性

`xml.parsing.unescaped.ampersand.or.nonterminated.character.entity.reference` property removed from resource bundle `messages.XmlPsiBundle`
: 从资源包 `messages.XmlParserBundle` 中使用属性

Old version of Kotlin UI DSL must not be used from 2025.1
: 迁移到 [Kotlin UI DSL](kotlin_ui_dsl.md).

### 数据库插件 2025.1 {id="database-plugin-20251"}

`com.intellij.database.view.models` package removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

`com.intellij.database.schemaEditor.model.DeObject` class removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

`com.intellij.database.view.editors.DatabaseEditorContext` class removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

`com.intellij.database.view.editors.DatabaseTableEditor` class removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

`com.intellij.database.view.ui.DbRefactoringDialogHelper` class removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

`com.intellij.database.view.ui.DbTableDialog` class removed
: 旧的表修改对话框最终被移除.
  新的对话框调用请使用 `com.intellij.database.actions.ddl.ModifyObjectAction.showDialog()`。

### 外部系统 2025.1 {id="external-system-20251"}

`com.intellij.openapi.externalSystem.service.internal.ExternalSystemProcessingManager` class now interface
: 重新编译代码使用情况.

### JavaScript 和 TypeScript 插件 2025.1 {id="javascript-and-typescript-plugin-20251"}

`com.intellij.lang.javascript.service.JSAsyncLanguageServiceBase.JSLanguageServiceInfoReporter` class moved to package `com.intellij.lang.javascript.service`
: 更新所有用法

`com.intellij.lang.javascript.JSElementTypes.toModuleContentType(IElementType type)` method removed
: 使用 `com.intellij.lang.javascript.JSModuleContentType.toModuleContentType(IElementType type)` 方法代替

`com.intellij.lang.javascript.BaseJSTokenTypes` class removed
: 使用 `com.intellij.lang.javascript.JSTokenTypes` 类代替

`com.intellij.lang.javascript.highlighting.TypeScriptHighlighter(DialectOptionHolder dialectOptionsHolder, boolean skipKeywordHighlights)` constructor removed
: 使用不带 `skipKeywordHighlights` 参数的构造函数

`com.intellij.lang.javascript.dialects.ECMA6SyntaxHighlighterFactory.ECMA6SyntaxHighlighter(DialectOptionHolder dialectOptionsHolder, boolean skipKeywordHighlights)` constructor removed
: 使用不带 `skipKeywordHighlights` 参数的构造函数

`com.intellij.lang.javascript.highlighting.JSHighlighter(DialectOptionHolder dialectOptionsHolder, boolean skipKeywordHighlights)` constructor removed
: 使用不带 `skipKeywordHighlights` 参数的构造函数

### Kotlin 插件 2025.1 {id="kotlin-plugin-20251"}

`org.jetbrains.kotlin.KtFakeSourceElement` class renamed to `org.jetbrains.kotlin.KtFakePsiSourceElement`
: 更新代码使用方式.

`org.jetbrains.kotlin.ir.linkage.IrDeserializer.IrLinkerExtension` class removed
: 该类已从 Kotlin 编译器中移除，不再可用.

`org.jetbrains.kotlin.ir.builders.TranslationPluginContext` class removed
: 该类已从 Kotlin 编译器中移除，不再可用.

`org.jetbrains.kotlin.analysis.decompiler.stub.file.ClsClassFinder.isKotlinInternalCompiledFile$default(ClsClassFinder, VirtualFile, byte[], int, Object)` method removed
: 重新编译代码使用情况.

### 远程开发 2025.1 {id="remote-development-20251"}

`com.jetbrains.rd.ide.model.AddToGroupRuleModel` class removed
: 移除所有用法.

`com.jetbrains.rd.ide.model.ActionConstraintModel` class removed
: 移除所有用法.

### 终端插件 2025.1 {id="terminal-plugin-20251"}

`com.jediterm.terminal.model.TextBufferChangesListener.historyCleared()` abstract method added
: 必须实现.

`com.intellij.terminal.ui.TerminalWidget.connectToSession(TerminalSession session)` abstract method added
: 必须实现.

`com.intellij.terminal.ui.TerminalWidget.getSession()` abstract method added
: 必须实现.

`com.intellij.terminal.ui.TerminalWidget.getTerminalSizeInitializedFuture()` abstract method added
: 必须实现.
