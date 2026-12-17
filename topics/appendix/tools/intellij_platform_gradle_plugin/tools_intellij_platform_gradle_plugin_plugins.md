<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 插件

<link-summary>IntelliJ Platform Gradle Plugin 插件。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

IntelliJ Platform Gradle Plugin 由若干子插件组成，应根据项目结构决定是否应用。

子插件架构允许应用一组特性，例如，为项目子模块提供 IntelliJ 平台依赖，而无需创建不必要的任务。

以下图表描述了随 IntelliJ Platform Gradle Plugin 提供的插件之间的依赖关系。


```mermaid
flowchart TB

    subgraph SETTINGS_LEVEL ["<div style='margin: 5px auto; font-size: 0.8rem'>settings.gradle.kts</div>"]
        Settings("<b>Settings</b>")
    end

    subgraph PROJECT_LEVEL ["<div style='margin: 5px auto; font-size: 0.8rem'>build.gradle.kts</div>"]
        Platform("<b>Platform</b>")
        Module("<b>Module</b>")
        GrammarKit("<b>GrammarKit</b>")
        Base
    end

    Module --> Base
    Platform --> Module & Base
    GrammarKit --> Base

    click Platform "#platform"
    click Module "#module"
    click Settings "#settings"
    click GrammarKit "#grammarkit"
    click Base "#base"

    style Platform stroke-width: 3px
    style Module stroke-width: 3px
    style Settings stroke-width: 3px
    style SETTINGS_LEVEL fill:transparent,stroke:#666,stroke-dasharray: 10 10
    style PROJECT_LEVEL fill:transparent,stroke:#666,stroke-dasharray: 10 10
```

旧版 `org.jetbrains.intellij.platform.migration` 插件在 `2.12.0` 中被移除。
迁移指南仍可作为历史参考使用。


