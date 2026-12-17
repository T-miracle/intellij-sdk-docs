<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 类型

<link-summary>IntelliJ Platform Gradle Plugin 数据类型、枚举和常量。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

本页列出了用于配置依赖项、扩展和 [](tools_intellij_platform_gradle_plugin_tasks.md) 的类型。

## `Coordinates`
{#Coordinates}

[`Coordinates`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/models/Coordinates.kt)

表示不含版本的 Maven 坐标。
由 [`platformDependency()` and `testPlatformDependency()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#tools) 使用。

| 属性     | 类型     | 说明                         |
|--------------|----------|-------------------------------------|
| `groupId`    | `String` | Maven 组 ID。                    |
| `artifactId` | `String` | Maven 构件 ID。                 |

使用 `Coordinates(groupId, artifactId)` 构造值。
其 `toString()` 表示形式为 `groupId:artifactId`。

## `CustomPluginRepositoryType`
{#CustomPluginRepositoryType}

[`CustomPluginRepositoryType`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/CustomPluginRepositoryType.kt)

Kotlin 类型别名用于 `com.jetbrains.plugin.structure.intellij.repository.CustomPluginRepositoryListingType`，
用于选择 [自定义插件仓库](tools_intellij_platform_gradle_plugin_repositories_extension.md#plugin-repositories) 的列表格式。
列表类型包括 `SIMPLE` 和 `PLUGIN_REPOSITORY`。

该别名不定义单独的 Java 类。
在 Groovy 中，直接导入并使用 `com.jetbrains.plugin.structure.intellij.repository.CustomPluginRepositoryListingType`，而不是 Kotlin 的别名。

## `FailureLevel`
{#FailureLevel}

[`VerifyPluginTask.FailureLevel`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginTask.kt)

枚举类，用于描述 IntelliJ 插件验证器 CLI 工具以 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务运行时的失败级别。

| 名称                               | 说明                                                                         |
|------------------------------------|-------------------------------------------------------------------------------------|
| `COMPATIBILITY_WARNINGS`           | 检测到与指定 IDE 版本的兼容性警告。                  |
| `COMPATIBILITY_PROBLEMS`           | 检测到与指定 IDE 版本的兼容性问题。                  |
| `DEPRECATED_API_USAGES`            | 插件使用了标记为已弃用的 API（`@Deprecated`）。                               |
| `SCHEDULED_FOR_REMOVAL_API_USAGES` | 插件使用了标记为即将移除的 API（`@ApiStatus.ScheduledForRemoval`）。 |
| `EXPERIMENTAL_API_USAGES`          | 插件使用了标记为实验性的 API（`@ApiStatus.Experimental`）。                 |
| `INTERNAL_API_USAGES`              | 插件使用了标记为内部的 API（`@ApiStatus.Internal`）。                         |
| `OVERRIDE_ONLY_API_USAGES`         | 错误使用仅供重写的 API（`@ApiStatus.OverrideOnly`）。                  |
| `NON_EXTENDABLE_API_USAGES`        | 错误地使用了不可扩展的 API（`@ApiStatus.NonExtendable`）。                |
| `PLUGIN_STRUCTURE_WARNINGS`        | 插件的结构无效。                                           |
| `MISSING_DEPENDENCIES`             | 插件缺少一些依赖项。                                               |
| `INVALID_PLUGIN`                   | 提供的插件构件无效。                                              |
| `NOT_DYNAMIC`                      | 插件可能无法在不重启 IDE 的情况下启用或禁用。                  |
| `ALL`                              | EnumSet 包含所有可能选项的常量。                                   |
| `NONE`                             | EnumSet 包含无选项的常量。                                             |

`NOT_DYNAMIC` 仅从控制台输出中检测到，无法与 [`verifyPlugin.teamCityOutputFormat = true`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-teamCityOutputFormat) 结合（即使通过 `ALL` 选择）；如果同时设置两者，[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务会立即失败。

参阅：
- [Extension: `intellijPlatform.pluginVerification.failureLevel`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-failureLevel)
- [Tasks: `verifyPlugin.failureLevel`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-failureLevel)
- [API 状态概览](verifying_plugin_compatibility.md#ide-support)


## `IntelliJPlatformDependencyConfiguration`
{#IntelliJPlatformDependencyConfiguration}

[`IntelliJPlatformDependencyConfiguration`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/extensions/IntelliJPlatformDependencyConfiguration.kt)

配置目标 IntelliJ 平台依赖。
被 `create(configuration)` 接受，并传递给目标平台助手的配置回调。
其 `type`、`version`、`productMode`、`useInstaller` 和 `useCache` 属性支持直接值和提供者赋值。
请参阅 [依赖配置参数](tools_intellij_platform_gradle_plugin_dependencies_extension.md#dependency-configuration-parameters) 以了解其类型和默认值。

## `IntelliJPlatformType`
{#IntelliJPlatformType}

<secondary-label ref="gradle-plugin-intellij-idea-2.9.0"/>
<secondary-label ref="gradle-plugin-pycharm-2.10.0"/>

[`IntelliJPlatformType`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/IntelliJPlatformType.kt)

描述了所有可用于插件开发、依赖解析和插件验证的 IntelliJ 平台类型。

每个条目暴露 `code: String`、`maven: Coordinates?` 和 `installer: Coordinates?`。
坐标缺失意味着该产品不可用对应分发格式。
下面的安装器列指示的是是否声明了安装器坐标，而不是每个版本是否都可用。

| 名称                    | 代码   | Maven 坐标                                  | 安装器坐标 |
|-------------------------|--------|----------------------------------------------------|:--------------:|
| `AndroidStudio`         | `AI`   | -                                                  |    &check;     |
| `Aqua`                  | `QA`   | -                                                  |    &check;     |
| `CLion`                 | `CL`   | `com.jetbrains.intellij.clion:clion`               |    &check;     |
| `DataGrip`              | `DB`   | -                                                  |    &check;     |
| `DataSpell`             | `DS`   | -                                                  |    &check;     |
| `FleetBackend`          | `FLIJ` | `com.jetbrains.intellij.fleetBackend:fleetBackend` |                |
| `Gateway`               | `GW`   | `com.jetbrains.intellij.gateway:gateway`           |    &check;     |
| `GoLand`                | `GO`   | `com.jetbrains.intellij.goland:goland`             |    &check;     |
| `IntellijIdeaCommunity` | `IC`   | `com.jetbrains.intellij.idea:ideaIC`               |    &check;     |
| `IntellijIdeaUltimate`  | `IU`   | `com.jetbrains.intellij.idea:ideaIU`               |    &check;     |
| `IntellijIdea`          | `IU`   | `com.jetbrains.intellij.idea:idea`                 |    &check;     |
| `JetBrainsClient`       | `JBC`  | -                                                  |    &check;     |
| `MPS`                   | `MPS`  | -                                                  |    &check;     |
| `PhpStorm`              | `PS`   | `com.jetbrains.intellij.phpstorm:phpstorm`         |    &check;     |
| `PyCharm`               | `PY`   | `com.jetbrains.intellij.pycharm:pycharm`           |    &check;     |
| `PyCharmProfessional`   | `PY`   | `com.jetbrains.intellij.pycharm:pycharmPY`         |    &check;     |
| `PyCharmCommunity`      | `PC`   | `com.jetbrains.intellij.pycharm:pycharmPC`         |    &check;     |
| `Rider`                 | `RD`   | `com.jetbrains.intellij.rider:riderRD`             |    &check;     |
| `RubyMine`              | `RM`   | `com.jetbrains.intellij.rubymine:rubymine`         |    &check;     |
| `RustRover`             | `RR`   | `com.jetbrains.intellij.rustrover:RustRover`       |    &check;     |
| `WebStorm`              | `WS`   | `com.jetbrains.intellij.webstorm:webstorm`         |    &check;     |
| `Writerside`            | `WRS`  | `com.jetbrains.intellij.idea:writerside`           |    &check;     |

说明：
- `Aqua`（`QA`）和 `Writerside`（`WRS`）已弃用，不再作为目标 IntelliJ 平台产品提供。
- `IntellijIdeaCommunity`（`IC`）和 `PyCharmCommunity`（`PC`）仅适用于早于 2025.3（构建 253）的版本。
  对于 2025.3 及以上版本，请使用 `IntellijIdea`（`IU`）和 `PyCharm`（`PY`）。
- `IntellijIdeaUltimate`（`IU`）和 `PyCharmProfessional`（`PY`）是早于 2025.3（构建 253）版本的遗留类型。
  对于 2025.3 及以上版本，请使用 `IntellijIdea`（`IU`）和 `PyCharm`（`PY`）。

### 产品代码转换 {id="IntelliJPlatformType-conversion"}
{#IntelliJPlatformType-conversion}

`IntelliJPlatformType.fromCode(code)` 将产品代码转换为枚举项，并对未知代码抛出 `IllegalArgumentException`。
对于共享代码 `IU` 和 `PY`，分别返回 `IntellijIdea` 和 `PyCharm`。

`IntelliJPlatformType.fromCode(code, version)` 还会考虑发布版本或构建号。
对于 2025.3 版本之前（构建号 253）的版本，它将 `IU` 映射到 `IntellijIdeaUltimate`，并将 `PY` 映射到 `PyCharmProfessional`。
对于较新版本，它返回统一的产品类型。
目标平台依赖助手在处理字符串代码和枚举参数时使用此版本感知的转换，除非版本为 `"latest"`。

公共的 `toIntelliJPlatformType(version)` 扩展接受一个 `String` 或 `IntelliJPlatformType` 值。
`IntelliJPlatformType.validateVersion(version)` 拒绝在统一产品边界及以上版本的社区产品版本。
`IntelliJPlatformType.toString()` 返回产品代码，而不是枚举项名称。

## `ProductMode`
{#ProductMode}

[`ProductMode`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/ProductMode.kt)

描述请求的产品模式，该模式在目标平台依赖中进行配置。

| 名称       | 说明                                                                                                                                                                                                                          |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MONOLITH` | 表示此过程本身执行所有必要的任务以提供智能功能。这是所有 IDE 的默认模式。                                                                                                    |
| `FRONTEND` | 表示该进程不执行如代码分析等繁重任务，而是从另一个进程获取必要信息。目前由 JetBrains 客户端连接到远程开发主机或 Code With Me 会话使用。 |
| `BACKEND`  | 作为远程开发主机运行的 IDE。                                                                                                                                                                                        |

`FRONTEND` 解析 JetBrains 客户端安装程序，而不是请求的产品的 IDE 分发包。
`BACKEND` 保留请求产品本身的分发包。
两种非 `MONOLITH` 模式均需要一个受管理的本地 IDE 路径，即使依赖项的 `useCache` 属性为 `false`。

参阅：
- [依赖扩展：依赖配置参数](tools_intellij_platform_gradle_plugin_dependencies_extension.md#dependency-configuration-parameters)
- [类型：SplitModeAware.PluginInstallationTarget](tools_intellij_platform_gradle_plugin_types.md#SplitModeAware-PluginInstallationTarget)

## `PluginBean`
{#PluginBean}

[`PluginBean`](%gh-pv%/intellij-plugin-structure/structure-intellij/src/main/java/com/jetbrains/plugin/structure/intellij/beans/PluginBean.java)

描述 <path>plugin.xml</path> 文件的内容。

参阅：
- [](plugin_configuration_file.md)

## `ProductInfo`
{#ProductInfo}

[`ProductInfo`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/models/ProductInfo.kt)

表示 IntelliJ 平台产品的相关信息。

该信息从 IntelliJ 平台目录中的 <path>product-info.json</path> 文件中获取。
参阅相应的 [`product-info.schema.json`](%gh-ic%/platform/buildData/resources/product-info.schema.json)。

| 名称                | 说明                                                              |
|---------------------|--------------------------------------------------------------------------|
| `name`              | 产品的名称，例如“IntelliJ IDEA”。                                |
| `version`           | 产品的发布版本，例如“2023.2”。                     |
| `versionSuffix`     | 版本的后缀，例如“EAP”。                                   |
| `buildNumber`       | 产品的构建号，例如 "232.8660.185"。                    |
| `productCode`       | 产品的代码，例如 "IU"。                                             |
| `envVarBaseName`    | 用于产品特定环境变量的基名。               |
| `dataDirectoryName` | 产品数据的目录名称。                                  |
| `minRequiredJavaVersion` | 产品所需的最低 Java 版本，当指定时。  |
| `svgIconPath`       | 产品 SVG 图标文件的路径。                                 |
| `productVendor`     | 产品的供应商。                                               |
| `launch`            | 产品针对不同操作系统和架构的启动配置列表。 |
| `customProperties`  | 产品自定义属性的列表。                            |
| `bundledPlugins`    | 当前版本捆绑提供的插件列表。           |
| `fileExtensions`    | 与产品关联的文件扩展名列表。                 |
| `modules`           | 产品模块的列表。                                      |
| `layout`            | 模块和插件之间的依赖关系映射。                            |

公共 Kotlin 扩展属性也暴露 `fullVersion`（`productCode-buildNumber`），版本感知的 `type`（`IntelliJPlatformType`），
以及 `frontendSplitRootModule`（产品特定的前端拆分模块 ID）。

启动入口使用 `ProductInfo.Launch.OS` 的值 `Linux`、`Windows` 和 `macOS`。
布局入口使用 `ProductInfo.LayoutItemKind` 的值 `plugin`、`pluginAlias`、`productModuleV2` 和 `moduleV2`。

### `validateSupportedVersion()`
{#ProductInfo-validateSupportedVersion}

验证解析的 IntelliJ 平台是否受支持，通过与最低支持的 IntelliJ 平台版本进行比对。

如果提供的版本较低，会抛出一个 `IllegalArgumentException` 并附带适当的消息。

{type="narrow"}
抛出
: `IllegalArgumentException`


## `ProductRelease.Channel`
{#ProductRelease-Channel}

[`ProductRelease.Channel`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/models/ProductRelease.kt)

[JetBrains IDEs](intellij_platform.md#ides-based-on-the-intellij-platform) 使用的可用通道列表
以及 [Android Studio](android_studio.md) 用于描述二进制发布版本。

| 名称        | 说明                |
|-------------|----------------------------|
| `RELEASE`   | 稳定版发布。            |
| `EAP`       | 早期访问计划。      |
| `MILESTONE` | 里程碑版发布。         |
| `BETA`      | 测试版发布。              |
| `CANARY`    | 可疑版发布。            |
| `PATCH`     | 修补版发布。             |
| `RC`        | 发布候选版。         |
| `PREVIEW`   | 预览版发布。           |

通道可用性取决于产品的发布元数据。

参阅：
- [Extension: `intellijPlatform.pluginVerification.ides`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ides)
- [Tasks: `printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases)


## `ProductReleasesFilterParameters`
{#ProductReleasesFilterParameters}

[`ProductReleasesFilterParameters`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/providers/ProductReleasesFilterParameters.kt)

为 IntelliJ 插件验证器提供清晰方式来筛选二进制产品发布版本的接口。

| 名称         | 说明                                                                                          |
|--------------|------------------------------------------------------------------------------------------------------|
| `sinceBuild` | 用于匹配二进制 IDE 发布版本的构建号。                                     |
| `untilBuild` | 用于匹配二进制 IDE 发布版本的构建号上限。                                    |
| `types`      | 一个匹配的 [`IntelliJPlatformType`](#IntelliJPlatformType) 类型列表。                            |
| `channels`   | 用于搜索的二进制发布版本的 [`ProductRelease.Channel`](#ProductRelease-Channel) 类型列表。 |

参阅：
- [Extension: `intellijPlatform.pluginVerification.ides`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ides)
- [Tasks: `printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases)
- [Gradle Properties: `productsReleasesAndroidStudioUrl`](tools_intellij_platform_gradle_plugin_gradle_properties.md#productsReleasesAndroidStudioUrl)
- [Gradle Properties: `productsReleasesJetBrainsIdesUrl`](tools_intellij_platform_gradle_plugin_gradle_properties.md#productsReleasesJetBrainsIdesUrl)


## `RequestedIntelliJPlatform`
{#RequestedIntelliJPlatform}

[`RequestedIntelliJPlatform`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/services/RequestedIntelliJPlatformsService.kt)

表示请求的 IntelliJ 平台构建，包含其类型、版本以及安装/缓存偏好设置。
由 Gradle 插件内部使用，用于在开发、依赖解析和插件验证过程中传播平台设置。

| 名称           | 说明                                                                       |
|----------------|-----------------------------------------------------------------------------------|
| `type`         | IntelliJ 平台类型。参阅 [`IntelliJPlatformType`](#IntelliJPlatformType)。      |
| `version`      | 要使用的 IntelliJ 平台版本（例如，“2024.2”、“241.15989.150”）。 |
| `useInstaller` | 是否应使用平台的安装分发包。                |
| `useCache`     | 在解析平台时是否应使用自定义缓存目录。      |
| `productMode`  | 所期望的产品模式。参阅 [`ProductMode`](#ProductMode)。                          |
| `isNightly`    | 请求是否针对夜间平台构建。用于在 [依赖版本选择](tools_intellij_platform_gradle_plugin_dependencies_extension.md#dependency-version-selection) 中。 |

## `SplitModeAware.PluginInstallationTarget`（以前称为 `SplitModeTarget`） {id="SplitModeAware-PluginInstallationTarget"}
{#SplitModeAware-PluginInstallationTarget}

[`SplitModeAware.PluginInstallationTarget`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/SplitModeAware.kt)

描述产品中的一个部分，开发的插件在 _splitMode_ 模式下可安装，由 [`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware) 处理。

| 名称       | 说明                                       |
|------------|---------------------------------------------------|
| `BACKEND`  | 在后端 IDE 中安装插件。                |
| `FRONTEND` | 在前端 IDE 中安装插件。               |
| `BOTH`     | 在后端和前端 IDE 中均安装插件。 |

## `Subsystems`
{#Subsystems}

[`VerifyPluginTask.Subsystems`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginTask.kt)

指定 IntelliJ 插件验证 CLI 工具在 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务中应检查的 IDE 子系统。

| 名称              | 说明                                  |
|-------------------|----------------------------------------------|
| `ALL`             | 验证全部代码。                             |
| `ANDROID_ONLY`    | 仅验证与 Android 支持相关的代码。 |
| `WITHOUT_ANDROID` | 排除与 Android 支持相关的错误。 |

参阅：
- [Extension: `intellijPlatform.pluginVerification.subsystemsToCheck`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-subsystemsToCheck)
- [Tasks: `verifyPlugin.subsystemsToCheck`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-subsystemsToCheck)


## `TestFrameworkType`
{#TestFrameworkType}

[`TestFrameworkType`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/TestFrameworkType.kt)

允许添加 `test-framework` 测试库变体。
请参阅 [依赖项扩展：测试](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)。

`TestFrameworkType` 是一个密封类，其变体是 Kotlin 单例对象，而非枚举项。
每个变体暴露其构件 `coordinates`。
在 Groovy 中，通过其 `INSTANCE` 字段访问变体，例如 `TestFrameworkType.JUnit5CodeInsight.INSTANCE`。

### 平台测试框架 {id="TestFrameworkType-Platform"}
{#TestFrameworkType-Platform}

<secondary-label ref="gradle-plugin-junit5-code-insight-2.19.0"/>
<secondary-label ref="gradle-plugin-junit5-variants-2.20.0"/>
<secondary-label ref="gradle-plugin-starter-products-2.18.0"/>

IntelliJ 平台的通用测试框架。

| 名称       | 坐标                                                                                                                                                                                                                                                                                                                 |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Platform` | <p>`com.jetbrains.intellij.platform:test-framework`</p><p>**参阅下方“已知问题”**</p>                                                                                                                                                                                                                                  |
| `JUnit5`   | <p>`com.jetbrains.intellij.platform:test-framework-junit5`</p><p>**参阅下方“已知问题”**</p>                                                                                                                                                                                                                           |
| `JUnit5CodeInsight` | `com.jetbrains.intellij.platform:test-framework-junit5-code-insight`                                                                                                                                                                                                                                       |
| `JUnit5Eel` | `com.jetbrains.intellij.platform:test-framework-junit5-eel`                                                                                                                                                                                                                                                        |
| `JUnit5Highlighting` | `com.jetbrains.intellij.platform:test-framework-junit5-highlighting`                                                                                                                                                                                                                                       |
| `JUnit5ProjectStructure` | `com.jetbrains.intellij.platform:test-framework-junit5-project-structure`                                                                                                                                                                                                                                 |
| `Bundled`  | <p>添加了 <path>[platformPath]/lib/testFramework.jar</path> 文件 </p><p>**参阅下方“使用内置”**</p>                                                                                                                                                                                                                      |
| `Metrics`  | `com.jetbrains.intellij.tools:ide-metrics-benchmark`<br/> `com.jetbrains.intellij.tools:ide-metrics-collector` <br/> `com.jetbrains.intellij.tools:ide-util-common`                                                                                                                                                         |
| `Starter`  | `com.jetbrains.intellij.tools:ide-starter-squashed` <br/> `com.jetbrains.intellij.tools:ide-starter-junit5` <br/> `com.jetbrains.intellij.tools:ide-starter-driver` <br/> `com.jetbrains.intellij.driver:driver-client` <br/> `com.jetbrains.intellij.driver:driver-sdk` <br/> `com.jetbrains.intellij.driver:driver-model` |

`Starter` 在通过 `testFramework()` 使用时，从 `262`（2026.2）开始为目标 IDE 构建添加了产品特定的构件。
这些构件使用组 `com.jetbrains.intellij.tools` 和带有 `ide-starter-product-` 前缀以及以下后缀的构件 ID：

- `idea-ultimate`, `idea-community`, `pycharm`, `pycharm-community`
- `goland`, `rider`, `webstorm`, `phpstorm`, `rubymine`
- `clion`, `datagrip`, `rustrover`, `android-studio`, `gateway`

对于早期版本，这些产品特定构件被省略；表格中列出的六个构件仍被保留。

> 与 `Platform` 和 `JUnit5` 测试框架相关的已知问题：
> - [](tools_intellij_platform_gradle_plugin_faq.md#missing-opentest4j-dependency-in-test-framework)
> - [](tools_intellij_platform_gradle_plugin_faq.md#junit5-test-framework-refers-to-junit4)
>
{title="已知问题"}

> 仅在测试明确需要目标 IDE 随附的 <path>lib/testFramework.jar</path> 时才使用 `Bundled`，且没有合适的已发布的 `TestFrameworkType` 变体。
> 当可用时，优先选择 `Platform` 或其中一个已发布的 `Plugin.*` 变体。
>
{style="warning" title="使用 Bundled 类型"}

### UI 工具测试框架 {id="TestFrameworkType-UiUtil"}
{#TestFrameworkType-UiUtil}

<primary-label ref="gradle-plugin-2.17.0"/>

用于使用 UI Driver 框架进行测试的工具模块。
这些 API 可能不稳定，并且可能在无需通知的情况下发生变更。

| 名称              | 坐标                                                     |
|-------------------|-----------------------------------------------------------------|
| `UiUtil.Debugger` | `com.jetbrains.intellij.debugger:debugger-ui-test-util`         |
| `UiUtil.Jupyter`  | `com.jetbrains.intellij.jupyter:jupyter-ui-test-util`           |

### 插件测试框架 {id="TestFrameworkType-Plugin"}
{#TestFrameworkType-Plugin}

<secondary-label ref="gradle-plugin-kotlin-test-framework-2.17.0"/>

一些插件提供了专用的测试框架，例如 `Plugin.Java` 在使用 Java/JVM 相关功能时。

| 名称                    | 坐标                                                               | 参阅       |
|-------------------------|---------------------------------------------------------------------------|-----------------|
| `Plugin.CLion`          | `com.jetbrains.intellij.clion:clion-merged-test-framework`                | [](clion.md)    |
| `Plugin.CSS`            | `com.jetbrains.intellij.css:css-test-framework`                           | [](webstorm.md) |
| `Plugin.Debugger`       | `com.jetbrains.intellij.platform:debugger-test-framework`                 |                 |
| `Plugin.Execution`      | `com.jetbrains.intellij.platform:execution-test-framework`                |                 |
| `Plugin.ExternalSystem` | `com.jetbrains.intellij.platform:external-system-test-framework`          |                 |
| `Plugin.Go`             | `com.jetbrains.intellij.go:go-test-framework`                             | [](goland.md)   |
| `Plugin.IJent`          | `com.jetbrains.intellij.platform:ijent-test-framework`                    |                 |
| `Plugin.Ruby`           | `com.jetbrains.intellij.idea:ruby-test-framework`                         | [](rubymine.md) |
| `Plugin.Java`           | `com.jetbrains.intellij.java:java-test-framework`                         | [](idea.md)     |
| `Plugin.JavaScript`     | `com.jetbrains.intellij.javascript:javascript-test-framework`             | [](webstorm.md) |
| `Plugin.Jupyter`        | `com.jetbrains.intellij.jupyter:jupyter-test-framework`                   |                 |
| `Plugin.Kotlin`         | `com.jetbrains.intellij.kotlin:kotlin-base-test-framework`                |                 |
| `Plugin.LSP`            | `com.jetbrains.intellij.platform:lsp-test-framework`                      |                 |
| `Plugin.Maven`          | `com.jetbrains.intellij.maven:maven-test-framework`                       |                 |
| `Plugin.MLCompletion`   | `com.jetbrains.intellij.ml:ml-llm-completion-test-framework`              |                 |
| `Plugin.MLCompletionCloud` | `com.jetbrains.intellij.ml:ml-llm-completion-cloud-test-framework`     |                 |
| `Plugin.MLNextEdits`    | `com.jetbrains.intellij.ml:ml-llm-next-edits-test-framework`              |                 |
| `Plugin.NavBar`         | `com.jetbrains.intellij.platform:navbar-test-framework`                   |                 |
| `Plugin.Notebooks`      | `com.jetbrains.intellij.notebooks:notebooks-visualization-test-framework` |                 |
| `Plugin.PolySymbols`    | `com.jetbrains.intellij.platform:poly-symbols-test-framework`             |                 |
| `Plugin.Python`         | `com.jetbrains.intellij.python:python-community-test-framework`           | [](pycharm.md)  |
| `Plugin.Qodana`         | `com.jetbrains.intellij.qodana:qodana-test-framework`                     |                 |
| `Plugin.RDClient`       | `com.jetbrains.intellij.rd:rd-client-test-framework`                      |                 |
| `Plugin.ReSharper`      | `com.jetbrains.intellij.resharper:resharper-test-framework`               | [](rider.md)    |
| `Plugin.Rider`          | `com.jetbrains.intellij.rider:rider-test-framework`                       | [](rider.md)    |
| `Plugin.Statistics`     | `com.jetbrains.intellij.platform:statistics-test-framework`               |                 |
| `Plugin.UAST`           | `com.jetbrains.intellij.platform:uast-test-framework`                     |                 |
| `Plugin.VCS`            | `com.jetbrains.intellij.platform:vcs-test-framework`                      |                 |
| `Plugin.XML`            | `com.jetbrains.intellij.xml:xml-test-framework`                           |                 |
| `Plugin.WebSymbols`     | `com.jetbrains.intellij.platform:web-symbols-test-framework`              |                 |

## `Variant`
{#Variant}

[`Variant`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/Variant.kt)

一个描述原生目标的数据显示类，具有 `os: String` 和 `arch: String` 属性。
它不是枚举类型。
公共 `org.jetbrains.intellij.platform.gradle.variants` 列表包含这六种组合：

| `os`      | `arch`              |
|-----------|---------------------|
| `linux`   | `x86_64`, `arm64` |
| `mac`     | `x86_64`, `arm64` |
| `windows` | `x86_64`, `arm64` |

原生目标标识符使用 `mac`，而非 `macOS`，并使用 `arm64`，而非 `aarch64`。
参阅 [`intellijPlatform.nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants) 以配置目标特定文件。

## `VerificationReportsFormats`
{#VerificationReportsFormats}

[`VerifyPluginTask.VerificationReportsFormats`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginTask.kt)

枚举类，描述由 IntelliJ 插件验证器 CLI 工具在 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务中运行时生成的结果类型。

| 名称       | 说明                    |
|------------|--------------------------------|
| `PLAIN`    | 纯文本文件。               |
| `HTML`     | HTML 格式输出文件。    |
| `MARKDOWN` | Markdown 文件。                 |
| `ALL`      | EnumSet 包含所有可能选项的常量。 |
| `NONE`     | EnumSet 包含无选项的常量。           |

参阅：
- [Extension: `intellijPlatform.pluginVerification.verificationReportsFormats`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-verificationReportsFormats)
- [Tasks: `verifyPlugin.verificationReportsFormats`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-verificationReportsFormats)


<include from="snippets.topic" element-id="missingContent"/>
