<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 集成测试：UI 测试

<primary-label ref="2024.2"/>

<link-summary>介绍如何在集成测试中与 UI 交互。</link-summary>

> 本页面是 [](integration_tests.md) 教程的一部分。

关于介绍和依赖项设置，请参阅 [](integration_tests_intro.md)。

## UI 层级 {id="ui-hierarchy"}

基于 IntelliJ 的 IDE 主要使用 Swing 和 AWT 构建用户界面，而 [JCEF](embedded_browser_jcef.md) 在特定场景（如 Markdown 渲染）中被使用。
这些 UI 框架将元素组织成父-子层级结构，类似于 HTML 的 DOM 结构：

* 顶层容器（IDE 框架和对话框）。
* 嵌套容器。
* 单个组件（按钮、文本字段和列表）。

每个 UI 元素（除顶层容器外）都必须有一个父容器，从而形成清晰的层级结构。

Driver 框架提供了一个 Kotlin DSL，该 DSL 与这种层级结构相匹配（参阅 [`com.intellij.driver.sdk.ui.components`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/ui/components/)）。

以下是一个示例：

```kotlin
ideFrame { // 1
  invokeAction("SearchEverywhere") // 2
  searchEverywherePopup { // 3
    actionButtonByXpath(xQuery { byAccessibleName("Preview") }) // 4
      .click()
  }
}
```

该代码展示了层级导航：

1. 找到主 IDE 窗口。
2. 触发 _Search Everywhere_ 操作。
3. 定位到 <control>Search Everywhere</control> 弹出窗口。
4. 在弹出窗口中找到并点击 <control>Preview</control> 按钮。

`invokeAction()` 通过其操作 ID 直接触发已注册的 [操作](action_system.md)，而无需模拟点击或键盘快捷键。
在上述示例中，`SearchEverywhere` 是 _Search Everywhere_ 操作注册的 ID。

代码可以更简洁：

```kotlin
ideFrame {
  actionButtonByXpath(xQuery { byAccessibleName("Preview") }).click()
}
```

但更短的代码有两个显著缺点：

* **精度降低**：代码在整个 IDE 窗口中搜索 <control>Preview</control> 按钮。
  它可能在项目资源管理器、工具窗口或其他 UI 元素中找到意外匹配。
  这会使测试不可靠，并在 UI 内容发生变化时容易出现失败。
* **可读性降低**：虽然代码更简洁，但无法清晰表达预期的导航路径。
  更长的版本明确指出了预期找到“预览”按钮的位置，使代码更易维护和调试。

明确说明组件层级有助于创建更健壮且易于维护的 UI 自动化代码。

## 查找组件 {id="searching-components"}

虽然驱动框架提供了许多预构建的组件（如 `ideFrame`、`codeEditor`、`button`、`tree` 等），有时仍需要定位自定义元素。

可通过暂停 IDE 以检查其 UI 结构来实现：

```kotlin
Starter.newContext(...).apply { ... }
  .runIdeWithDriver().useDriverAndCloseIde {
    Thread.sleep(30.minutes.inWholeMilliseconds) // pause the IDE
  }
```

当测试运行时，日志中会出现以下这行内容：`http://localhost:63343/api/remote-driver/`。
打开此 URL 将显示 IDE Swing 组件树的 HTML 表示：

![](integration_tests_devtools.png){width=706 thumbnail=true}

使用浏览器中的开发者工具，可以检查组件的详细属性。
以下是一个示例组件：

```html

<div accessiblename="Current File"
     asstring="<result of calling toString on component>"
     class="ActionButtonWithText"
     enabled="true" hide_dropdown_icon="HIDE_DROPDOWN_ICON"
     javaclass="com.intellij.execution.ui.RedesignedRunConfigurationSelector$createCustomComponent$1"
     myaction="Select Run/Debug Configuration (null)"
     tool_tip_text_key="ToolTipText"
     visible="true" visible_text="Current File" visible_text_keys=""/>
```

还有其他属性，为清晰起见已省略。

该元素对应于以下按钮：

![](integration_tests_ui_sample.png){width=706 thumbnail=true}

与 Selenium 等网页测试框架类似，XPath 用于定位组件。
Driver 框架提供了一个简单的 XPath 构建器 [`QueryBuilder`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/ui/QueryBuilder.kt)。

为了可靠地识别组件，应优先使用这些属性，这些属性可通过 `QueryBuilder` 中预定义的方法获取：

- `accessiblename`: `xQuery { byAccessibleName() }`
- `visible_text`: `xQuery { byVisibleText() }`
- `javaclass`: `xQuery { byType() }`
- `myicon`: `xQuery { byAttribute("myicon", "") }`

单个组件可以通过多种方式找到：

```kotlin
xQuery { byAccessibleName("Current File") }
xQuery { byVisibleText("Current File") }
xQuery {
  byType("com.intellij.execution.ui.RedesignedRunConfigurationSelector\$createCustomComponent$1")
}
```

可以将多个属性组合以实现更精确的选择，例如：

