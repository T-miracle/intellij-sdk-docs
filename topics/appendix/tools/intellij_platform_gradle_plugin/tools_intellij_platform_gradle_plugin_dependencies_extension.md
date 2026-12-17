<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 依赖扩展

<link-summary>IntelliJ Platform Gradle Plugin dependencies 扩展点。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

IntelliJ Platform Gradle Plugin 通过应用一个嵌套的 `dependencies {}` 扩展来增强 `dependencies.intellijPlatform {}` 配置块。

该类提供了添加到不同 IntelliJ 平台 [产品](#default-target-platforms) 及管理 [本地](#custom-target-platforms) 依赖的方法。

它还包含添加 [插件](#plugins)（包括内置）、[JetBrains 运行时](#java-runtime)，以及像 IntelliJ 插件验证器和市场 ZIP 签名工具这样的 [工具](#tools) 方法。

> 相应的必需仓库必须在 `repositories {}` 部分中定义，参阅 [](tools_intellij_platform_gradle_plugin_repositories_extension.md)。
>
{style="note"}

**示例：**

- 配置 Maven Central 和 [`defaultRepositories()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories)
- 目标 IntelliJ IDEA%ijPlatform%
- 添加对内置 Java 插件的依赖
- 添加 JUnit4 测试依赖
- 添加 JUnit4 测试框架，用于使用 JUnit4 测试插件

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%")

    bundledPlugin("com.intellij.java")

    testFramework(TestFrameworkType.Platform)
  }

  testImplementation("junit:junit:4.13.2")
  // other dependencies, e.g., 3rd-party libraries
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea '%ijPlatform%'

    bundledPlugin 'com.intellij.java'

    testFramework TestFrameworkType.Platform.INSTANCE
  }

  testImplementation 'junit:junit:4.13.2'
  // other dependencies, e.g., 3rd-party libraries
}
```

</tab>
</tabs>


## 目标平台 {id="target-platforms"}

> 主开发配置中仅声明一个目标 IntelliJ 平台依赖。
>
{style="warning"}

所有产品辅助类均接受 `version` 作为 `String` 或 `Provider<String>`，并可选地接受依赖配置回调。

### 默认目标平台 {id="default-target-platforms"}

<secondary-label ref="gradle-plugin-intellij-idea-2.9.0"/>
<secondary-label ref="gradle-plugin-pycharm-2.10.0"/>

请参阅 [](#custom-target-platforms) 以了解非默认目标。

| 函数                                 | 说明                                                      |
|------------------------------------------|------------------------------------------------------------------|
| `androidStudio(version, configure = {})` | [Android Studio](android_studio.md)                              |
| `clion(version, configure = {})`         | [CLion](clion.md)                                                |
| `datagrip(version, configure = {})`      | [DataGrip](data_grip.md)                                         |
| `dataspell(version, configure = {})`     | [DataSpell](https://www.jetbrains.com/dataspell/)                |
| `fleetBackend(version, configure = {})`  | [Fleet](https://www.jetbrains.com/fleet/) 后端                |
| `gateway(version, configure = {})`       | [Gateway](https://www.jetbrains.com/remote-development/gateway/) |
| `goland(version, configure = {})`        | [GoLand](goland.md)                                              |
| `intellijIdea(version, configure = {})`  | [IntelliJ IDEA](idea.md)                                         |
| `mps(version, configure = {})`           | [MPS](https://www.jetbrains.com/mps/)                            |
| `phpstorm(version, configure = {})`      | [PhpStorm](phpstorm.md)                                          |
| `pycharm(version, configure = {})`       | [PyCharm](pycharm.md)                                            |
| `rider(version, configure = {})`         | [Rider](rider.md)                                                |
| `rubymine(version, configure = {})`      | [RubyMine](rubymine.md)                                          |
| `rustRover(version, configure = {})`     | [RustRover](https://www.jetbrains.com/rust/)                     |
| `webstorm(version, configure = {})`      | [WebStorm](webstorm.md)                                          |

说明：
- 写入端（`WRS`）已弃用，不再作为 IntelliJ 平台的目标。
- Aqua（`QA`）已弃用，不再作为 IntelliJ 平台的目标。
- IntelliJ IDEA 社区版（`IC`）和终极版（`IU`）的旧版辅助类在 2025.3 之前版本中仍可用。
- PyCharm 社区版（`PC`）和专业版（`PY`）的旧版辅助类在 2025.3 之前版本中仍可用。

### 旧版目标平台辅助类 {id="legacy-target-platform-helpers"}

以下辅助类仍可用于解析 2025.3 之前的版本产品线：

| 函数                                         | 说明                                                      |
|--------------------------------------------------|------------------------------------------------------------------|
| `intellijIdeaCommunity(version, configure = {})` | IntelliJ IDEA 社区版（`IC`）适用于 2025.3 之前的版本。 |
| `intellijIdeaUltimate(version, configure = {})`  | IntelliJ IDEA 终极版（`IU`）适用于 2025.3 版本之前的版本。  |
| `pycharmCommunity(version, configure = {})`      | PyCharm 社区版（`PC`）适用于 2025.3 之前的版本。       |
| `pycharmProfessional(version, configure = {})`   | PyCharm 专业版（`PY`）适用于 2025.3 版本之前的版本。    |

### 自定义目标平台 {id="custom-target-platforms"}

| 函数                                | 说明                                                                                                                                |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| `create(type, version, configure = {})` | 添加一个可配置的 IntelliJ 平台依赖。参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesParametrizePlatform)。 |
| `create(configure)`                      | 添加一个完全通过 `Action<IntelliJPlatformDependencyConfiguration>` 配置的依赖。                                          |
| `create(configuration)`                  | 从现有的 `IntelliJPlatformDependencyConfiguration` 添加依赖。                                                                |
| `local(localPath)`                      | 添加对本地 IntelliJ 平台实例的依赖。参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。       |
| `local(localPath, configurationName)`    | 将本地 IntelliJ 平台依赖添加到指定的配置中。此重载需要一个 `Provider<*>` 用于 `localPath`。                 |

对于 `create(type, version)`，`type` 可接受一个 [`IntelliJPlatformType`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType) 或产品代码如 `"IU"`。
支持的参数组合为直接类型和版本、直接类型和版本提供者，或两个参数的提供者。
使用 `create { ... }` 时，在配置回调中设置 `type` 和 `version`。
JetBrains 客户端没有专用的产品辅助类；请使用 `create(IntelliJPlatformType.JetBrainsClient, version)` 或请求 `ProductMode.FRONTEND`。

`local(localPath)` 接受一个 `String`、`File`、`Path`、`Directory`，或提供这些类型之一的提供者。
路径必须指向一个已存在的 IDE 安装目录，而不是归档文件。
在 macOS 上，以 <path>.app</path> 结尾的路径会被解析为其 <path>Contents</path> 目录。
默认情况下，依赖项会被添加到 `intellijPlatformLocal` 中。
自定义 `configurationName` 重载会改变依赖项的目标位置，而不会修改主平台请求配置。

### 依赖配置参数 {id="dependency-configuration-parameters"}

目标平台辅助类上的可选 `configure` 回调用于配置
[`IntelliJPlatformDependencyConfiguration`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformDependencyConfiguration):

| 参数      | 类型                            | 说明                                                                                                                                                                                |
|----------------|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `type`         | `Property<IntelliJPlatformType>` | 目标产品。由产品辅助类或 `type` 参数的 `create()` 设置。                                                                                                         |
| `version`      | `Property<String>`              | IntelliJ 平台版本。由辅助类的 `version` 参数设置。                                                                                                                     |
| `productMode`  | `Property<ProductMode>`         | 请求的产品模式。默认值：`ProductMode.MONOLITH`。                                                                                                                               |
| `useInstaller` | `Property<Boolean>`             | 选择一个 IDE 安装程序（`true`）或 Maven 构件（`false`）。未设置时使用产品默认值；大多数产品使用安装程序，而 Rider 使用多操作系统 ZIP 构件。                           |
| `useCache`     | `Property<Boolean>`             | 使用管理的 IDE 缓存，而不是 Gradle 缓存。继承 [`intellijPlatform.caching.ides.enabled`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-ides-enabled)。 |

所有属性支持直接值和 `Provider` 实例的赋值。
管理缓存的位置由 [`intellijPlatform.caching.ides.path`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-ides-path) 配置。

当 `productMode = ProductMode.FRONTEND` 时，依赖项会解析匹配的 JetBrains 客户端安装程序，无论 `useInstaller` 如何。
当 `splitMode` 启用或请求非 `MONOLITH` 的 `productMode` 时，即使 `useCache` 被禁用，IDE 也会被提取到管理的 IDE 缓存中。

参阅：

- [Types: `IntelliJPlatformType`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType)
- [Types: `ProductMode`](tools_intellij_platform_gradle_plugin_types.md#ProductMode)

## 目标版本 {id="target-versions"}

{#target-versions}

IntelliJ Platform Gradle Plugin 允许在开发中使用两种 IntelliJ 平台构件类型：安装程序和多操作系统 ZIP 构件。
安装程序是大多数产品的默认选择，而 Rider 默认使用多操作系统归档文件。
插件目前会警告关于 Rider 安装程序（`useInstaller = true`）；保留归档默认设置。
并非每个产品都提供两种格式；请参阅 [`IntelliJPlatformType`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType) 参考文档。
Fleet Backend 仅提供 Maven 归档坐标，无法作为安装程序解析。
使用 `useInstaller = false` 用于 Fleet Backend。

### 最新安装程序 {id="latest-installer"}

使用 `"latest"` 作为平台版本，例如 `intellijIdea("latest")`，以选择请求的产品类型中最新的安装程序。
选择器会跨所有发布渠道比较构建号，因此结果可能是 EAP 版本而非稳定版本。
此选择器需要 `useInstaller = true`；无法与多操作系统归档一起使用。
当使用管理的 IDE 缓存时，它会接收解析出的具体版本，而不是 `"latest"`。

### 安装程序 {id="target-versions-installers"}

{#target-versions-installers}

当声明对 IntelliJ 平台的依赖项使用 `useInstaller = true` 时，IDE 安装程序会被解析。
IntelliJ 平台安装器是最终分发版本，供最终用户在本地机器上安装和运行 IDE 使用。
这些构件是从 JetBrains 下载 CDN（download.jetbrains.com）或 Android Studio CDN 解析的。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea '%ijPlatform%'
  }
}
```

</tab>
</tabs>


可通过执行 [`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases) 任务列出可用的安装器。
安装器下载 URL 由产品发布元数据解析获得。

IntelliJ 平台安装器是操作系统和架构特定的，并包含捆绑的 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md)。
也可使用发布的 EAP 安装器。

为应用所需仓库，可使用 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories) 或显式 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-platform-installers) 辅助工具。

### 多操作系统归档 {id="target-versions-multi-os-archives"}

{#target-versions-multi-os-archives}

仍然可以使用从 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-maven-repositories) 解析的多操作系统 ZIP 归档。

为启用解析此类构件，需在辅助工具配置中通过设置 `useInstaller = false` 退出安装器依赖：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  intellijPlatform {
    defaultRepositories()
  }
}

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
repositories {
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%") {
      useInstaller = false
    }
  }
}
```

</tab>
</tabs>


多操作系统归档文件不包含 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md)，这些是运行 IDE 本地、执行测试及其他关键操作所必需的。
自动 [运行时依赖](#java-runtime) 在 IDE 声明了运行时版本时，会使用该版本。
JetBrains 运行时仓库也必须进行配置，可通过 `defaultRepositories()` 或 `jetbrainsRuntime()` 仓库辅助工具完成。
如果 IDE 未声明运行时版本，则应使用显式的运行时依赖。

建议依赖安装包版本，但针对 EAP 多操作系统归档进行目标设置，有助于确保插件在即将发布的 IDE 版本中正常运行。

为应用所需仓库，可使用 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories) 或显式 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-maven-repositories) 辅助工具。

### 最新版本 {id="target-versions-latest"}

{#target-versions-latest}

将基于安装包的 IntelliJ 平台依赖项的版本设置为 `"latest"`（或 `Constraints.LATEST_VERSION` 常量），以获取请求平台类型下最新的可用版本。
版本从所有渠道的发布列表中根据请求类型解析，选择构建号最高的匹配发布版本：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.Constants.Constraints

dependencies {
  intellijPlatform {
    intellijIdea("latest")
    // or:
    intellijIdea(Constraints.LATEST_VERSION)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    intellijIdea 'latest'
  }
}
```

</tab>
</tabs>

`"latest"` 版本仅适用于安装程序分发版（默认 `useInstaller = true`）；将其与 `useInstaller = false` 组合会导致构建失败。

相同的版本值可用于 [自定义测试配置](tools_intellij_platform_gradle_plugin_testing_extension.md) 注册到 `intellijPlatformTesting` 中：

```kotlin
val runLatestIde = intellijPlatformTesting.runIde.register("runLatestIde") {
  type = IntelliJPlatformType.IntellijIdea
  version = "latest"
}
```

> 由于解析出的版本遵循最新发布版本，所使用的 IntelliJ 平台版本可能随时间变化，从而影响构建的可重现性。
>
{style="warning"}

## 插件 {id="plugins"}

请确保定义了所需的 [插件仓库](tools_intellij_platform_gradle_plugin_repositories_extension.md#plugin-repositories) 以访问非内置插件。

参阅：

- [](plugin_dependencies.md)

> 根据目标插件是否与目标平台内置，使用正确的函数。
>
{title="内置插件与非内置插件的区别"}

### 内置插件 {id="bundled-plugin"}

使用 `bundledPlugin(id)` 或 `bundledPlugins(ids)` 在当前目标 IntelliJ 平台中添加对内置插件的依赖。
内置插件 ID 列表可通过 [`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins) 任务获取。

| 函数              | 说明                                    |
|-----------------------|------------------------------------------------|
| `bundledPlugin(id)`   | 添加对一个内置插件的依赖。         |
| `bundledPlugins(ids)` | 添加对多个内置插件的依赖。 |

单数辅助方法接受一个 `String` 或 `Provider<String>`。
复数辅助方法接受可变参数、一个 `List<String>` 或一个 `Provider<List<String>>`。
所需的内置插件和模块依赖会进行传递性解析。

### 内置模块 {id="bundled-modules"}

使用 `bundledModule(id)` 或 `bundledModules(ids)` 来添加对 IntelliJ 平台内置模块的依赖。
当需要在类路径中包含特定平台模块时，此方法非常有用。
`id` 的值可以是内置模块 ID，或目标 IDE 导出的模块别名，例如 `com.intellij.modules.vcs`。

| 函数              | 说明                                                 |
|-----------------------|-------------------------------------------------------------|
| `bundledModule(id)`   | 添加对一个内置模块或模块别名的依赖。      |
| `bundledModules(ids)` | 添加对多个内置模块或别名的依赖。   |

单数辅助方法接受一个 `String` 或 `Provider<String>`。
复数辅助方法接受可变参数、一个 `List<String>` 或一个 `Provider<List<String>>`。
使用模块助手而不是 `bundledPlugin()`，当请求的入口是一个无插件归档的类路径支持模块时。

### 非内置插件 {id="non-bundled-plugin"}

使用 `plugin(notation)` 或 `plugins(notations)` 来添加对非内置插件的依赖（例如，托管在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上）。

参数 `notation` 使用以下格式：

- `pluginId:version` 或
- `pluginId:version@channel`.

或者使用：
- `plugin(id, version, group)`——其中 `group` 可以定义一个发布渠道，如 `@eap`，或完整的Maven坐标组（默认为 `com.jetbrains.plugins`）。这些参数可以是直接字符串或字符串提供者。
- `plugins(vararg notations)`、`plugins(List<String>)` 或 `plugins(Provider<List<String>>)`——用于多个插件。

对于单独参数形式，`id` 和 `version` 必须都是直接字符串，或都是字符串提供者。
如果提供了 `group`，则该参数也应使用相同的形式。

`group` 参数还可以通过在值前加上 `@` 字符来描述发布渠道，例如 `@eap` 或 `@nightly`。
渠道值用于前缀 JetBrains Marketplace 组并构建 `nightly.com.jetbrains.plugins`。

如果显式定义，可与任何自定义插件仓库一起使用，例如 `org.acme.plugins`。

| 函数                                        | 说明                                                                 |
|-------------------------------------------------|-----------------------------------------------------------------------------|
| `plugin(id, version, group, configure = {})`      | 添加对插件的依赖。`group` 默认为 `com.jetbrains.plugins`。 |
| `plugin(notation, configure = {})`               | 使用 `String` 或 `Provider<String>` 语法添加依赖。           |
| `plugins(notations)`                             | 在不使用配置回调的情况下添加对多个插件的依赖。     |

#### 插件库排除 {id="plugin-library-exclusions"}
{#plugin-library-exclusions}

<primary-label ref="gradle-plugin-2.19.0"/>

<p id="excluding-plugin-bundled-libraries">
非内置插件可能在其 <path>lib/</path> 和 <path>lib/modules/</path> 目录中包含与目标 IntelliJ 平台或开发插件提供的库冲突的库。
</p>

`plugin()` 和 `testPlugin()` 上的可选 `configure` 回调接受一个 `Action<IntelliJPlatformPluginConfiguration>`。
可用于使用 Gradle 的 Ant 风格模式排除打包库，相对于插件的 <path>lib/</path> 和 <path>lib/modules/</path> 目录，例如 `jena-*.jar`：

| 函数                                  | 说明                                               |
|-------------------------------------------|-----------------------------------------------------------|
| `excludeBundledLibrary(pattern)`           | 从声明的插件中排除匹配的库文件。 |
| `excludeBundledLibraries(vararg patterns)` | 增加了多个库排除模式。                |

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    plugin("org.example.plugin:1.0") {
      excludeBundledLibrary("jena-*.jar")
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    plugin('org.example.plugin:1.0') {
      excludeBundledLibrary('jena-*.jar')
    }
  }
}
```

</tab>
</tabs>

排除规则适用于插件的类路径及其沙箱副本，包括位于 <path>lib/modules/</path> 下的匹配库。
规则与插件 ID 相关联，不会排除其他插件的库。
对同一插件 ID 声明的模式在构建范围内合并。
被过滤的插件必须保留有效的插件描述文件；若排除包含该描述文件的 JAR 文件，则会失败。

在 Groovy 中，使用带回调的单独参数形式需要显式指定 `group` 参数，例如，
`plugin('org.example.plugin', '1.0', 'com.jetbrains.plugins') { ... }`.
上述的语法形式不需要额外参数。

相同的配置块也适用于测试作用域 [`testPlugin()`](#test-scope-plugin-and-module-helpers) 辅助功能。

### 兼容插件 {id="compatible-plugins"}

提供自动选择与当前配置的 IntelliJ 平台兼容版本的辅助功能，通过请求 JetBrains Marketplace API 实现。
这些辅助功能处于孵化阶段。

这些功能会将插件版本与通过此扩展配置的目标平台进行匹配。
请确保已定义所需的 [插件仓库](tools_intellij_platform_gradle_plugin_repositories_extension.md#plugin-repositories)。

| 函数                 | 说明                                       |
|--------------------------|---------------------------------------------------|
| `compatiblePlugin(id)`   | 添加对兼容插件的依赖。         |
| `compatiblePlugins(ids)` | 添加对多个兼容插件的依赖。 |

单数辅助方法接受一个 `String` 或 `Provider<String>`。
复数辅助方法接受可变参数、一个 `List<String>` 或一个 `Provider<List<String>>`。
如果 JetBrains Marketplace 无法为请求的插件 ID 提供兼容更新，则解析失败。

### 多模块设置 {id="multi-module-setup"}

在处理多模块项目时，使用 `pluginComposedModule(dependency)` 来添加对需要打包到主插件 JAR 中的插件模块的依赖。
这将生成一个包含所有子模块类的单个插件 JAR 文件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
pluginComposedModule(implementation(project(":submodule")))
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
pluginComposedModule(implementation(project(':submodule')))
```

</tab>
</tabs>

为了使用插件模型 v2，请使用 `pluginModule(dependency)`，它会将子模块的 JAR 移动到 `lib/modules/` 子目录中。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
pluginModule(implementation(project(":submodule")))
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
pluginModule(implementation(project(':submodule')))
```

</tab>
</tabs>

两个辅助功能都接受 Gradle `Dependency`；一个 `null` 依赖会被忽略。

### 内置插件 {id="local-plugin"}

使用 `localPlugin(localPath)` 为本地 IntelliJ 平台插件添加依赖。
它接受一个 `String`、`File` 或 `Directory`，指向插件目录或归档文件，或一个提供 `String`、`File`、`Path` 或 `Directory` 的提供者。
`localPlugin(dependency)` 重载接受一个 Gradle `ProjectDependency`。

## 测试 {id="testing"}

使用 `testFramework()` 或 `testFrameworks()` 显式添加 [测试框架](testing_plugins.md) 库及其测试基类。
对于通用的 IntelliJ 平台测试，使用 `TestFrameworkType.Platform`：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

dependencies {
  intellijPlatform {
    testFramework(TestFrameworkType.Platform)
  }

  testImplementation("junit:junit:4.13.2")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

dependencies {
  intellijPlatform {
    testFramework TestFrameworkType.Platform.INSTANCE
  }

  testImplementation 'junit:junit:4.13.2'
}
```

</tab>
</tabs>

参阅 [`TestFrameworkType`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType) 参考文档以了解其他测试框架，
例如 `Plugin.Java` 用于测试基于 Java 的功能。

提供的辅助工具可将基础构件添加到测试类路径或其变体中，例如 Java、Go、ReSharper 等。

| 函数                                          | 说明                                                                                                                                                                      |
|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `testFramework(type, version, configurationName)` | 将请求的 [`TestFrameworkType`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType) 添加到配置中。`version` 和 `configurationName` 为可选。 |
| `testFrameworks(vararg types)`                    | 添加所有请求的测试框架变体，使用与构建兼容的版本。                                                                                                    |
| `testFrameworks(types: List<TestFrameworkType>)` | 在列表中使用构建兼容版本添加所有测试框架变体。                                                                                                  |

`testFramework()` 可接受 `version` 作为 `String` 或 `Provider<String>`。
默认版本选择器是 `Constants.Constraints.CLOSEST_VERSION`；参阅 [依赖版本选择](#dependency-version-selection)。
默认 `configurationName` 是 `intellijPlatformTestDependencies`。
在 Groovy 中，基于提供者的版本重载需要所有三个参数，包括配置名称。
发布的框架依赖项排除了已由目标 IDE 提供的传递性模块。

#### `testFrameworks()`

<primary-label ref="gradle-plugin-2.19.0"/>

可使用 `testFrameworks()` 重载一次性添加多个测试框架变体：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

dependencies {
  intellijPlatform {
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
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.TestFrameworkType

dependencies {
  intellijPlatform {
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
若要请求特定版本或配置，请单独调用 `testFramework()`。
对于 `TestFrameworkType.Bundled`，JAR 直接从 IDE 获取，不使用 `version`。

> 在罕见情况下，当需要内置的 <path>\$PLATFORM_PATH\$/lib/testFramework.jar</path> 库时，
> 使用 [`TestFrameworkType.Bundled`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType) 将其附加。
>
{style="warning"}

与 `Platform` 和 `JUnit5` 测试框架相关的两个已知问题：

- [](tools_intellij_platform_gradle_plugin_faq.md#missing-opentest4j-dependency-in-test-framework)
- [](tools_intellij_platform_gradle_plugin_faq.md#junit5-test-framework-refers-to-junit4)

参阅：

- [Types: `TestFrameworkType`](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType)

### 测试范围内的插件和模块辅助工具 {id="test-scope-plugin-and-module-helpers"}

该扩展还提供了添加仅用于测试的依赖项的辅助工具：

| 函数                         | 说明                                                                                                     |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------|
| `testPlugin(notation, configure = {})` | 使用 `pluginId:version` 或 `pluginId:version@channel` 语法为非内置插件添加测试依赖。 |
| `testPlugin(id, version, group, configure = {})` | 为插件添加测试依赖。`group` 默认值为 `com.jetbrains.plugins`。                  |
| `testPlugins(vararg notations)`  | 为多个非内置插件添加测试依赖。                                                         |
| `testBundledPlugin(id)`          | 通过 ID 为内置插件添加测试依赖。                                                               |
| `testBundledPlugins(vararg ids)` | 通过 ID 为多个内置插件添加测试依赖。                                                      |
| `testLocalPlugin(localPath)`     | 为本地插件添加测试依赖；可接受路径或项目依赖。                               |
| `testBundledModule(id)`          | 为特定的内置平台模块或模块别名添加测试依赖。                                  |
| `testBundledModules(vararg ids)` | 为多个内置平台模块或别名添加测试依赖。                                        |

`testPlugin()` 支持与 `plugin()` 相同的直接字符串、提供者以及 [库排除](#plugin-library-exclusions) 重载形式。
`testPlugins()`、`testBundledPlugins()` 和 `testBundledModules()` 每个都接受可变参数、列表，或列表的提供者。
单数形式的内置辅助方法接受字符串或字符串的提供者。
`testLocalPlugin()` 接受与 `localPlugin()` 相同的路径类型和项目依赖重载；它没有列表重载。
`testPlugin(...)` 的辅助方法还接受与 [`plugin(...)`](#excluding-plugin-bundled-libraries) 相同的配置块，用于排除插件中捆绑的库。

## 砂箱运行时类路径 {id="sandbox-runtime-classpaths"}
{#sandbox-runtime-classpaths}

插件使用专用的可解析配置，用于将依赖项复制到沙箱中开发插件的 <path>lib/</path> 目录：

| 配置                                    | 说明                                                                                                                                                                                   |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `intellijPlatformSandboxRuntimeClasspath`        | 扩展项目的 `runtimeClasspath`，并为常规沙箱（如由 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 创建的沙箱）提供运行时依赖项。 |
| `intellijPlatformTestSandboxRuntimeClasspath`    | 扩展 `intellijPlatformSandboxRuntimeClasspath` 和 `intellijPlatformTestRuntimeClasspath`，并为由 [`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox) 创建的测试沙箱提供运行时依赖项。 |

从任一配置中排除依赖项只会改变相应沙箱的内容。
它不会从项目的编译、运行时或测试类路径中移除该依赖项。
因为测试沙箱配置扩展了常规沙箱配置，添加到 `intellijPlatformSandboxRuntimeClasspath` 中的排除项同时适用于常规和测试沙箱。
当需要排除项仅适用于测试沙箱时，请配置 `intellijPlatformTestSandboxRuntimeClasspath`。

例如，以下配置使 Joda-Time 可用于插件编译，但阻止其 JAR 被复制到任一沙箱中：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  implementation("joda-time:joda-time:2.8.1")
}

configurations.named("intellijPlatformSandboxRuntimeClasspath") {
  exclude(group = "joda-time", module = "joda-time")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  implementation 'joda-time:joda-time:2.8.1'
}

configurations.named('intellijPlatformSandboxRuntimeClasspath') {
  exclude group: 'joda-time', module: 'joda-time'
}
```

</tab>
</tabs>

默认情况下，两个沙箱配置均排除 `org.jetbrains.kotlin:kotlin-stdlib`、`org.jetbrains.kotlin:kotlin-stdlib-jdk8` 以及 IntelliJ 平台提供的已知 Kotlin 协程模块。
协程排除项涵盖 `org.jetbrains.kotlinx`、`com.intellij.platform` 和 `org.jetbrains.intellij.deps.kotlinx` 组。
将 [`org.jetbrains.intellij.platform.useDefaultSandboxExclusions=false`](tools_intellij_platform_gradle_plugin_gradle_properties.md#useDefaultSandboxExclusions) 设置为排除。

## 原生文件 {id="native-files"}

操作系统和架构特定的原生可执行文件和库通过
[`intellijPlatform.nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants) 配置，而不是单独的依赖辅助工具。
每个目标为其文件暴露一个 `ConfigurableFileCollection`。
请参阅 [`Variant`](tools_intellij_platform_gradle_plugin_types.md#Variant) 以获取支持的操作系统和架构标识符。

## 工具 {id="tools"}

| 函数                                       | 说明                                                                                                                                                                                                                                      |
|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `pluginVerifier()` / `pluginVerifier(version)` | 添加对 [IntelliJ 插件验证器](verifying_plugin_compatibility.md) 的依赖。默认情况下，使用 `Constants.Constraints.LATEST_VERSION` 选择器应用。 |
| `zipSigner()` / `zipSigner(version)`           | 添加对 [市场场 ZIP 签名工具](plugin_signing.md) 的依赖。默认情况下，使用 `Constants.Constraints.LATEST_VERSION` 选择器应用。                 |
| `bundledLibrary(path)`                         | **请参阅下方说明**<p> 添加对当前 IntelliJ 平台内置库 JAR 文件的依赖，例如 <path>lib/annotations.jar</path>。</p>                                                                                                |
| `platformDependency(coordinates, version, configurationName)` | 从 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#intellij-maven-repositories) 添加一个自定义 IntelliJ 平台依赖。`version` 和 `configurationName` 为可选。 |
| `testPlatformDependency(coordinates, version, configurationName)` | 添加对自定义 IntelliJ 平台构件的测试依赖。`version` 和 `configurationName` 为可选。 |

工具版本可接受 `String` 或 `Provider<String>`。
`bundledLibrary()` 路径可接受 `String` 或 `Provider<String>`，且相对于 IDE 安装目录。

对于 `platformDependency()` 和 `testPlatformDependency()`，`coordinates` 是
[`Coordinates`](tools_intellij_platform_gradle_plugin_types.md#Coordinates) 值，而非 Gradle 依赖字符串表示法。
默认版本是目标 IDE 构建分支中最近的、不晚于 IDE 构建版本的版本。
夜间平台依赖使用请求的平台版本；参阅 [依赖版本选择](#dependency-version-selection)。
由目标 IDE 已经提供的传递依赖被排除。

| 辅助功能                     | 默认 `configurationName`          |
|----------------------------|--------------------------------------|
| `platformDependency()`     | `intellijPlatformDependencies`     |
| `testPlatformDependency()` | `intellijPlatformTestDependencies` |

`configurationName` 选择依赖目标；版本选择和传递排除仍使用主目标 IntelliJ 平台。
`version` 参数接受一个 `String` 或 `Provider<String>`。
在 Groovy 中，基于提供者的重载需要所有三个参数，包括 `configurationName`。

> 不要在生产环境中使用 **`bundledLibrary()`**，因为直接访问 IntelliJ 平台库不被推荐。
>
> 仅应在 IntelliJ Platform Gradle Plugin 与最新 IntelliJ 平台类路径变更不一致时作为临时解决方案使用。
>
{style="warning"}

参阅：

- [](verifying_plugin_compatibility.md), [Tasks: `verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)
- [](plugin_signing.md), [Tasks: `signPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin)

### 依赖版本选择 {id="dependency-version-selection"}
{#dependency-version-selection}

工具和平台构件辅助类使用 Gradle 版本约束：

| 选择器                               | 行为                                                                                             | 默认值                                                                                   |
|----------------------------------------|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| `Constants.Constraints.CLOSEST_VERSION` | 限制版本为目标 IDE 的构建分支，不晚于 IDE 构建版本，并优先使用该构建版本。 | `javaCompiler()`, `testFramework()`, `platformDependency()`, `testPlatformDependency()` |
| `Constants.Constraints.PLATFORM_VERSION` | 优先使用请求的平台版本。                                                            | 用于替代 `CLOSEST_VERSION` 的夜间平台依赖。                          |
| `Constants.Constraints.LATEST_VERSION`  | 应用 `prefer("+")`。                                                                               | `pluginVerifier()`, `zipSigner()`                                                              |

显式设置工具或平台构件版本时，使用 Gradle 的 `prefer()` 约束，而非严格的版本锁定。
目标平台 [`"latest"` selector](#latest-installer) 不同：它从产品发布元数据中选择一个具体的安装包。

## Java 运行时 {id="java-runtime"}

使用 `jetbrainsRuntime()` 或 `jetbrainsRuntimeExplicit()` 依赖辅助类，可以加载自定义版本的 JetBrains 运行时。
然而，如果存在，建议依赖 IntelliJ 平台依赖中内置的运行时。

当需要独立运行时，会默认应用 `jetbrainsRuntime()` 辅助类。
它从 IDE 的 <path>dependencies.txt</path> 文件中读取 `runtimeBuild`，若不可用则回退到 `jdkBuild`。
如果无法获取运行时版本，该辅助类不会添加依赖；请使用显式版本或本地运行时替代。

| 函数                                                  | 说明                                                                                                                                                                                                                     |
|-----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <p>`jetbrainsRuntime()`</p>                               | 若从 IntelliJ Maven 仓库解析，会添加对当前 IntelliJ 平台中 [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 版本的依赖。 |
| <p>`jetbrainsRuntime(version, variant, architecture)`</p> | 从如 `21.0.3b446.1` 这样的版本、变体和架构中构建特定操作系统的运行时版本。                                                                                                                   |
| <p>`jetbrainsRuntimeLocal(localPath)`</p>                 | 添加对本地 [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 实例的依赖。                                                                                  |
| <p>`jetbrainsRuntimeExplicit(explicitVersion)`</p>        | 添加对显式版本的 [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 的依赖。                                                                               |

对于 `jetbrainsRuntime(version, variant, architecture)`，默认变体为 `jcef`，默认架构从当前主机检测获取。
`version` 必须使用 `[sdk]b[build]` 格式，例如 `21.0.3b446.1`。
生成的运行时版本使用操作系统标识符 `windows`, `osx`, 或 `linux`，以及标准化的架构标识符，如 `x64` 或 `aarch64`。
Kotlin 允许省略最后两个参数；Groovy 要求提供所有三个参数，其中 `null` 用于选择默认值。
基于提供者的重载接受所有三个参数的提供者。

`jetbrainsRuntimeExplicit()` 接受一个 `String` 或 `Provider<String>`，包含完整的构件版本，例如 `jbr_jcef-21.0.3-linux-x64-b446.1`。
`jetbrainsRuntimeLocal()` 接受一个 `String`、`Path` 或 `Directory`，或一个提供一个 `String`、`File`、`Path` 或 `Directory` 的提供者。

请参阅 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md) 以获取更多详情。

## 代码插桩 {id="code-instrumentation"}

使用 [`instrumentCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode) 任务处理的代码插桩过程需要额外依赖项才能正常工作并正确调整 Java 字节码。
已移除的 `instrumentationTools()` 便捷辅助类不再必要。
如果需要，你仍然可以单独添加并配置依赖项。

`javaCompiler()` 辅助类添加了用于代码插桩的 Java 编译器依赖。
默认情况下，它使用 [最近版本选择器](#dependency-version-selection)。

`javaCompiler()` 辅助类默认启用，并指向与当前使用的 IntelliJ 平台版本相近的工具版本。

| 函数                                              | 说明                         |
|-------------------------------------------------------|-------------------------------------|
| <p>`javaCompiler()`</p><p>`javaCompiler(version)`</p> | 添加对 Java 编译器的依赖。 |

显式的 `version` 接受一个 `String` 或 `Provider<String>`。

- [](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode)

## 语法和解析器生成 {id="grammar-and-parser-generation"}

用于 [](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit) 插件任务的辅助类。

| 函数                                 | 说明                                                                                                              |
|------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| `grammarKit()`<br/>`grammarKit(version)` | 添加了由 [`generateParser`](tools_intellij_platform_gradle_plugin_tasks.md#generateParser) 使用的语法套件依赖。 |
| `jflex()`<br/>`jflex(version)`           | 添加了由 [`generateLexer`](tools_intellij_platform_gradle_plugin_tasks.md#generateLexer) 使用的 JFlex 依赖。         |

两个辅助类都接受显式的版本作为 `String` 或 `Provider<String>`。
无参数形式分别使用 `Constants.Constraints.GRAMMAR_KIT_VERSION` 和 `Constants.Constraints.JFLEX_VERSION`，且在 Kotlin 中可用。
在 Groovy 中，需显式传递版本：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    grammarKit()
    jflex()
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.Constants.Constraints

dependencies {
  intellijPlatform {
    grammarKit(Constraints.GRAMMAR_KIT_VERSION)
    jflex(Constraints.JFLEX_VERSION)
  }
}
```

</tab>
</tabs>

## 组合 UI {id="compose-ui"}

| 函数      | 说明                                                                             |
|---------------|-----------------------------------------------------------------------------------------|
| `composeUI()` | 添加了在 IntelliJ 平台中使用 Compose UI 所需的内置模块。 |

`composeUI()` 处于孵化阶段，并根据目标 IDE 构建来解析内置模块。
下面的行是累计的：

| 目标构建 | 新增模块                                                                                                                                                             |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2024.3+      | `intellij.libraries.skiko`, `intellij.platform.compose`                                                                                                                   |
| 2025.1+      | `intellij.libraries.compose.foundation.desktop`, `intellij.platform.jewel.foundation`, `intellij.platform.jewel.ui`, `intellij.platform.jewel.ideLafBridge`               |
| 2025.3+      | `intellij.libraries.compose.runtime.desktop`                                                                                                                              |

## 依赖排除 {id="dependency-exclusions"}

| 函数                | 说明                                                              |
|-------------------------|--------------------------------------------------------------------------|
| `excludeKotlinStdlib()` | 从依赖中排除传递性的 Kotlin 标准库构件。 |
| `excludeCoroutines()`   | 从依赖中排除传递性的 Kotlin 协程构件。       |

这些是 Gradle 的 `ModuleDependency` 上的顶层 Kotlin 扩展函数，而不是 `dependencies.intellijPlatform` 的方法。
在 Kotlin 中，可在依赖配置回调内导入并调用它们。
在 Groovy 中，导入其生成的静态方法，并显式传递依赖：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.extensions.excludeCoroutines
import org.jetbrains.intellij.platform.gradle.extensions.excludeKotlinStdlib

dependencies {
  implementation("io.kotest:kotest-assertions-core:5.9.1") {
    excludeKotlinStdlib()
    excludeCoroutines()
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import static org.jetbrains.intellij.platform.gradle.extensions.IntelliJPlatformDependenciesExtensionKt.excludeCoroutines
import static org.jetbrains.intellij.platform.gradle.extensions.IntelliJPlatformDependenciesExtensionKt.excludeKotlinStdlib

dependencies {
  implementation('io.kotest:kotest-assertions-core:5.9.1') { dependency ->
    excludeKotlinStdlib(dependency)
    excludeCoroutines(dependency)
  }
}
```

</tab>
</tabs>

`excludeKotlinStdlib()` 涵盖 `org.jetbrains.kotlin:kotlin-stdlib` 和 `org.jetbrains.kotlin:kotlin-stdlib-jdk8`。
`excludeCoroutines()` 涵盖 `kotlinx-coroutines-core`、`kotlinx-coroutines-core-jvm`、`kotlinx-coroutines-jdk8`、`kotlinx-coroutines-debug`，
`kotlinx-coroutines-guava`、`kotlinx-coroutines-slf4j` 和 `kotlinx-coroutines-test` 在 `org.jetbrains.kotlinx`、`com.intellij.platform` 和 `org.jetbrains.intellij.deps.kotlinx` 组中。
这些辅助工具会排除传递性的 Maven 依赖；对于打包在其他插件内的 JAR 文件，请使用 [插件库排除](#plugin-library-exclusions)。

<include from="snippets.topic" element-id="missingContent"/>
