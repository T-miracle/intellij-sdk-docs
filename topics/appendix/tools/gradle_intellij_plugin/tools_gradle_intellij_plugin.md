<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle IntelliJ Plugin (1.x)
<primary-label ref="Obsolete"/>

<tldr>

**当前版本**：%gradle-intellij-plugin-version%

**GitHub**: [发布版本与变更日志](https://github.com/JetBrains/intellij-platform-gradle-plugin/releases), [问题跟踪器](https://github.com/JetBrains/intellij-platform-gradle-plugin/issues)

</tldr>

<link-summary>Gradle IntelliJ Plugin 配置基于 Gradle 的插件项目，用于构建、测试、验证和发布插件。</link-summary>

<snippet id="gradlePluginObsolete">

> Gradle IntelliJ Plugin (1.x) 已不再进行主动开发。
>
> 尽可能使用 [](tools_intellij_platform_gradle_plugin.md) 代替。
>
{title="停止维护说明" style="warning"}

</snippet>

Gradle IntelliJ Plugin 是一个用于 Gradle 构建系统的插件，可帮助配置为 IntelliJ 基础 IDE 构建、测试、验证和发布插件的环境。

该插件使用指定的 IntelliJ SDK 以及内置或第三方插件，为 IntelliJ 平台构建插件。

该插件提供了以下功能：
- 添加额外的 IntelliJ 特定依赖项
- 修改 `processResources` 任务，以在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中填充适当的名称、版本等标签
- 修改编译任务，为代码注入空值断言，并使用 IntelliJ GUI Designer 生成的类进行编译
- 开发 IntelliJ 平台插件时有用的额外构建步骤

> 请参阅 [](tools_gradle_intellij_plugin_faq.md) 和 [](tools_gradle_intellij_plugin_examples.md)。
>
> 在访问 [问题跟踪器](https://github.com/JetBrains/intellij-platform-gradle-plugin/issues) 之前，请确保同时更新插件和 Gradle 至最新版本。
> 请参阅 [CONTRIBUTING](https://github.com/JetBrains/intellij-platform-gradle-plugin/blob/master/CONTRIBUTING.md) 了解如何提交反馈并为该项目做出贡献。
>

## 用法 {id="usage"}

<include from="snippets.topic" element-id="gradlePluginVersion"/>

要在基于 Gradle 的项目中启用此插件，请在 Gradle 构建脚本的 `plugins` 部分注册插件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.intellij") version "%gradle-intellij-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id "org.jetbrains.intellij" version "%gradle-intellij-plugin-version%"
}
```

</tab>
</tabs>

升级到 `1.x` 版本时，请务必遵循 [迁移指南](https://lp.jetbrains.com/gradle-intellij-plugin) 来调整现有的构建脚本。

> 该项目需要 Gradle 7.3 或更高版本。
> 然而，建议使用最新版本的 Gradle。
> 参阅 [Gradle 安装](https://gradle.org/install/) 指南。
>
{title="最低 Gradle 版本"}

### IDE 配置 {id="ide-configuration"}

在设置插件后，IDE 中还需要一些额外的配置。

<control>Gradle JVM</control> 必须在 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path> 中设置为 Java 11。
当目标版本为 2022.3+ 时，需要使用 Java 17（参阅 [详情](build_number_ranges.md#platformVersions)）。

#### 附加源码 {id="attaching-sources"}

> 当使用 Gradle IntelliJ Plugin 版本 **1.17.2** 或更高版本时，此步骤无需执行。
>
{style="tip"}

在 IDE 中启用 [](#intellij-extension-downloadsources) 后，对于 2023.2 及更高版本的 IDE，需要额外配置一些设置。

<tabs>

<tab title="2023.3+">

在 <ui-path>Settings | Advanced Settings</ui-path> 中，于 <ui-path>Build Tools. Gradle</ui-path> 部分启用选项 <control>Download sources</control>。
然后从 <control>Gradle</control> 工具窗口调用 <control>Reload All Gradle Projects</control> 操作。

</tab>

<tab title="2023.2">

在 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path> 中启用 <control>Download sources for dependencies</control>。
然后从 <control>Gradle</control> 工具窗口调用 <control>Reload All Gradle Projects</control> 操作。

</tab>

<tab title="早期版本">

无需额外的 IDE 设置。

</tab>

</tabs>

### 快照发布 {id="snapshot-release"}
快照版本是每日从主分支构建的预发布版本——由于每天使用相同版本号构建，不建议用于生产构建。

要切换到快照版本，需在 Gradle 设置文件中添加一条条目，将 Gradle 指向专用的快照仓库。

> 当前 Gradle IntelliJ Plugin 快照版本是 ![GitHub 快照发布](https://img.shields.io/nexus/s/org.jetbrains.intellij/org.jetbrains.intellij.gradle.plugin?server=https://oss.sonatype.org&label=)
>
> 为确保使用最新的快照版本，请通过 `--refresh-dependencies` 选项调用 Gradle。
>
{style="note"}

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>build.gradle.kts</path>

```kotlin
plugins {
  id("org.jetbrains.intellij") version "..."
}
```

<path>settings.gradle.kts</path>

```kotlin
pluginManagement {
  repositories {
    maven("https://oss.sonatype.org/content/repositories/snapshots/")
    gradlePluginPortal()
  }
}
```
</tab>
<tab title="Groovy" group-key="groovy">

<path>build.gradle</path>

```groovy
plugins {
  id "org.jetbrains.intellij" version "..."
}
```

<path>settings.gradle</path>

```groovy
pluginManagement {
  repositories {
    maven {
      url 'https://oss.sonatype.org/content/repositories/snapshots/'
    }
    gradlePluginPortal()
  }
}
```

</tab>
</tabs>


### 配置缓存 {id="configuration-cache"}
Gradle 构建系统提供了 [配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html) 特性，通过缓存配置阶段来提升构建性能。

Gradle IntelliJ Plugin 完全兼容该机制，可通过手动启用配置缓存功能并使用 `--configuration-cache` 标志实现，例如：

```shell
gradle buildPlugin --configuration-cache
```

或通过在 <path>gradle.properties</path> 文件中启用它：

```properties
org.gradle.unsafe.configuration-cache = true
```

有关更多详情，请参阅 Gradle 文档中的 [使用配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage)。


### 多模块项目 {id="multi-module-project"}
有时将插件拆分为多个模块 — 即可以将核心插件代码与其他第三方插件依赖代码分离。
最常见的做法是使用 [Gradle 多项目构建](https://docs.gradle.org/current/userguide/multi_project_builds.html) 特性。

采用此方法时，子项目可以相互声明依赖，例如：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  implementation(project(":shared"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  implementation project(':shared')
}
```

</tab>
</tabs>

因为 Gradle IntelliJ Plugin 引入了代码插桩，而默认 `implementation` 配置与之不兼容，需显式指定 `instrumentedJar` 配置以引用插件生成的插桩 JAR 文件，而非默认 JAR 文件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  implementation(project(":shared", "instrumentedJar"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  implementation project(path: ':shared', configuration: 'instrumentedJar')
}
```

</tab>
</tabs>

## 配置 {id="configuration"}

### IntelliJ 扩展 {id="configuration-intellij-extension"}
{#configuration-intellij-extension}

应用 Gradle IntelliJ Plugin 后，`intellij` 扩展可用于配置插件及提供的任务的通用设置。

必须指定至少 [`intellij.version`](#intellij-extension-version) 属性。

**示例：**


<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellij {
  version.set("2022.1.1")
  type.set("IU")
  plugins.set(listOf("com.jetbrains.php:221.5787.21"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellij {
  version = "2022.1.1"
  type = "IU"
  plugins = ["com.jetbrains.php:221.5787.21"]
}
```

</tab>
</tabs>


#### `version`
{#intellij-extension-version}

所有可用的 JetBrainsIDE 版本均可在 [](intellij_artifacts.md) 页面描述的仓库中找到。

用于构建插件的 IntelliJ 平台 IDE 版本。
请参阅 [](plugin_compatibility.md) 和 [](build_number_ranges.md) 以获取更多详情。

{type="narrow"}
必填
: `true`

类型
: `String`

可接受值
:
- 版本号：`2022.1.1` 或 `IC-2022.1.1`
- 构建号：`221.5080.210` 或 `IC-221.5080.210`
- 快照：`221-EAP-SNAPSHOT` 或 `LATEST-EAP-SNAPSHOT`

> _版本号_ 格式是指定 IntelliJ 平台版本最常用的方式。
> 其他格式仅在插件依赖于目标 IDE 的特定部分或早期采用的 EAP 版本时使用。


#### `type`
{#intellij-extension-type}

基于 IntelliJ 的 IDE 分发类型的类型。
类型也可作为 [`intellij.version`](#intellij-extension-version) 属性值的前缀指定。

{type="narrow"}
类型
: `String`

默认值
: `IC`

可接受值
:
- `IU` - [IntelliJ IDEA 旗舰版](idea.md)
- `CL` - [CLion](clion.md)
- `PY` - [PyCharm 专业版](pycharm.md)
- `PS` - [PhpStorm](phpstorm.md)
- `RD` - [Rider](rider.md)
- `GO` - [GoLand](goland.md)
- `AI` - [Android Studio](android_studio.md)
- `RR` - [Rust Rover](https://www.jetbrains.com/rust/)
- `JPS`- 仅 JPS
- `GW`- 网关

要针对 `type` 不直接支持的 IDE 构建，请参阅 _产品特定_ 页面。

#### `pluginName`
{#intellij-extension-pluginname}

用于生成 ZIP 分发包的插件名称部分：<path>build/distributions/PluginName-1.0.0.zip</path>，以及沙箱目录中的插件目录名称。

{type="narrow"}
类型
: `String`

默认值
: `${project.name}`


#### `localPath`
{#intellij-extension-localpath}

用于构建插件的本地安装的 IDE 分发路径。
使用 `intellij.localPath` 可以在 [](intellij_artifacts.md) 中不可用的 IDE 上构建插件。

{type="narrow"}
类型
: `String`

默认值
: `null`

示例
:
- Windows: <path>C:\Users\user\AppData\Local\JetBrains\Toolbox\apps\IDEA-U\ch-0\211.7142.45</path>
- macOS: <path>/Applications/Android Studio 4.2 Preview.app/Contents</path>（注意 <path>/Contents</path> 末尾后缀）
- Linux: <path>/home/user/idea-IC-181.4445.78</path>

> `intellij.version` 和 `intellij.localPath` 不能同时指定。
>
{style="warning"}


#### `localSourcesPath`
{#intellij-extension-localsourcespath}

本地存档中 IDE 源代码的路径。
当指定 [`intellij.localPath`](#intellij-extension-localpath) 时，用于解析本地安装的 IDE 分发版源文件。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `plugins`
{#intellij-extension-plugins}

内置的 IDE 插件以及来自 [JetBrains Marketplace](https://plugins.jetbrains.com) 或配置的 [`intellij.pluginsRepositories`](#intellij-extension-pluginsrepositories) 的插件列表。

请参阅 [](plugin_dependencies.md) 以获取更多详情。

说明：
- 对于来自 [JetBrains Marketplace](https://plugins.jetbrains.com) 的插件，使用 `pluginId:version` 格式，例如 `org.intellij.plugins.markdown:231.8109.126`。
  选择的版本必须与目标 IDE 的版本兼容。
- 对于内置插件，使用插件 ID 并省略版本部分，例如：`org.intellij.groovy`。
- 对于子项目，使用项目引用 `project(':subproject', 'instrumentedJar')`。
- 对于本地构建的插件，传递解压后插件归档的 <path>lib/</path> 目录路径，例如：`file("/path/to/plugin/lib/")` 或 `file("/projects/plugin-name/build/idea-sandbox/plugins/plugin-name/lib/")`。
  请参阅 [](tools_gradle_intellij_plugin_faq.md#how-to-add-a-dependency-on-a-plugin-available-in-the-file-system)。
- 为了在项目中引用插件的类，还需在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中定义一个依赖项，参见 [](plugin_dependencies.md)。

{type="narrow"}
类型
: `List<Any>`

默认值
: `[]`

可接受值
:
  - `org.plugin.id:version[@channel]` 格式，`String` 类型：
    - `org.intellij.plugins.markdown:8.5.0`
    - `org.intellij.scala:2017.2.638@nightly`
  - `bundledPluginId` 格式，`String` 类型：
    - `org.intellij.groovy`
  - `project(...)` 格式，`Project` 类型：
    - `project(":projectName", "instrumentedJar")`
    - `project(":plugin-subproject", "instrumentedJar")`
  - `file(...)` 格式，`File` 类型：
    - `file("/path/to/plugin/lib/")`
    - `file("/projects/plugin-name/build/idea-sandbox/plugins/plugin-name/lib/")`


#### `updateSinceUntilBuild`
{#intellij-extension-updatesinceuntilbuild}

允许使用 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 和 [`patchPluginXml.untilBuild`](#tasks-patchpluginxml-untilbuild) 属性的值来修补 <path>[plugin.xml](plugin_configuration_file.md)</path>。

{type="narrow"}
类型
: `Boolean`

默认值
: `true`


#### `sameSinceUntilBuild`
{#intellij-extension-samesinceuntilbuild}

允许使用 [`patchPluginXml.untilBuild`](#tasks-patchpluginxml-untilbuild) 对 <path>[plugin.xml](plugin_configuration_file.md)</path> 进行修补，其值来自 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 并带有 `*` 通配符，例如 `sinceBuild.*`、e.g.、`221.*`。

说明：
- 适用于针对 EAP 版本构建插件。
- 如果 [`patchPluginXml.untilBuild`](#tasks-patchpluginxml-untilbuild) 有值被设置，则忽略 [`intellij.sameSinceUntilBuild`](#intellij-extension-samesinceuntilbuild)。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


#### `instrumentCode`
{#intellij-extension-instrumentcode}

允许对 Java 类进行 [空值性](https://www.jetbrains.com/help/idea/nullable-and-notnull-annotations.html) 断言的仪器化，并编译由 [IntelliJ GUI 设计器](https://www.jetbrains.com/help/idea/gui-designer-basics.html) 创建的表单。

{type="narrow"}
类型
: `Boolean`

默认值
: `true`


#### `sandboxDir`
{#intellij-extension-sandboxdir}

用于运行带有开发插件的 IDE 的 [安全沙箱目录](ide_development_instance.md#the-development-instance-sandbox-directory) 路径。

{type="narrow"}
类型
: `String`

默认值
: `${project.buildDir}/idea-sandbox`


#### `intellijRepository`
{#intellij-extension-intellijrepository}

基于 IntelliJ 的 IDE 分发版本的仓库 URL。

{type="narrow"}
类型
: `String`

默认值
: `https://cache-redirector.jetbrains.com/www.jetbrains.com/intellij-repository`


#### `pluginsRepositories`
{#intellij-extension-pluginsrepositories}

配置用于下载插件依赖项的仓库。
请参阅 [Maven 接口](https://plugins.jetbrains.com/docs/marketplace/maven-interface.html) 了解 Maven 仓库格式详情。

{type="narrow"}
类型
: `PluginsRepositoryConfiguration`

默认值
: `pluginsRepositories { marketplace() }`

可接受值
:
- `marketplace()` - 使用包含在 [JetBrains Marketplace](https://plugins.jetbrains.com) 中的插件的 Maven 仓库
- `maven(repositoryUrl)` - 使用自定义 Maven 仓库并包含插件
- `maven { repositoryUrl }` - 使用自定义 Maven 仓库并包含插件以及可配置的附加参数（凭据、认证等）
- `custom(pluginsXmlUrl)` - 使用一个 [自定义插件仓库](custom_plugin_repository.md)


#### `jreRepository`
{#intellij-extension-jrerepository}

用于下载 [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 的仓库 URL。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `ideaDependencyCachePath`
{#intellij-extension-ideadependencycachepath}

IDE 依赖缓存存储的目录路径。
若未设置，则依赖项将被提取到 [Gradle 缓存](https://docs.gradle.org/current/userguide/directory_layout.html#dir:gradle_user_home) 目录下的下载 ZIP 归档文件旁边。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `downloadSources`
{#intellij-extension-downloadsources}

启用 IntelliJ 平台源码的下载。
如果未设置 `CI` 环境变量，则默认启用——该变量在持续集成环境（如 GitHub Actions、TeamCity 等）中通常存在。

{type="narrow"}
类型
: `Boolean`

默认值
: `!System.getenv().containsKey("CI")`


#### `configureDefaultDependencies`
{#intellij-extension-configuredefaultdependencies}

启用当前项目中默认 IntelliJ 平台依赖项的配置。
否则，可以使用 `DependenciesUtils.intellij()`、`DependenciesUtils.intellijPlugin()` 和 `DependenciesUtils.intellijPlugins()` 函数进行显式配置。

{type="narrow"}
类型
: `Boolean`

默认值
: `true`


#### `extraDependencies`
{#intellij-extension-extradependencies}

从 IntelliJ 仓库配置额外的依赖构件。
对它们的依赖只能通过 `DependenciesUtils.intellijExtra()` 函数在 `dependencies` 块中显式配置。

{type="narrow"}
类型
: `List<String>`

默认值
: `[]`


#### `pluginDependencies`
{#intellij-extension-plugindependencies}

外部插件的依赖列表。

{type="narrow"}
类型
: `List<PluginDependency>`

默认值
: `[]`


## 任务 {id="tasks"}


### `buildPlugin`
{#tasks-buildplugin}

编译插件并准备用于 [部署](publishing_plugin.md) 的 ZIP 归档文件。

`buildPlugin` 任务扩展了 [`Zip`](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.bundling.Zip.html)Gradle 任务。

<include from="plugin_content.md" element-id="doNotRepackageLibraries"/>

#### `archiveBaseName`
{#tasks-buildplugin-archivebasename}

ZIP 归档文件的基名。

该任务会自动预配置，并将 [`prepareSandbox`](#tasks-preparesandbox) 和 [`jarSearchableOptions`](#tasks-jarsearchableoptions) 任务的输出构件作为输入。

{type="narrow"}
类型
: `String`

默认值
: `${prepareSandboxTask.pluginName}`


### `buildSearchableOptions`
{#tasks-buildsearchableoptions}

构建插件的 UI 组件索引（可搜索选项）。
该任务会启动一个无头 IDE 实例，以收集插件的 [设置](settings.md) 所提供的所有可用选项。

注意，这是一个基于 [`runIde`](#tasks-runide) 的任务，具有预定义的参数，且 [`runIde`](#tasks-runide) 任务的所有属性也适用于 [`buildSearchableOptions`](#tasks-buildsearchableoptions) 任务。

> 如果插件未实现自定义设置，建议使用 [禁用它](tools_gradle_intellij_plugin_faq.md#how-to-disable-building-searchable-options)。
> 参阅 [`noSearchableOptionsWarning`](tools_gradle_intellij_plugin_build_features.md#nosearchableoptionswarning) 构建功能。
>


#### `outputDir`
{#tasks-buildsearchableoptions-outputdir}

{type="narrow"}
类型
: `File`

默认值
: `build/searchableOptions`


### `classpathIndexCleanup`
{#tasks-classpathindexcleanup}

移除由 `PathClassLoader` 创建的 `classpath.index` 文件。
由于实现缺陷，该加载器忽略了 `idea.classpath.index.enabled=false` 标志，作为临时解决方案，文件必须手动删除。

当 [`intellij.version`](#intellij-extension-version) 设置为 `2022.1` 或更高时，该任务将被启用。

#### `classpathIndexFiles`
{#tasks-classpathindexcleanup-classpathindexfiles}

需要移除的 `classpath.index` 文件列表。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值：
: 使用 `sourceSets` 配置解析的 `classpath.index` 文件列表。


### `downloadRobotServerPlugin`
{#tasks-downloadrobotserverplugin}

下载 `robot-server` 插件。
运行使用 [`runIdeForUiTests`](#tasks-runideforuitests) 任务的UI测试时，需要 `robot-server` 插件。


#### `version`
{#tasks-downloadrobotserverplugin-version}

需要下载的机器人服务器插件版本。

{type="narrow"}
类型
: `String`

默认值
: `LATEST`


#### `pluginArchive`
{#tasks-downloadrobotserverplugin-pluginarchive}

机器人服务器插件归档文件，默认下载至 [Gradle 缓存](https://docs.gradle.org/current/userguide/directory_layout.html#dir:gradle_user_home)。

{type="narrow"}
类型
: `File`

默认值
: [Gradle 缓存](https://docs.gradle.org/current/userguide/directory_layout.html#dir:gradle_user_home)


#### `outputDir`
{#tasks-downloadrobotserverplugin-outputdir}

解压后的归档文件位置。

{type="narrow"}
类型
: `File`

默认值
: `build/robotServerPlugin`


### `downloadZipSignerTask`
{#tasks-downloadzipsignertask}

解析并下载 Marketplace ZIP Signer CLI 工具，用于 [`signPlugin`](#tasks-signplugin) 任务。


#### `version`
{#tasks-downloadzipsignertask-version}

要下载的 ZIP Signer CLI 工具版本。

{type="narrow"}
类型
: `String`

默认值
: `LATEST`


#### `cliPath`
{#tasks-downloadzipsignertask-clipath}

ZIP Signer CLI 工具的路径。

{type="narrow"}
类型
: `File`

默认值
: [Gradle 缓存](https://docs.gradle.org/current/userguide/directory_layout.html#dir:gradle_user_home)


#### `cli`
{#tasks-downloadzipsignertask-cli}

ZIP Signer CLI 工具的输出结果。

{type="narrow"}
类型
: `File`

默认值
: [`cliPath`](#tasks-downloadzipsignertask-clipath)


### `initializeIntelliJPlugin`
{#tasks-initializeintellijplugin}

初始化 Gradle IntelliJ Plugin 并执行各种检查，例如插件是否为最新版本。


### `instrumentCode`
{#tasks-instrumentcode}

以下属性用于调节 `instrumentCode { ... }` 块中的仪器化行为。


#### `ideaDependency`
{#tasks-instrumentcode-ideadependency}

对 IntelliJ IDEA 的依赖关系。

{type="narrow"}
类型
: `IdeaDependency`

默认值
: [`intellij.ideaDependency`](#tasks-setupdependencies-idea)


#### `javac2`
{#tasks-instrumentcode-javac2}

IntelliJ IDEA 的 <path>javac2.jar</path> 文件路径。

{type="narrow"}
类型
: `File`

默认值
: <path>lib/javac2.jar</path> 在 [`instrumentCode.ideaDependency`](#tasks-instrumentcode-ideadependency) 中被解析。


#### `compilerVersion`
{#tasks-instrumentcode-compilerversion}

仪器化编译器的版本。
在目标非 IntelliJ IDEA IDE（如 例如、[CLion](clion.md) 或 [Rider](rider.md)）时使用。

{type="narrow"}
类型
: `String`

默认值
: IDE 依赖项的构建号。


#### `classesDirs`
{#tasks-instrumentcode-classesdirs}

包含编译类文件的目录列表。

{type="narrow"}
类型
: `FileCollection`

默认值
: `sourceSets.[].output.classesDirs`


#### `formDirs`
{#tasks-instrumentcode-formdirs}

包含 GUI Designer 表单文件的目录列表。

{type="narrow"}
类型
: `FileCollection`

默认值
: 项目源集的 `.form` 文件。


#### `outputDir`
{#tasks-instrumentcode-outputdir}

用于生成类的输出目录。

{type="narrow"}
类型
: `File`

默认值
: [`setupInstrumentCode.instrumentedDir`](#tasks-setupinstrumentcode-instrumenteddir)


#### `compilerClassPathFromMaven`
{#tasks-instrumentcode-compilerclasspathfrommaven}

Java 仪器化编译器的类路径。

{type="narrow"}
类型
: `FileCollection`


### `instrumentedJar`
{#tasks-instrumentedjar}

创建包含仪器化类的 JAR 文件。


### `jarSearchableOptions`
{#tasks-jarsearchableoptions}

创建包含可搜索选项的 JAR 文件，用于与插件分发。


#### `outputDir`
{#tasks-jarsearchableoptions-outputdir}

JAR 文件将被创建的输出目录。

{type="narrow"}
类型
: `String`

默认值
: `build/searchableOptions`


#### `pluginName`
{#tasks-jarsearchableoptions-pluginname}

插件的名称。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.pluginName`](#intellij-extension-pluginname)


#### `sandboxDir`
{#tasks-jarsearchableoptions-sandboxdir}

安全沙箱的输出目录。

{type="narrow"}
类型
: `String`

默认值
: [`prepareSandbox.outputDir`](#tasks-preparesandbox)


### `listBundledPlugins`
{#tasks-listbundledplugins}

列出当前目标 IDE 内置的插件的所有 ID。
可用于确定插件 ID，以设置 [插件依赖](plugin_dependencies.md)。

参阅 [](#tasks-printBundledPlugins)。


#### `ideDir`
{#tasks-listbundledplugins-idedir}

IDE 依赖源文件的路径。
通过 [`setupDependencies.idea`](#tasks-setupdependencies-idea) 依赖自动配置。

{type="narrow"}
类型
: `File`

默认值
: [`setupDependencies.idea`](#tasks-setupdependencies-idea)


#### `outputFile`
{#tasks-listbundledplugins-outputfile}

输出列表将被存储的文件路径。

{type="narrow"}
类型
: `File`

默认值
: `File("${project.buildDir}/listBundledPlugins.txt")`


### `listProductsReleases`
{#tasks-listproductsreleases}

列出所有基于 IntelliJ 的 IDE 版本及其更新信息。
结果列表用于使用 [`runPluginVerifier`](#tasks-runpluginverifier) 任务通过插件验证器测试插件。

插件验证器 需要一个包含将用于验证插件构建的 IDE 列表。
IDE 发布版本的可用性可能会随时间变化，即由于某个版本中存在安全问题——该版本将被移除并替换为更新的 IDE 发布版本。

通过 [`listProductsReleases`](#tasks-listproductsreleases) 任务，可以列出当前满足给定条件（如平台类型、自/至发布版本）的可用 IDE。
这个列表是从远程更新文件：`https://www.jetbrains.com/updates/updates.xml` 获取的，经过解析并根据指定的 [`listProductsReleases.types`](#tasks-listproductsreleases-types)、[`listProductsReleases.sinceVersion`](#tasks-listproductsreleases-sinceversion)、[`listProductsReleases.untilVersion`](#tasks-listproductsreleases-untilversion)（或 [`listProductsReleases.sinceBuild`](#tasks-listproductsreleases-sincebuild)、[`listProductsReleases.untilBuild`](#tasks-listproductsreleases-untilbuild)）属性进行过滤。

结果列表存储在 [`listProductsReleases.outputFile`](#tasks-listproductsreleases-outputfile) 中，如果 [`runPluginVerifier`](#tasks-runpluginverifier) 任务未指定 [`runPluginVerifier.ideVersions`](#tasks-runpluginverifier-ideversions) 属性，则 插件验证器 使用该列表作为源；若未指定，则使用 [`listProductsReleases`](#tasks-listproductsreleases) 任务的输出结果。

参阅 [](#tasks-printproductsreleases)。


#### `productsReleasesUpdateFiles`
{#tasks-listproductsreleases-productsreleasesupdatefiles}

产品发布更新文件的路径。
默认情况下，从 `IntelliJPluginConstants.IDEA_PRODUCTS_RELEASES_URL` 下载一个。

{type="narrow"}
类型
: `FileCollection`

默认值
: [Gradle 缓存](https://docs.gradle.org/current/userguide/directory_layout.html#dir:gradle_user_home)


#### `types`
{#tasks-listproductsreleases-types}

以列表形式列出将在结果中显示的 IDE 类型。

{type="narrow"}
类型
: `List<String>`

默认值
: [`intellij.type`](#intellij-extension-type)


#### `sinceVersion`
{#tasks-listproductsreleases-sinceversion}

以产品营销版本格式列出结果的下限边界，例如`2020.2.1`。
优先级高于 [`listProductsReleases.sinceBuild`](#tasks-listproductsreleases-sincebuild) 属性。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.version`](#intellij-extension-version)


#### `untilVersion`
{#tasks-listproductsreleases-untilversion}

以产品营销版本格式列出结果的上限边界，例如`2020.2.1`。
优先级高于 [`listProductsReleases.untilBuild`](#tasks-listproductsreleases-untilbuild) 属性。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `sinceBuild`
{#tasks-listproductsreleases-sincebuild}

以构建号格式列出结果的下限边界，例如 `192`。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.version`](#intellij-extension-version)


#### `untilBuild`
{#tasks-listproductsreleases-untilbuild}

以构建号格式列出结果的上限边界，例如 `192`。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `releaseChannels`
{#tasks-listproductsreleases-releasechannels}

产品更新将根据这些发布渠道进行过滤。

{type="narrow"}
类型
: `Channel`

默认值
: `EnumSet.allOf(ListProductsReleasesTask.Channel)`


#### `outputFile`
{#tasks-listproductsreleases-outputfile}

输出列表将被存储的文件路径。

{type="narrow"}
类型
: `File`

默认值
: `File("${project.buildDir}/listProductsReleases.txt")`


#### `androidStudioUpdatePath`
{#tasks-listproductsreleases-androidstudioupdatepath}

对于 [Android Studio 发布版本](android_studio_releases_list.md)，会使用独立的更新存储。

{type="narrow"}
类型
: `String`

默认值
: `https://raw.githubusercontent.com/JetBrains/intellij-sdk-docs/main/topics/_generated/android_studio_releases.xml`


### `patchPluginXml`
{#tasks-patchpluginxml}

使用任务提供的值修补 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件。

> 为保持并生成最新的变更日志，建议使用 [Gradle 变更日志插件](https://github.com/JetBrains/gradle-changelog-plugin)。
>
{style="note"}

#### `destinationDir`
{#tasks-patchpluginxml-destinationdir}

修补后的 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件将被写入的目录。

{type="narrow"}
类型
: `String`

默认值
: `${project.buildDir}/patchedPluginXmlFiles`


#### `pluginXmlFiles`
{#tasks-patchpluginxml-pluginxmlfiles}

需要修补的 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件列表。

{type="narrow"}
类型
: `List<File>`

默认值
: 从项目中自动发现


#### `pluginDescription`
{#tasks-patchpluginxml-plugindescription}

[`<description>`](plugin_configuration_file.md#idea-plugin__description) 标签中使用的插件描述。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `sinceBuild`
{#tasks-patchpluginxml-sincebuild}

[`<idea-version>`](plugin_configuration_file.md#idea-plugin__idea-version) 标签的 `since-build` 属性中用于修补的 [版本范围](build_number_ranges.md) 的下界。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.version`](#intellij-extension-version) 格式的 `Branch.Build.Fix`


#### `untilBuild`
{#tasks-patchpluginxml-untilbuild}

[`<idea-version>`](plugin_configuration_file.md#idea-plugin__idea-version) 标签的 `until-build` 属性中用于修补的 [版本范围](build_number_ranges.md) 的上界。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.version`](#intellij-extension-version) 格式的 `Branch.Build.*`


#### `version`
{#tasks-patchpluginxml-version}

[`<version>`](plugin_configuration_file.md#idea-plugin__version) 标签中使用的插件版本。

{type="narrow"}
类型
: `String`

默认值
: `${project.version}`


#### `changeNotes`
{#tasks-patchpluginxml-changenotes}

[`<change-notes>`](plugin_configuration_file.md#idea-plugin__change-notes) 标签中使用的插件变更说明。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `pluginId`
{#tasks-patchpluginxml-pluginid}

[`<id>`](plugin_configuration_file.md#idea-plugin__id) 标签中使用的插件ID。

{type="narrow"}
类型
: `String`

默认值
: `null`


### `prepareSandbox`
{#tasks-preparesandbox}

准备包含已安装插件及其依赖项的沙箱目录。


#### `pluginName`
{#tasks-preparesandbox-pluginname}

插件的名称。

{type="narrow"}
类型
: `String`

默认值
: [`intellij.pluginName`](#intellij-extension-pluginname)


#### `configDir`
{#tasks-preparesandbox-configdir}

包含插件配置的目录。

{type="narrow"}
类型
: `String`

默认值
: `${intellij.pluginName}/config`


#### `pluginJar`
{#tasks-preparesandbox-pluginjar}

用于准备沙箱的输入插件JAR文件。

{type="narrow"}
类型
: `File`

默认值
: `jar` 任务的输出。


#### `librariesToIgnore`
{#tasks-preparesandbox-librariestoignore}

在准备沙箱时将被忽略的库。
默认情况下，会排除所有属于 [`setupDependenciesTask.idea`](#tasks-setupdependencies-idea) 依赖项的库。

{type="narrow"}
类型
: `List<File>`

默认值
: `org.jetbrains.intellij.tasks.SetupDependenciesTask.idea.get().jarFiles`


#### `pluginDependencies`
{#tasks-preparesandbox-plugindependencies}

外部插件的依赖列表。

{type="narrow"}
类型
: `List<PluginDependency>`

默认值
: `org.jetbrains.intellij.IntelliJPluginExtension.getPluginDependenciesList`


### `prepareTestingSandbox`
{#tasks-preparetestingsandbox}

为测试目的准备包含已安装插件及其依赖项的沙箱目录。

请参阅 [`prepareSandbox` Task](#tasks-preparesandbox)。


### `prepareUiTestingSandbox`
{#tasks-prepareuitestingsandbox}

为 UI 测试目的准备包含已安装插件及其依赖项的沙箱目录。

请参阅 [`prepareSandbox` Task](#tasks-preparesandbox)。


### `printProductsReleases`
{#tasks-printproductsreleases}

打印由 [`listProductsReleases`](#tasks-listproductsreleases) 任务产生的输出。


#### `inputFile`
{#tasks-printproductsreleases-inputfile}

由 [`listProductsReleases`](#tasks-listproductsreleases) 任务提供的输出文件。


### `printBundledPlugins`
{#tasks-printBundledPlugins}

打印由 [`listBundledPlugins`](#tasks-listbundledplugins) 任务产生的输出。


#### `inputFile`
{#tasks-printBundledPlugins-inputfile}

由 [`listBundledPlugins`](#tasks-listbundledplugins) 任务提供的输出文件。


### `publishPlugin`
{#tasks-publishplugin}

将插件发布到远程 [JetBrains Marketplace](https://plugins.jetbrains.com) 仓库。

以下属性是发布 DSL `publishPlugin { ... }` 的一部分，该 DSL 允许 Gradle 将插件上传至 [JetBrains Marketplace](https://plugins.jetbrains.com)。
注意，插件必须至少手动 [已上传](publishing_plugin.md#uploading-a-plugin-to-jetbrains-marketplace) 一次到仓库（以指定许可证、仓库 URL 等选项），之后才能通过 Gradle 实现上传。

参阅 [如何生成认证令牌](https://plugins.jetbrains.com/docs/marketplace/plugin-upload.html) 的说明。

参阅 [](publishing_plugin.md#publishing-plugin-with-gradle) 教程以获取逐步说明。


#### `token`
{#tasks-publishplugin-token}

认证令牌。

**必需**

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `channels`
{#tasks-publishplugin-channels}

要上传插件的频道名称列表。

{type="narrow"}
类型
: `List<String>`

默认值
: `["default"]`

#### `hidden`
{#tasks-publishplugin-hidden}

将发布标记为隐藏，以防止在批准后公开发布。
参阅 [隐藏版本](https://plugins.jetbrains.com/docs/marketplace/hidden-plugin.html) 中 JetBrains Marketplace 文档的内容。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


#### `host`
{#tasks-publishplugin-host}

插件仓库的 URL 主机。

{type="narrow"}
类型
: `String`

默认值
: [JetBrains Marketplace](https://plugins.jetbrains.com)


#### `distributionFile`
{#tasks-publishplugin-distributionfile}

要上传的插件 ZIP 文件。

{type="narrow"}
类型
: `File`

默认值
: [`buildPlugin`](#tasks-buildplugin) 任务的输出。


#### `ideServices`
{#tasks-publishplugin-ideServices}

指定是否应使用 IDE 服务插件仓库服务。
该功能仍处于孵化阶段，尚未对公众开放使用。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


### `runIde`
{#tasks-runide}

使用已开发插件安装的 IDE 实例进行运行。

`runIde` 任务扩展了 [`JavaExec`](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.JavaExec.html) Gradle 任务——所有 `JavaExec` 中可用的属性以及以下属性均可用于配置 `runIde` 任务。

#### `ideDir`
{#tasks-runide-idedir}

IDE 依赖源文件的路径。
通过 [`setupDependencies.idea`](#tasks-setupdependencies-idea) 依赖自动配置。

{type="narrow"}
类型
: `File`

默认值
: [`setupDependencies.idea`](#tasks-setupdependencies-idea)


#### `jbrVersion`
{#tasks-runide-jbrversion}

用于运行 IDE 的自定义 JetBrains 运行时（JBR）版本。

{type="narrow"}
类型
: `String`

默认值
: `null`

允许的值
:
- `8u112b752.4`
- `8u202b1483.24`
- `11_0_2b159`

> 关于 JBR 版本和变体的更多信息，请参阅 [](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance)。
>
{style="note"}


#### `jbrVariant`
{#tasks-runide-jbrvariant}

在使用插件运行 IDE 时所使用的 JetBrains 运行时（JBR）变体。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `jbrArch`
{#tasks-runide-jbrarch}

JetBrains 运行时的架构。
默认情况下，根据当前操作系统和 JRE 架构进行解析。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `pluginsDir`
{#tasks-runide-pluginsdir}

在使用 [`prepareSandbox`](#tasks-preparesandbox) 任务准备的沙箱中，到 `plugins` 目录的路径。
提供给 `idea.plugins.path` 系统属性。

{type="narrow"}
类型
: `Directory`

默认值
: [`prepareSandbox.destinationDir`](#tasks-preparesandbox)


#### `autoReloadPlugins`
{#tasks-runide-autoreloadplugins}

启用动态插件的自动重新加载。
当动态插件的 JAR 文件被修改时，将自动重新加载这些插件。
这可以显著加快开发周期，避免在代码更改后需要重新启动整个开发实例。
从 2020.2 版本及以上默认启用。

请参阅 [启用自动重新加载](ide_development_instance.md#enabling-auto-reload) 以获取更多详情。

{type="narrow"}
类型
: `Boolean`

默认值
: `true`


### `runIdeForUiTests`
{#tasks-runideforuitests}

启动包含已开发插件和 robot-server 的 IDE 实例，以准备 UI 测试。

参阅 [intellij-ui-test-robot](https://github.com/JetBrains/intellij-ui-test-robot) 项目。

参阅 [`runIde`](#tasks-runide) 任务以获取更多详情。


### `runIdePerformanceTest`
{#tasks-runideperformancetest}

在已安装开发插件的 IDE 上运行性能测试。

`runIdePerformanceTest` 任务扩展了 `RunIdeBase` 任务，因此 `JavaExec` 和 [`runIde`](#tasks-runide) 任务的所有配置属性也可用于 `runIdePerformanceTest` 中。
参阅 [`runIde`](#tasks-runide) 任务以获取更多详情。

当前该任务处于适配阶段；未来将增加更多文档。

#### `testDataDir`
{#tasks-runideperformancetest-testdatadir}

包含测试项目和 <path>.ijperf</path> 文件的目录路径。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `artifactsDir`
{#tasks-runideperformancetest-artifactsdir}

性能测试构件（IDE日志、快照、截图等）将被存储的目录路径。
如果目录不存在，则会自动创建。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `profilerName`
{#tasks-runideperformancetest-profilername}

执行期间将使用的分析器名称。

{type="narrow"}
类型
: `ProfilerName`

默认值
: `ProfilerName.ASYNC`

可接受值
:
- `ProfilerName.ASYNC`
- `ProfilerName.YOURKIT`


### `runPluginVerifier`
{#tasks-runpluginverifier}

运行 [IntelliJ 插件验证器](https://github.com/JetBrains/intellij-plugin-verifier) 工具以检查与指定IDE版本的二进制兼容性（另请参阅 [](verifying_plugin_compatibility.md)）。

插件验证DSL`runPluginVerifier { ... }` 允许定义用于验证的IDE列表、明确的工具版本以及任一可用的 [选项](https://github.com/JetBrains/intellij-plugin-verifier#common-options)，并通过代理将其传递给验证CLI。

> 更多详情、示例或问题报告，请参阅 [IntelliJ 插件验证器](https://github.com/JetBrains/intellij-plugin-verifier) 仓库。
>

> 要在 [`-offline`](https://github.com/JetBrains/intellij-plugin-verifier/pull/58) 模式下运行插件验证器，请设置 Gradle [`offline` start parameter](https://docs.gradle.org/current/javadoc/org/gradle/StartParameter.html#setOffline-boolean-)。
>


#### `ideVersions`
{#tasks-runpluginverifier-ideversions}

需要检查的 IDE 以 [`intellij.version`](#intellij-extension-version) 格式，即：`["IC-2019.3.5", "PS-2019.3.2"]`。
查看 [IntelliJ 平台构建列表](https://jb.gg/intellij-platform-builds-list) 上可用的构建版本。

{type="narrow"}
类型
: `List<String>`

默认值
: [`listProductsReleases`](#tasks-listproductsreleases) 任务的输出。


#### `verifierVersion`
{#tasks-runpluginverifier-verifierversion}

IntelliJ 插件验证器版本。
除非绝对必要，否则不要更改。

{type="narrow"}
类型
: `String`

默认值
: `LATEST`


#### `verifierPath`
{#tasks-runpluginverifier-verifierpath}

本地预下载的 IntelliJ 插件验证器 JAR 文件的路径。
如果设置了，[`runPluginVerifier.verifierVersion`](#tasks-runpluginverifier-verifierversion) 将被忽略。

{type="narrow"}
类型
: `String`

默认值
: 使用 [`runPluginVerifier.verifierVersion`](#tasks-runpluginverifier-verifierversion) 属性解析得到的 JAR 文件路径。


#### `localPaths`
{#tasks-runpluginverifier-localpaths}

一个本地已安装的 IDE 分发版路径列表，用于验证，除了在 [`runPluginVerifier.ideVersions`](#tasks-runpluginverifier-ideversions) 中指定的版本外。

{type="narrow"}
类型
: `List<File>`

默认值
: `[]`


#### `distributionFile`
{#tasks-runpluginverifier-distributionfile}

需要验证的插件 ZIP 文件。
如果为空，该任务将被跳过。

{type="narrow"}
类型
: `File`

默认值
: `buildPlugin` 任务的输出。


#### `failureLevel`
{#tasks-runpluginverifier-failurelevel}

定义当任何报告的问题匹配时，任务应失败的验证级别。
可设置为 `FailureLevel` 或 `EnumSet<FailureLevel>`。

{type="narrow"}
类型
: `org.jetbrains.intellij.tasks.RunPluginVerifierTask.FailureLevel`

默认值
: `FailureLevel.COMPATIBILITY_PROBLEMS`

允许的值
:
- `FailureLevel.COMPATIBILITY_WARNINGS` - 检测到与指定 IDE 版本不兼容的警告。
- `FailureLevel.COMPATIBILITY_PROBLEMS` - 检测到与指定 IDE 版本的兼容性问题。
- `FailureLevel.DEPRECATED_API_USAGES` - 插件使用了标记为已弃用的 API（`@Deprecated`）。
- `FailureLevel.SCHEDULED_FOR_REMOVAL_API_USAGES` - 插件使用了标记为即将移除的 API（`@ApiStatus.ScheduledForRemoval`）。
- `FailureLevel.EXPERIMENTAL_API_USAGES` - 插件使用了标记为实验性的 API（`@ApiStatus.Experimental`）。
- `FailureLevel.INTERNAL_API_USAGES` - 插件使用了标记为内部的 API（`@ApiStatus.Internal`）。
- `FailureLevel.OVERRIDE_ONLY_API_USAGES` - 错误地使用了仅允许重写的 API（`@ApiStatus.OverrideOnly`）。
- `FailureLevel.NON_EXTENDABLE_API_USAGES` - 错误地使用了不可扩展的 API（`@ApiStatus.NonExtendable`）。
- `FailureLevel.PLUGIN_STRUCTURE_WARNINGS` - 插件的结构无效。
- `FailureLevel.MISSING_DEPENDENCIES` - 插件缺少某些依赖项。
- `FailureLevel.INVALID_PLUGIN` - “提供的插件构件无效。”
- `FailureLevel.NOT_DYNAMIC` - “插件在无需 IDE 重启的情况下无法加载或卸载。”
- `FailureLevel.ALL` - 以上全部
- `FailureLevel.NONE` - 以上均不成立


#### `verificationReportsDir`
{#tasks-runpluginverifier-verificationreportsdir}

用于保存验证报告的目录路径。

{type="narrow"}
类型
: `String`

默认值
: `${project.buildDir}/reports/pluginVerifier`

#### `verificationReportsFormats`
{#tasks-runpluginverifier-verificationreportsformats}

验证报告将输出的格式。

{type="narrow"}
类型
: `List<String>`

默认值
: `["plain", "html"]`

可接受值
:
- `plain`（控制台输出）
- `html`（HTML 格式）
- `markdown`（Markdown 格式）

#### `downloadDir`
{#tasks-runpluginverifier-downloaddir}

用于下载验证所用 IDE 的目录路径。
默认情况下，依赖于 `plugin.verifier.home.dir` 系统属性，若不存在则回退到 `XDG_CACHE_HOME` 环境变量——更多详情请参阅 [XDG 基础目录](https://wiki.archlinux.org/title/XDG_Base_Directory)。

{type="narrow"}
类型
: `String`

默认值
: `System.getProperty("plugin.verifier.home.dir")/ides`、`System.getenv("XDG_CACHE_HOME")/pluginVerifier/ides`、`System.getProperty("user.home")/.cache/pluginVerifier/ides` 或系统临时目录。


#### `jbrVersion`
{#tasks-runpluginverifier-jbrversion}

用于运行验证的自定义 JetBrains 运行时（JBR）版本。

{type="narrow"}
类型
: `String`

默认值
: `null`

可接受值
:
- `8u112b752.4`
- `8u202b1483.24`
- `11_0_2b159`

> 关于 JBR 版本和变体的更多信息，请参阅 [](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance)。
>
{style="note"}


#### `jbrVariant`
{#tasks-runpluginverifier-jbrvariant}

运行验证时使用的 JetBrains 运行时（JBR）变体。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `jbrArch`
{#tasks-runpluginverifier-jbrarch}

JetBrains 运行时的架构。
默认情况下，根据当前操作系统和 JRE 架构进行解析。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `runtimeDir`
{#tasks-runpluginverifier-runtimedir}

包含 JVM 运行时的目录路径。
重写 [`runPluginVerifier.jbrVersion`](#tasks-runpluginverifier-jbrversion)。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `externalPrefixes`
{#tasks-runpluginverifier-externalprefixes}

外部库类前缀的列表。
插件验证器不会为这些包中的类报告 `No such class`。

{type="narrow"}
类型
: `List<String>`

默认值
: `[]`

#### `ignoredProblems`
{#tasks-runpluginverifier-ignoredproblems}

一个包含将在验证报告中被忽略的问题列表的文件。
它必须包含形式为 `<plugin_xml_id>:<plugin_version>:<problem_description_regexp_pattern>` 的行。

{type="narrow"}
类型
: `File`

默认值
: `null`

#### `teamCityOutputFormat`
{#tasks-runpluginverifier-teamcityoutputformat}

一个控制输出格式的标志 - 如果设置为 `true`，将返回 [TeamCity 测试格式](https://www.jetbrains.com/help/teamcity/service-messages.html)——TeamCity 兼容的输出到标准输出（stdout）。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


#### `subsystemsToCheck`
{#tasks-runpluginverifier-subsystemstocheck}

指定 IDE 中应检查的子系统。

{type="narrow"}
类型
: `String`

默认值
: `all`

可接受值
:
- `all`
- `android-only`
- `without-android`

#### `freeArgs`
{#tasks-runpluginverifier-freeArgs}

作为额外参数直接传递给 IntelliJ 插件验证器的任意命令行参数，除了由插件验证器 DSL 提供的参数。

需要值的参数必须在列表的单独元素中提供。

{type="narrow"}
类型
: `List<String>`

默认值
: `[]`

可接受值
:
- `["-team-city"]` 作为开关
- `["-suppress-internal-api-usages", "jetbrains-plugins"]` 作为带值的参数

### `setupDependencies`
{#tasks-setupdependencies}

配置构建和运行项目所需的依赖项。
该任务会被自动添加到 [“同步后” Gradle 触发器](https://www.jetbrains.com/help/idea/work-with-gradle-tasks.html#config_triggers_gradle) 中，以在 Gradle 同步后立即为 IntelliJ IDEA 提供 IntelliJ SDK 依赖。

> 在从项目中移除 Gradle IntelliJ Plugin 后，可能会出现 `Task 'setupDependencies' not found in root project` 异常。
> 请参阅 [常见问题](tools_gradle_intellij_plugin_faq.md#task-setupdependencies-not-found-in-root-project) 以获取更多详情。
>
{style="warning"}


#### `idea`
{#tasks-setupdependencies-idea}

该任务暴露了 `setupDependencies.idea` 属性，该属性包含用于构建插件的解析 IDE 依赖的引用。

该属性可在 Gradle 配置中引用，以访问 IDE 依赖的类路径。


### `setupInstrumentCode`

准备代码仪器化任务。


#### `instrumentationEnabled`
{#tasks-setupinstrumentcode-instrumentationenabled}

控制代码仪器化是否启用的标志。

{type="narrow"}
类型
: `Boolean`

默认值
: [`intellij.instrumentCode`](#intellij-extension-instrumentcode)


#### `instrumentedDir`
{#tasks-setupinstrumentcode-instrumenteddir}

仪器化类将被保存到的目录路径。

{type="narrow"}
类型
: `Directory`

默认值
: `${project.buildDir}/instrumented`



### `signPlugin`
{#tasks-signplugin}

使用 [marketplace-zip-signer](https://github.com/JetBrains/marketplace-zip-signer) 库，使用提供的密钥对 ZIP 归档进行签名。

在将插件发布到 [JetBrains Marketplace](https://plugins.jetbrains.com) 之前，使用 [`signPlugin`](#tasks-signplugin) 任务进行签名时，需要通过 `signPlugin { ... }` 插件签名 DSL 提供证书链和私钥及其密码。

一旦指定了 [`signPlugin.privateKey`](#tasks-signplugin-privatekey)（或 [`signPlugin.privateKeyFile`](#tasks-signplugin-privatekeyfile)）和 [`signPlugin.certificateChain`](#tasks-signplugin-certificatechain)（或 [`signPlugin.certificateChainFile`](#tasks-signplugin-certificatechainfile)）属性，该任务将在 [`publishPlugin`](#tasks-publishplugin) 任务执行前自动运行。

详情请参阅 [插件签名](plugin_signing.md) 文章。

#### `certificateChain`
{#tasks-signplugin-certificatechain}

包含 X509 证书的字符串。
证书链中的第一个证书将被用作证书颁发机构（CA）。
指向 `cert` 命令行选项。

> 该属性可接受以纯文本或 Base64 编码字符串形式提供的值。
>
{style="note"}

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `certificateChainFile`
{#tasks-signplugin-certificatechainfile}

包含 X509 证书的文件。
证书链中的第一个证书将被用作证书颁发机构（CA）。
指向 `cert-file` 命令行选项。

{type="narrow"}
类型
: `File`

默认值
: `null`


#### `privateKey`
{#tasks-signplugin-privatekey}

以 PEM 格式编码的私钥。
指向 `key` 命令行选项。

> 该属性可接受以纯文本或 Base64 编码字符串形式提供的值。
>
{style="note"}

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `privateKeyFile`
{#tasks-signplugin-privatekeyfile}

包含以 PEM 格式编码的私钥的文件。
指向 `key-file` 命令行选项。

{type="narrow"}
类型
: `File`

默认值
: `null`


#### `password`
{#tasks-signplugin-password}

解密私钥所需的密码。
指向 `key-pass` 命令行选项。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `cliVersion`
{#tasks-signplugin-cliversion}

返回将被使用的 [JetBrains Marketplace ZIP 签名命令行工具](https://github.com/JetBrains/marketplace-zip-signer) 版本。

{type="narrow"}
类型
: `String`

默认值
: `LATEST`


#### `cliPath`
{#tasks-signplugin-clipath}

[JetBrains Marketplace ZIP 签名命令行工具](https://github.com/JetBrains/marketplace-zip-signer) 文件的路径。
优先于 [`signPlugin.cliVersion`](#tasks-signplugin-cliversion)。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `keyStore`
{#tasks-signplugin-keystore}

KeyStore 文件路径。
指向 `ks` 命令行选项。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `keyStorePassword`
{#tasks-signplugin-keystorepassword}

KeyStore 密码。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `keyStoreKeyAlias`
{#tasks-signplugin-keystorekeyalias}

KeyStore 密钥别名。
指向 `ks-key-alias` 命令行选项。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `keyStoreType`
{#tasks-signplugin-keystoretype}

KeyStore 类型。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `keyStoreProviderName`
{#tasks-signplugin-keystoreprovidername}

JCA KeyStore 提供者名称。
指向 `ks-provider-name` 命令行选项。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `inputArchiveFile`
{#tasks-signplugin-inputarchivefile}

输入，未签名的 ZIP 归档文件。
指向 `in` 命令行选项。

由 [`buildPlugin`](#tasks-buildplugin) 任务提供。

#### `outputArchiveFile`
{#tasks-signplugin-outputarchivefile}

输出，已签名的 ZIP 归档文件。
指向 `out` 命令行选项。

预定义为带有 `-signed` 名称后缀的 ZIP 归档文件名。

{type="narrow"}
类型
: `File`


### `verifyPlugin`
{#tasks-verifyplugin}

验证 <path>[plugin.xml](plugin_configuration_file.md)</path> 描述文件的完整性与内容，以及插件归档结构。


#### `ignoreFailures`
{#tasks-verifyplugin-ignorefailures}

指定当此任务执行的验证失败时，构建是否应失败。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


#### `ignoreWarnings`
{#tasks-verifyplugin-ignorewarnings}

指定当此任务执行的验证发出警告时，构建是否应失败。

{type="narrow"}
类型
: `Boolean`

默认值
: `true`


#### `ignoreUnacceptableWarnings`
{#tasks-verifyplugin-ignoreunacceptablewarnings}

指定当此任务执行的验证发出不可接受的警告时，构建是否应失败。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


#### `pluginDir`
{#tasks-verifyplugin-plugindir}

用于验证的构建插件文件的位置。

{type="narrow"}
类型
: `File`

默认值
: `${prepareSandboxTask.destinationDir}/${prepareSandboxTask.pluginName}`


### `verifyPluginConfiguration`
{#tasks-verifypluginconfiguration}

验证插件项目配置：

- [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 属性不能低于当前使用的 IntelliJ SDK 所设置的 [`intellij.version`](#intellij-extension-version) 主版本。
- Java 配置的 `sourceCompatibility` 属性不能低于由 [`intellij.version`](#intellij-extension-version) 指定的用于构建 IntelliJ SDK 的 Java 版本。
- Java 配置的 `targetCompatibility` 属性不能高于由 [`intellij.version`](#intellij-extension-version) 或 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 属性指定的 IDE 运行版本所要求的 Java 版本。
- 如果使用了 Kotlin 配置，其 `kotlinJvmTarget` 属性不能高于由 [`intellij.version`](#intellij-extension-version) 或 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 属性指定的 IDE 运行版本所要求的 Java 版本。
- Kotlin 配置的 `kotlinLanguageVersion` 属性（如果使用）不能低于由 [`intellij.version`](#intellij-extension-version) 或 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 属性指定的 IntelliJ 平台版本中内置的 Kotlin 版本。
- Kotlin 配置的 `kotlinApiVersion` 属性（如果使用）不能高于由 [`intellij.version`](#intellij-extension-version) 或 [`patchPluginXml.sinceBuild`](#tasks-patchpluginxml-sincebuild) 属性指定的 IntelliJ 平台版本中内置的 Kotlin 版本。

> 关于特定 IntelliJ SDK 中使用的 Java 版本的详细信息，请参阅 [](build_number_ranges.md)。

- 使用 Gradle Kotlin 插件时，会自动添加对 Kotlin 标准库（stdlib）的依赖，这可能会与 IntelliJ 平台提供的版本发生冲突。

> 了解更多关于控制此行为的信息，请参阅 [](using_kotlin.md#kotlin-standard-library)。

- 旧的默认 [`runPluginVerifier.downloadDir`](#tasks-runpluginverifier-downloaddir) 路径包含已下载的 IDE，但现在使用的是另一个默认路径。
  [常见问题部分](tools_gradle_intellij_plugin_faq.md#the-plugin-verifier-download-directory-is-set-to-but-downloaded-ides-were-also-found-in) 的链接


### `verifyPluginSignature`
{#tasks-verifypluginsignature}

使用 [marketplace-zip-signer](https://github.com/JetBrains/marketplace-zip-signer) 库验证插件归档文件的签名。

详情请参阅 [插件签名](plugin_signing.md) 文章。

#### `certificateChain`
{#tasks-verifypluginsignature-certificatechain}

> 当前不可用 — 请使用 [`verifyPluginSignature.certificateChainFile`](#tasks-verifypluginsignature-certificatechainfile) 代替。
>
{style="note"}

{type="narrow"}
类型
: `String`

默认值
: `null`


#### `certificateChainFile`
{#tasks-verifypluginsignature-certificatechainfile}

包含 X509 证书的文件。
证书链中的第一个证书将被用作证书颁发机构（CA）。
指向 `cert` 命令行选项。

默认情况下，证书链文件路径设置为 [`signPlugin.certificateChainFile`](#tasks-signplugin-certificatechainfile) 属性的值。
若该属性不存在，则使用 [`signPlugin.certificateChain`](#tasks-signplugin-certificatechain) 属性，但由于 CLI 工具的限制，会创建一个临时文件并将证书链写入其中。

{type="narrow"}
类型
: `File`

默认值
: [`signPlugin.certificateChainFile`](#tasks-signplugin-certificatechainfile)


#### `inputArchiveFile`
{#tasks-verifypluginsignature-inputarchivefile}

输入已签名的 ZIP 归档文件。
指向 `in` 命令行选项。

由 [`signPlugin`](#tasks-signplugin) 任务提供。
