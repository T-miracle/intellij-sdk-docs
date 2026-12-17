<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 常用配置示例

<link-summary>针对特定任务的配方，使用 IntelliJ Platform Gradle Plugin</link-summary>

## 诊断 Gradle 配置 {id="diagnose-gradle-configuration"}
{#diagnose-gradle-configuration}

<primary-label ref="gradle-plugin-2.20.0"/>

[JSON 报告任务](tools_intellij_platform_gradle_plugin_tasks.md#json-reports) 在不编译或启动 IDE 的情况下提供项目元数据和诊断信息。
从 [`intellijPlatformInfo`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformInfo) 开始，它会报告声明的设置和可用命令，而默认不解析 IDE。

在自动化场景中，每次调用都应使用一个全新的输出目录。
以下示例使用 POSIX shell 和 `jq` 来读取 JSON 文件：

```bash
mkdir -p build/reports/intellij-platform || exit 1
report_dir=$(mktemp -d "$PWD/build/reports/intellij-platform/info.XXXXXX") || exit 1
./gradlew intellijPlatformInfo --output="$report_dir/info.json" &&
  jq '.data' "$report_dir/info.json"
```

在多项目构建中，需明确指定任务，例如 `:plugin:intellijPlatformInfo`。
绝对的 `--output` 路径可以避免歧义，因为相对输出路径是相对于任务所在项目解析的。

如果声明的设置无法解释问题，请运行 [`intellijPlatformDoctor`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDoctor)。
Doctor 会定位目标 IDE 并修补插件描述文件，以便下载 IDE 及其依赖项。
它会报告建议的修复方案，但不会实际应用这些修复。

```bash
mkdir -p build/reports/intellij-platform || exit 1
report_dir=$(mktemp -d "$PWD/build/reports/intellij-platform/doctor.XXXXXX") || exit 1
gradle_status=0
./gradlew intellijPlatformDoctor --fail-on=error \
  --output="$report_dir/doctor.json" || gradle_status=$?
if test -f "$report_dir/doctor.json"; then
  jq '{status, issues: [.issues[] | select(.suppressed == false)], unavailable}' \
    "$report_dir/doctor.json" || exit 1
fi
exit "$gradle_status"
```

Doctor 在选定由 `--fail-on` 确定的问题前会先生成报告。
配置错误、无效选项或不可写的目标路径可能导致报告无法生成。
保留 Gradle 的退出状态，检查新文件是否存在，并检查其 `status`、`issues` 和 `unavailable` 字段；仅报告存在并不代表命令成功执行。
不要读取之前运行的默认报告，也不要将 Gradle 的控制台输出解析为 JSON。

为进一步调查：

- 使用 [`intellijPlatformDiscover`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDiscover) 来查找内置插件或模块 ID，或查询候选 IDE 版本。
- 使用 [`intellijPlatformSdk`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformSdk) 来定位已解析的 SDK 归档、源码以及类路径所有者。
- 使用 [`intellijPlatformCompatibilityMatrix`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformCompatibilityMatrix) 来检查声明的兼容性以及配置的验证目标，而非验证成功的证明。

在分享之前请审阅报告：SDK 和项目路径可能暴露本地机器信息。

## 在 CI 中运行 UI 测试 {id="run-ui-tests-in-ci"}
{#run-ui-tests-in-ci}

<primary-label ref="gradle-plugin-2.20.0"/>

主插件提供了基于 Starter 的 [`testUi`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi) 任务以及一个独立的 `testUi` 源集。
将 UI 测试放置在 <path>src/testUi/java</path> 中，或在使用 Kotlin JVM 插件时放置在 <path>src/testUi/kotlin</path> 中，资源放置在 <path>src/testUi/resources</path> 中。
该任务使用 JUnit Platform，并自动添加 Starter 测试框架依赖。
参阅 [](integration_tests_intro.md) 以了解如何编写 Starter 测试。

将 UI 执行保留在一个独立的 CI 任务中，并使用图形会话以及测试所需的操作系统依赖。
在无显示的 Linux 运行器上，提供一个显示服务器（如 Xvfb），并为测试进程配置 `DISPLAY`。
该任务不属于 `check`，因此需要显式调用：

```bash
./gradlew testUi
```

要运行较小的测试集，使用 Gradle 的测试过滤功能：

```bash
./gradlew testUi --tests 'com.example.ui.SmokeTest'
```

收集 <path>build/reports/tests/testUi/</path> 和 <path>build/test-results/testUi/</path> 作为 CI 构件，包括测试失败时的情况。
Gradle 会生成 HTML 和 JUnit XML 报告；仅 Gradle 执行成功并不能证明预期的 UI 测试已实际运行。
让 CI 任务验证预期的 `<testcase>` 是否出现在 <path>build/test-results/testUi/TEST-*.xml</path> 中，并且没有 `<skipped>`、`<failure>` 或 `<error>` 子项。
以示例说明，[插件模板的 UI 任务](https://github.com/JetBrains/intellij-platform-plugin-template/blob/c282411421f8645577a9250b4b798a0faaa45c12/.github/workflows/build.yml#L144-L166) 会检查测试结果，并在测试失败时仍保留构件。
插件 UI 测试示例会自行捕获截图；在无条件构件步骤中上传 <path>build/reports/ui-test-screenshots/</path>（或由 `ui.test.screenshots.path` 配置的目录），以确保截图在测试失败时仍被保留。
启动插件的 IDE 日志与 Gradle 的测试报告是分开的。
例如，插件模板工作流收集 <path>out/ide-tests/tests/\*\*/log/</path>、<path>out/ide-tests/tests/\*\*/logs/</path> 和 <path>out/artifacts/</path>；请保留与你 Starter 配置中使用的等效路径一致。
请将常规的 `check` 和 `verifyPlugin` 任务与基于 IDE 的执行分开。
验证器的 [自动 IDE 选择](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ides) 仍可用于跟踪推荐目标，但所选矩阵可能随着发布目录的变化而改变。

为增加额外的 IDE 目标，需在 [`intellijPlatformTesting.testIdeUi`](tools_intellij_platform_gradle_plugin_testing_extension.md#intellijPlatformTesting) 中注册命名条目。
容器名称仍为 `testIdeUi`；它不是内置执行任务的名称。

## 使用自定义沙箱位置运行自定义任务 {id="run-a-custom-task-with-a-customized-sandbox-location"}

要使用不同沙箱目录运行自定义任务，请配置其 [`prepareSandboxTask`](tools_intellij_platform_gradle_plugin_testing_extension.md#preparesandboxtask) 沙箱生产者。
若要将所有沙箱移动到新位置，请设置 [`intellijPlatform.sandboxContainer`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-sandboxContainer)。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runWithCustomSandbox by intellijPlatformTesting.runIde.registering {
  // ...

  prepareSandboxTask {
    sandboxDirectory = project.layout.buildDirectory.dir("custom-sandbox")
    sandboxSuffix = ""
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runWithCustomSandbox {
    // ...

    prepareSandboxTask {
      sandboxDirectory = project.layout.buildDirectory.dir('custom-sandbox')
      sandboxSuffix = ''
    }
  }
}
```

</tab>
</tabs>


这将导致以下沙箱结构：

```text
build/
├── custom-sandbox
│   ├── config
│   ├── log
│   ├── plugins
│   └── system
...
```

## 从任何 Gradle 任务访问 IntelliJ 平台 {id="access-intellij-platform-from-any-gradle-task"}

通过 [](tools_intellij_platform_gradle_plugin_task_awares.md) 可以使用 IntelliJ Platform Gradle Plugin 提供的功能增强任何 Gradle 任务。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.tasks.aware.IntelliJPlatformVersionAware

abstract class MyTask : DefaultTask(), IntelliJPlatformVersionAware

val myTask by tasks.registering(MyTask::class) {
  doLast {
    println("platformPath = \n${platformPath}")
    println("productInfo.buildNumber = ${productInfo.buildNumber}")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.aware.IntelliJPlatformVersionAware

abstract class MyTask extends DefaultTask implements IntelliJPlatformVersionAware {}

tasks.register('myTask', MyTask) {
  doLast {
    println("platformPath = \n${platformPath}")
    println("productInfo.buildNumber = ${productInfo.buildNumber}")
  }
}
```

</tab>
</tabs>


一旦注册的任务继承了 `*Aware` 接口，例如 [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)，所有相关的信息将在配置阶段注入。


## 用插件捆绑额外文件 {id="bundle-additional-files-with-the-plugin"}

可通过在准备沙箱时将文件添加到插件目录来捆绑额外文件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  prepareSandbox {
    from(layout.projectDirectory.dir("extraFiles")) {
      into(pluginName.map { "$it/extra" })
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.PrepareSandboxTask

tasks.named('prepareSandbox', PrepareSandboxTask) { task ->
  from(layout.projectDirectory.dir('extraFiles')) {
    into(task.pluginName.map { "$it/extra" })
  }
}
```

</tab>
</tabs>


要将其应用于自定义任务，使用 [`prepareSandboxTask`](tools_intellij_platform_gradle_plugin_testing_extension.md#preparesandboxtask) 引用：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runWithCustomSandbox by intellijPlatformTesting.runIde.registering {
  // ...

  prepareSandboxTask {
    from(...) {
      into(...)
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runWithCustomSandbox {
    // ...

    prepareSandboxTask {
      from(...)
      into(...)
    }
  }
}
```

</tab>
</tabs>


可将其应用于所有 [`PrepareSandboxTask`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 的方式为：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.tasks.PrepareSandboxTask

tasks {
  withType<PrepareSandboxTask>().configureEach {
    from(...) {
      into(...)
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.PrepareSandboxTask

tasks.withType(PrepareSandboxTask).configureEach {
  from(...) {
    into(...)
  }
}
```

</tab>
</tabs>


## 通过修改沙箱文件来调整 IDE 配置 {id="adjust-ide-configuration-by-altering-sandbox-files"}

当使用 [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 任务本地启动 IDE 或运行测试时，IDE 会在沙箱目录中创建和更新配置文件。
这些文件可能与可信路径、宏、最近项目、自定义插件、颜色方案等有关。
默认情况下，沙箱存储在 <path>.intellijPlatform/sandbox/</path> 下，位于构建目录之外，并在 `clean` 任务之后仍然存在。
使用 [`cleanSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#cleanSandbox) 来移除它们。

清理沙箱后重新创建配置文件，需自定义 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 任务。
以下示例将位于 <path>\$USER_HOME$/IdeaProjects/GradleProject</path> 目录中的项目标记为可信，类似于用户首次打开项目时点击 _Trust Project_ 对话框的情况。

```kotlin
import org.jetbrains.intellij.platform.gradle.tasks.PrepareSandboxTask

tasks.withType<PrepareSandboxTask>().configureEach {
  doLast {
    val trustedPathsFile = sandboxConfigDirectory.file("options/trusted-paths.xml").get().asFile
    trustedPathsFile.parentFile.mkdirs()

    trustedPathsFile.writeText(
      """
            <application>
              <component name="Trusted.Paths">
                <option name="TRUSTED_PROJECT_PATHS">
                  <map>
                    <entry key="${'$'}USER_HOME$/IdeaProjects/GradleProject" value="true" />
                  </map>
                </option>
              </component>
            </application>
            """.trimIndent()
    )
  }
}
```


## ProGuard 配置 {id="proguard-configuration"}

为了配置 [ProGuard](https://github.com/Guardsquare/proguard)，需要拦截 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 任务，并将由 [`composedJar`](tools_intellij_platform_gradle_plugin_tasks.md#composedJar) 任务生成的插件 JAR 归档替换为混淆/最小化后的文件。

首先，定义 ProGuard JAR 归档的位置，并将其存储在 <path>build/libs/</path> 目录内。
将输出 ProGuard 的位置传递给 `outjars()` 辅助类，并将其作为 [`prepareSandbox.pluginJar`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-pluginJar) 的新沙箱输入使用。

最后，将 [`composedJar.archiveFile`](tools_intellij_platform_gradle_plugin_tasks.md#composedJar-archiveFile) 传递给 `injars()` 辅助方法。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import proguard.gradle.ProGuardTask

buildscript {
  repositories {
    mavenCentral()
  }
  dependencies {
    classpath("com.guardsquare:proguard-gradle:7.5.0")
  }
}

tasks {
  val proguardJar = layout.buildDirectory.file("libs/$name-$version-proguard.jar")

  val proguard by registering(ProGuardTask::class) {
    injars(composedJar.flatMap { it.archiveFile })
    outjars(proguardJar)

    // ...
  }

  prepareSandbox {
    pluginJar = proguardJar
    dependsOn(proguard)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import proguard.gradle.ProGuardTask

buildscript {
  repositories {
    mavenCentral()
  }
  dependencies {
    classpath("com.guardsquare:proguard-gradle:7.5.0")
  }
}

def proguardJar = layout.buildDirectory.file("libs/$name-$version-proguard.jar")

tasks.register('proguard', ProGuardTask) {
  it.injars(composedJar.archiveFile)
  outjars(proguardJar)

  // ...
}

prepareSandbox {
  pluginJar = proguardJar
  dependsOn(proguard)
}
```

</tab>
</tabs>


## 使用默认参数运行 IDE {id="run-the-ide-with-a-default-argument-provided"}

从命令行运行 IDE 时，可以传递一个参数，例如项目或文件的路径，以自动打开它。
这在使用 [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 任务时也是可行的：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    argumentProviders += CommandLineArgumentProvider {
      listOf("/path/to/the/project")
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
runIde {
  argumentProviders.add({
    ['/path/to/the/project']
  } as CommandLineArgumentProvider)
}
```

</tab>
</tabs>


## 以 LightEdit 模式运行 IDE {id="run-the-ide-in-lightedit-mode"}

向 [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 传递 IntelliJ IDEA `-e` 或 `--edit` 参数，以在 LightEdit 模式下打开文件：

```bash
./gradlew runIde --args='-e /absolute/path/to/file'
```

省略文件路径以打开一个空的 LightEdit 窗口。
为了将此配置作为独立可重用的任务，注册一个自定义 `runIde` 任务：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runIdeLightEdit by intellijPlatformTesting.runIde.registering {
  task {
    args("-e", project.layout.projectDirectory.file("README.md").asFile.absolutePath)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runIdeLightEdit {
    task {
      args '-e', project.layout.projectDirectory.file('README.md').asFile.absolutePath
    }
  }
}
```

</tab>
</tabs>


## 从 JetBrains Marketplace 解析插件，使用最新兼容版本 {id="resolve-plugin-from-jetbrains-marketplace-in-the-latest-compatible-version"}

使用内置的 [`compatiblePlugin()` or `compatiblePlugins()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助方法，选择一个与目标 IntelliJ 平台兼容的 JetBrains Marketplace 插件版本。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%")
    compatiblePlugin("org.intellij.scala")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    intellijIdea('%ijPlatform%')
    compatiblePlugin('org.intellij.scala')
  }
}
```

</tab>
</tabs>

所选版本可能随着兼容性更新的发布而发生变化。
为可重复构建，确定一个兼容版本，然后显式锁定该版本 `plugin(id, version)`。

## 排除冲突的库 {id="exclude-conflicting-libraries"}
{#exclude-conflicting-libraries}

<primary-label ref="gradle-plugin-2.19.0"/>

插件依赖的配置块可以排除该插件自带的库。
当依赖项提供一个与项目所需版本冲突的库时使用此方法：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    plugin("com.example.dependency", "1.0.0") {
      excludeBundledLibrary("legacy-*.jar")
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    plugin('com.example.dependency', '1.0.0', '') {
      excludeBundledLibrary('legacy-*.jar')
    }
  }
}
```

</tab>
</tabs>

将示例插件 ID、版本和模式替换为正在配置的依赖项。
模式相对于其 <path>lib/</path> 和 <path>lib/modules/</path> 目录。
它们会影响类路径和沙箱安装，相同插件 ID 的排除项在构建中会合并。
Groovy 的 ID/版本重载需要在闭包前显式提供空的通道参数。
请参阅 [内置库排除规则](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugin-library-exclusions) 了解完整行为。

这与从项目自身沙箱运行时类路径中排除 Maven 依赖项不同。
对于这种情况，请配置 `intellijPlatformSandboxRuntimeClasspath`：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
configurations.named("intellijPlatformSandboxRuntimeClasspath") {
  exclude(group = "com.example", module = "library-provided-by-ide")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
configurations.named('intellijPlatformSandboxRuntimeClasspath') {
  exclude group: 'com.example', module: 'library-provided-by-ide'
}
```

</tab>
</tabs>

测试沙箱的运行时配置会继承这些排除项。
有关沙箱运行时配置的详细信息，请参阅 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox)。
仅当目标 IDE 或其他依赖项提供所需 API 时，才排除库；排除项不会检查二进制兼容性。

## 向沙箱 IDE 提供订阅密钥 {id="provide-a-subscription-key"}
{#provide-a-subscription-key}

<primary-label ref="gradle-plugin-2.19.0"/>

[`intellijPlatform.subscriptionKey`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-subscriptionKey) 为沙箱准备任务提供一个密钥文件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  subscriptionKey = layout.projectDirectory.file("local/subscription.key")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  subscriptionKey = layout.projectDirectory.file('local/subscription.key')
}
```

</tab>
</tabs>

请将密钥文件从版本控制中移除。
在 CI 环境中，将其作为机密文件挂载，并通过 [`subscriptionKey` Gradle property](tools_intellij_platform_gradle_plugin_gradle_properties.md#subscriptionKey) 提供其路径，而不是在构建脚本中硬编码：

```bash
./gradlew prepareTestSandbox \
  -Porg.jetbrains.intellij.platform.subscriptionKey=/run/secrets/subscription.key
```

该属性在未设置扩展或任务覆盖时提供默认值；在使用时，可省略上述显式文件赋值。
沙箱准备会将密钥复制到 <path>idea.key</path> 对应的沙箱配置目录中。
将准备好的沙箱也视为敏感内容，不要将密钥上传到 CI 构件中，也不要将其包含在插件分发包中。

## 构建并运行原生变体 {id="build-and-run-native-variants"}
{#build-and-run-native-variants}

<primary-label ref="gradle-plugin-2.19.0"/>

[`nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants) 可以将操作系统和架构特定的文件覆盖到共享插件上。
该功能需要 IntelliJ 平台 `2026.1` 或更高版本，以及 `since-build` 至少为 `261`。
将通用文件保留在正常的插件布局中，并单独配置每个目标的额外文件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  pluginConfiguration.ideaVersion.sinceBuild = "261"
  nativeVariants {
    enabled = true
    linux.x86_64.from(file("native/linux-x86_64"))
    linux.arm64.from(file("native/linux-arm64"))
    mac.x86_64.from(file("native/mac-x86_64"))
    mac.arm64.from(file("native/mac-arm64"))
    windows.x86_64.from(file("native/windows-x86_64"))
    windows.arm64.from(file("native/windows-arm64"))
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  pluginConfiguration.ideaVersion.sinceBuild = '261'
  nativeVariants {
    enabled = true
    linux.x86_64.from(file('native/linux-x86_64'))
    linux.arm64.from(file('native/linux-arm64'))
    mac.x86_64.from(file('native/mac-x86_64'))
    mac.arm64.from(file('native/mac-arm64'))
    windows.x86_64.from(file('native/windows-x86_64'))
    windows.arm64.from(file('native/windows-arm64'))
  }
}
```

</tab>
</tabs>

每个源目录内的路径相对于插件根目录。
例如，<path>native/linux-arm64/bin/helper</path> 在该变体中变为 <path>bin/helper</path>。
为每个分发的目标提供二进制文件；插件会将其打包，但不会进行跨平台原生代码编译。

在本地开发时，`runIde` 和自定义 `intellijPlatformTesting.runIde` 条目会自动选择当前主机的覆盖层。
共享的基础沙箱和 `buildPlugin` 构件保持平台无关性。
自定义测试条目不会自动选择原生覆盖层。

显式构建六个平台构件：

```bash
./gradlew buildPluginVariants
```

[`buildPluginVariants`](tools_intellij_platform_gradle_plugin_tasks.md#buildPluginVariants) 任务将分类 ZIP 文件写入 <path>build/distributions/</path>。
每个变体都有一个重写后的描述文件，包含特定操作系统/架构版本及依赖项。
检查发布时需检查匹配的构件；基础 `buildPlugin` 构件不包含这些覆盖层。

## 尝试最新的 IDE 安装器 {id="try-the-latest-ide-installer"}
{#try-the-latest-ide-installer}

<primary-label ref="gradle-plugin-2.19.0"/>

`"latest"` 选择器会为选定产品解析最新可用的安装器：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    intellijIdea("latest") {
      useInstaller = true
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    intellijIdea('latest') {
      useInstaller = true
    }
  }
}
```

</tab>
</tabs>

这对独立的向前兼容性检查有用，而非可复现的基准。
选择范围跨越发布通道，因此最新构建可能是 EAP。
Maven 分布不支持 `"latest"`。
为正常开发目标固定一个具体版本，并参阅 [目标版本](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-latest) 了解离线行为。


## 使用 Grammar-Kit 生成词法分析器和语法分析器 {id="generate-a-lexer-and-parser-with-grammar-kit"}

<primary-label ref="gradle-plugin-2.12.0"/>

[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit) 子插件为从 [语法工具包](https://github.com/JetBrains/Grammar-Kit) 源文件生成 [自定义语言](custom_language_support.md) 词法分析器和语法分析器添加了 [`generateLexer`](tools_intellij_platform_gradle_plugin_tasks.md#generateLexer) 和 [`generateParser`](tools_intellij_platform_gradle_plugin_tasks.md#generateParser) 任务。
该功能未被主插件应用，因此需显式地将其应用在 `org.jetbrains.intellij.platform` 旁边：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>build.gradle.kts</path>
```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
  id("org.jetbrains.intellij.platform.grammarkit") version "%intellij-platform-gradle-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>build.gradle</path>
```groovy
plugins {
  id 'org.jetbrains.intellij.platform' version '%intellij-platform-gradle-plugin-version%'
  id 'org.jetbrains.intellij.platform.grammarkit' version '%intellij-platform-gradle-plugin-version%'
}
```

</tab>
</tabs>


将任务指向语法源文件，并将它们的输出添加到 `main` 源集中，以触发编译生成：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  generateLexer {
    sourceFile = file("src/main/grammar/Simple.flex")
  }

  generateParser {
    sourceFile = file("src/main/grammar/Simple.bnf")
  }
}

sourceSets {
  main {
    java {
      srcDir(tasks.generateLexer)
      srcDir(tasks.generateParser)
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.GenerateLexerTask
import org.jetbrains.intellij.platform.gradle.tasks.GenerateParserTask

tasks.named('generateLexer', GenerateLexerTask) {
  sourceFile = file('src/main/grammar/Simple.flex')
}

tasks.named('generateParser', GenerateParserTask) {
  sourceFile = file('src/main/grammar/Simple.bnf')
}

sourceSets {
  main {
    java {
      srcDir(tasks.named('generateLexer'))
      srcDir(tasks.named('generateParser'))
    }
  }
}
```

</tab>
</tabs>


默认情况下，每个任务会写入位于 <path>[buildDirectory]/generated/sources/</path> 下方的独立目录，拥有该目录，并将其声明为任务输出。
将任务传递给 `srcDir()` 会注册生成的源文件，并使编译任务依赖于生成过程，因此无需显式声明 `dependsOn`。

Grammar-Kit 和 JFlex 的版本会自动提供。
使用 [`grammarKit()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#grammar-and-parser-generation) 和 [`jflex()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#grammar-and-parser-generation) 依赖辅助工具进行覆盖：

```kotlin
dependencies {
  intellijPlatform {
    grammarKit("2023.3.4")
    jflex("1.10.17")
  }
}
```

为了将生成的代码输出到与手动编写代码共享的目录（例如 <path>src/main/gen</path>），请将 [`targetRootOutputDir`](tools_intellij_platform_gradle_plugin_tasks.md#generateParser-targetRootOutputDir) 与明确的输出路径一起设置，以确保仅清除生成的文件：

```kotlin
tasks {
  generateParser {
    sourceFile = file("src/main/grammar/Simple.bnf")
    targetRootOutputDir = file("src/main/gen")
    pathToParser = "org/intellij/sdk/language/parser/SimpleParser.java"
    pathToPsiRoot = "org/intellij/sdk/language/psi"
    purgeOldFiles = true
  }
}
```

> 对于使用 IntelliJ Platform Gradle Plugin 构建的项目，这将替代独立的 [](tools_gradle_grammar_kit_plugin.md)（`org.jetbrains.grammarkit`）。
> 不要在同一个项目中同时应用这两个插件。
>
{style="note"}
