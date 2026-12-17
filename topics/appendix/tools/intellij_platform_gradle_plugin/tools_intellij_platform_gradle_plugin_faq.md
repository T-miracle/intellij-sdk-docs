<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ Platform Gradle Plugin 常见问题

<link-summary>使用 IntelliJ Platform Gradle Plugin（2.x）的常见问题解答</link-summary>

### 如何诊断 Gradle 配置问题？ {id="how-to-diagnose-gradle-configuration-problems"}

从 [诊断 Gradle 配置](tools_intellij_platform_gradle_plugin_recipes.md#diagnose-gradle-configuration) 开始。
首先运行 `intellijPlatformInfo` 来在不解析 IDE 的情况下检查声明的配置；当需要更深入的检查时，请使用 `intellijPlatformDoctor`。

### 如何修改 `runIde` 任务的系统属性？ {id="how-to-modify-system-properties-of-the-runide-task"}

使用 [完全相同的任务文档](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.JavaExec.html)，配置 [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 任务：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    jvmArgumentProviders += CommandLineArgumentProvider {
      listOf("-Dname=value")
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks {
  runIde {
    jvmArgumentProviders.add({
      ["-Dname=value"]
    } as CommandLineArgumentProvider)
  }
}

```

</tab>
</tabs>


### 未找到任务 `runIdeForUiTests` {id="task-runideforuitests-not-found"}

旧版 [`runIdeForUiTests`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeForUiTests) 任务已被移除。
对于使用 Robot Server 的 UI 测试，需注册一个自定义 [`runIde`](tools_intellij_platform_gradle_plugin_testing_extension.md#intellijPlatformTesting) 配置，并将其插件依赖添加 `robotServerPlugin()`。
基于 Starter 的 UI 测试使用独立的测试流程；请参阅 [](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi)。
对于 UI 测试的 CI 流程，请参阅 [在 CI 中运行 UI 测试](tools_intellij_platform_gradle_plugin_recipes.md#run-ui-tests-in-ci)。

### 测试框架中缺少 `opentest4j` 依赖 {id="missing-opentest4j-dependency-in-test-framework"}

在受 [IJPL-157292](https://youtrack.jetbrains.com/issue/IJPL-157292/lib-testFramework.jar-is-missing-library-opentest4j) 影响的 IntelliJ 平台版本中，使用 `TestFrameworkType.Platform` 或 `TestFrameworkType.JUnit5` 时，`opentest4j` 依赖无法解析。

这将导致 `NoClassDefFoundError` 异常：

```text
java.lang.NoClassDefFoundError: org/opentest4j/AssertionFailedError
```

为应用该补丁，需将缺失的 `org.opentest4j:opentest4j` 测试依赖添加到 Gradle 构建配置中：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  // ...
  testImplementation("org.opentest4j:opentest4j:1.3.0")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  // ...
  testImplementation 'org.opentest4j:opentest4j:1.3.0'
}
```

</tab>
</tabs>


### JUnit5 测试框架引用了 JUnit4 {id="junit5-test-framework-refers-to-junit4"}

在受影响的 IntelliJ 平台版本 [IJPL-159134](https://youtrack.jetbrains.com/issue/IJPL-159134/JUnit5-Test-Framework-refers-to-JUnit4-java.lang.NoClassDefFoundError-junit-framework-TestCase) 中，JUnit5 测试框架在运行测试时会引用 JUnit4 类。

这会导致 `NoClassDefFoundError` 异常：

```text
Caused by: java.lang.NoClassDefFoundError: junit/framework/TestCase

Caused by: java.lang.NoClassDefFoundError: org/junit/rules/TestRule
```

为应用该临时解决方案，请在 Gradle 构建配置中添加 JUnit4 测试运行时依赖项：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  // ...
  testRuntimeOnly("junit:junit:4.13.2")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  // ...
  testRuntimeOnly 'junit:junit:4.13.2'
}
```

</tab>
</tabs>


### 迁移至 1.x 后，对内置插件的依赖无法解析 {id="migrateToPluginId"}

{id="migrateToPluginId"}

在使用 [](tools_gradle_intellij_plugin.md) 时，为了兼容性原因，在添加对内置插件的依赖时可以指定插件的 _目录名称_。
现在必须使用实际的插件 ID。
例如，提供插件 ID `com.intellij.java` 而不是其目录名称 `java`。
为该情况及其他一些常用场景提供了迁移提示。

参阅 [](plugin_dependencies.md#bundled-and-other-plugins) 以获取所有内置插件 ID 以及一些常用插件 ID 的列表。

### 如何禁用动态插件的自动重新加载？ {id="how-to-disable-the-automatic-reload-of-dynamic-plugins"}

请参阅 [](ide_development_instance.md#enabling-auto-reload) 以了解重要注意事项。

全局禁用自动重新加载，请使用 [`intellijPlatform.autoReload`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-autoReload)：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  autoReload = false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  autoReload = false
}
```

</tab>
</tabs>


也可以为特定的 [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 基础任务禁用它，如下所示：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    autoReload = false
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks {
  runIde {
    autoReload = false
  }
}
```

</tab>
</tabs>


### 如何禁用可搜索选项的构建？ {id="how-to-disable-building-the-searchable-options"}

可通过 [`intellijPlatform.buildSearchableOptions`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-buildSearchableOptions) 禁用可搜索选项的构建：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  buildSearchableOptions = false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  buildSearchableOptions = false
}
```

</tab>
</tabs>


由于禁用了可搜索选项，插件提供的 [设置](settings.md) 将不会在 <ui-path>Settings</ui-path> 对话框中被搜索。
建议对于不打算提供自定义设置的插件禁用该任务。

### Gradle 会因 `The request for this plugin could not be satisfied` 而失败 {id="gradle-fails-with-the-request-for-this-plugin-could-not-be-satisfied"}

如果将 IntelliJ Platform Gradle Plugin 应用于项目多次，并且版本指定超过一次，Gradle 可能会抛出以下异常：

`The request for this plugin could not be satisfied because the plugin is already on the classpath with an unknown version, so compatibility cannot be checked.`

在 <path>settings.gradle.kts</path> 文件中应用插件时，当在其他 <path>build.gradle.kts</path> 文件中应用时，需要省略版本声明。

### 如何查看沙箱实例的日志文件？ {id="how-to-show-the-log-file-of-a-sandbox-instance"}

查看运行中 IDE 日志的最便捷方式是在 <control>Run</control> 工具窗口中添加一个标签页，显示 <path>idea.log</path> 文件的内容。
在 Gradle `runIde` 运行配置中，根据 [沙箱位置](ide_development_instance.md#the-development-instance-sandbox-directory) 的说明添加日志文件路径，参阅 [查看日志](https://www.jetbrains.com/help/idea/setting-log-options.html)。

### 在根项目 'projectName' 中未找到任务 `setupDependencies` {id="task-setupdependencies-not-found-in-root-project-projectname"}

当项目作用域中不存在 `setupDependencies` 任务时，会抛出此异常。

请参阅 [从 Gradle IntelliJ 插件迁移](tools_intellij_platform_gradle_plugin_migration.md#setupdependencies) 以获取更多详情。

### 如何将我的插件 API 源码暴露给依赖插件？ {id="how-to-expose-my-plugin-api-sources-to-dependent-plugins"}

请参阅 [](bundling_plugin_openapi_sources.md) 部分以获取详细信息。

### 如何静默特定问题在 `pluginVerification` 中？ {id="mutePluginVerifierProblems"}

{id="mutePluginVerifierProblems"}

为了静默特定问题（例如，插件名称中使用特定禁用词汇），使用 [`freeArgs`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-freeArgs) 参数传递一个以逗号分隔的问题ID列表。

查看 [可用选项](https://github.com/JetBrains/intellij-plugin-verifier/?tab=readme-ov-file#specific-options) 的完整列表。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  pluginVerification {
    // ...
    freeArgs = listOf(
      "-mute",
      "TemplateWordInPluginId,ForbiddenPluginIdPrefix"
    )
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  pluginVerification {
    // ...
    freeArgs = [
      "-mute",
      "TemplateWordInPluginId,ForbiddenPluginIdPrefix",
    ]
  }
}
```

</tab>
</tabs>


### JaCoCo 报告覆盖率为 0% {id="jacoco-reports-0-coverage"}

当目标为 IntelliJ SDK `2022.1+` 时，Gradle IntelliJ Plugin 使用以下系统属性指定的 `PathClassLoader` 类加载器：

```text
-Djava.system.class.loader=com.intellij.util.lang.PathClassLoader
```

因此，JaCoCo——以及其他依赖于引导类加载器中可用类的外部工具——无法发现插件类。

此外，如果启用了代码插桩（参见 [`intellij.instrumentCode`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-instrumentCode)），则必须切换到编译和插桩后的输出，而不是默认的编译类。

对 Gradle 配置文件的以下修改：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  withType<Test> {
    configure<JacocoTaskExtension> {
      isIncludeNoLocationClasses = true
      excludes = listOf("jdk.internal.*")
    }
  }

  jacocoTestReport {
    classDirectories.setFrom(instrumentCode)
  }

  jacocoTestCoverageVerification {
    classDirectories.setFrom(instrumentCode)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
test {
  jacoco {
    includeNoLocationClasses = true
    excludes = ["jdk.internal.*"]
  }
}

jacocoTestReport {
  classDirectories.setFrom(instrumentCode)
}

jacocoTestCoverageVerification {
  classDirectories.setFrom(instrumentCode)
}
```

</tab>
</tabs>

### Kotlin 编译器抛出 `Out of memory. Java heap space` 错误 {id="kotlin-compiler-throws-out-of-memory-java-heap-space-error"}

请升级到 Kotlin 1.9.0。
如果使用 Kotlin 1.8.20，请参阅 [](using_kotlin.md#incremental-compilation) 部分。

### 如何检查最新的 EAP 版本？ {id="how-to-check-the-latest-available-eap-release"}

为了列出符合特定标准的 IntelliJ 平台版本（如 IntelliJ 平台类型、发布渠道或构建范围），
使用 [](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases) 任务如下：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.IntelliJPlatformType
import org.jetbrains.intellij.platform.gradle.models.ProductRelease

tasks {
  printProductsReleases {
    channels = listOf(ProductRelease.Channel.EAP)
    types = listOf(IntelliJPlatformType.IntellijIdea)
    untilBuild = provider { null }

    doLast {
      val latestEap = productsReleases.get().max()
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.IntelliJPlatformType
import org.jetbrains.intellij.platform.gradle.models.ProductRelease

tasks {
  printProductsReleases {
    channels = [ProductRelease.Channel.EAP]
    types = [IntelliJPlatformType.IntellijIdea]
    untilBuild = null

    doLast {
      def latestEap = productsReleases.get().max()
    }
  }
}
```

</tab>
</tabs>

为了让构建始终指向最新可用版本，而不是仅列出该版本，将基于安装器的 IntelliJ 平台依赖项的版本设置为 [`"latest"`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-latest)。
此操作将通过安装程序分发在所有渠道（包括 EAP）上为请求的平台类型解析最新版本（默认 `useInstaller = true`）：

```kotlin
dependencies {
  intellijPlatform {
    intellijIdea("latest")
  }
}
```

当目标为多操作系统 ZIP 归档文件时（`useInstaller = false`），仍支持 1.x `LATEST-EAP-SNAPSHOT` 版本关键字（以及类似的 `*-EAP-SNAPSHOT` 快照坐标），该内容由 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-maven-repositories) 添加的 [`snapshots()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-maven-repositories) 辅助工具解析。


### 插件在 Gradle 离线模式下如何表现？ {id="offline-mode"}
{#offline-mode}

Gradle 的 [`--offline`](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_execution_options) 离线模式仅允许 Gradle 解析其缓存中的构件；未缓存的 Gradle 管理依赖项将无法解析。
并不能保证插件中的每个自定义网络路径都避免网络访问或在缓存缺失时失败。

例如 `compatiblePlugin()` 和 `compatiblePlugins()` 会直接查询 JetBrains MarketplaceAPI，而未检查 Gradle 的离线标志。
未缓存的 `intellijPlatformDiscover --kind=releases` 也可能生成部分报告，而非导致构建失败。

对于离线 CI，固定 IntelliJ Platform Gradle Plugin 版本，并在运行离线前填充所需的 Gradle 和依赖缓存。
确认任何自定义的基于网络的操作已获取所需数据；不要假设每个插件缓存未命中都会快速失败或避免网络访问。


### 当前选定的 Java 运行时不是 JetBrains 运行时（JBR） {id="the-currently-selected-java-runtime-is-not-jetbrains-runtime-jbr"}

在运行测试或 IDE 时，若已加载插件，则必须使用 JetBrains 运行时（JBR）。
在插件配置中未找到 JBR 的情况下，[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration) 任务会记录以下警告：

```text
The currently selected Java Runtime is not JetBrains Runtime (JBR).
This may lead to unexpected IDE behaviors.
Please use IntelliJ Platform binary release with bundled JBR
or define it explicitly with project dependencies or JVM Toolchain.
```

为了正确运行测试或特定 IDE：

- 使用自带 JetBrains Runtime 的 IDE 二进制分发包。例如，通过以下方法引用本地 IDE：[`local(localPath)`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#custom-target-platforms)
  <tabs group="languages">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
    }
  }

  dependencies {
    intellijPlatform {
      local("/Users/hsz/Applications/IntelliJ IDEA Ultimate.app")
    }
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
    repositories {
      mavenCentral()

      intellijPlatform {
        defaultRepositories()
      }
    }

    dependencies {
      intellijPlatform {
        local '/Users/hsz/Applications/IntelliJ IDEA Ultimate.app'
      }
    }
    ```

  </tab>
  </tabs>

- 显式添加对 JetBrains 运行时的依赖，使用 [`jetbrainsRuntime()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#java-runtime)
  <tabs group="languages">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
      jetbrainsRuntime()
    }
  }

  dependencies {
    intellijPlatform {
      intellijIdea("%ijPlatform%")
      jetbrainsRuntime("...")
    }
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
    repositories {
      mavenCentral()

      intellijPlatform {
        defaultRepositories()
        jetbrainsRuntime()
      }
    }

    dependencies {
      intellijPlatform {
        intellijIdea '%ijPlatform%'
        jetbrainsRuntime('...', null, null)
      }
    }
    ```

  </tab>
  </tabs>

- 配置 JVM 工具链时，同时指定供应商以及 [Foojay 工具链插件](https://github.com/gradle/foojay-toolchains)。
  保持基于目标的自动语言版本；参阅 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md#foojay-toolchains-plugin)。
  <tabs group="languages">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  kotlin {
    jvmToolchain {
      vendor = JvmVendorSpec.JETBRAINS
    }
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
    java {
      toolchain {
        vendor = JvmVendorSpec.JETBRAINS
      }
    }
    ```

  </tab>
  </tabs>

### 在配置阶段启动外部进程 `/usr/sbin/sysctl -n hw.cachelinesize` 是不支持的（macOS）
{id="external-process-unsupported-macos"}

当在 macOS 上使用自定义插件仓库时，如果启用了 [配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)，Gradle 可能会抛出以下异常：

```text
org.gradle.api.InvalidUserCodeException: Starting an external process '/usr/sbin/sysctl -n hw.cachelinesize' during configuration time is unsupported.
	at org.gradle.internal.classpath.Instrumented.start(Instrumented.java:314)
	at io.smallrye.common.cpu.CacheInfo.parseProcessOutput(CacheInfo.java:213)
```

这是由于用于自定义仓库创建的 `undertow` 库，在 macOS 上尝试通过执行外部进程来确定 CPU 缓存级别所导致的。

在覆盖其传递依赖之前，请升级 IntelliJ Platform Gradle Plugin。
对于仍解析受影响 `smallrye-common-cpu` 版本的旧版插件，可使用以下临时方案。
如果已解析了较新版本，请不要强制使用版本 `2.10.0`。

1. 在 <path>gradle.properties</path> 文件中设置 `smallrye.cpu.determine-cache-level` 系统属性为 `false`：

   ```properties
   systemProp.smallrye.cpu.determine-cache-level=false
   ```

2. 在 <path>build.gradle.kts</path>（或 <path>build.gradle</path>）文件的 `buildscript` 块中强制设置 `io.smallrye.common:smallrye-common-cpu` 依赖版本为 `2.10.0`：

   <tabs group="languages">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   buildscript {
     configurations.classpath {
       resolutionStrategy {
         force("io.smallrye.common:smallrye-common-cpu:2.10.0")
       }
     }
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   buildscript {
     configurations.classpath {
       resolutionStrategy {
         force 'io.smallrye.common:smallrye-common-cpu:2.10.0'
       }
     }
   }
   ```

   </tab>
   </tabs>

### plugin.xml: `Cannot resolve plugin com.intellij.modules.vcs`

升级到 IntelliJ Platform Gradle Plugin 的最新版本。

<include from="snippets.topic" element-id="missingContent"/>