```kotlin
xQuery { and(byAccessibleName("Current File"), byVisibleText("Current File")) }
xQuery {
  or(
    contains(byAccessibleName("Current")),
    byType("com.intellij.execution.ui.RedesignedRunConfigurationSelector\$createCustomComponent$1")
  )
}
```

## 与组件的交互 {id="interaction-with-components"}

一旦定位到组件，就可以与其进行交互或验证其属性。

点击 <control>Current File</control> 按钮：

```kotlin
x(xQuery { byVisibleText("Current File") }).click()
```

[`x()`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/ui/Finder.kt) 调用创建了对组件的懒加载引用。
这意味着 XPath 查询不会立即执行，组件查找仅在调用操作（如 `click()`）时发生。

以下是一段包含 UI 交互的测试代码：

```kotlin
runIdeWithDriver().useDriverAndCloseIde {
  waitForIndicators(1.minutes)
  ideFrame {
    x(xQuery { byVisibleText("Current File") }).click()
  }
}
```

除了鼠标点击，还可以模拟键盘输入和快捷键：

```kotlin
keyboard {
  typeText("Sample text")
  enter()
  hotKey(if (SystemInfo.isMac) KeyEvent.VK_META else KeyEvent.VK_CONTROL, KeyEvent.VK_A)
  backspace()
}
```

键盘方法使用 `java.awt.Robot` 来执行按键操作，因此要在特定组件中输入文本或在合适位置调用快捷键，组件必须首先获得焦点。
最可靠的方法是先对组件执行 `click`。

> 在 macOS 时，通过 `java.awt.Robot` 的交互需要特殊权限。
> IntelliJ IDEA 应通过 <control>Accessibility</control> 页面授予必要的权限，该页面位于 <ui-path>System Settings | Privacy & Security</ui-path> 下。
>
{style="note"}

## 示例：测试插件工具窗口 {#plugin-ui-test-example}

