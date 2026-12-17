<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 从 Gradle IntelliJ Plugin (1.x) 迁移

<link-summary>从 Gradle IntelliJ Plugin (1.x) 迁移到 IntelliJ Platform Gradle Plugin (2.x) 的迁移指南</link-summary>

## 插件名称变更 {id="plugin-name-change"}

随着 **2.x** 分支为插件带来了重大不兼容变更，名称已从 _Gradle IntelliJ Plugin_ 更改为
_IntelliJ Platform Gradle Plugin_，因为旧名称容易与 IDE 内置的 Gradle 支持插件混淆。

该插件以新名称发布到 Gradle Plugin Portal，作为新的条目，而旧版本已标记为已弃用。

## 最低 Gradle 和 Java 版本 {id="minimum-gradle-and-java-versions"}

当前所需的最低 Gradle 版本为 **9.0.0**，运行在 Java **17** 或更高版本上。
所需的 IntelliJ 平台目标版本必须为 **2023.3** 或更高版本，且可能需要比运行 Gradle 的 JVM 更新的 Java 运行时。
请参阅 [](tools_intellij_platform_gradle_plugin.md#requirements)。

## 插件 ID 变更 {id="plugin-id-change"}

插件 ID 已从 `org.jetbrains.intellij` 更改为 `org.jetbrains.intellij.platform`。
为应用此变更，请使用：

```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}
```

## 迁移插件 {id="migration-plugin"}

早期 2.x 版本引入了专用的迁移插件，以简化从 Gradle IntelliJ Plugin 1.x 向新版本的过渡。

应用 [](#plugin-id-change) 后，Gradle 将无法处理 <path>build.gradle.kts</path> 文件，因为旧的 [](#intellij-extension) 已不再存在。

> `org.jetbrains.intellij.platform.migration` 插件已在 IntelliJ Platform Gradle Plugin`2.12.0` 中被移除。
> 请将本迁移指南作为手动检查清单，并仅应用 `org.jetbrains.intellij.platform`。
>
{style="note"}

## `intellij {}` 扩展 {id="intellij-extension"}

`intellij {}` 扩展已不再可用，已被 `intellijPlatform {}` 取代。
注意可用属性有所不同，请参阅 [](tools_intellij_platform_gradle_plugin_extension.md) 以获取详细信息。

### `intellij.pluginName`

使用：[`intellijPlatform.pluginConfiguration.name`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-name)：

```kotlin
intellijPlatform {
  pluginConfiguration {
    name = ...
  }
}
```

### `intellij.type`, `intellij.version`

在 `dependencies{}` 块中定义 IntelliJ 平台依赖：

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    create(type, version)
  }
}
```

参阅：[](tools_intellij_platform_gradle_plugin_dependencies_extension.md)

### `intellij.plugins`

`intellij.plugins` 属性已不再可用。

> 内置插件现在与来自其他来源（如 JetBrains Marketplace）的插件分开定义。
>
{style="note"}

请在 `dependencies {}` 块中定义对插件或内置插件的依赖：

**示例：**

配置对 <path>gradle.properties</path> 中 `platformPlugins` 和 `platformBundledPlugins` 属性列出的逗号分隔插件的依赖关系。

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    plugins(providers.gradleProperty("platformPlugins").map { it.split(',') })
    bundledPlugins(providers.gradleProperty("platformBundledPlugins").map { it.split(',') })
  }
}
```

