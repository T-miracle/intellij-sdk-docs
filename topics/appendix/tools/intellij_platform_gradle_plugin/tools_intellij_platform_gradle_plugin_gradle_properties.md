<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle 属性文件

<link-summary>IntelliJ Platform Gradle Plugin 提供一组 Gradle 属性来控制其行为。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

IntelliJ Platform Gradle Plugin 暴露了多个 Gradle 属性，用于控制部分低级 Gradle 插件行为。
为了启用或禁用某个特定功能，请在 <path>gradle.properties</path> 文件中添加一个项目属性，其格式如下：

```properties
org.jetbrains.intellij.platform.<name>=<value>
```


## `downloadSources`
{#downloadSources}

告诉 IDE 在使用 IntelliJ Platform Gradle Plugin 时需要下载源码。

值会直接传递给 [IDEA Gradle 插件](https://docs.gradle.org/current/userguide/idea_plugin.html) 的 `idea.module.downloadSources` 属性。

参阅：
- [`IdeaModule.downloadSources`](https://docs.gradle.org/current/dsl/org.gradle.plugins.ide.idea.model.IdeaModule.html#org.gradle.plugins.ide.idea.model.IdeaModule:downloadSources)

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.downloadSources=true
```


## `intellijPlatformCache`
{#intellijPlatformCache}

指定本地 IntelliJ 平台缓存目录的位置，用于存储与当前项目相关的文件，例如：
- 为 [`localPlatformArtifacts`](tools_intellij_platform_gradle_plugin_repositories_extension.md#additional-repositories) 本地 Ivy 仓库生成的 XML 文件
- [`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin) 任务使用的自更新锁文件
- 用于解析 IDE 版本的缓存产品发布列表

> 该目录应从版本控制中排除。
>
{style="warning"}

{type="narrow"}
默认值
: <path>[rootProject]/.intellijPlatform/</path>

示例
:
```properties
org.jetbrains.intellij.platform.intellijPlatformCache=/path/to/intellijPlatformCache/
```


## `intellijPlatformIdesCache`
{#intellijPlatformIdesCache}

<primary-label ref="gradle-plugin-2.7.0"/>

指定 IntelliJ 平台 IDEs 缓存目录的位置，用于存储下载的 IDE 分发版本及相关构件
以及相关构件。
此缓存用于避免在不同项目构建中重复下载相同的 IDE 版本，并且可以在多个项目之间共享。
序列化的 IDE 布局索引存储在其 <path>layoutIndex/</path> 子目录中。

**注意：** 此目录可以跨项目共享，并应从版本控制中排除。

参阅：
- [Extension: `intellijPlatform.caching.ides`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-ides)

{type="narrow"}
默认值
: <path>[intellijPlatformCache](#intellijPlatformCache)/ides/</path>

示例
:
```properties
org.jetbrains.intellij.platform.intellijPlatformIdesCache=/path/to/ides-cache/
```

## `intellijPlatformIdesCacheEnabled`
{#intellijPlatformIdesCacheEnabled}

<primary-label ref="gradle-plugin-2.10.5"/>

指示 IntelliJ 平台 IDE 的缓存是否在全球范围内启用。

该属性仍可使用 `useCache` 在 IntelliJ 平台依赖配置中进行本地覆盖。

参阅：
- [Extension: `intellijPlatform.caching.ides.enabled`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-ides-enabled)

{type="narrow"}
默认值
: `false`

示例
:
```properties
org.jetbrains.intellij.platform.intellijPlatformIdesCacheEnabled=true
```

## `localPlatformArtifacts`
{#localPlatformArtifacts}

应用于 `repositories {}` 块的 [`localPlatformArtifacts()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#additional-repositories) 条目是必需的，以确保需要在正确使用由 IntelliJ Platform Gradle Plugin 和 Gradle 加载之前进行额外预处理的项目依赖项。

{type="narrow"}
默认值
: <path>[intellijPlatformCache](#intellijPlatformCache)/localPlatformArtifacts/</path>

示例
:
```properties
org.jetbrains.intellij.platform.localPlatformArtifacts=/path/to/localPlatformArtifacts/
```


## `noSearchableOptionsWarning`
{#noSearchableOptionsWarning}

当 [`buildSearchableOptions` task](tools_intellij_platform_gradle_plugin_tasks.md#buildSearchableOptions) 未产生任何结果时，例如插件未实现任何 [设置](settings.md)，系统会显示警告，建议禁用该功能以提升与 [`buildSearchableOptions` property](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-buildSearchableOptions) 的性能。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.noSearchableOptionsWarning=false
```


## `forceBuildSearchableOptions`
{#forceBuildSearchableOptions}

<primary-label ref="gradle-plugin-2.15.0"/>

强制执行 [`buildSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#buildSearchableOptions) 任务，即使描述符分析未发现任何 `Configurable` 扩展点。
该属性会覆盖自动跳过优化以及 [`intellijPlatform.buildSearchableOptions`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-buildSearchableOptions) 扩展属性。

{type="narrow"}
默认值
: `false`

示例
:
```properties
org.jetbrains.intellij.platform.forceBuildSearchableOptions=true
```


## `paidPluginSearchableOptionsWarning`
{#paidPluginSearchableOptionsWarning}

由于 IDE 的限制，无法以无界面模式运行 IDE 以收集付费插件的可搜索选项。
由于付费插件需要提供有效许可证并显示 UI 对话框，无法处理此类情况，任务将失败。
此功能标志在付费插件运行任务时显示指定警告。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.paidPluginSearchableOptionsWarning=false
```


## `productsReleasesAndroidStudioUrl`
{#productsReleasesAndroidStudioUrl}

<secondary-label ref="gradle-plugin-changed-2.18.0"/>

指定从何处获取所有 Android Studio 版本列表的 URL。
JSON 列表用于解析 Android Studio 分布版本，并为 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务选择 IDE。
自定义镜像必须提供 JSON 而非 XML。

{type="narrow"}
默认值
: `https://jb.gg/android-studio-releases-list.json`

示例
:
```properties
org.jetbrains.intellij.platform.productsReleasesAndroidStudioUrl=https://...
```


## `productsReleasesJetBrainsIdesUrl`
{#productsReleasesJetBrainsIdesUrl}

在 `2.18.0` 中已被移除。
JetBrainsIDE 版本列表现在通过 [`productsReleasesCdnBuildsUrl`](#productsReleasesCdnBuildsUrl) 进行配置。


## `selfUpdateCheck`
{#selfUpdateCheck}

检查当前使用的 IntelliJ Platform Gradle Plugin 是否过时，并判断是否有新版本可用。
更新检查从 [Gradle 插件门户](https://plugins.gradle.org/m2/) 读取 Maven 元数据。

如果当前版本已过时，插件将发出警告，显示当前版本和最新版本信息。

功能支持 Gradle [`--offline`](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_execution_options) 模式。

> 强烈建议始终使用最新可用版本。
> 更早版本的插件可能无法完全支持最新的 IDE 版本。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.selfUpdateCheck=false
```


## `subscriptionKey`
{#subscriptionKey}

<primary-label ref="gradle-plugin-2.19.0"/>

指定一个 IntelliJ IDEA 订阅密钥文件的路径，该文件作为 [`intellijPlatform.subscriptionKey`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-subscriptionKey) 的默认值使用。
密钥文件被复制到 <path>config/idea.key</path>，并在每个准备好的沙箱中从 <path>config/disabled_plugins.txt</path> 中移除 `com.intellij.modules.ultimate`。
设置 [`PrepareSandboxTask.subscriptionKey`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-subscriptionKey) 以覆盖特定沙箱任务的该值。

> 将密钥文件保留在版本控制之外。
> 该属性包含路径，而非订阅密钥本身。
>
{style="warning"}

{type="narrow"}
默认值
: 空（订阅激活已禁用）

示例
:
```text
org.jetbrains.intellij.platform.subscriptionKey=/path/to/idea.key
```

为所有项目全局配置密钥文件路径，请通过 `ORG_GRADLE_PROJECT_org.jetbrains.intellij.platform.subscriptionKey` 环境变量设置相应的 Gradle 项目属性。


## `testIdeBundledPluginsClasspathEnabled`
{#testIdeBundledPluginsClasspathEnabled}

在 `2.20.0` 中已被移除。
IntelliJ 平台 <path>product-info.json</path> 文件中声明的内置插件现在始终被添加到 [`testIde`](tools_intellij_platform_gradle_plugin_tasks.md#testIde) 和普通 Gradle [`test`](tools_intellij_platform_gradle_plugin_tasks.md#test) 任务使用的类路径中。
使用 [`testIdeBundledPluginsClasspathExcludes`](#testIdeBundledPluginsClasspathExcludes) 来排除可选的内置插件。


## `testIdeBundledPluginsClasspathExcludes`
{#testIdeBundledPluginsClasspathExcludes}

指定一个由逗号分隔的内置插件 ID 或模块 ID 列表，这些插件将被排除在 [`testIde`](tools_intellij_platform_gradle_plugin_tasks.md#testIde) 和普通 Gradle [`test`](tools_intellij_platform_gradle_plugin_tasks.md#test) 任务使用的类路径之外。
需要被排除插件的内置插件也会被一并排除。
被测试插件所依赖的插件、其插件依赖项，或显式声明的内置插件和模块，永远不会被排除。

显式设置此属性将覆盖所有默认值，包括以下版本特定的排除项。
设置为空值以禁用默认的 ID 排除。

{type="narrow"}
默认值
: `com.intellij.openRewrite,com.intellij.ja,com.intellij.ko,com.intellij.zh,org.jetbrains.plugins.vue,org.jetbrains.plugins.clion.radler`

  默认情况下，还会在 IntelliJ 平台 `2023.3`（构建号 `233`）上排除 `com.intellij.spring.boot`，在 `2024.1`（构建号 `241`）上排除 `com.intellij.swagger`。
  这些 IDE 版本不包含相应的测试服务实现。

示例
:
```text
org.jetbrains.intellij.platform.testIdeBundledPluginsClasspathExcludes=
```


## `verifyPluginDefaultRecommendedIdes`
{#verifyPluginDefaultRecommendedIdes}

<primary-label ref="gradle-plugin-2.14.0"/>

控制是否在未显式配置 IntelliJ 插件验证器 IDE 时，自动使用 [`intellijPlatform.pluginVerification.ides.recommended()`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ides)。
请保持此选项开启，以进行正常的兼容性检查。
选择项遵循当前发布目录，因此目标 IDE 集可以在不修改构建配置的情况下发生变化。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.verifyPluginDefaultRecommendedIdes=false
```


## `shimServerPort`
{#shimServerPort}

指定本地 Shim 服务器的起始端口。
Shim 服务器用于将请求代理到已注册的 [`customPluginRepository()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#plugin-repositories) 授权的自定义插件仓库。
如果端口被占用，服务器会尝试后续端口，直到找到一个可用端口。

{type="narrow"}
默认值
: `7348`

示例
:
```properties
org.jetbrains.intellij.platform.shimServerPort=7348
```


## `useCacheRedirector`
{#useCacheRedirector}

控制由 IntelliJ Platform Gradle Plugin 添加的 Maven 仓库是使用 JetBrains 缓存重定向器还是直接 URL。
将此属性设置为 `false`，以在存在替代方案时使用直接 URL。
没有直接替代方案的仓库（如 JetBrains 运行时仓库）保留其配置的 URL。
对于隔离网络，请参阅 [](tools_intellij_platform_gradle_plugin_repositories_extension.md#mirrored-repositories)。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.useCacheRedirector=false
```


## `useDefaultSandboxExclusions`
{#useDefaultSandboxExclusions}

<primary-label ref="gradle-plugin-2.19.0"/>

控制 IntelliJ 平台提供的 Kotlin 标准库和 Kotlin 协程依赖是否默认从沙箱运行时类路径中排除。
排除规则适用于为运行 IDE 和测试准备的沙箱，包括 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 和 [`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox) 任务。
将此属性设置为 `false` 可以退出默认的排除规则。

{type="narrow"}
默认值
: `true`

示例
:
```text
org.jetbrains.intellij.platform.useDefaultSandboxExclusions=false
```


## `addDefaultIntelliJPlatformDependencies`
{#addDefaultIntelliJPlatformDependencies}

控制在创建 IntelliJ 平台依赖时是否应自动添加默认的 IntelliJ 平台依赖（如 `com.intellij` 和 `intellij.rider`）。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.platform.addDefaultIntelliJPlatformDependencies=false
```



## `productsReleasesCdnBuildsUrl`
{#productsReleasesCdnBuildsUrl}

指定从何处获取 JetBrains IDE 版本列表的 URL。
`{type}` 占位符会被替换为产品代码。
JSON 列表提供了 IDE 解析、JetBrains 客户端以及 IntelliJ 插件验证器目标的版本、构建号、发布渠道和下载链接。

{type="narrow"}
默认值
: `https://data.services.jetbrains.com/products?code={type}&fields=code,releases.type,releases.version,releases.build,releases.downloads`

示例
:
```properties
org.jetbrains.intellij.platform.productsReleasesCdnBuildsUrl=https://...
```


## `verifyPluginProjectConfigurationMutedMessages`
{#verifyPluginProjectConfigurationMutedMessages}

允许静默特定由 [`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration) 任务报告的消息。
该属性接受由逗号分隔的消息模式列表。
每个模式均使用大小写敏感的子字符串搜索匹配消息文本。

{type="narrow"}
默认值
: empty（没有消息被静音）

示例
:
```properties
org.jetbrains.intellij.platform.verifyPluginProjectConfigurationMutedMessages=Kotlin Standard Library,Java Runtime is not JetBrains Runtime
```
