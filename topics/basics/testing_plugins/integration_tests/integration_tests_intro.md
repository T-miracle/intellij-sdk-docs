<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 集成测试简介

<primary-label ref="2024.2"/>

<link-summary>演示如何创建第一个集成测试。</link-summary>

> 本页面是 [](integration_tests.md) 教程的一部分。

## 添加依赖项 {id="adding-dependencies"}

集成测试框架由两个主要组件构成：

* **启动器**：负责 IDE 配置、测试项目设置、IDE 启动以及输出收集。
* **驱动器**：提供额外功能，例如 UI 交互和对 IDE API 的 JMX 调用。

使用 JUnit Jupiter 在 JUnit 平台编写 UI 测试。启动器使用 JUnit 5 扩展和专用监听器，这些在 JUnit 4 中不可用。

示例使用当前 IntelliJ Platform Gradle Plugin；请检查其 [要求](tools_intellij_platform_gradle_plugin.md#requirements) 以获取支持的 Gradle 和目标 IDE 版本。
保持 [基于目标的工具链语言版本自动配置](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md#foojay-toolchains-plugin)；用于运行 Gradle 的 JVM 是单独配置的。

自 `2.20.0` 以来，IntelliJ Platform Gradle Plugin 提供了 `testUi` 任务及其 `src/testUi` 源集，并自动配置了 Starter、Driver 和 JUnit Platform 依赖项。
将目标 IDE 依赖项添加到 <path>build.gradle.kts</path> 中，并运行 `./gradlew testUi`：

```kotlin
import org.jetbrains.intellij.platform.gradle.*

plugins {
  //...
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}

repositories {
  //...
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("2026.2.5")
  }
}
```

内置任务提供测试框架依赖项，并将 Starter 指向由 `buildPlugin` 生成的插件分发包。
它未与 `test`、`check` 或 `build` 关联，因此需显式调用 `testUi`。
如果 Starter 依赖图中包含 JUnit Vintage，请将 JUnit 4 API 添加到 UI 测试运行时；测试仍可使用 JUnit Jupiter：

```kotlin
dependencies {
  testUiRuntimeOnly("junit:junit:4.13.2")
}
```

对于独立的 UI 测试套件，向 `intellijPlatformTesting.testIdeUi` 注册另一个任务；名为 `extraUi` 的任务使用 `src/extraUi`，而非 `src/testUi`：

```kotlin
val extraUi by intellijPlatformTesting.testIdeUi.registering
```

> 注意：Driver 和 UI 组件处于实验阶段，其 API 可能发生变化。
>
{style="note"}

## 创建第一个集成测试 {id="creating-the-first-integration-test"}

配置完成之后，是时候编写第一个集成测试了，该测试将：

* 启动已安装插件的 IDE。
* 等待所有后台进程完成。
* 执行关闭操作。

在 `src/testUi/kotlin` 中创建一个新的 Kotlin 文件，并输入以下代码：

```kotlin
import com.intellij.driver.sdk.waitForIndicators
import com.intellij.ide.starter.driver.engine.runIdeWithDriver
import com.intellij.ide.starter.models.IdeInfo
import com.intellij.ide.starter.models.TestCase
import com.intellij.ide.starter.plugins.PluginConfigurator
import com.intellij.ide.starter.project.NoProject
import com.intellij.ide.starter.runner.Starter
import com.intellij.tools.ide.starter.product.idea.ultimate.IdeaUltimate
import org.junit.jupiter.api.Test
import java.nio.file.Path
import kotlin.time.Duration.Companion.minutes

class PluginTest {
  @Test
  fun simpleTestWithoutProject() {
    Starter.newContext(
      testName = "testExample",
      TestCase(IdeInfo.IdeaUltimate, projectInfo = NoProject)
        .withVersion(checkNotNull(System.getProperty("ide.test.version")))
    ).apply {
      val pathToPlugin = checkNotNull(System.getProperty("path.to.build.plugin"))
      PluginConfigurator(this).installPluginFromPath(Path.of(pathToPlugin))
    }.runIdeWithDriver().useDriverAndCloseIde {
      waitForIndicators(5.minutes)
    }
  }
}
```

测试的每个部分如下所述：

### 1. 上下文创建 {id="1-context-creation"}

<tabs>

<tab title="262+">

```kotlin
Starter.newContext(
  testName = "testExample",
  TestCase(IdeInfo.IdeaUltimate, projectInfo = NoProject))
```

</tab>

<tab title="262 之前">

```kotlin
import com.intellij.ide.starter.ide.IdeProductProvider

Starter.newContext(
  testName = "testExample",
  TestCase(IdeProductProvider.IU, projectInfo = NoProject))
```

</tab>

</tabs>

> 自版本 262 起，推荐的方式是表明 IDE 已从 `IdeProductProvider.IU` 变更为 `IdeInfo.IdeaUltimate`。
>
{style="note"}

Context 对象存储 IDE 运行时配置：

* IDE 类型（例如、IntelliJ IDEA、PhpStorm、GoLand）。
* 项目配置（本例中使用 `NoProject`）。
* 自定义 VM 选项、路径和 SDK 设置。

`testUi` 任务将 `ide.test.version` 设置为目标 IDE 版本，除非你自己设置了该属性。
启动器不会自动读取该属性；请将其传递给 `withVersion()` 以选择其启动的 IDE 版本：

<tabs>

<tab title="262+">

```kotlin
TestCase(IdeInfo.IdeaUltimate, projectInfo = NoProject)
  .withVersion(checkNotNull(System.getProperty("ide.test.version")))
```

</tab>

<tab title="262 之前">

```kotlin
import com.intellij.ide.starter.ide.IdeProductProvider

TestCase(IdeProductProvider.IU, projectInfo = NoProject).withVersion("2024.3")
```

</tab>

</tabs>

`testName` 参数定义了测试构件的文件夹名称，当在单个测试中运行多个 IDE 实例时非常有用。
测试用例在没有项目的情况下启动 IDE，因此会显示欢迎屏幕。

### 2. 插件安装（可选） {id="2-plugin-installation-optional"}

```kotlin
.apply {
  val pathToPlugin = checkNotNull(System.getProperty("path.to.build.plugin"))
  PluginConfigurator(this).installPluginFromPath(java.nio.file.Path.of(pathToPlugin))
}
```

内置的 `testUi` 任务将 `path.to.build.plugin` 设置为由 `buildPlugin` 生成的插件分发归档文件。
`installPluginFromPath(Path)` 将该归档文件解压到测试 IDE 中；仅在你已有解压后的插件目录时才使用 `installPluginFromDir(Path)`。

> [`PluginConfigurator`](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/plugins/PluginConfigurator.kt) 可以从本地路径或 Marketplace 安装插件。
>
{style="note"}

### 3. IDE 生命周期管理 {id="3-ide-life-cycle-management"}

```kotlin
.runIdeWithDriver().useDriverAndCloseIde {
}
```

这两种方法：

* 启动 IDE 实例（`runIdeWithDriver`）。
* 关闭 IDE（`useDriverAndCloseIde`）。

空的 lambda 用于 IDE 交互（`useDriverAndCloseIde`）。

> 当首次运行测试时，可能需要比预期更长的时间，因为它需要下载 IDE。
> 后续运行将更快，使用已缓存的 IDE 版本。
>
{style="note"}

## 理解测试架构 {id="understanding-the-test-architecture"}

测试现在可以运行，并且应该通过。

集成测试在两个独立进程中运行：

* 测试进程：
    * 执行测试代码，并向 IDE 发送命令。
    * 管理 IDE 的生命周期。
    * 控制测试流程和断言。
* IDE 进程：
    * 接收并执行来自测试进程的命令。

这种双进程架构解释了集成测试的几个关键方面：

* 为什么调试需要特殊考虑。
* 测试进程与 IDE 进程之间需要通信协议。
* 为什么需要一个内置插件分发包。
* 某些测试特定异常的来源。

## 调试测试 {id="debugging-the-test"}

> 为了从控制台自动附加调试器到测试 IDE 实例，请启用 `debugger.auto.attach.from.console` 注册表键（打开 <ui-path>Help | Find Action</ui-path> 并搜索 <control>Registry</control>）。
>
{style="tip"}

由于 IDE 作为一个独立进程运行，测试无法直接调试。
要调试测试，必须将调试器附加到正在运行的 IDE 进程。

通用调试工作流程：

1. 以调试模式运行测试。
2. 在 <control>Console</control> 标签页中，点击 <control>Debug</control> 工具窗口中 IDE 启动后出现的 <control>Attach debugger</control> 链接。

## 修改 VM 选项 {id="modifying-vm-options"}

被测试 IDE 的 VM 选项（如堆大小或系统属性）可以从测试中在两个层级进行调整：

* `IDETestContext.applyVMOptionsPatch()` 将其应用于整个上下文，因此它们会在该上下文的每次运行中被复用。
* `IDERunContext.addVMOptionsPatch()` 仅将其应用于当前运行。

修补块暴露了一个 `VMOptions` 接收器，并提供了诸如 `withXmx()` 和 `addSystemProperty()` 之类的辅助方法：

```kotlin
context.applyVMOptionsPatch {
  withXmx(2048)
  addSystemProperty("idea.trust.all.projects", true)
  addSystemProperty("ide.show.tips.on.startup.default.value", false)
}
```

* `idea.trust.all.projects` 自动信任已打开的项目，因此信任确认对话框不会阻塞测试。
* `ide.show.tips.on.startup.default.value` 在启动时禁用 <control>Tips of the Day</control> 对话框，因此不会干扰UI交互。

## 在测试中打开项目 {id="opening-projects-in-tests"}

虽然使用空项目启动IDE很有用，但通常需要使用实际项目来验证真实场景。
可以修改测试以打开一个项目。

框架支持多种方式指定测试项目：

* [GitHub 项目](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/project/GitHubProject.kt):
  ```kotlin
  GitHubProject.fromGithub(
      branchName = "master",
      "JetBrains/ij-perf-report-aggregator"
  )
  ```
* [远程存档](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/project/RemoteArchiveProjectInfo.kt):
  ```kotlin
  RemoteArchiveProjectInfo(
      "https://github.com/example/repo/archive/master.zip"
  )
  ```
* [本地项目](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/project/LocalProjectInfo.kt):
  ```kotlin
  LocalProjectInfo(
      Path("src/test/resources/test-projects/simple-project")
  )
  ```

以下示例展示了如何打开一个 GitHub 项目：

```kotlin
@Test
fun simpleTest() {
  Starter.newContext(
    "testExample",
    TestCase(
      IdeInfo.IdeaUltimate,
      GitHubProject.fromGithub(
        branchName = "master",
        repoRelativeUrl = "JetBrains/ij-perf-report-aggregator"
      )
    ).withVersion(checkNotNull(System.getProperty("ide.test.version")))
  ).apply {
    val pathToPlugin = checkNotNull(System.getProperty("path.to.build.plugin"))
    PluginConfigurator(this).installPluginFromPath(Path.of(pathToPlugin))
  }.runIdeWithDriver().useDriverAndCloseIde {
    waitForIndicators(5.minutes)
  }
}
```

尽管简单，该测试验证了一个关键方面：插件不会干扰 IDE 启动。

> `waitForIndicators` 在 lambda 中确保测试会等待所有指示器消失后才退出 IDE。
>
{style="note"}

## 捕获来自 IDE 的异常 {id="catching-exceptions-from-ide"}

该测试有一个关键限制：它无法检测到 IDE 进程内部发生的异常或卡死情况。
原因和解决方案如下所述。

由于双进程架构：

* IDE 进程中的异常不会自动传播到测试进程。
* 内置插件从 IDE 的 [`MessageBus`](%gh-ic%/platform/extensions/src/com/intellij/util/messages/MessageBus.kt) 中收集异常。
* 这些异常被存储在日志中的错误文件夹内。
* Starter 框架从 IDE 中收集异常，并将其传递给 DI 注册的 [`CIServer`](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/ci/CIServer.kt) 对象中的方法 `reportTestFailure`。

TeamCity 报告默认使用，其他环境则回退到 [`NoCIServer`](%gh-ic%/tools/intellij.tools.ide.starter/src/com/intellij/ide/starter/ci/NoCIServer.kt)。
然而，可以通过使用 Kodein 依赖注入进行自定义。

以下示例展示了如何在 IDE 异常发生时使测试失败：

```kotlin
init {
  di = DI {
    extend(di)
    bindSingleton<CIServer>(overrides = true) {
      object : CIServer by NoCIServer {
        override fun reportTestFailure(
          testName: String,
          message: String,
          details: String,
          linkToLogs: String?
        ) {
          fail { "$testName fails: $message. \n$details" }
        }
      }
    }
  }
}
```

以上代码：

* 用自定义实现覆盖了默认的 `CIServer` 对象。
* 提供了 `reportTestFailure` 方法，在测试运行期间若记录到任何 IDE 异常，则会以详细错误信息失败测试。

此可扩展模式可根据需要应用于定制 Starter 框架的其他方面。

## 完整示例 {id="complete-example"}

以下是构成未来插件测试基础的完整测试实现：

```kotlin
import com.intellij.driver.sdk.waitForIndicators
import com.intellij.ide.starter.ci.CIServer
import com.intellij.ide.starter.ci.NoCIServer
import com.intellij.ide.starter.di.di
import com.intellij.ide.starter.driver.engine.runIdeWithDriver
import com.intellij.ide.starter.models.IdeInfo
import com.intellij.ide.starter.models.TestCase
import com.intellij.ide.starter.plugins.PluginConfigurator
import com.intellij.ide.starter.project.GitHubProject
import com.intellij.ide.starter.runner.Starter
import com.intellij.tools.ide.starter.product.idea.ultimate.IdeaUltimate
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.fail
import org.kodein.di.DI
import org.kodein.di.bindSingleton
import java.nio.file.Path
import kotlin.time.Duration.Companion.minutes

class PluginTest {
  init {
    di = DI {
      extend(di)
      bindSingleton<CIServer>(overrides = true) {
        object : CIServer by NoCIServer {
          override fun reportTestFailure(
            testName: String,
            message: String,
            details: String,
            linkToLogs: String?
          ) {
            fail { "$testName fails: $message. \n$details" }
          }
        }
      }
    }
  }
  @Test
  fun simpleTest() {
    Starter.newContext(
      "testExample",
      TestCase(
        IdeInfo.IdeaUltimate,
        GitHubProject.fromGithub(
          branchName = "master",
          repoRelativeUrl = "JetBrains/ij-perf-report-aggregator"
        )
      ).withVersion(checkNotNull(System.getProperty("ide.test.version")))
    ).apply {
      val pathToPlugin = checkNotNull(System.getProperty("path.to.build.plugin"))
      PluginConfigurator(this).installPluginFromPath(Path.of(pathToPlugin))
    }.runIdeWithDriver().useDriverAndCloseIde {
      waitForIndicators(5.minutes)
    }
  }
}
```

该测试通过以下方式为更复杂的测试提供了稳健的基础：

* 下载并打开一个真实项目。
* 使用已安装插件启动 IDE。
* 等待所有后台进程完成。
* 监控异常和卡顿情况。
* 执行关闭操作。

集成测试示例可在 [ide-starter-examples](%gh-starter-examples-master%) 仓库中找到。
