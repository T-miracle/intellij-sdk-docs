<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 仓库扩展

<link-summary>IntelliJ Platform Gradle Pluginrepositories 扩展点。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

这是一个用于在 Gradle 构建脚本中管理 IntelliJ 平台仓库的扩展类。
它被应用于 `RepositoryHandler`。

可在 `Project` 作用域和 Gradle 设置的 `DependencyResolutionManagement` 中使用。

提供方法用于添加：

- IntelliJ 平台仓库（用于发布版、快照版和夜间构建）
- JetBrains Marketplace 仓库（用于依赖非内置插件）
- JetBrains 运行时仓库
- Android Studio 和 IntelliJ 平台二进制发布仓库（用于 IntelliJ 插件验证器）
- Ivy 本地仓库（用于访问本地依赖）

<snippet id="recommendedCallout">

> 大多数情况下，[`defaultRepositories()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories) 仓库就足够了。
>
{style="tip"}

**示例：**

配置 Maven Central 和 [`defaultRepositories()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories) 仓库：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  mavenCentral()

  intellijPlatform {
    defaultRepositories()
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
```

</tab>
</tabs>


</snippet>

## 默认仓库 {id="default-repositories"}
{#default-repositories}

默认仓库定义适用于大多数插件。

| 函数                | 说明                                                                                                |
|-------------------------|------------------------------------------------------------------------------------------------------------|
| `defaultRepositories()` | 应用一组构建插件和运行常见任务所需的推荐仓库。 |

包括：
- `jetbrainsIdeInstallers()` 和 `androidStudioInstallers()`——IntelliJ 平台和 Android Studio 安装器发布通道，用于开发和运行 IntelliJ 插件验证器
- `releases()` 和 `snapshots()`——IntelliJ 平台发布通道
- `localPlatformArtifacts()`——用于使用 IntelliJ 平台内置的插件或引用本地 IDE
- `jetbrainsRuntime()`——JetBrains 运行时发布版本
- `marketplace()` – JetBrains Marketplace 插件仓库
- `intellijDependencies()` – 用于解析运行特定任务时所用的额外 IntelliJ 平台依赖

## 在隔离网络中工作 {id="mirrored-repositories"}
{#mirrored-repositories}

当 Gradle 在隔离网络中运行时，无法访问 IntelliJ 平台构件、插件及附加依赖所使用的公共仓库。
在此类配置中，请避免使用 `defaultRepositories()`，改用内部镜像仓库。
即使使用了镜像，也请在 `repositories {}` 中保留 `localPlatformArtifacts()`，因为它是一个本地 Ivy 仓库，用于内置插件、本地 IDE 及其他本地构件。

`defaultRepositories()` 辅助工具会添加以下远程仓库。
将这些端点内部进行镜像或代理：

缓存重定向端点（默认使用）：
- IntelliJ 平台发布版：`https://cache-redirector.jetbrains.com/www.jetbrains.com/intellij-repository/releases`
- IntelliJ 平台快照版：`https://cache-redirector.jetbrains.com/www.jetbrains.com/intellij-repository/snapshots`
- IntelliJ 平台依赖：`https://cache-redirector.jetbrains.com/intellij-dependencies`
- JetBrains Marketplace（Maven）：`https://cache-redirector.jetbrains.com/plugins.jetbrains.com/maven`
- JetBrains 运行时（Ivy）：`https://cache-redirector.jetbrains.com/intellij-jbr`

直接端点（当缓存重定向器禁用时）：
- IntelliJ 平台发布版：`https://www.jetbrains.com/intellij-repository/releases`
- IntelliJ 平台快照版：`https://www.jetbrains.com/intellij-repository/snapshots`
- IntelliJ 平台依赖：`https://packages.jetbrains.team/maven/p/ij/intellij-dependencies`
- JetBrains Marketplace（Maven）：`https://plugins.jetbrains.com/maven`

安装器仓库（Ivy）：
- JetBrainsIDE 安装器：`https://download.jetbrains.com`
- Android Studio 安装器：`https://redirector.gvt1.com/edgedl/android/studio`

大多数仓库助手接受一个配置操作，以覆盖创建仓库的 URL、凭据或内容过滤器。
例如 `releases { url = uri("https://example.com/intellij-releases") }` 替换发布仓库的 URL，而不会更改其他仓库。
`customPluginRepository()` 助手是一个例外；请参阅 [插件仓库](#plugin-repositories) 了解其本地模拟和认证限制。

仓库镜像不会重定向独立的元数据请求，例如 IDE 发布列表或插件更新检查。
对于这些请求，请参阅 [`productsReleasesCdnBuildsUrl`](tools_intellij_platform_gradle_plugin_gradle_properties.md#productsReleasesCdnBuildsUrl)，
[`productsReleasesAndroidStudioUrl`](tools_intellij_platform_gradle_plugin_gradle_properties.md#productsReleasesAndroidStudioUrl),
和 [`selfUpdateCheck`](tools_intellij_platform_gradle_plugin_gradle_properties.md#selfUpdateCheck) 属性。
参阅 [](tools_intellij_platform_gradle_plugin_faq.md#offline-mode)。

## IntelliJ 平台安装器 {id="intellij-platform-installers"}

IntelliJ 平台安装包是最终交付给最终用户用于在其机器上安装和运行产品的 IDE 分发版本。
这些安装包也可用于开发和运行与 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务集成的 IntelliJ 插件验证工具。

| 函数                    | 说明                                                |
|-----------------------------|------------------------------------------------------------|
| `jetbrainsIdeInstallers()`  | 增加一个用于访问 JetBrains IDE 安装包的仓库。 |
| `androidStudioInstallers()` | 增加一个用于访问 Android Studio 安装包的仓库。 |

参阅：
- [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-installers)
- [](intellij_artifacts.md)
- [](verifying_plugin_compatibility.md)


## IntelliJ Maven 仓库 {id="intellij-maven-repositories"}

IntelliJ 平台构件也可以以多操作系统归档形式分发，但其中不包含 [](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md) 内置组件，需显式添加到项目依赖中。

以下 IntelliJ 平台仓库不仅包含稳定版、快照版和夜间版的 IntelliJ 平台发布版本，还包含各种依赖项，例如：
- 用于 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#code-instrumentation) 的 Java 编译器
- 用于 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing) 的测试框架

| 函数      | 说明                                                                                 |
|---------------|---------------------------------------------------------------------------------------------|
| `releases()`  | 添加了一个用于访问 IntelliJ 平台稳定版本的仓库。                          |
| `snapshots()` | 添加了一个用于访问 IntelliJ 平台快照版本的仓库。                        |
| `nightly()`   | 添加了一个用于访问 IntelliJ 平台夜间版本的仓库，该版本不公开提供。 |

参阅：
- [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-multi-os-archives)
- [](intellij_artifacts.md)


## 插件仓库 {id="plugin-repositories"}

可以使用 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助方法定义对另一个插件的依赖。
这样的插件会像其他依赖一样，通过添加到项目配置中的仓库在 Gradle 中解析。

统一托管插件的仓库是 [JetBrains Marketplace](https://plugins.jetbrains.com)，可通过 `marketplace()` 辅助方法添加。
要引用其插件，使用 [`plugin(id, version)`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 依赖辅助方法。

也可以从除 JetBrains Marketplace 之外的普通 Maven 仓库解析插件。
在这种情况下，使用 [`plugin(id, version, group)`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 来引用它们，它将构建 `group:id:version` 插件坐标。

第三种可能是使用一个 [自定义插件仓库](custom_plugin_repository.md)，通过定义指向 XML 列表文件的 URL 来提供可选的授权凭据，例如：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.CustomPluginRepositoryType

repositories {
  intellijPlatform {
    customPluginRepository("https://example.com/plugins.xml", CustomPluginRepositoryType.SIMPLE) {
      credentials<HttpHeaderCredentials> {
        name = "Authorization"
        value = "Automation amFrdWJfdGVzdDotX...MkV2UkFwekFWTnNwZjA="
      }
      authentication {
        create<HttpHeaderAuthentication>("header")
      }
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.CustomPluginRepositoryType

repositories {
  intellijPlatform {
    customPluginRepository('https://example.com/plugins.xml', CustomPluginRepositoryType.SIMPLE) { repository ->
      repository.credentials(HttpHeaderCredentials) {
        name = 'Authorization'
        value = 'Automation amFrdWJfdGVzdDotX...MkV2UkFwekFWTnNwZjA='
      }
      repository.authentication {
        header(HttpHeaderAuthentication)
      }
    }
  }
}
```

</tab>
</tabs>

`customPluginRepository()` 通过本地 HTTP 代理服务器将 XML 列表和插件下载暴露给 Gradle。
将上游列表 URL 作为 `url` 参数传递；配置操作无法更改该参数。
该操作在为其代理 URL 分配后配置本地 Ivy 仓库；更改 `url` 会替换该端点，而不是上游 URL。
辅助工具在之后不会重置 URL，因此覆盖它可能会导致插件解析失败。
只有 `PasswordCredentials` 和 `HttpHeaderCredentials` 由操作配置的内容会被转发到上游，而不是任意的 Gradle 认证设置。
关于代理服务器端口配置，请参阅 [`shimServerPort`](tools_intellij_platform_gradle_plugin_gradle_properties.md#shimServerPort)。

最终的插件归档将使用与解析列表相同的凭据进行解析。

| 函数                            | 说明                                                                                                                                                              |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `marketplace()`                     | 添加一个用于访问托管在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上的插件的仓库。                                                                |
| `customPluginRepository(url, type)` | 创建一个自定义插件仓库，从中可以解析插件。支持可选凭据（例如HttpHeaderCredentials）。参阅 [](custom_plugin_repository.md)。 |

> 如果使用 macOS 且 [配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html) 已启用，请参阅 [本常见问题解答条目](tools_intellij_platform_gradle_plugin_faq.md#external-process-unsupported-macos)。
{style="note"}


## 其他仓库 {id="additional-repositories"}

| 函数                            | 说明                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `localPlatformArtifacts()`          | 某些依赖项，如 [本地 IntelliJ 平台实例](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform) 和内置的 IDE 插件，需要在被 IntelliJ Platform Gradle Plugin 使用并由 Gradle 加载之前进行额外的预处理。<p> 此预处理涉及生成描述这些特定构件的 XML 文件。生成后，这些文件将存储在唯一的自定义 [Ivy](https://ant.apache.org/ivy/) 仓库目录中。</p> |
| `intellijDependencies()`            | 添加一个用于访问 IntelliJ 平台依赖项的仓库。                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `jetbrainsRuntime()`                | 为访问 [JetBrains 运行时](ide_development_instance.md#using-a-jetbrains-runtime-for-the-development-instance) 版本添加一个仓库。                                                                                                                                                                                                                                                                                                                                                    |

参阅：

- [](plugin_dependencies.md)

<snippet id="localPlatformArtifacts_required">

> 注意，除非使用推荐的默认值 [`defaultRepositories()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories)，
> [`localPlatformArtifacts()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#additional-repositories) 项需要显式添加到 `repositories {}` 块中，以使用本地依赖（内置插件、本地 IDE、自定义插件仓库等）。
>
{style="tip" title="localPlatformArtifacts() 与 defaultRepositories()"}

</snippet>

<include from="snippets.topic" element-id="missingContent"/>