以下端到端测试改编自 [IntelliJ 平台插件模板](https://github.com/JetBrains/intellij-platform-plugin-template/blob/c282411/src/testUi/kotlin/org/jetbrains/plugins/template/MyToolWindowTest.kt)。
它启动一个临时项目，其中已安装插件，并激活其工具窗口，然后验证点击 **Shuffle** 会将显示的值从 `?` 更改为 1 到 100 之间的某个数字。
将操作 ID、工具窗口 ID、按钮文本和标签文本替换为插件中的对应值。

```kotlin
import com.intellij.driver.sdk.invokeAction
import com.intellij.driver.sdk.ui.components.common.ideFrame
import com.intellij.driver.sdk.ui.components.common.toolWindow
import com.intellij.driver.sdk.ui.components.elements.JLabelUiComponent
import com.intellij.driver.sdk.ui.components.elements.button
import com.intellij.driver.sdk.ui.shouldBe
import com.intellij.driver.sdk.waitForIndicators
import com.intellij.ide.starter.driver.engine.runIdeWithDriver
import com.intellij.ide.starter.models.IdeInfo
import com.intellij.ide.starter.models.TestCase
import com.intellij.ide.starter.plugins.PluginConfigurator
import com.intellij.ide.starter.project.LocalProjectInfo
import com.intellij.ide.starter.runner.Starter
import com.intellij.tools.ide.starter.product.idea.ultimate.IdeaUltimate
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.io.TempDir
import java.nio.file.Files
import java.nio.file.Path
import kotlin.time.Duration.Companion.minutes

class MyToolWindowTest {
  @TempDir
  lateinit var projectDir: Path

  @Test
  fun testShuffleDisplaysRandomNumber() {
    val screenshotsDir = Files.createDirectories(
      Path.of(System.getProperty("ui.test.screenshots.path", "build/reports/ui-test-screenshots")).toAbsolutePath()
    )

    Starter.newContext(
      testName = "myToolWindowShuffle",
      TestCase(IdeInfo.IdeaUltimate, LocalProjectInfo(projectDir))
        .withVersion(checkNotNull(System.getProperty("ide.test.version")))
    ).apply {
      val pluginPath = checkNotNull(System.getProperty("path.to.build.plugin"))
      PluginConfigurator(this).installPluginFromPath(Path.of(pluginPath))
    }.runIdeWithDriver().useDriverAndCloseIde {
      waitForIndicators(1.minutes)
      invokeAction("ActivateMyToolWindowToolWindow")

      ideFrame {
        toolWindow("MyToolWindow") {
          val randomLabel = x(JLabelUiComponent::class.java) {
            contains(byVisibleText("The random number is:"))
          }
          driver.takeScreenshot(screenshotsDir.resolve("before-shuffle").toString())
          randomLabel.shouldBe("The initial random number should be unknown") {
            getText() == "The random number is: ?"
          }

          button("Shuffle").click()

          try {
            randomLabel.shouldBe("Shuffle should display a number from 1 to 100") {
              getText().matches(Regex("The random number is: ([1-9][0-9]?|100)"))
            }
          } finally {
            driver.takeScreenshot(screenshotsDir.resolve("after-shuffle").toString())
          }
        }
      }
    }
  }
}
```

标签断言使用了 `shouldBe`，它等待 UI 达到预期状态，而不是依赖固定延迟。
测试默认在 <path>build/reports/ui-test-screenshots/</path> 中捕获交互前后截图；请配置 CI 系统在测试失败时也保留该目录。

## 断言属性 {id="asserting-properties"}

完整的 UI 测试：

```kotlin
@Test
fun simpleTestForCustomUIElement() {
  Starter.newContext(
    "testExample",
    TestCase(
      IdeInfo.IdeaUltimate,
      GitHubProject.fromGithub(
        branchName = "master",
        repoRelativeUrl = "JetBrains/ij-perf-report-aggregator"
      )
    )
  )
    .runIdeWithDriver().useDriverAndCloseIde {
      waitForIndicators(1.minutes)
      ideFrame {
        x(xQuery { byVisibleText("Current File") }).click() //1
        val configurations = popup().jBlist( //2
          xQuery { contains(byVisibleText("Edit Configurations")) } //3
        )
        configurations.shouldBe("Configuration list is not present", present) //4
        Assertions.assertTrue(
          configurations.rawItems.contains("backup-data"), //5
          "Configurations list doesn't contain 'backup-data' item: ${configurations.rawItems}"
        ) //6
      }
    }
}
```

测试执行以下操作：

1. 通过点击 <control>Current File</control> 按钮打开弹出窗口。
2. 使用 `popup()` 定位包含配置列表的弹出窗口列表。
   无需使用 XPath，因为在调用时刻，UI 上没有其他弹出窗口显示。
3. 查找包含文本 `Edit Configurations` 的列表。
   使用 XQuery 查找包含可见文本 `Edit Configurations` 的列表组件，并验证列表的存在性。
4. 使用 `shouldBe(<message>, present)` 确保列表存在。
   这很重要，因为 `popup().jBlist` 创建了一个懒加载引用，而并未实际检查结果。
   实际的检查发生在 `shouldBe` 调用 `present` 方法时。
   请参阅 [](#should-methods) 了解 `shouldBe()` 如何等待并断言条件的详细信息。
5. 通过访问 `rawItems` 属性获取所有列表项，并断言 `backup-data` 存在于列表中。
6. 在错误消息中包含完整列表内容以供调试。

## 等待 {id="waiting"}

集成测试通常需要等待 IDE 达到某种特定状态。
测试 SDK 提供了自身的等待 API，包含两类方法：

* `should()`UI 组件上的方法，用于断言和等待组件状态。
* `waitFor()` 方法，用于等待任意条件和常见的 IDE 状态。

### `should()` 方法 {id="should-methods"}

测试 SDK 为 UI 组件添加了扩展方法，会持续轮询条件，直到条件成立或超时（默认为 15 秒）。
每个方法返回相同的组件，因此可以链式调用，当条件在规定时间内未满足时会抛出 [`WaitForException`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/waits.kt)。

```kotlin
// waits until the condition returns true
component.should { isEnabled() }

// same as should(); reads as a state assertion, often with a predefined condition
component.shouldBe(enabled)

// waits until the condition returns false
component.shouldNot(present)

// waits until the block runs without throwing; rethrows the last error on timeout
component.shouldBeNoExceptions { /* assertions */ }
```

条件可以使用预定义的检查项之一：`enabled`、`notEnabled`、`present`、`notPresent` 或 `focusOwner`。

特定组件类型会添加自己的断言，例如 `JListUiComponent.shouldBeEqualTo()`，`JEditorUiComponent.shouldContainText()`，或 `UiComponent.shouldHaveFocus()`。
所有条件和断言的完整集合可在
[`conditions.kt`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/ui/conditions.kt).

### `waitFor()` 方法 {id="waitfor-methods"}

通用的 `waitFor()` 会持续轮询一个任意条件，直到该条件返回 `true` 或超时（默认为5秒，每秒检查一次），超时会抛出 `WaitForException`：

```kotlin
waitFor("the expected state description", timeout = 30.seconds) {
  // return true once the expected state is reached
}
```

对于常见的IDE和UI状态，测试SDK提供了基于 `waitFor()` 构建的现成辅助工具：

```kotlin
// waits only until the Project reference becomes available (see the note below)
waitForProjectOpen(timeout)

// waits until the project is opened and no progress indicators remain for 10 seconds
waitForIndicators(project, timeout)

// waits until the code analysis daemon has finished analyzing the file
waitForCodeAnalysis(file = file)

// waits until no dialogs are open
waitForNoOpenedDialogs()
```

`waitForCodeAnalysis()` 需要 `file` 参数命名，因为第一个参数是可选的 `Project`。

> `waitForProjectOpen()` 仅保证 `Project` 引用不为 `null`。
> UI、项目视图和服务仍可能未初始化，这可能导致测试不稳定。
> 为了等待IDE完全就绪，建议使用 `waitForIndicators()`，它也等待项目打开。
>
{style="warning"}

通用的 `waitFor()` 以及IDE状态辅助工具定义在
[`com.intellij.driver.sdk`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk) 包及其子包。
