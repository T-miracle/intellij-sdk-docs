<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# IntelliJ 平台和插件 API 2020.* 中的不兼容变更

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

<link-summary>2020.* 版本中已知的不兼容 API 变更列表</link-summary>

<include from="snippets.topic" element-id="apiChangesHeader"/>

<include from="snippets.topic" element-id="apiChangesJavaVersion"/>

## 2020.3

### IntelliJ 平台 2020.3 {id="intellij-platform-20203"}

`com.intellij.openapi.application.NonBlockingReadAction.finishOnUiThread` method parameter type changed from ``Consumer<T>`` to ``Consumer<? super T>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.openapi.diagnostic.ErrorReportSubmitter.submit` method parameter type changed from ``Consumer<SubmittedReportInfo>`` to ``Consumer<? super SubmittedReportInfo>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.execution.ui.ConsoleView.attachToProcess` method `ProcessHandler` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.util.indexing.FileContentImpl(VirtualFile, byte[])` constructor removed
: `FileContentImpl` 的构造函数已被工厂方法替代，请使用 `FileContentImpl#createByContent(VirtualFile, byte[])`.

`com.intellij.spellchecker.quickfixes.ChangeTo(String)` constructor removed
: 已被 `ChangeTo(String, PsiElement, TextRange)` 替代.

`com.intellij.spellchecker.tokenizer.SpellcheckingStrategy.getDefaultRegularFixes(boolean, String, PsiElement)` method removed
: 已被 `SpellcheckingStrategy.getDefaultRegularFixes(boolean, String, PsiElement, TextRange)` 替代.

`com.intellij.psi.stubs.IStubElementType.createStub` method parameter type changed from `StubElement` to ``StubElement<?>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.execution.application.ApplicationConfiguration.isSwingInspectorEnabled()` method removed
: Swing Inspector 功能已从产品中移除.

`com.intellij.execution.application.ApplicationConfiguration.setSwingInspectorEnabled(boolean)` method removed
: Swing Inspector 功能已从产品中移除.

`show.swing.inspector` property removed from resource bundle `messages.ExecutionBundle`
: Swing Inspector 功能已从产品中移除.

`show.swing.inspector.disabled` property removed from resource bundle `messages.ExecutionBundle`
: Swing Inspector 功能已从产品中移除.

### Java 插件 2020.3 {id="java-plugin-20203"}

The PSI structure of multi-dimensional arrays in Java source files changed (see `com.intellij.psi.PsiTypeElement`)
: 现在子节点被展平：所有维度的括号均作为 `PsiTypeElement` 的直接子节点，表示多维数组.
  此变更不会破坏源代码或二进制兼容性，但可能在遍历 Java 源文件树的代码中产生行为变化。

The `com.intellij.psi.PsiAnnotation.getOwner` method now returns `PsiType` instead of `PsiTypeElement` for type annotations in Java source files
: 该变更支持判断类型注解是附加在内部类上，还是附加在多维数组的特定维度上.
该变更不破坏源码或二进制兼容性，但可能对调用方产生行为上的变化。

### PhpStorm 和 PHP 插件 2020.3 {id="phpstorm-and-php-plugin-20203"}

Added PHP 8 support
: 请参阅 [PhpStorm 2020.3 中的不兼容变更](php_open_api_breaking_changes_203.md).

### Python 插件 2020.3 {id="python-plugin-20203"}

All parameters in `com.jetbrains.python.psi.PyElementVisitor` marked `@NotNull`
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.jetbrains.python.parsing.ParsingContext(SyntaxTreeBuilder, LanguageLevel, StatementParsing.FUTURE)` method parameter `StatementParsing.FUTURE` removed
: 它在解析中已不再使用.

`com.jetbrains.python.parsing.StatementParsing(ParsingContext, StatementParsing.FUTURE)` method parameter `StatementParsing.FUTURE` removed
: 它在解析中已不再使用.

`com.jetbrains.python.parsing.StatementParsing.FUTURE` class removed
: 请使用 `com.jetbrains.python.psi.FutureFeature` 代替.

`com.jetbrains.python.sdk.PythonSdkUpdater.updateOrShowError(Sdk, SdkModificator, Project, Component)` method parameter `SdkModificator` removed
: 该处理不够严谨，只需传递可编辑的 SDK 即可.

`python.sdk.interpreter.field.is.empty` property removed from resource bundle `messages.PyBundle`
: 请使用 `python.sdk.field.is.empty` 来自 `messages.PySdkBundle` 代替.

`base.interpreter` property removed from resource bundle `messages.PyBundle`
: 请使用 `python.venv.base.label` 来自 `messages.PySdkBundle` 代替.

