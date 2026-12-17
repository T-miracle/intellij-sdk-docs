<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 测试常见问题

<web-summary>
插件测试的常见问题、技巧和问题。
编写自动化测试、避免不稳定测试、调试以及处理常见场景。
</web-summary>

<link-summary>插件测试的常见问题和问题。</link-summary>

本页列出了若干常见问题/问题及对插件测试有用的技巧。

<include from="testing_plugins.md" element-id="testSamples"/>

## 有用类 {id="useful-classes"}

- [`UsefulTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/UsefulTestCase.java)
- [`PlatformTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java)
- [`CodeInsightTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestUtil.java)
- [`EditorTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/EditorTestUtil.java)
- [`PsiTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PsiTestUtil.java)
- [`VfsTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/VfsTestUtil.java)
- [`IoTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/openapi/util/io/IoTestUtil.java)
- [`IndexingTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/IndexingTestUtil.kt)
- [`LeakHunter`](%gh-ic%/platform/testFramework/common/src/LeakHunter.java)

### UI

请参阅 [插件 UI 测试示例](integration_tests_ui.md#plugin-ui-test-example) 以了解一个端到端的 UI 集成测试，该测试安装并运行一个插件。

- [`ProjectViewTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/ProjectViewTestUtil.java)
- [`TestLookupElementPresentation`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/TestLookupElementPresentation.java)
- [`IconTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/ui/IconTestUtil.java)
- [`TreeTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/ui/tree/TreeTestUtil.java)
- [`EdtTestUtil`](%gh-ic%/platform/testFramework/common/src/EdtTestUtil.java)

## 问题 {id="issues"}

### 未解析的测试框架依赖项 {id="unresolved-test-framework-dependencies"}
<primary-label ref="2024.2"/>

<include from="tests_and_fixtures.md" element-id="testFrameworkDependencies"/>

### 针对 2021.3+ 版本的“未找到测试”问题 {id="no-tests-found-targeting-20213"}
<primary-label ref="2021.3"/>

请参阅 [说明](api_changes_list_2021.md#20213)。

### 如何避免测试不稳定（flaky tests）？ {id="how-to-avoid-flaky-tests"}

始终在测试类的 `finally {}` 块中调用 `super.tearDown()`，以避免先前运行（失败）测试导致的泄漏和副作用：

<tabs>
<tab title="Java" group-key="java">

```java
protected void tearDown() throws Exception {
  try {
    // test specific tear-down calls
  } catch (Exception e) {
    addSuppressedException(e);
  } finally {
    super.tearDown();
  }
}
```
</tab>

<tab title="Kotlin" group-key="kotlin">

```kotlin
override fun tearDown() {
  try {
    // test specific tear-down calls
  } catch (e: Throwable) {
    addSuppressedException(e)
  } finally {
    super.tearDown()
  }
}
```
</tab>
</tabs>

避免对操作系统特定的假设（例如文件系统大小写敏感性，硬编码分隔符而非 `java.io.File.separator`，默认编码，行结束符）。

使用 _有序_ 集合或 [`UsefulTestCase.assertUnorderedCollection()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/UsefulTestCase.java)。

代码延迟执行（例如通过 `Application.invokeLater()`）可能在测试执行期间不会运行（并且在生产环境中也可能失败）。
使用 `Application.invokeLater(runnable, myProject.getDisposed())`。

当目标版本为 2024.2 或更高版本时，请参阅 [](#how-to-handle-projectactivity)。

### 如何在使用资源时避免测试失败？ {id="how-to-avoid-test-failure-when-using-resources"}

在某些情况下，新增或修改的文件（例如 插件提供的 XML DTD）不会在 [虚拟文件系统](virtual_file_system.md) 中刷新。
在这种情况下，请删除 <path>test-system/caches</path> 文件夹中的 [安全沙箱目录](ide_development_instance.md#the-development-instance-sandbox-directory) 并重新尝试。

### 如何启用 DEBUG/TRACE 日志记录？ {id="how-to-enable-debugtrace-logging"}

提供 JVM 系统属性 `idea.log.debug.categories` 或 `idea.log.trace.categories` 来指定日志记录类别名称。
可以使用逗号分隔的值列表设置多个类别。

**示例** 将 DEBUG 级别设置为类别 `com.my.plugin.ui` 和 `com.my.plugin.backend`：

<tabs group="gradle">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  test {
    systemProperty("idea.log.debug.categories", "com.my.plugin.ui,com.my.plugin.backend")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
test {
  systemProperty("idea.log.debug.categories", "com.my.plugin.ui,com.my.plugin.backend")
}
```

</tab>
</tabs>

### 如何为失败的测试生成独立的日志？ {id="how-to-get-separate-logs-for-failing-tests"}
<primary-label ref="2021.3"/>

设置系统属性 `idea.split.test.logs` 为 `true`，以在 <path>splitTestLogs</path> 子目录中为失败的测试生成独立的日志文件（WARN/ERROR 级别消息）。

## 技巧 {id="techniques"}

### 如何在生产代码中标记仅用于测试的元素？ {id="how-to-mark-test-only-elements-in-production-code"}

使用 [`@TestOnly`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/TestOnly.java) 注解，其使用情况将通过检查 <control>JVM languages | Test-only usage in production code</control> 高亮显示。

用于标记其可见性高于测试使用所需成员，请使用 [`@VisibleForTesting`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/VisibleForTesting.java)

### 如何为目录中的所有文件运行测试？ {id="how-to-run-tests-for-all-files-in-a-directory"}

请使用 [`FileBasedTestCaseHelper`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/FileBasedTestCaseHelper.java)，有关详细说明请参阅其 Javadoc。

### 如何在每个测试基础上修改设置？ {id="how-to-modify-setup-on-a-per-test-basis"}

请使用 `UsefulTestCase.getTestName()` 或创建一个可通过 `UsefulTestCase.annotatedWith()` 检查的自定义注解。

### 如何运行性能测试？ {id="how-to-run-a-performance-test"}

使用 [`PlatformTestUtil.startPerformanceTest()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java) 来断言机器调整的指标。

### 如何分发待处理的 UI 事件？ {id="how-to-dispatch-pending-ui-events"}

使用 [`PlatformTestUtil.dispatchAllInvocationEventsInIdeEventQueue()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PlatformTestUtil.java)。

### 如何禁用 stderr 日志记录？ {id="how-to-disable-stderr-logging"}

使用 [`DefaultLogger.disableStderrDumping()`](%gh-ic%/platform/util/src/com/intellij/openapi/diagnostic/DefaultLogger.java) 并传递 `getTestRootDisposable()`。

### 如何临时注册资源（DTD、XSD）？ {id="how-to-register-a-resource-dtd-xsd-temporarily"}


使用 [`ExternalResourceManagerExBase.registerResourceTemporarily()`](%gh-ic%/xml/xml-psi-impl/src/com/intellij/javaee/ExternalResourceManagerExBase.kt) 并传递 `getTestRootDisposable()`。

### 如何在测试中替换组件/服务？ {id="how-to-replace-a-componentservice-in-tests"}

通过在 [服务声明](plugin_services.md#declaring-a-service) 中提供专用的测试实现使用 `testServiceImplementation`，或使用 [`ServiceContainerUtil`](%gh-ic%/platform/testFramework/common/src/ServiceContainerUtil.kt)。

### 如何在测试中替换扩展点？ {id="how-to-replace-extension-points-in-tests"}

使用 [`ExtensionTestUtil`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/ExtensionTestUtil.kt)。

### 如何等待指定的时间量？ {id="how-to-wait-for-a-specified-amount-of-time"}

如果可能，请使用 [](#how-to-wait-for-condition-with-timeout) 方法。
否则，请调用 `com.intellij.util.TimeoutUtil.sleep()`。

### 如何在超时条件下等待条件？ {id="how-to-wait-for-condition-with-timeout"}

使用 [`WaitFor`](%gh-ic%/platform/util/src/com/intellij/util/WaitFor.java)。

### 如何测试 JVM 语言？ {id="how-to-test-a-jvm-language"}
<primary-label ref="IntelliJIDEA"/>

支持 JVM 语言的插件可能需要在测试项目中配置 JDK 和语言标准库，以便在测试期间正确解析如 `java.lang.String` 这样的类。
继承 [`LightJavaCodeInsightFixtureTestCase`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase.java) 的测试使用了 [Java 插件](%gh-ic%/java) 源中的其中一个模拟 JDK（注意 <path>mockJDK-\$JAVA_VERSION\$</path> 目录）。
这些 JAR 文件不在插件项目依赖中，因此必须将 IntelliJ 平台源码检出到运行测试的机器上，并将源码位置提供给测试框架。
通过在 `test` 任务配置中设置 `idea.home.path` 系统属性为检出源码的绝对路径来实现：

<tabs group="gradle">
<tab title="Kotlin" group-key="kotlin">

```kotlin
test {
  systemProperty("idea.home.path", "/path/to/intellij-community-sources")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
test {
  systemProperty "idea.home.path", "/path/to/intellij-community-sources"
}
```

</tab>
</tabs>


测试框架默认使用的 JDK 版本取决于目标平台版本，且为最新支持版本。
更简单地将 JDK 版本更改为自定义版本的方法是通过重写 `LightJavaCodeInsightFixtureTestCase.getProjectDescriptor()` 并使用 `LightJavaCodeInsightFixtureTestCase` 中定义的一个预设项目描述符。
如果项目描述符需要更多自定义配置，其 `getSdk()` 方法可以调用 [`IdeaTestUtil.getMockJdk*()`](%gh-ic%/java/testFramework/shared/src/com/intellij/testFramework/IdeaTestUtil.java) 方法中的某一个。

有时在测试 JVM 语言时，需要向测试项目中添加标准库或其他库。
如果所需的库在 Maven 仓库中可用，使用 [`MavenDependencyUtil`](%gh-ic%/java/testFramework/shared/src/com/intellij/testFramework/fixtures/MavenDependencyUtil.java)，e.g：

```java
MavenDependencyUtil.addFromMaven(model,
    "org.jetbrains.kotlin:kotlin-stdlib:1.6.10");
```

对于 [轻量级测试](light_and_heavy_tests.md)，使用便捷方法 [`DefaultLightProjectDescriptor.withRepositoryLibrary()`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/DefaultLightProjectDescriptor.java)
并使用 [`JavaModuleFixtureBuilder.addMavenLibrary()`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/builders/JavaModuleFixtureBuilder.java) 来处理 [重量级测试](light_and_heavy_tests.md)。

如果所需的库是未发布的 JAR 文件，使用 [`PsiTestUtil.addLibrary()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/PsiTestUtil.java) 或 `addProjectLibrary()` 方法以及 JAR 文件路径 例如：

```java
PsiTestUtil.addLibrary(model,
    "internal-library", getTestDataPath(), "internal-library-2.0.jar");
```

### 如何处理 `ProjectActivity`？ {id="how-to-handle-projectactivity"}
<primary-label ref="2024.2"/>

[`ProjectActivity`](%gh-ic%/platform/core-api/src/com/intellij/openapi/startup/StartupActivity.kt) 在测试中打开项目时不再被等待。
如果测试依赖于 `ProjectActivity`（例如自动项目重新导入）中执行的某个任务，请实现一个专用的 [事件/监听器](messaging_infrastructure.md) 并显式等待它。
作为临时方案，使用 [`StartupActivityTestUtil.waitForProjectActivitiesToComplete()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/StartupActivityTestUtil.kt)。

### 如何处理索引？ {id="how-to-handle-indexing"}
<primary-label ref="2024.2"/>

索引现在在后台线程中异步运行。
使用 [`IndexingTestUtil.waitUntilIndexesAreReady()/suspendUntilIndexesAreReady()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/IndexingTestUtil.kt)
等待索引完全填充。

<include from="snippets.topic" element-id="missingContent"/>
