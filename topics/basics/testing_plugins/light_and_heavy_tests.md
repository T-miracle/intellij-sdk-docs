<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 轻量级测试与重量级测试

<link-summary>轻量测试通过复用单个项目进行多个测试，而重型测试则为每个测试创建新项目。</link-summary>

<include from="testing_plugins.md" element-id="testSamples"/>

<include from="tests_and_fixtures.md" element-id="testFrameworkDependencies"/>

插件测试在真实的、而非模拟的 IntelliJ 平台环境中运行，并为大多数应用和项目 [服务](plugin_services.md) 使用真实实现。

加载和初始化项目所有组件和服务以运行测试是一个相对昂贵的操作，因此希望避免为每个测试都执行此操作。
根据加载和执行时间，IntelliJ 平台测试框架将测试区分为 *轻量* 测试和 *重型* 测试：

* *轻量* 测试在可能的情况下会复用前一次测试运行的项目。
* *重型* 测试为每次测试创建一个新的项目。

轻量和重型测试使用不同的基类或测试fixture类，如下所述。

> 由于性能差异，请尽可能编写 *轻量* 测试。
>
{style="note"}

## 轻量测试 {id="light-tests"}

编写轻量测试的标准方式是继承以下其中一个类：

<tabs>
<tab title="默认值">

使用 [`LightPlatformTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/LightPlatformTestCase.java)
或 [`BasePlatformTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/BasePlatformTestCase.java)
用于没有对 Java 功能依赖的测试。

**示例：**
- [`JavaCopyrightTest`](%gh-ic%/java/java-tests/testSrc/com/intellij/java/copyright/JavaCopyrightTest.kt)
- [`HtmlDocumentationTest`](%gh-ic%/xml/tests/src/com/intellij/html/HtmlDocumentationTest.kt)
- [`AcceptWordAsCorrectTest`](%gh-ic%/plugins/grazie/src/test/kotlin/com/intellij/grazie/spellchecker/inspector/AcceptWordAsCorrectTest.java)

</tab>

<tab title="使用 Java PSI 的插件">

> 显式依赖于 `TestFramework.Plugin.Java` 是必需的，参见 [测试框架依赖项](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)。
>
{title="Java 测试框架（2024.2 及更高版本）"}

对于需要 [Java PSI](idea.md#java-plugin) 或相关功能的测试：
- [`LightJavaCodeInsightFixtureTestCase`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase.java) 用于 JUnit 3
- [`LightJavaCodeInsightFixtureTestCase4`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase4.kt) 用于 JUnit 4（2021.1 及以后版本）
- [`LightJavaCodeInsightFixtureTestCase5`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase5.kt) 用于 JUnit 5（2021.1 及以后版本）

**示例：**
- [`PatternValidatorTest`](%gh-ic%/plugins/IntelliLang/tests/test/org/intellij/plugins/intelliLang/pattern/PatternValidatorTest.java)（JUnit 3）
- [`JavaCtrlMouseTest`](%gh-ic%/java/java-tests/testSrc/com/intellij/java/codeInsight/javadoc/JavaCtrlMouseTest.kt)（JUnit 4）
- [`MissingJavadocHighlightingTest`](%gh-ic%/java/java-tests/testSrc/com/intellij/java/codeInsight/daemon/MissingJavadocHighlightingTest.java)（JUnit 5）

> 请参阅 [](testing_faq.md#how-to-test-a-jvm-language) 了解如何设置测试环境以自动获取所需的 _Mock JDK_。

</tab>
</tabs>

### LightProjectDescriptor

在编写轻量级测试时，可以指定测试中使用的项目要求，例如模块类型、配置的 [SDK](sdk.md)、[面相（facets）](facet.md)、[库](library.md) 等。
通过扩展 [`LightProjectDescriptor`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/LightProjectDescriptor.java) 并从 `getProjectDescriptor()` 返回项目描述符（通常存储在 `static final` 字段中）来实现。

在执行每个测试之前，如果测试用例返回的项目描述符与前一个相同，则会复用项目实例；否则会重新创建项目实例（`equals() = false`）。

当 [测试 JVM 语言](testing_faq.md#how-to-test-a-jvm-language) 时，请参阅 [`DefaultLightProjectDescriptor`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/DefaultLightProjectDescriptor.java)。

## 重型测试 {id="heavy-tests"}

编写重型测试的标准方式是扩展 [`HeavyPlatformTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/HeavyPlatformTestCase.java)。

**示例：**
- [`ModuleDeleteProviderTest`](%gh-ic%/java/java-tests/testSrc/com/intellij/openapi/roots/ui/configuration/actions/ModuleDeleteProviderTest.java)
- [`FacetTypeUnloadingTest`](%gh-ic%/java/idea-ui/testSrc/com/intellij/facet/FacetTypeUnloadingTest.kt)
- [`SourceFolderManagerTest`](%gh-ic%/platform/external-system-impl/testSrc/com/intellij/openapi/externalSystem/service/project/manage/SourceFolderManagerTest.kt)

### 设置多模块项目 {id="setting-up-a-multi-module-project"}

如果测试需要多模块项目，则必须使用重型测试。
以下代码片段展示了多模块 Java 项目结构的设置：

```java
TestFixtureBuilder<IdeaProjectTestFixture> projectBuilder =
    IdeaTestFixtureFactory.getFixtureFactory().createFixtureBuilder(getName());

// fixture must be created before adding modules:
myFixture = JavaTestFixtureFactory.getFixtureFactory()
    .createCodeInsightFixture(projectBuilder.getFixture());

// add and configure modules:
JavaModuleFixtureBuilder<?> builder1 =
    projectBuilder.addModule(JavaModuleFixtureBuilder.class);
// optionally, configure the module, e.g.:
// builder1.setLanguageLevel(...);
// builder1.addJdk(...);

JavaModuleFixtureBuilder<?> builder2 =
    projectBuilder.addModule(JavaModuleFixtureBuilder.class);
// configure another module...
```
