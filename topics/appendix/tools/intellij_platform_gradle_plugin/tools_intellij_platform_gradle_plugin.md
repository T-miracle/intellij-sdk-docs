<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ Platform Gradle Plugin (2.x)

<link-summary>IntelliJ Platform Gradle Plugin 用户与迁移指南。</link-summary>

<tldr id="tldr">

**当前版本**：%intellij-platform-gradle-plugin-version%

**GitHub**: [发布版本与变更日志](https://github.com/JetBrains/intellij-platform-gradle-plugin/releases), [问题跟踪器](https://github.com/JetBrains/intellij-platform-gradle-plugin/issues)

**JetBrains 平台论坛**：[Gradle 构建脚本](https://platform.jetbrains.com/c/intellij-platform/gradle-build-scripts/6) 分类

</tldr>

_IntelliJ 平台 Gradle 插件 2.x_ 是一个 [Gradle](https://docs.gradle.org/current/userguide/userguide.html) 插件，用于构建、测试、验证、配置环境以及发布基于 IntelliJ 的 IDE 插件。
它是 _[](tools_gradle_intellij_plugin.md)_ 的继任者，后者已不再进行主动开发。

了解更多详情，请参阅 [发布公告](https://blog.jetbrains.com/platform/2024/07/intellij-platform-gradle-plugin-2-0/)。

<snippet id="faq">

> 参阅 [](tools_intellij_platform_gradle_plugin_faq.md) 和 [](tools_intellij_platform_gradle_plugin_migration.md)。
>
{title="常见问题"}

</snippet>

## Requirements

当前 IntelliJ Platform Gradle Plugin 2.x 版本需要以下 *最小* 版本：

- IntelliJ 平台：**2023.3**
- Gradle：**9.0.0**

  请参阅 [Gradle 安装指南](https://gradle.org/install/) 了解如何升级。
- Java 运行时：**17**

  请参阅 <control>Gradle JVM</control> 在 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path> 中。

这些是运行 Gradle 插件所需的最低要求。
目标 IDE 可能需要更新的 Java 运行时；插件默认会从目标 IntelliJ 平台配置 Java 工具链的语言版本。
参阅 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md) 和 [平台版本](build_number_ranges.md#platformVersions)。

在升级较旧的 2.x 构建时，请参阅 [](tools_intellij_platform_gradle_plugin_migration.md#upgrading-2-x)。

## 配置 {id="setup"}

> 注意，该插件具有新的 ID `org.jetbrains.intellij.platform`。
>
{style="note"}

为了将 IntelliJ Platform Gradle Plugin 应用于项目，请在 Gradle 构建文件中的 `plugins` 块中添加以下条目：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id 'org.jetbrains.intellij.platform' version '%intellij-platform-gradle-plugin-version%'
}
```

</tab>
</tabs>

### 使用快照版本 {id="using-snapshot-release"}
{collapsible="true" default-state="collapsed"}

要使用该插件的最新快照版本，请在 Gradle 设置文件中添加以下内容：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>settings.gradle.kts</path>
```kotlin
pluginManagement {
  repositories {
    maven("https://central.sonatype.com/repository/maven-snapshots/")
    gradlePluginPortal()
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>settings.gradle</path>
```groovy
pluginManagement {
  repositories {
    maven {
      url 'https://central.sonatype.com/repository/maven-snapshots/'
    }
    gradlePluginPortal()
  }
}
```

</tab>
</tabs>


> 当前 IntelliJ Platform Gradle Plugin 快照版本是 ![Maven 快照](https://img.shields.io/maven-metadata/v?metadataUrl=https%3A%2F%2Fcentral.sonatype.com%2Frepository%2Fmaven-snapshots%2Forg%2Fjetbrains%2Fintellij%2Fplatform%2Fintellij-platform-gradle-plugin%2Fmaven-metadata.xml&label=)
>
> 快照版本发布时具有固定版本号，因此 Gradle 可以使用插件的缓存版本。
>
> 要更新依赖缓存中的所有依赖项，请使用 `--refresh-dependencies` 命令行选项。

### 插件 {id="plugins"}

IntelliJ Platform Gradle Plugin 由 [插件](tools_intellij_platform_gradle_plugin_plugins.md) 组成，可根据具体用途应用。
默认情况下，[](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件（`org.jetbrains.intellij.platform`）应应用于主插件项目模块。

在 [多模块项目](#multi-module-project-structure) 中工作时，必须使用 [模块插件](tools_intellij_platform_gradle_plugin_plugins.md#module)（`org.jetbrains.intellij.platform.module`）而不是仅创建针对主模块的特定任务和配置。

[](tools_intellij_platform_gradle_plugin_plugins.md#settings) 插件（`org.jetbrains.intellij.platform.settings`）允许在 <path>settings.gradle.kts</path> 文件中直接添加与插件开发相关的仓库，如果项目配置涉及 [](#configuration.dependencyResolutionManagement)。

### 在 IDE 中附加源码 {id="attaching-sources-in-the-ide"}

为了在 IDE 中附加 IntelliJ 平台源码，IDE 版本 2023.2 及以上版本必须启用 <control>Download sources</control> 设置。
此选项尊重插件的 [](tools_intellij_platform_gradle_plugin_gradle_properties.md#downloadSources) 属性，该属性默认启用。

<tabs>

<tab title="2023.3+">

在 <ui-path>Settings | Advanced Settings</ui-path> 中，于 <ui-path>Build Tools. Gradle</ui-path> 部分启用选项 <control>Download sources</control>。
然后从 <control>Gradle</control> 工具窗口调用 <control>Reload All Gradle Projects</control> 操作。

</tab>

<tab title="2023.2">

在 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path> 中启用 <control>Download sources for dependencies</control>。
然后从 <control>Gradle</control> 工具窗口中调用 <control>Reload All Gradle Projects</control> 操作。

</tab>

<tab title="早期版本">

无需额外的 IDE 设置。

</tab>

</tabs>

在 IDE 中附加源代码的操作由 _Plugin DevKit_ 插件处理，因此建议始终使用最新的 IDE 版本。

如果打开的编译类文件本地没有源码可用，_Plugin DevKit_ 插件将检测相关的源码坐标，并提供一个用于 <control>Download IntelliJ Platform sources</control> 或 <control>Attach \$API_NAME\$ sources</control> 的操作。

## 配置 {id="configuration"}

> 自动补全、快速文档以及其他代码洞察功能可用于许多扩展函数和属性。
>
{title="查看配置选项"}

### 配置仓库 {id="configuration.repositories"}

{#configuration.repositories}

IntelliJ Maven 仓库（参见 [](intellij_artifacts.md)）为发布 Maven 分发的产品提供 Maven 分发包。
可用的分发版本因产品和格式而异；参见 [`IntelliJPlatformType` product table](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType) 中的 Maven 和安装器坐标。
IntelliJ Maven 仓库有三种变体：

- 发布版
- 快照版
- 夜间版（仅部分构件）

<include from="tools_intellij_platform_gradle_plugin_repositories_extension.md" element-id="recommendedCallout"/>

**示例 2：**

使用 IntelliJ 平台的发布版本构建插件，并依赖来自 JetBrains Marketplace 的插件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  mavenCentral()

  intellijPlatform {
    localPlatformArtifacts()
    jetbrainsIdeInstallers()
    jetbrainsRuntime()
    releases()
    marketplace()
    intellijDependencies()
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
  mavenCentral()

  intellijPlatform {
    localPlatformArtifacts()
    jetbrainsIdeInstallers()
    jetbrainsRuntime()
    releases()
    marketplace()
    intellijDependencies()
  }
}
```

</tab>
</tabs>


请参阅 [](tools_intellij_platform_gradle_plugin_repositories_extension.md) 了解如何配置额外的仓库。

#### 依赖解析管理 {id="configuration.dependencyResolutionManagement"}

{#configuration.dependencyResolutionManagement}

为了在 Gradle 设置文件中访问 IntelliJ Platform Gradle Plugin 以用于 `dependencyResolutionManagement`，请添加：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>settings.gradle.kts</path>

```kotlin
import org.jetbrains.intellij.platform.gradle.extensions.intellijPlatform

plugins {
  id("org.jetbrains.intellij.platform.settings") version "%intellij-platform-gradle-plugin-version%"
}

dependencyResolutionManagement {
  repositoriesMode = RepositoriesMode.FAIL_ON_PROJECT_REPOS

  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
    }
  }
}
```

</tab>

<tab title="Groovy" group-key="groovy">

<path>settings.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform.settings' version '%intellij-platform-gradle-plugin-version%'
}

dependencyResolutionManagement {
  repositoriesMode = RepositoriesMode.FAIL_ON_PROJECT_REPOS

  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
    }
  }
}
```

</tab>
</tabs>

#### 缓存重定向器 {id="configuration.cacheRedirector"}
{#configuration.cacheRedirector}

某些仓库默认指向 JetBrains 缓存重定向器，以提供更好的资源解析。
然而，如果可用，也可以使用直接的仓库 URL。

为了关闭 JetBrains 缓存重定向器的默认使用，请查看 [](tools_intellij_platform_gradle_plugin_gradle_properties.md#useCacheRedirector)Gradle 属性。

### 配置 IntelliJ 平台 {id="setting-up-intellij-platform"}

依赖项和 [仓库](#configuration.repositories) 通过在 Gradle 构建文件中的 `dependencies {}` 和 `repositories {}` 块内显式声明来处理。

针对 IntelliJ IDEA%ijPlatform% 的最小配置：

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
    intellijIdea("%ijPlatform%")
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
    intellijIdea('%ijPlatform%')
  }
}
```

</tab>
</tabs>

上一个示例中的 `intellijIdea` 是用于向项目添加 IntelliJ 平台依赖项的扩展函数之一。
请参阅 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 以了解如何针对其他 IDE。

> 在声明 IntelliJ 平台依赖项时，默认会解析 IDE 安装器。
> IDE 安装器是操作系统特定的，并包含 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md) 内置组件。
> 可用的发布渠道取决于产品的发布分发版本。
>
> 对于仅支持 Maven 的快照或跨操作系统的归档文件，可通过在依赖项辅助配置中使用 `useInstaller = false` 来排除安装器发布。
>
> **重要：** 非安装包的归档文件不包含 JetBrains 运行时（JBR）；插件会尝试从 IDE 的元数据中解析一个独立的运行时。
>
> 了解更多关于 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions) 的信息。
>
{style="note"}

#### 参数化 IntelliJ 平台依赖 {id="dependenciesParametrizePlatform"}

{#dependenciesParametrizePlatform}

依赖助手接受 Gradle 提供者，允许通过 <path>gradle.properties</path> 配置目标平台：

```properties
platformType = IU
platformVersion = %ijPlatform%
```

以上 Gradle 属性可以在 Gradle 构建文件中通过如下方式引用：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  intellijPlatform {
    val type = providers.gradleProperty("platformType")
    val version = providers.gradleProperty("platformVersion")

    create(type, version)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  intellijPlatform {
    def type = providers.gradleProperty('platformType')
    def version = providers.gradleProperty('platformVersion')

    create(type, version)
  }
}
```

</tab>
</tabs>


`create()` 辅助类也接受 [`IntelliJPlatformType`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType) 类型：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.IntelliJPlatformType

dependencies {
  intellijPlatform {
    val version = providers.gradleProperty("platformVersion")

    create(IntelliJPlatformType.IntellijIdea, version)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.IntelliJPlatformType

dependencies {
  intellijPlatform {
    def version = providers.gradleProperty('platformVersion')

    create(IntelliJPlatformType.IntellijIdea, version)
  }
}
```

</tab>
</tabs>

#### 本地 IntelliJ 平台 IDE 实例 {id="dependenciesLocalPlatform"}

{#dependenciesLocalPlatform}

可以使用 `local` 辅助函数引用本地可用的基于 IntelliJ 的 IDE：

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
    local("/Users/user/Applications/IntelliJ IDEA Ultimate.app")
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
    local '/Users/user/Applications/IntelliJ IDEA Ultimate.app'
  }
}
```

</tab>
</tabs>


<include from="tools_intellij_platform_gradle_plugin_repositories_extension.md" element-id="localPlatformArtifacts_required"/>

### 设置插件依赖 {id="setting-up-plugin-dependencies"}

为了指定对插件的依赖，必须区分内置插件与在 JetBrains Marketplace 中可用的插件。

[](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 提供了一组辅助工具来管理 [插件依赖](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins)：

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

    bundledPlugin("com.intellij.java")
    compatiblePlugin("org.intellij.scala")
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

    bundledPlugin 'com.intellij.java'
    compatiblePlugin 'org.intellij.scala'
  }
}
```

</tab>
</tabs>


<include from="tools_intellij_platform_gradle_plugin_repositories_extension.md" element-id="localPlatformArtifacts_required"/>

### 多模块项目结构 {id="multi-module-project-structure"}

在开发复杂插件时，将代码库拆分为多个子模块通常更为方便。
为了避免子模块被仅属于根模块的特定任务或配置（例如签名、发布或运行插件的任务）所污染，
引入了一个专用的子插件。

基于 IntelliJ 平台的插件项目根模块必须应用主 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件，如下所示：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id 'org.jetbrains.intellij.platform' version '%intellij-platform-gradle-plugin-version%'
}
```

</tab>
</tabs>


包含 IntelliJ 平台依赖插件代码的子模块应使用 [](tools_intellij_platform_gradle_plugin_plugins.md#module) 插件代替：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.intellij.platform.module")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id 'org.jetbrains.intellij.platform.module'
}
```

</tab>
</tabs>

当子模块未声明自己的 `intellijPlatform {}` 依赖目标时，模块项目会继承根项目的 IntelliJ 平台目标。
添加到根项目 `api`、`implementation` 或 `runtimeOnly` 配置中的模块项目依赖，将自动打包为位于 <path>lib/modules/</path> 下的插件模块。
仅在模块的类必须合并到主插件 JAR 中时使用 `pluginComposedModule(dependency)`。


<include from="snippets.topic" element-id="missingContent"/>