参阅：
- [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins)
- [](tools_intellij_platform_gradle_plugin_faq.md#migrateToPluginId)

<include from="tools_intellij_platform_gradle_plugin_repositories_extension.md" element-id="localPlatformArtifacts_required"/>

### `intellij.localPath`

在 `dependencies {}` 块中定义对本地 IDE 实例的依赖：

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    local(localPath)
  }
}
```

参阅：[](tools_intellij_platform_gradle_plugin_dependencies_extension.md#custom-target-platforms)

<include from="tools_intellij_platform_gradle_plugin_repositories_extension.md" element-id="localPlatformArtifacts_required"/>

### `intellij.updateSinceUntilBuild`, `intellij.sameSinceUntilBuild`

<path>plugin.xml</path> 文件中的 since/until 属性现在由 [`intellijPlatform`](tools_intellij_platform_gradle_plugin_extension.md) 扩展点管理。

### `intellij.intellijRepository`, `intellij.pluginsRepositories`, `intellij.jreRepository`

使用 `repositories {}` 块来管理仓库。

参阅：[](tools_intellij_platform_gradle_plugin_repositories_extension.md)

### `intellij.sandboxDir`

使用 [`intellijPlatform.sandboxContainer`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-sandboxContainer)。

### `intellij.downloadSources`

下载和附加源码由 _Plugin DevKit_ 插件管理。
请参阅 [](tools_intellij_platform_gradle_plugin.md#attaching-sources-in-the-ide) 以及 [`downloadSources`](tools_intellij_platform_gradle_plugin_gradle_properties.md#downloadSources)Gradle 属性。

### `intellij.ideaDependency`

通过 [`intellijPlatform.productInfo`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-productInfo) 属性访问 [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo) 对象。

## 任务 {id="tasks"}

1.x 和 2.x 之间验证任务的名称含义发生了变化：

| Gradle IntelliJ Plugin 1.x 任务 | IntelliJ Platform Gradle Plugin 2.x 任务 |
|--------------------------------|-----------------------------------------|
| `runPluginVerifier` | [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)，用于运行 IntelliJ 插件验证器 |
| `verifyPlugin` | [`verifyPluginStructure`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginStructure)，用于验证归档文件和描述文件 |
| `verifyPluginConfiguration` | [`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)，用于检查构建配置 |

### 运行测试 {id="running-tests"}

对于 JVM 插件测试，需声明所需的 [测试框架依赖](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)。
基于 Starter 的 [`testUi`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi) 任务会自动提供其框架依赖。

### `downloadRobotServerPlugin`

现在可以通过 `plugins { robotServerPlugin() }` 依赖助手在声明自定义任务时下载 Robot Server 插件。


### `runIdeForUiTests`

`runIdeForUiTests` 任务已过时，应使用显式声明替代。

