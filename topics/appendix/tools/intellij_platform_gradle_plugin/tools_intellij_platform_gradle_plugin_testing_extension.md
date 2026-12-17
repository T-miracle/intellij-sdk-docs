<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台测试扩展

<link-summary>IntelliJ Platform Gradle Plugin 测试扩展。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

_IntelliJ 平台 Gradle 插件_ 引入了一个顶层 `intellijPlatformTesting` 扩展。
它提供了注册自定义任务以运行 IDE、单元测试、UI 测试或性能测试的可能性。

每个自定义任务都会创建一个专用的沙箱，以将其与其他任务或构建流程隔离，因为它们可能依赖于不同的 IntelliJ 平台版本、插件或其他配置。

## IntelliJ 平台测试 {id="intellijPlatformTesting"}

{#intellijPlatformTesting}

在 IntelliJ Platform Gradle Plugin 被 [已应用](tools_intellij_platform_gradle_plugin.md#setup) 之后，可以使用 `intellijPlatformTesting` 扩展来注册新的任务以满足项目的特定需求。

该扩展暴露了四个 `NamedDomainObjectContainer` 实例，用于注册任务配置。
注册一个入口会创建一个名称为该入口名称的执行任务，以及一个名为 `prepareSandbox_<name>` 的沙箱准备任务。
容器名称描述的是任务类型，而不是仅仅通过访问容器而创建的额外任务。

针对独立的基于 Starter 的 UI 测试工作流，请参阅 [](tools_intellij_platform_gradle_plugin_recipes.md#run-ui-tests-in-ci)。
内置任务的名称为 `testUi`；自定义任务容器保持为 `testIdeUi`。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatformTesting {
  runIde
  testIde
  testIdeUi
  testIdePerformance
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting {
  runIde
  testIde
  testIdeUi
  testIdePerformance
}
```

</tab>
</tabs>


默认情况下，创建的任务依赖于 IntelliJ 平台定义的 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md)。
可直接配置入口以选择另一个 IDE，并使用 `task {}` 或 `prepareSandboxTask {}` 来定制其执行或沙箱准备。

每个注册的入口都扩展了 [IntelliJ 平台依赖配置模型](tools_intellij_platform_gradle_plugin_dependencies_extension.md#dependency-configuration-parameters)，因此像 `type`、`version`、`productMode`、`useInstaller` 和 `useCache` 这样的属性可以直接在入口上配置。
额外的 `localPath` 属性选择本地 IDE 安装，并优先于远程请求。
若没有 `localPath`，显式设置 `type`、`version` 或 `useInstaller` 将选择一个自定义远程 IDE，即使项目的基础 IDE 是本地的。
否则，当配置了基础本地 IDE 时，将复用该 IDE。
`version` 接受 `"latest"`（或 `Constraints.LATEST_VERSION`）以解析配置的 `type` 的 [最新的可用安装程序版本](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-latest)。

在使用 [](tools_intellij_platform_gradle_plugin_plugins.md#module) 插件的项目中，此扩展仅能注册自定义 `testIde` 任务。
使用 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件在根项目中注册自定义 `runIde`、`testIdeUi` 和 `testIdePerformance` 任务。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runPhpStorm by intellijPlatformTesting.runIde.registering {
  type = IntelliJPlatformType.PhpStorm
  version = ...
  useInstaller = ...
  localPath = ...

  sandboxDirectory = ...

  splitMode = ...
  pluginInstallationTarget = ...

  task {
    ...
  }

  prepareSandboxTask {
    ...
  }

  plugins {
    ...
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runPhpStorm {
    type = IntelliJPlatformType.PhpStorm
    version = ...
    useInstaller = ...
    localPath = ...

    sandboxDirectory = ...

    splitMode = ...
    pluginInstallationTarget = ...

    task {
      ...
    }

    prepareSandboxTask {
      ...
    }

    plugins {
      ...
    }
  }
}
```

</tab>
</tabs>

### 常用属性 {id="intellijPlatformTesting-properties"}
{#intellijPlatformTesting-properties}

| 属性 | 类型 | 默认或行为 |
|----------|------|---------------------|
| `name` | `String`（只读） | 注册条目的名称，也用于执行任务。 |
| `localPath` | `DirectoryProperty` | 未设置。选择本地 IDE 而非下载。 |
| `sandboxDirectory` | `DirectoryProperty` | 继承基础 `prepareSandbox` 任务的沙箱目录。 |
| `splitMode` | `Property<Boolean>` | 继承基础 `prepareSandbox` 任务的分片模式设置。 |
| `pluginInstallationTarget` | `Property<PluginInstallationTarget>` | 继承基础 `prepareSandbox` 任务的安装目标；有效默认值为 `BACKEND`。 |
| `splitModeTarget` | `Property<SplitModeTarget>` | `pluginInstallationTarget` 的已弃用兼容别名。 |

每个条目实现 `Buildable`，可直接传递给 `dependsOn()` 以调度其执行任务。
`task` 和 `prepareSandboxTask` 属性提供对相应 `TaskProvider` 实例的只读访问。

### `task {}`

根据注册对象的类型，可用于配置的不同 `task` 类如下：

| 类型                 | 任务类                                                                                    |
|----------------------|-----------------------------------------------------------------------------------------------|
| `runIde`             | [`RunIdeTask`](tools_intellij_platform_gradle_plugin_tasks.md#runIde)                         |
| `testIde`            | [`TestIdeTask`](tools_intellij_platform_gradle_plugin_tasks.md#testIde)                       |
| `testIdeUi`          | [`TestIdeUiTask`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi)                   |
| `testIdePerformance` | [`TestIdePerformanceTask`](tools_intellij_platform_gradle_plugin_tasks.md#testIdePerformance) |

### `prepareSandboxTask {}`

`prepareSandboxTask` 指向一个专用的 [`PrepareSandboxTask`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 任务实例，仅与新创建的任务关联。
该任务的名称基于创建任务的名称，例如 `prepareSandbox_[TASK_NAME]`。
执行任务会自动使用该任务的沙箱。
对于 `runIde` 条目，当启用原生变体时，沙箱还包括当前主机的 [原生变体](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants)。
自定义 `testIde`、`testIdeUi` 和 `testIdePerformance` 条目不会自动选择原生变体。

### `testFramework(...)`

为创建的测试条目添加对 `test-framework` 库变体的依赖。
版本可以以字符串形式提供，或以 `Provider<String>` 形式提供。
若未指定，则使用与配置的 IntelliJ 平台构建最接近的版本。
这是条目所针对的平台构建版本，它可能与项目基础的 IntelliJ 平台版本不同。

参阅：
- [Types: `TestFrameworkType`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType)
- [依赖项扩展：测试](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)

### `testFrameworks(...)`

<primary-label ref="gradle-plugin-2.19.0"/>

为创建的测试条目添加对多个 `test-framework` 库变体的依赖。
它接受可变参数 `TestFrameworkType` 或一个 `List<TestFrameworkType>`。
每个变体都会选择最接近配置的 IntelliJ 平台构建版本。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

val platformTests by intellijPlatformTesting.testIde.registering {
  testFrameworks(
    TestFrameworkType.Platform,
    TestFrameworkType.Plugin.Java,
  )
  testFrameworks(
    listOf(
      TestFrameworkType.JUnit5,
      TestFrameworkType.Plugin.Maven,
    )
  )
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

intellijPlatformTesting.testIde {
  platformTests {
    testFrameworks(
      TestFrameworkType.Platform.INSTANCE,
      TestFrameworkType.Plugin.Java.INSTANCE
    )
    testFrameworks([
      TestFrameworkType.JUnit5.INSTANCE,
      TestFrameworkType.Plugin.Maven.INSTANCE
    ])
  }
}
```

</tab>
</tabs>

复数形式重载不接受显式版本。
若要固定特定版本，请单独调用 `testFramework(type, version)`。

参阅：
- [Types: `TestFrameworkType`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType)
- [依赖项扩展：测试](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)

### `plugins {}`

为已注册条目所对应的 IDE 和测试类路径及沙箱配置插件。

从项目测试插件配置中继承远程和本地插件依赖。
内置插件和模块辅助类会针对条目的目标 IDE 进行解析。
插件也可以在条目的沙箱中被禁用。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runIdeWithPlugins by intellijPlatformTesting.runIde.registering {
  // ...
  plugins {
    plugin("pluginId", "1.0.0") {
      excludeBundledLibrary("jena-*.jar")
      excludeBundledLibraries("legacy-*.jar", "unused-*.jar")
    }
    disablePlugin("bundledPluginId")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runIdeWithPlugins {
    // ...
    plugins {
      plugin('pluginId', '1.0.0', '') {
        excludeBundledLibrary('jena-*.jar')
        excludeBundledLibraries('legacy-*.jar', 'unused-*.jar')
      }
      disablePlugin('bundledPluginId')
    }
  }
}
```

</tab>
</tabs>

| 函数                       | 说明                                                                                                                                  |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `plugin(id, version, channel, configure)` | 添加插件依赖。频道和配置块是可选的。请一致以字符串或字符串提供者的形式提供 ID、版本和频道。 |
| `plugin(notation, configure)`  | 使用 `pluginId:version` 或 `pluginId:version@channel` 添加插件依赖，以字符串或提供者形式提供。配置块是可选的。 |
| `plugins(notations)`           | 使用字符串表示法为自定义 IntelliJ 平台添加对插件的依赖：<p>`pluginId:version` 或 `pluginId:version@channel`</p>  |
| `compatiblePlugin(id)`         | 添加对与自定义 IntelliJ 平台版本兼容的插件的依赖。                                                     |
| `compatiblePlugins(ids)`       | 添加对与自定义 IntelliJ 平台版本兼容的插件版本的依赖。                                                       |
| `bundledPlugin(id)`            | 添加对自定义目标 IDE 中内置的 IntelliJ 平台插件的依赖。                                                          |
| `bundledPlugins(ids)`          | 添加对自定义目标 IDE 中内置的 IntelliJ 平台插件的依赖。                                                           |
| `bundledModule(id)`            | 添加对自定义目标 IDE 中内置的 IntelliJ 平台模块或模块别名的依赖。                                         |
| `bundledModules(ids)`          | 添加对内置 IntelliJ 平台模块或自定义目标 IDE 中模块别名的依赖。                                        |
| `disablePlugin(id)`            | 禁用特定插件及其 ID。                                                                                                    |
| `disablePlugins(ids)`          | 禁用特定插件，使用其 ID 列表。                                                                                        |
| `localPlugin(path)`            | 添加对本地 IntelliJ 平台插件的依赖。支持路径或对其他模块的依赖。                                       |
| `robotServerPlugin(version)`   | 添加对 Robot Server Plugin 的依赖。支持字符串或提供者；默认使用最新版本。                                          |

对于非默认的 Marketplace 频道，需在频道中包含 `@`：`plugin("pluginId", "1.0", "@eap")` 或 `plugin("pluginId:1.0@eap")`。
在三个参数重载中，裸的 `"eap"` 被解释为 Maven 组，而非 Marketplace 频道。

`plugins()`、`compatiblePlugins()`、`bundledPlugins()`、`bundledModules()` 和 `disablePlugins()` 可接受可变字符串数组、`List<String>` 或 `Provider<List<String>>`。
单数形式的 `compatiblePlugin()`、`bundledPlugin()`、`bundledModule()` 和 `disablePlugin()` 方法也接受 `Provider<String>` 参数。
`localPlugin()` 可接受 `String`、`File`、`Directory`、本地路径的提供者，或 `ProjectDependency`。

#### 内置库排除规则 {id="intellijPlatformTesting-plugins-exclusions"}
{#intellijPlatformTesting-plugins-exclusions}

<primary-label ref="gradle-plugin-2.19.0"/>

可选的 `plugin()` 配置块暴露了 [`IntelliJPlatformPluginConfiguration`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/extensions/IntelliJPlatformPluginConfiguration.kt)：

| 函数 | 说明 |
|----------|-------------|
| `excludeBundledLibrary(pattern)` | 排除匹配一个 Gradle Ant 风格模式的文件。 |
| `excludeBundledLibraries(patterns)` | 排除匹配任意提供的可变参数模式的文件。 |

模式相对于依赖插件的 <path>lib/</path> 和 <path>lib/modules/</path> 目录。
匹配的文件将从项目类路径和沙箱安装中排除。
对相同插件 ID 声明的模式在构建范围内合并，而不是隔离到此测试条目中。
要为多个插件配置排除，请使用单独的 `plugin()` 调用；复数形式的 `plugins()` 辅助方法不接受配置块。
使用 Groovy 时，ID/版本重载在提供配置闭包时需要显式指定通道参数；使用 `''` 表示默认通道。

<include from="snippets.topic" element-id="missingContent"/>