## 平台 {id="platform"}
{#platform}

<link-summary>顶层插件，为基于 IntelliJ 的 IDE 提供所有插件开发工具。</link-summary>

**插件 ID: `org.jetbrains.intellij.platform`**

这是一个顶层插件，为基于 IntelliJ 的 IDE 提供所有插件开发工具。
对于由多个模块构建的插件，将其应用于生成该插件的根项目，并在其子模块中使用 [](#module) 插件。
如果 Gradle 构建包含多个彼此独立打包的插件项目，则应在每个插件项目的根目录中应用此插件；指导原则是按可分发单元划分，而非对整个构建一次性应用。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>build.gradle.kts</path>
```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>build.gradle</path>
```groovy
plugins {
  id 'org.jetbrains.intellij.platform' version '%intellij-platform-gradle-plugin-version%'
}
```

</tab>
</tabs>

### 可用任务 {id="platform-available-tasks"}
{#platform-available-tasks}

也包含从 [](#base-available-tasks) 继承的诊断和导出任务。

[`buildPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#buildPlugin),
[`buildPluginVariants`](tools_intellij_platform_gradle_plugin_tasks.md#buildPluginVariants),
[`buildPluginVariants_<os>_<arch>`](tools_intellij_platform_gradle_plugin_tasks.md#buildPluginVariants-variant-tasks),
[`buildSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#buildSearchableOptions),
[`cleanSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#cleanSandbox),
[`composedJar`](tools_intellij_platform_gradle_plugin_tasks.md#composedJar),
[`generateManifest`](tools_intellij_platform_gradle_plugin_tasks.md#generateManifest),
[`generateSplitModeRunConfigurations`](tools_intellij_platform_gradle_plugin_tasks.md#generateSplitModeRunConfigurations),
[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin),
[`instrumentCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode),
[`instrumentedJar`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentedJar),
[`jarSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#jarSearchableOptions),
[`patchPluginXml`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml),
[`prepareJarSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#prepareJarSearchableOptions),
[`preparePluginVariant_<os>_<arch>`](tools_intellij_platform_gradle_plugin_tasks.md#preparePluginVariant),
[`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox),
[`prepareSandbox_runIde`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-runIde),
[`prepareSandbox_runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-runIde),
[`prepareSandbox_runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-runIde),
[`prepareTest`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTest),
[`prepareTestIdePerformanceSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestIdePerformanceSandbox),
[`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox),
[`printBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledModules),
[`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins),
[`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases),
[`publishPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin),
[`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde),
[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend),
[`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend),
[`runIdeSplitMode`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeSplitMode),
[`signPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin),
[`test`](tools_intellij_platform_gradle_plugin_tasks.md#test),
[`testIdePerformance`](tools_intellij_platform_gradle_plugin_tasks.md#testIdePerformance),
[`testUi`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi),
[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration),
[`verifyPluginSignature`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginSignature),
[`verifyPluginStructure`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginStructure),
[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)

[`testIde`](tools_intellij_platform_gradle_plugin_tasks.md#testIde) 任务类型已预配置，但默认情况下不会注册具有该名称的任务。
通过 [](tools_intellij_platform_gradle_plugin_testing_extension.md#intellijPlatformTesting) 注册命名的测试任务。


## 模块 {id="module"}
{#module}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>
<secondary-label ref="gradle-plugin-composed-module-2.7.0"/>

<link-summary>在多模块架构中，为编译和测试子模块提供更小的功能集。</link-summary>

**插件 ID: `org.jetbrains.intellij.platform.module`**

该插件在多模块架构中为编译和测试子模块提供更小的功能集。

与主插件相比，它省略了 IDE 运行、UI 测试、性能测试、发布、签名、可搜索选项生成以及二进制插件验证任务。
[](tools_intellij_platform_gradle_plugin_testing_extension.md) 可以注册自定义 `testIde` 任务在模块项目中，但不能注册 `runIde`、`testIdeUi` 或 `testIdePerformance` 任务。


<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>settings.gradle.kts</path>

```kotlin
rootProject.name = "..."

include(":submodule")
```

<path>submodule/build.gradle.kts</path>

```kotlin
plugins {
  id("org.jetbrains.intellij.platform.module")
}

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}
```

<path>build.gradle.kts</path>

```kotlin
plugins {
  id("org.jetbrains.intellij.platform") version "%intellij-platform-gradle-plugin-version%"
}

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  implementation(project(":submodule"))

  intellijPlatform {
    intellijIdea("%ijPlatform%")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>settings.gradle</path>

```groovy
rootProject.name = '...'

include ':submodule'
```

<path>submodule/build.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform.module'
}

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}
```

<path>build.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform' version '%intellij-platform-gradle-plugin-version%'
}

repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  implementation project(':submodule')

  intellijPlatform {
    intellijIdea '%ijPlatform%'
  }
}
```

</tab>
</tabs>


当根项目应用了 [](#platform) 插件并声明了目标平台，且模块未配置自己的目标平台时，模块项目会继承根项目的 IntelliJ 平台依赖。
添加到根项目 `api`、`implementation` 或 `runtimeOnly` 配置中的 IntelliJ 平台模块项目的项目依赖，会自动打包到最终插件分发的 `lib/modules/` 目录中。

若要将子模块内容合并到主插件 JAR 文件中，请使用 `pluginComposedModule(project(":submodule"))`。

### 可用任务 {id="module-available-tasks"}
{#module-available-tasks}

也包含从 [](#base-available-tasks) 继承的诊断和导出任务。

[`cleanSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#cleanSandbox),
[`composedJar`](tools_intellij_platform_gradle_plugin_tasks.md#composedJar),
[`generateManifest`](tools_intellij_platform_gradle_plugin_tasks.md#generateManifest),
[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin),
[`instrumentCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode),
[`instrumentedJar`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentedJar),
[`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox),
[`prepareTest`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTest),
[`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox),
[`printBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledModules),
[`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins),
[`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases),
[`test`](tools_intellij_platform_gradle_plugin_tasks.md#test),
[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)


## 设置 {id="settings"}
{#settings}

<secondary-label ref="gradle-plugin-changed-2.20.0"/>

<link-summary>该插件可用于 Gradle 设置文件中。</link-summary>

**插件 ID: `org.jetbrains.intellij.platform.settings`**

如果项目仓库在 <path>settings.gradle.kts</path> 中使用 `dependencyResolutionManagement` 定义，请确保在 <path>settings.gradle.kts</path> 中包含 Settings 插件。

该方法允许在 <path>build.gradle.kts</path> 文件中省略 `repositories {}` 的定义。
请参阅 [](tools_intellij_platform_gradle_plugin.md#configuration.dependencyResolutionManagement) 以获取更多详情。

Settings 插件还会为每个项目默认设置 `kotlin.stdlib.default.dependency` 属性为 `false`，在应用项目插件之前。
这可以防止 Kotlin Gradle 插件自动添加 Kotlin 标准库依赖，以免与 IntelliJ 平台内置的版本发生冲突。
显式配置的 Gradle 属性或已存在的项目额外属性（名称相同）将优先使用，并保持不变。
请参阅 [](using_kotlin.md#kotlin-standard-library) 以获取关于 Kotlin 标准库依赖的更多信息。

Settings 插件还会在每个项目中注册 `composed-jar` 的兼容性规则。
这使得不应用 IntelliJ Platform Gradle Plugin 的项目在消费模块依赖时可以接受普通的 JAR 变体。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>settings.gradle.kts</path>

```kotlin
import org.jetbrains.intellij.platform.gradle.extensions.intellijPlatform

plugins {
  id("org.jetbrains.intellij.platform.settings") version "%intellij-platform-gradle-plugin-version%"
}

rootProject.name = "..."

dependencyResolutionManagement {
  repositoriesMode = RepositoriesMode.FAIL_ON_PROJECT_REPOS

  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
    }
  }
}

include(":submodule")
```

<path>build.gradle.kts</path>

```kotlin
plugins {
  id("org.jetbrains.intellij.platform")
}

dependencies {
  implementation(project(":submodule"))

  intellijPlatform {
    intellijIdea("%ijPlatform%")
  }
}
```

> 注意，<path>build.gradle.kts</path> 再也不定义 IntelliJ Platform Gradle Plugin 版本了，此前该版本是在 <path>settings.gradle.kts</path> 文件中声明的。
> 在两个地方指定版本可能导致以下 Gradle 异常：
>
> `The request for this plugin could not be satisfied because the plugin is already on the classpath with an unknown version, so compatibility cannot be checked.`


<path>submodule/build.gradle.kts</path>

```kotlin
plugins {
  id("org.jetbrains.intellij.platform.module")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>settings.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform.settings' version '%intellij-platform-gradle-plugin-version%'
}

rootProject.name = '...'

dependencyResolutionManagement {
  repositoriesMode = RepositoriesMode.FAIL_ON_PROJECT_REPOS

  repositories {
    mavenCentral()

    intellijPlatform {
      defaultRepositories()
    }
  }
}

include ':submodule'
```

<path>build.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform'
}

dependencies {
  implementation project(':submodule')

  intellijPlatform {
    intellijIdea '%ijPlatform%'
  }
}
```

> 注意，<path>build.gradle</path> 再也不定义 IntelliJ Platform Gradle Plugin 版本了，此前该版本是在 <path>settings.gradle</path> 文件中声明的。
> 在两个地方指定版本可能导致以下 Gradle 异常：
>
> `The request for this plugin could not be satisfied because the plugin is already on the classpath with an unknown version, so compatibility cannot be checked.`


<path>submodule/build.gradle</path>

```groovy
plugins {
  id 'org.jetbrains.intellij.platform.module'
}
```

</tab>
</tabs>


## GrammarKit
{#grammarkit}

<primary-label ref="gradle-plugin-2.12.0"/>

<link-summary>增加了 GrammarKit 和 JFlex 任务，用于生成解析器和词法分析器。</link-summary>

**插件 ID: `org.jetbrains.intellij.platform.grammarkit`**

该插件应用了 [](#base) 插件，并增加了使用 JFlex 生成词法分析器和使用 GrammarKit 生成解析器的任务支持。

请参阅 [](tools_intellij_platform_gradle_plugin_recipes.md#generate-a-lexer-and-parser-with-grammar-kit) 以获取完整配置，该配置注册了生成任务并将输出连接到源集。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>build.gradle.kts</path>
```kotlin
plugins {
  id("org.jetbrains.intellij.platform.grammarkit") version "%intellij-platform-gradle-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>build.gradle</path>
```groovy
plugins {
  id 'org.jetbrains.intellij.platform.grammarkit' version '%intellij-platform-gradle-plugin-version%'
}
```

</tab>
</tabs>

### 可用任务 {id="grammarkit-available-tasks"}
{#grammarkit-available-tasks}

也包含从 [](#base-available-tasks) 继承的诊断和导出任务。

[`generateLexer`](tools_intellij_platform_gradle_plugin_tasks.md#generateLexer),
[`generateParser`](tools_intellij_platform_gradle_plugin_tasks.md#generateParser),
[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin),
[`printBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledModules),
[`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins),
[`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases)


## 基础 {id="base"}
{#base}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

<link-summary>准备所有自定义配置、转换器和基础任务，用于管理 IntelliJ 平台依赖，JetBrains 运行时、CLI 工具及其他组件。</link-summary>

**插件 ID: `org.jetbrains.intellij.platform.base`**

准备所有自定义配置、转换器和基础任务，用于管理 IntelliJ 平台依赖，JetBrains 运行时、CLI 工具及其他组件。

应用了 Gradle 的 `java-library` 和 `idea` 插件。
Java 工具链的语言版本默认为 IntelliJ 平台目标所要求的 Java 版本。
当存在 Kotlin JVM 插件时，其 JVM 目标默认设置为配置的 Java 工具链语言版本。
这些约定可以在构建脚本中被覆盖。

它还会在 <path>build.gradle.kts</path> 文件中引入 [](tools_intellij_platform_gradle_plugin_extension.md) 以及 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 和 [](tools_intellij_platform_gradle_plugin_repositories_extension.md)，以帮助预先配置项目依赖：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  ...

  // Repositories Extension
  intellijPlatform { ... }
}

dependencies {
  ...

  // Dependencies Extension
  intellijPlatform { ... }
}

// IntelliJ Platform Extension
intellijPlatform { ... }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
  ...

  // Repositories Extension
  intellijPlatform { ... }
}

dependencies {
  ...

  // Dependencies Extension
  intellijPlatform { ... }
}

// IntelliJ Platform Extension
intellijPlatform { ... }
```

</tab>
</tabs>


插件还引入了一个任务监听器，允许创建带有 [](tools_intellij_platform_gradle_plugin_task_awares.md) 装饰的自定义任务。
请参阅 [](tools_intellij_platform_gradle_plugin_recipes.md) 以获取更多详情。

### 可用任务 {id="base-available-tasks"}
{#base-available-tasks}

[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin),
[`printBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledModules),
[`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins),
[`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases)

#### 诊断和 dump 任务 {id="diagnostic-and-dump-tasks"}

<primary-label ref="gradle-plugin-2.20.0"/>

基础插件还注册了以下诊断和 dump 任务，这些任务被平台、模块和 GrammarKit 插件继承：

| 区域 | 任务 |
|------|-------|
| 环境与配置 | [`intellijPlatformInfo`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformInfo), [`intellijPlatformDoctor`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDoctor) |
| 工具发现 | [`intellijPlatformDiscover`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDiscover), [`intellijPlatformSdk`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformSdk) |
| 项目与依赖结构 | [`intellijPlatformProjectGraph`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformProjectGraph), [`intellijPlatformDistribution`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDistribution), [`intellijPlatformDependencyGraph`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDependencyGraph) |
| 测试与兼容性 | [`intellijPlatformTestMatrix`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformTestMatrix), [`intellijPlatformCompatibilityMatrix`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformCompatibilityMatrix) |
| 产品及内置组件的崩溃日志 | [`dumpProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#dumpProductsReleases), [`dumpBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#dumpBundledPlugins), [`dumpBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#dumpBundledModules) |