运行包含 Robot Server 插件的 IDE 任务现在应声明为一个自定义 `runIde` 任务，并加载插件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val runIdeForUiTests by intellijPlatformTesting.runIde.registering {
  task {
    jvmArgumentProviders += CommandLineArgumentProvider {
      listOf(
        "-Drobot-server.port=8082",
        "-Dide.mac.message.dialogs.as.sheets=false",
        "-Djb.privacy.policy.text=<!--999.999-->",
        "-Djb.consents.confirmation.enabled=false",
      )
    }
  }

  plugins {
    robotServerPlugin()
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatformTesting.runIde {
  runIdeForUiTests {
    task {
      jvmArgumentProviders.add({
        [
          '-Drobot-server.port=8082',
          '-Dide.mac.message.dialogs.as.sheets=false',
          '-Djb.privacy.policy.text=<!--999.999-->',
          '-Djb.consents.confirmation.enabled=false',
        ]
      } as CommandLineArgumentProvider)
    }

    plugins {
      robotServerPlugin()
    }
  }
}
```

</tab>
</tabs>


### `runPluginVerifier`

运行 IntelliJ 插件验证器的任务现在称为 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)。

使用 [`intellijPlatform.pluginVerification`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification) 扩展来配置它。

### `setupDependencies`

为了在 IDE 中使 IntelliJ SDK 依赖项可用，`setupDependencies` 任务由 Gradle IntelliJ Plugin 1.x 提供。
该任务不再必要，但在从 1.x 迁移时，Gradle 可能仍希望在 _afterSync_ 阶段执行它。

> 由于 <control>Tasks Activation</control> 中存在 `setupDependencies` 任务，如果该任务不存在，IDE 可能会抛出以下异常：
> ```
> Task 'setupDependencies' not found in root project 'projectName'.
> ```
>
> 为了解决此问题，请从项目中移除对 `setupDependencies` 任务的所有引用。
>
{title="找不到 setupDependencies 任务" style="warning"}

若要完全移除该方法，必须在 IDE 中手动删除其引用。

<procedure title="移除 'setupDependencies' 任务">

1. 打开 <control>Gradle</control> 工具窗口
2. 右键单击主模块并选择 <control>Tasks Activation</control>
3. 在 <control>Tasks Activation</control> 对话框中，找到并删除 `setupDependencies` 条目。

</procedure>

另外，编辑 <path>.idea/workspace.xml</path> 文件并删除 `setupDependencies` 条目。

> `setupDependencies` 任务已在 IntelliJ Platform Gradle Plugin 2.19.0 中被移除。
>
{style="warning"}

## 其他 {id="other"}

### 未解析的 'idea-ext' 插件 {id="unresolved-idea-ext-plugin"}

在 <path>build.gradle.kts</path> 中显式添加对 [插件](https://github.com/JetBrains/gradle-idea-ext-plugin) 的依赖：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.gradle.plugin.idea-ext") version "1.1.9"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id 'org.jetbrains.gradle.plugin.idea-ext' version '1.1.9'
}
```

</tab>
</tabs>

## 在 2.x 版本内升级 {id="upgrading-2-x"}
{#upgrading-2-x}

当前引用描述了最新发布的 2.x API。
在升级较旧的 2.x 构建时，请检查以下兼容性与配置变更，以及 [发布说明](https://github.com/JetBrains/intellij-platform-gradle-plugin/releases)。

### 最低版本要求 {id="minimum-versions"}

最低支持版本在这些发布版本中发生变化：

| Gradle 插件版本 | 最低 Gradle 版本 | IntelliJ 平台的最低目标版本 |
|-----------------------|----------------|----------------------------------|
| `2.0.0` | `8.2` | `2022.3` |
| `2.2.0` | `8.5` | `2022.3` |
| `2.7.1` | `8.6` | `2022.3` |
| `2.10.0` | `8.13` | `2022.3` |
| `2.12.0` | `9.0.0` | `2022.3` |
| `2.14.0` | `9.0.0` | `2023.3` |

运行 Gradle 的 JVM 与目标 IDE 所需的 Java 版本是两个独立的要求。
请参阅 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md)。

### 依赖项和缓存配置 {id="dependency-and-cache-configuration"}

#### 模块打包 {id="module-packaging"}

<secondary-label ref="gradle-plugin-changed-2.7.0"/>

`pluginModule(project(...))` 在插件分发中将一个独立的 JAR 包打包到 <path>lib/modules/</path> 下。
要将模块合并到主插件 JAR 中，请使用 `pluginComposedModule(project(...))`。

#### 项目缓存根目录 {id="project-cache-root"}

<secondary-label ref="gradle-plugin-changed-2.8.0"/>

[`intellijPlatform.caching.path`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-path) 是只读的。
通过 [`org.jetbrains.intellij.platform.intellijPlatformCache`](tools_intellij_platform_gradle_plugin_gradle_properties.md#intellijPlatformCache) 配置项目缓存根目录，而不是通过赋值给 `caching.path`。

#### 已移除的依赖 API {id="removed-dependency-apis"}

<secondary-label ref="gradle-plugin-changed-2.12.0"/>

已弃用的位置参数 `useInstaller` 和 `productMode` 已从依赖项辅助类中移除。
请在配置块中设置它们：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%") {
      useInstaller = false
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    intellijIdea('%ijPlatform%') {
      useInstaller = false
    }
  }
}
```

</tab>
</tabs>

在 `2.12.0` 中移除的其他已弃用 API 包括：

| 已移除的 API | 替代方案 |
|-------------|-------------|
| `intellijPlatform.cachePath` | 只读的 `intellijPlatform.caching.path`；请使用上述 Gradle 属性配置根目录 |
| 依赖配置 `useCustomCache` | `useCache` |
| `instrumentationTools()` | 自动编译器依赖；使用 `javaCompiler(version)` 来覆盖它 |
| `intellijPlatform.verifyPlugin` | `intellijPlatform.pluginVerification` |
| `pluginVerification.ides.ide()` / `ides()` | `create()` 或 `select()` |
| `aqua()` / `writerside()` | 已停用的目标产品；依赖辅助类已不可用 |

`org.jetbrains.intellij.platform.migration` 插件及其遗留的 stub 任务类，包括 `RunPluginVerifierTask`，也在 `2.12.0` 中被移除。

### 默认值变更 {id="changed-defaults"}

#### 上限兼容版本 {id="upper-compatibility-bound"}

<secondary-label ref="gradle-plugin-changed-2.6.0"/>

`ideaVersion.untilBuild` 没有默认值。
显式配置的值仍会写入 <path>plugin.xml</path>。

#### 最小兼容构建版本 {id="minimum-compatible-build"}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

`sinceBuild` 默认为目标 IDE 的主版本号，例如 `243`，而非主/次版本对。
显式配置的值仍会写入 <path>plugin.xml</path>。

#### 沙箱容器 {id="sandbox-container"}

<secondary-label ref="gradle-plugin-changed-2.12.0"/>

默认沙箱容器为 <path>.intellijPlatform/sandbox/</path>，位于构建目录之外。
使用 [`cleanSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#cleanSandbox)，而非 `clean`，来移除这些持久沙箱。

#### 按项目配置的沙箱路径 {id="per-project-sandbox-paths"}

<secondary-label ref="gradle-plugin-changed-2.13.0"/>

沙箱路径也包含项目名称。

#### 工具链与验证 {id="toolchain-and-verification"}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

- Java 工具链的语言版本遵循目标平台，除非被覆盖，且在未配置明确目标时，会自动选择推荐的验证器 IDE。
  签名和发布凭据默认使用 `CERTIFICATE_CHAIN`、`PRIVATE_KEY`、`PRIVATE_KEY_PASSWORD` 和 `PUBLISH_TOKEN` 环境变量。

#### 验证器失败等级 {id="verifier-failure-levels"}

<secondary-label ref="gradle-plugin-changed-2.15.0"/>

默认的验证器失败等级也包含内部 API 和仅重写 API 的使用。

#### 产品发布元数据 {id="product-release-metadata"}

<secondary-label ref="gradle-plugin-changed-2.18.0"/>

产品发布元数据使用 JSON 格式；自定义 Android Studio 发布镜像必须不再提供 XML。
`productsReleasesJetBrainsIdesUrl` 属性已被移除，改用 [`productsReleasesCdnBuildsUrl`](tools_intellij_platform_gradle_plugin_gradle_properties.md#productsReleasesCdnBuildsUrl)。

#### 安全沙箱运行时依赖 {id="sandbox-runtime-dependencies"}

<secondary-label ref="gradle-plugin-changed-2.19.0"/>

Kotlin 标准库和协程依赖默认从沙箱运行时类路径中排除。
设置插件也默认将 `kotlin.stdlib.default.dependency` 设置为 `false`，除非明确配置。

### 任务配置变更 {id="task-configuration-changes"}

#### 分离模式 {id="split-mode"}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

[`pluginInstallationTarget`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginInstallationTarget) 替代了 `splitModeTarget`，后者仍作为已弃用的兼容别名保留。
专用的 [`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend) 和 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend) 任务可以分别启动两个进程。

#### 分发归档和安装设置 {id="distribution-archives-and-setup"}

<secondary-label ref="gradle-plugin-changed-2.19.0"/>

- 在 `2.19.0` 中，`PublishPluginTask.archiveFile` 已被 [`archiveFiles`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-archiveFiles) 替换，以支持多个原生分发版本。
  原生变体归档在发布前不会自动签名。
- 无操作的 `setupDependencies` 任务在 `2.19.0` 中被移除；请按照 [上述内容](#setupdependencies) 中描述的方式移除旧的 IDE 任务激活引用。

#### 插件验证运行时 {id="plugin-verifier-runtime"}

<secondary-label ref="gradle-plugin-changed-2.19.0"/>

插件验证默认使用每个 IDE 的内置运行时。
将 [`pluginVerification.useBundledRuntime`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-useBundledRuntime) 设置为 `false` 可以使用构建运行时。
显式赋值给 [`verifyPlugin.useBundledRuntime`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-useBundledRuntime) 任务属性将优先于扩展值。

#### UI 测试和内置插件类路径 {id="ui-tests-and-bundled-plugin-classpaths"}

<secondary-label ref="gradle-plugin-changed-2.20.0"/>

- 预配置的 Starter UI 任务名为 [`testUi`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi)，并使用 <path>src/testUi</path>。
  自定义任务容器仍为 `intellijPlatformTesting.testIdeUi`。
- 在 `2.20.0` 中，`testIdeBundledPluginsClasspathEnabled` 已被移除；内置插件始终会包含在测试类路径中。
  使用 [`testIdeBundledPluginsClasspathExcludes`](tools_intellij_platform_gradle_plugin_gradle_properties.md#testIdeBundledPluginsClasspathExcludes) 进行可选排除。
  所需及显式声明的插件依赖关系得以保留。

### 编译集成 {id="compiled-integrations"}

<secondary-label ref="gradle-plugin-changed-2.20.1"/>

`org.jetbrains.intellij.platform.gradle.extensions.IntelliJPlatformTestingExtension.CommonParameters.getBuildDependencies()` 现在返回公共 Gradle `org.gradle.api.tasks.TaskDependency`。
之前返回的是内部 `org.gradle.api.internal.tasks.DefaultTaskDependency`。
前一个具体返回 JVM 方法签名已被移除。
请重新编译常规插件和其他依赖该签名的编译集成，以避免 `NoSuchMethodError`。
将使用 `DefaultTaskDependency` 特定方法的源代码迁移到公共 Gradle API。
仅使用测试 DSL 的普通构建脚本通常不受影响。