`interpreter` property removed from resource bundle `messages.PyBundle`
: 请使用 `python.interpreter.label` 来自 `messages.PySdkBundle` 代替.

`com.jetbrains.python.psi.LanguageLevel.hasWithStatement()` method removed
: 它对所有支持的 Python 版本都是 `true`.

### CLion/AppCode 2020.3

Required changes in project setup
: 针对 2020.3 版本，请参阅 [迁移指南](https://blog.jetbrains.com/clion/2020/12/migration-guide-for-plugins-2020-3/).

## 2020.2

### IntelliJ 平台 2020.2 {id="intellij-platform-20202"}

Support for JavaFX deprecated
: 插件应迁移到 [JCEF](embedded_browser_jcef.md).
  或者，显式添加对 [插件的 JavaFX 运行时](https://plugins.jetbrains.com/plugin/14250-javafx-runtime-for-plugins) 的依赖。

`com.intellij.psi.util.PsiTreeUtil.processElements(element, processor)` method parameter type changed from `PsiElementProcessor` to `PsiElementProcessor<PsiElement>`
: 这可能会破坏与传递更具体处理器的客户端的源兼容性.
  在之前，传递更具体的处理器是非法的，因为 `processElements` 会将每个子项 `PsiElement` 传递给处理器，无论其类型如何。
  然而，这在一些编写不佳的客户端中是有效的，例如`PsiElementProcessor.CollectFilteredElements` 和 `PsiElementProcessor.FindFilteredElement`（现在均已弃用）。
  为简化迁移，引入了一个新的三参数 `processElements(element, elementClass, processor)`，可按元素类进行过滤。
  在大多数情况下，最简单的迁移方式是将所需的元素类作为第二个参数添加。
  但建议使用 `SyntaxTraverser`API，它更丰富且更灵活。

`com.maddyhome.idea.copyright.util.FileTypeUtil.getFileTypeByName(String)` method removed
: 这是一个内部工具方法，不建议在插件中使用.
  请使用 `FileTypeManager.getInstance().findFileTypeByName()` 代替。

`javassist` package removed
: [Javassist](https://github.com/jboss-javassist/javassist) 库已被移除，请将其与插件捆绑使用.

`com.intellij.compiler.backwardRefs.LanguageCompilerRefAdapter.INSTANCES` field removed
: 该字段在插件卸载时会泄漏插件扩展的实例.
  请直接使用 `com.intellij.compiler.backwardRefs.LanguageCompilerRefAdapter#EP_NAME.getExtensionList()`。

`groovy.util.AntBuilder` class removed
: 需要添加 `org.codehaus.groovy:groovy-ant` 依赖.

`groovy.util.GroovyTestCase` class removed
: 需要添加 `org.codehaus.groovy:groovy-test` 依赖.

`groovy.util.GroovyTestSuite` class removed
: 需要添加 `org.codehaus.groovy:groovy-test` 依赖.

`groovy.json.internal` package removed
: 请使用来自 `org.apache.groovy.json.internal` 包中的类.

`com.intellij.openapi.externalSystem.service.execution.TaskCompletionProvider(Project, ProjectSystemId, TextAccessor, Options)` constructor parameter type changed from `groovyjarjarcommonscli.Options` to `org.apache.commons.cli.Options`
: 相关继承类需要相应更新.

`org.jetbrains.plugins.gradle.service.execution.cmd.GradleCommandLineOptionsProvider.getSupportedOptions()` method return type changed from `groovyjarjarcommonscli.Options` to `org.apache.commons.cli.Options`
: 相关调用位置需要相应更新.

`com.intellij.openapi.editor.markup.MarkupModel.addLineHighlighter(TextAttributesKey, int, int)` abstract method added
: 请改用 `MarkupModel.addLineHighlighter(int, int, TextAttributes)`.

`com.intellij.openapi.editor.markup.MarkupModel.addRangeHighlighter(TextAttributesKey, int, int, int, HighlighterTargetArea)` abstract method added
: 请改用 `MarkupModel.addRangeHighlighter(int, int, int, TextAttributes, HighlighterTargetArea)`.

`com.intellij.codeInsight.daemon.LineMarkerProvider.getLineMarkerInfo` method return type changed from ``LineMarkerInfo`` to ``LineMarkerInfo<?>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInsight.daemon.LineMarkerProvider.collectSlowLineMarkers` method parameter type changed from ``List<PsiElement>`` to ``List<? extends PsiElement>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInsight.daemon.LineMarkerProvider.collectSlowLineMarkers` method parameter type changed from ``List<PsiElement>`` to ``Collection<? super LineMarkerInfo<?>>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.util.indexing.FileBasedIndex.FileTypeSpecificInputFilter.registerFileTypesUsedForIndexing` method parameter type changed from ``Consumer<FileType>`` to ``Consumer<? super FileType>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.impl.include.FileIncludeProvider.registerFileTypesUsedForIndexing` method parameter type changed from ``Consumer<FileType>`` to ``Consumer<? super FileType>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInsight.highlighting.HighlightUsagesHandlerBase.selectTargets` method parameter type changed from ``List<T>`` to ``List<? extends T>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInsight.highlighting.HighlightUsagesHandlerBase.selectTargets` method parameter type changed from ``Consumer<List<? extends T>>`` to ``Consumer<? super List<? extends T>>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInsight.highlighting.HighlightUsagesHandlerBase.computeUsages` method parameter type changed from ``List<T>`` to ``List<? extends T>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.pom.java.LanguageLevel.JDK_13_PREVIEW` field removed
: 请移除支持 Java 13 语言级别特性的插件代码.
IntelliJ IDEA 支持最新 Java 版本的预览特性以及一个即将发布的版本（如果可用）。

#### VCS

`com.intellij.diff.util.DiffUserDataKeysEx.REVISION_INFO` field removed
: 请使用 `com.intellij.diff.DiffVcsDataKeys.REVISION_INFO` 代替.

`com.intellij.codeInsight.actions.FormatChangedTextUtil.getChangedElements(Project, Change[], Function)` method removed
: 请使用 `com.intellij.codeInsight.actions.VcsFacadeImpl.getVcsInstance().getChangedElements(...)` 代替.

### GitHub 插件 2020.2 {id="github-plugin-20202"}

`org.jetbrains.plugins.github.util.LazyCancellableBackgroundProcessValue(ProgressManager)` constructor removed
: 为更精确地控制任务调度所需.
  请使用 `org.jetbrains.plugins.github.util.LazyCancellableBackgroundProcessValue.Companion#create(ProgressManager, (ProgressIndicator) -> T)` 而非继承子类。

`org.jetbrains.plugins.github.util.LazyCancellableBackgroundProcessValue.compute(ProgressIndicator)` method return type changed from `T` to `CompletableFuture<T>`
: 为更精确地控制任务调度所需.
  请使用 `org.jetbrains.plugins.github.util.LazyCancellableBackgroundProcessValue.Companion#create(ProgressManager, (ProgressIndicator) -> T)` 而非继承子类。

`org.jetbrains.plugins.github.pullrequest.ui.GHCompletableFutureLoadingModel()` constructor removed
: 模型已变为可释放对象，现在构造函数中必须传递父级可释放对象.

`org.jetbrains.plugins.github.util.GithubGitHelper.getPossibleRemoteUrlCoordinates()` method removed
: 请使用 `org.jetbrains.plugins.github.util.GHProjectRepositoriesManager.getKnownRepositories()` 代替.

### Groovy 插件 2020.2 {id="groovy-plugin-20202"}

`org.jetbrains.plugins.groovy.formatter.AlignmentProvider.addPair` method parameter type changed from `Boolean` to `boolean`
: 请调整或重新编译代码.

### Java EE 插件 2020.2 {id="java-ee-plugins-20202"}

Java EE plugins split
: 插件 `com.intellij.javaee` _Java EE: EJB, JPA, Servlets_ 已拆分为：
- `com.inteellij.javaee` _Java EE 平台_ - 主插件，其他 JavaEE/Jakarta 插件依赖于此
- `com.intellij.javaee.app.servers.integration` _Java EE: 应用服务器集成_
- `com.intellij.javaee.ejb` _Java EE: 企业 Java Bean (EJB)_
- `com.intellij.javaee.jpa` _Java EE: JPA_
- `com.intellij.javaee.web` _Java EE: Web/Servlets_

### JavaScript 插件 2020.2 {id="javascript-plugin-20202"}

`com.intellij.lang.javascript.linter.jslint` package removed
: JSLint 功能已从内置中移除，并移至独立插件.
  [问题](https://youtrack.jetbrains.com/issue/WEB-44511)

### PhpStorm 与 PHP 插件 2020.2 {id="phpstorm-and-php-plugin-20202"}

Added Union Types Support
: 请参阅 [PhpStorm 2020.2 中的不兼容变更](php_open_api_breaking_changes_202.md).

### Kotlin 插件 1.4 {id="kotlin-plugin-14"}

`org.jetbrains.kotlin.idea.core.formatter.KotlinCodeStyleSettings.PACKAGES_TO_USE_STAR_IMPORTS` field type changed from `PackageEntryTable` to `KotlinPackageEntryTable`
: 此变更是为了实现 Kotlin 的导入布局顺序.
  `KotlinPackageEntryTable` 可以与 `PackageEntryTable` 以相同方式使用。

### Python 插件 2020.2 {id="python-plugin-20202"}

`com.jetbrains.python.PythonDialectsTokenSetProvider.INSTANCE` field removed
: `PythonDialectsTokenSetProvider` 已成为应用服务，请改用 `PythonDialectsTokenSetProvider.getInstance()`.

`com.jetbrains.python.psi.PyUtil.getLanguageLevelForVirtualFile(Project, VirtualFile)` method removed
: 请使用 `PythonLanguageLevelPusher.getLanguageLevelForVirtualFile(Project, VirtualFile)` 代替.

## 2020.1

### IntelliJ 平台 2020.1 {id="intellij-platform-20201"}

`com.intellij.compiler.ant` package removed
: “生成 Ant 构建”功能已从 IDE 中移除.
  删除扩展此类的代码，或改用对 `generate-ant` 插件的依赖。

`org.jetbrains.jps.incremental.ModuleLevelBuilder.getCompilableFileExtensions` marked abstract
: 在 `ModuleLevelBuilder` 的实现中进行实现.

`com.intellij.codeInsight.TargetElementUtilBase` class removed
: 请使用 `com.intellij.codeInsight.TargetElementUtil` 代替.

`com.intellij.psi.stubs.PrebuiltStubsProviderBase` class now extends `com.intellij.index.PrebuiltIndexProvider` and inherits its abstract method `getIndexRoot()`
: 请使用 `com.intellij.psi.stubs.PlatformPrebuiltStubsProviderBase` 代替.

`com.intellij.psi.PsiElementVisitor.visitElement` method `PsiElement` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitFile` method `PsiFile` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitBinaryFile` method `PsiBinaryFile` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitPlainTextFile` method `PsiPlainTextFile` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitErrorElement` method `PsiErrorElement` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitPlainText` method `PsiPlainText` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitDirectory` method `PsiDirectory` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitComment` method `PsiComment` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitWhiteSpace` method `PsiWhiteSpace` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.psi.PsiElementVisitor.visitOuterLanguageElement` method `OuterLanguageElement` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.codeInspection.unused.ImplicitPropertyUsageProvider.isUsed` method `Property` parameter marked `@NotNull`
: 如果继承类将参数类型声明为可空，这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.lang.ReadOnlyASTNode` class removed
: 使用基于 `com.intellij.testFramework.ReadOnlyLightVirtualFile` 的 PSI.

Java code migrated to use `TYPE_USE` nullability annotations
: 在极少数情况下，现有的 Kotlin 代码可能由于 Kotlin 编译器中的某些问题而变得无法编译：如果一个方法被使用或重写，且该方法是用 Java 编写的，并返回一个被标注为 `@Nullable` 或 `@NotNull` 的数组.

`com.intellij.navigation.ChooseByNameContributorEx.processNames` method parameter type changed from `Processor<String>` to ``Processor<? extends String>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

`com.intellij.navigation.ChooseByNameContributorEx.processElementsWithName` method parameter type changed from `Processor<NavigationItem>` to ``Processor<? extends NavigationItem>``
: 这可能会破坏使用 Kotlin 编写的继承类的源代码兼容性.

Images module functionality (package `org.intellij.images.*`) extracted to plugin
: 通过 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 元素显式声明依赖 [必须声明](plugin_dependencies.md)：
  * 在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中添加 `<depends>com.intellij.platform.images</depends>`
  * 添加到 <path>build.gradle</path>：

    ```groovy
    intellij {
      plugins = ['platform-images']
    }
    ```
  * 如果插件通过 `com.intellij.platform.images` 依赖其他插件（例如 CSS），请确保使用 `gradle-intellij-plugin` 0.4.19 或更高版本

### Python 插件 2020.1 {id="python-plugin-20201"}

`com.jetbrains.python.psi.PyCallExpression.PyMarkedCallee` class removed
: 请使用 `com.jetbrains.python.psi.types.PyCallableType` 代替.

`com.jetbrains.python.psi.PyCallExpression.multiResolveCallee` method return type changed from `List<PyMarkedCallee>` to `List<PyCallableType>`
: 使用 `com.jetbrains.python.psi.types.PyCallableType` 代替 `com.jetbrains.python.psi.PyCallExpression.PyMarkedCallee`.
