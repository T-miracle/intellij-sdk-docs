<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 任务的 Aware 接口

<link-summary>IntelliJ Platform Gradle Plugin 任务 `*Aware` 接口。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

`*Aware` 接口为 Gradle 任务提供 IntelliJ 平台相关功能和默认约定。
它们扩展了 [`IntelliJPlatformAware`](#IntelliJPlatformAware) 标记接口，并且在应用 IntelliJ Platform Gradle Plugin 时，可以与标准 Gradle 任务注册一起使用。
实现接口本身不会运行关联的工具。具体的依赖项和约定取决于该接口提供的功能。
尤其是，沙箱消费者必须使用 [`applySandboxFrom()`](#SandboxAware-applySandboxFrom) 与生产者关联。

IntelliJ Platform Gradle Plugin 支持创建自定义任务，这些任务可以使用 `*Aware` 接口。
示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.tasks.aware.PluginAware
import org.jetbrains.intellij.platform.gradle.tasks.aware.parse

abstract class RetrievePluginNameTask : DefaultTask(), PluginAware {
    @TaskAction
    fun retrievePluginName() {
        pluginXml.parse { name }.orNull?.let(::println)
    }
}

tasks.register<RetrievePluginNameTask>("retrievePluginName")
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.aware.PluginAware
import org.jetbrains.intellij.platform.gradle.tasks.aware.PluginAwareKt

abstract class RetrievePluginNameTask extends DefaultTask implements PluginAware {
  @TaskAction
  void retrievePluginName() {
    if (pluginXml.present) {
      println(PluginAwareKt.parse(pluginXml.get()) { bean -> bean.name })
    }
  }
}

tasks.register('retrievePluginName', RetrievePluginNameTask)
```

</tab>
</tabs>


## `AutoReloadAware`
{#AutoReloadAware}

<tldr>

**继承自**：[`RunnableIdeAware`](#RunnableIdeAware)

**源码**：[`AutoReloadAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/AutoReloadAware.kt)

</tldr>

提供在 IDE 中运行时自动重新加载插件的可能性。


### `autoReload`
{#AutoReloadAware-autoReload}

启用动态插件的自动重新加载。
动态插件在内容修改时将自动重新加载。

这可以显著加快开发周期，避免在代码更改后需要重新启动整个开发实例。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.autoReload`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-autoReload)



## `ComposeHotReloadAware`
{#ComposeHotReloadAware}

<primary-label ref="gradle-plugin-2.11.0"/>

<tldr>

**依赖于**：[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin) 在非模块项目中

**被继承于**：[`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde)，[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend)，[`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend)，[`runIdeSplitMode`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeSplitMode)

**源码**：[`ComposeHotReloadAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/ComposeHotReloadAware.kt)

</tldr>

提供 Compose 热重载代理所需的 Java Agent 文件路径，以启用 Compose UI 的热重载功能。


### `composeHotReload`
{#ComposeHotReloadAware-composeHotReload}

在任务中启用代码变更后自动重载 Compose UI。
即使启用了此属性，代理也不会附加到分离模式前端进程。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

命令行选项
: `--compose-hot-reload`

### `composeHotReloadAgentConfiguration`
{#ComposeHotReloadAware-composeHotReloadAgentConfiguration}

包含 Compose 热重载代理 JAR 依赖配置。
当启用热重载时，该集合必须解析为恰好一个代理 JAR。
启动时添加 `-XX:+AllowEnhancedClassRedefinition` 和 `-javaagent:<agent path>`；所选运行时必须支持增强类重定义。


{type="narrow"}
类型
: `ConfigurableFileCollection`


## `CoroutinesJavaAgentAware`
{#CoroutinesJavaAgentAware}

<tldr>

**依赖于**：[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin) 在非模块项目中

**被继承于**：[`RunnableIdeAware`](#RunnableIdeAware)，[`TestableAware`](#TestableAware)

**源码**：[`CoroutinesJavaAgentAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/CoroutinesJavaAgentAware.kt)

</tldr>

提供用于启用协程调试的协程库 Java Agent 文件路径。


### `coroutinesJavaAgentFile`
{#CoroutinesJavaAgentAware-coroutinesJavaAgentFile}

协程 Java Agent 文件的路径。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: 自动解析并存储在 [`intellijPlatform.caching.path`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-path) 中。



## `IntelliJPlatformAware`
{#IntelliJPlatformAware}

<tldr>

**源码**：[`IntelliJPlatformAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/IntelliJPlatformAware.kt)

</tldr>

标记需要 IntelliJ Platform Gradle Plugin 预配置的任务。
未声明任何属性或方法。
本页的能力接口直接或间接扩展了它；仅 [`SandboxStructure`](#SandboxStructure) 本身并不具备此特性。


## `IntelliJPlatformVersionAware`
{#IntelliJPlatformVersionAware}

<tldr>

**继承自**：[`RuntimeAware`](#RuntimeAware)，[`CoroutinesJavaAgentAware`](#CoroutinesJavaAgentAware)，[`SplitModeAware`](#SplitModeAware)，[`patchPluginXml`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml)，[`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox)，[`printBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledModules)，[`printBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#printBundledPlugins)，[`dumpBundledModules`](tools_intellij_platform_gradle_plugin_tasks.md#dumpBundledModules)，[`dumpBundledPlugins`](tools_intellij_platform_gradle_plugin_tasks.md#dumpBundledPlugins)，[`intellijPlatformDoctor`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDoctor)，[`intellijPlatformSdk`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformSdk)

**源码**：[`IntelliJPlatformVersionAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/IntelliJPlatformVersionAware.kt)

</tldr>

提供一个任务，使其能够访问项目中当前使用的 IntelliJ 平台信息。

[`intelliJPlatformConfiguration`](#IntelliJPlatformVersionAware-intelliJPlatformConfiguration) 输入属性接收任务的 IntelliJ 平台依赖文件。
解析这些文件可提供诸如 [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo) 和 IntelliJ 平台目录等详细信息。

需要在项目中添加对 IntelliJ 平台的依赖，并可通过 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 中的辅助工具获取。



### `intelliJPlatformConfiguration`
{#IntelliJPlatformVersionAware-intelliJPlatformConfiguration}

存储所选的 IntelliJ 平台依赖文件。

它不应被直接访问。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `intelliJPlatformPluginConfiguration`
{#IntelliJPlatformVersionAware-intelliJPlatformPluginConfiguration}

包含任务的可选 IntelliJ 平台插件依赖文件。
它不应被直接访问。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `intelliJPlatformTestRuntimeFixClasspathConfiguration`
{#IntelliJPlatformVersionAware-intelliJPlatformTestRuntimeFixClasspathConfiguration}

包含带有自定义 IntelliJ 平台核心依赖的 `intellijPlatformTestRuntimeFixClasspath` 配置，用于运行测试。
在 [`TestableAware`](#TestableAware) 预配置期间填充，而非为每个平台感知任务填充。
它不应被直接访问。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `platformPath`
{#IntelliJPlatformVersionAware-platformPath}

提供直接指向 IntelliJ 平台依赖构件的路径。

{type="narrow"}
访问
: 只读

类型
: `Path`


### `productInfo`
{#IntelliJPlatformVersionAware-productInfo}

提供关于 IntelliJ 平台产品的信息。

该信息从 IntelliJ 平台目录中的 <path>product-info.json</path> 文件中获取。

{type="narrow"}
访问
: 只读

类型
: [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo)


### `validateIntelliJPlatformVersion()`
{#IntelliJPlatformVersionAware-validateIntelliJPlatformVersion}

验证解析的 IntelliJ 平台是否受支持，通过与最低支持的 IntelliJ 平台版本进行比对。

调用 [`ProductInfo.validateSupportedVersion()`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo-validateSupportedVersion)。

{type="narrow"}
抛出
: `IllegalArgumentException`



## `JavaCompilerAware`
{#JavaCompilerAware}

<tldr>

**被继承于**：[`instrumentCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode)，[`instrumentTestCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentTestCode)

**源码**：[`JavaCompilerAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/JavaCompilerAware.kt)

</tldr>

提供对 Java 编译器的依赖，以使 [代码注入](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode) 能够正确配置由 IntelliJ 平台提供的 Ant 任务。


### `javaCompilerConfiguration`
{#JavaCompilerAware-javaCompilerConfiguration}

包含 `intellijPlatformJavaCompiler` 配置，并添加了 Java 编译器依赖。

{type="narrow"}
类型
: `ConfigurableFileCollection`



## `KotlinMetadataAware`
{#KotlinMetadataAware}

<tldr>

**继承自**：[`generateManifest`](tools_intellij_platform_gradle_plugin_tasks.md#generateManifest)，[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)，[`intellijPlatformDoctor`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDoctor)

**源码**：[`KotlinMetadataAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/KotlinMetadataAware.kt)

</tldr>

提供从 Kotlin Gradle 插件和 `compileKotlin` 任务中获取 Kotlin 特定元数据的访问权限。
对于 Kotlin Gradle 插件 1.8.0 及更高版本，编译选项从 `compilerOptions` 读取；较早版本使用 `kotlinOptions`。
可选的元数据属性可以被清除；其类型不包含空值参数。


### `kotlinPluginAvailable`
{#KotlinMetadataAware-kotlinPluginAvailable}

表示 Kotlin Gradle 插件已加载并可用。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`


### `kotlinxCoroutinesLibraryPresent`
{#KotlinMetadataAware-kotlinxCoroutinesLibraryPresent}

表示解析的组合 JAR 依赖图中包含一个 `org.jetbrains.kotlinx` 组件，其模块名称以 `kotlinx-coroutines` 开头。
此处包含传递依赖。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 从组合 JAR 依赖图中检测到。


### `kotlinApiVersion`
{#KotlinMetadataAware-kotlinApiVersion}

Kotlin 编译选项的 `apiVersion` 值。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则为配置的编译选项。


### `kotlinLanguageVersion`
{#KotlinMetadataAware-kotlinLanguageVersion}

Kotlin 编译选项的 `languageVersion` 值。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则为配置的编译选项。


### `kotlinVersion`
{#KotlinMetadataAware-kotlinVersion}

项目中使用的 Kotlin 版本。

{type="narrow"}
类型
: `Property<String>`

默认值
: `kotlin.coreLibrariesVersion` 当应用 Kotlin Gradle Plugin 时


### `kotlinJvmTarget`
{#KotlinMetadataAware-kotlinJvmTarget}

Kotlin 编译选项的 `jvmTarget` 值。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则为配置的编译选项。


### `kotlinStdlibDefaultDependency`
{#KotlinMetadataAware-kotlinStdlibDefaultDependency}

`kotlin.stdlib.default.dependency` 在 `gradle.properties` 文件中定义的属性值。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 如果指定了 Gradle 属性值且应用了 Kotlin Gradle Plugin，则使用该属性值



## `ModuleAware`
{#ModuleAware}

<tldr>

**继承自**：[`PluginAware`](#PluginAware)，[`composedJar`](tools_intellij_platform_gradle_plugin_tasks.md#composedJar)，[`initializeIntelliJPlatformPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#initializeIntelliJPlatformPlugin)

**源码**：[`ModuleAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/ModuleAware.kt)

</tldr>

提供当前任务是否在 IntelliJ 平台插件模块上下文下执行的信息。

### `module`
{#ModuleAware-module}

表示当前项目是否代表一个 IntelliJ 平台插件模块。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `PluginManager.isModule`

说明：
- IntelliJ Platform Gradle Plugin 会自动为实现 ModuleAware 的任一任务在任务预配置阶段绑定该属性。
- 此值通常不会手动设置；在任务中消费该值以实现分支逻辑。



## `PluginAware`
{#PluginAware}

<tldr>

**依赖于**：[`patchPluginXml`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml) 用于非模块项目

**被继承于**：[`RunnableIdeAware`](#RunnableIdeAware)，[`prepareJarSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#prepareJarSearchableOptions)，[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)，[`intellijPlatformDoctor`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDoctor)

**源码**：[`PluginAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/PluginAware.kt)

</tldr>

提供当前正在构建的插件信息。

它解析并解析最终的 <path>plugin.xml</path> 描述文件，使其详细信息易于访问。


### `pluginXml`
{#PluginAware-pluginXml}

存储已修补 <path>plugin.xml</path> 文件的路径。
对于模块项目，该约定未设置，因此消费者必须处理缺失的描述文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`patchPluginXml.outputFile`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-outputFile) 用于非模块项目


### `parse {}`
{#PluginAware-parse}

Kotlin 扩展函数提供对解析后的 [`PluginBean`](tools_intellij_platform_gradle_plugin_types.md#PluginBean) 的访问。
`Path` 和 `RegularFile` 重载直接返回块的结果；`Provider<RegularFile>` 重载返回映射后的 `Provider<T>`。
在 Kotlin 中导入 `org.jetbrains.intellij.platform.gradle.tasks.aware.parse`。
Groovy 可以通过显式 bean 参数调用 `PluginAwareKt` 上生成的静态方法。

例如，在具有现有 [`pluginXml`](#PluginAware-pluginXml) 的任务操作内部：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val name = pluginXml.parse { name }.get()
println("Plugin Name: $name")
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.aware.PluginAwareKt

def name = PluginAwareKt.parse(pluginXml.get()) { bean -> bean.name }
println("Plugin Name: $name")
```

</tab>
</tabs>


## `PluginInstallationTargetAware`
{#PluginInstallationTargetAware}

<primary-label ref="gradle-plugin-2.14.0"/>

<tldr>

**继承自**：[`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox)，[`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox)，[`prepareTestIdePerformanceSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestIdePerformanceSandbox)，[`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde)，[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend)，[`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend)，[`runIdeSplitMode`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeSplitMode)

**源码**：[`PluginInstallationTargetAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/PluginInstallationTargetAware.kt)

</tldr>

提供沙箱生产者和分离模式启动任务所用的插件安装目标属性。

### `pluginInstallationTarget`
{#PluginInstallationTargetAware-pluginInstallationTarget}

指定插件在分离模式下应安装到产品的哪个部分。
值为 `BACKEND`、`FRONTEND` 和 `BOTH`。
`BOTH` 为两个进程使用共享的插件目录，而不是创建两个副本。

沙箱生产者通常从 [`intellijPlatform.pluginInstallationTarget`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginInstallationTarget) 获取约定。
[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend) 和 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend) 的生产者默认分别采用 `BACKEND` 和 `FRONTEND`。
[`SandboxAware`](#SandboxAware) 的消费者通过 [`applySandboxFrom()`](#SandboxAware-applySandboxFrom) 从其生产者继承约定。

{type="narrow"}
类型
: [`Property<PluginInstallationTarget>`](tools_intellij_platform_gradle_plugin_types.md#SplitModeAware-PluginInstallationTarget)

默认值
: 任务特定的约定；有效回退是 `BACKEND`


## `PluginVerifierAware`
{#PluginVerifierAware}

<tldr>

**继承自**：[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)

**源码**：[`PluginVerifierAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/PluginVerifierAware.kt)

</tldr>

提供 IntelliJ 插件验证器可执行文件的路径。

通过 [`intellijPlatform.pluginVerifier()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 或 [`intellijPlatform.pluginVerification.cliPath`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-cliPath) 提供命令行接口（CLI）。


### `pluginVerifierExecutable`
{#PluginVerifierAware-pluginVerifierExecutable}

IntelliJ 插件验证器可执行文件的路径。

{type="narrow"}
类型
: `RegularFileProperty`



## `ProblemsAware`
{#ProblemsAware}

<tldr>

**被继承于**：[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)，[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)

**源码**：[`ProblemsAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/ProblemsAware.kt)

</tldr>

提供访问 Gradle 公共 `org.gradle.api.problems.Problems` API 以进行结构化问题报告。
该 Gradle API 处于孵化阶段。

### `problems`
{#ProblemsAware-problems}

提供任务使用的注入 Gradle 问题 API 实例。

{type="narrow"}
类型
: `Problems`


## `ProductReleasesServiceAware`
{#ProductReleasesServiceAware}

<tldr>

**被继承于**：[`printProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#printProductsReleases)，[`dumpProductsReleases`](tools_intellij_platform_gradle_plugin_tasks.md#dumpProductsReleases)，[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)，[`intellijPlatformDiscover`](tools_intellij_platform_gradle_plugin_tasks.md#intellijPlatformDiscover)

**源码**：[`ProductReleasesServiceAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/ProductReleasesServiceAware.kt)

</tldr>

提供共享的产品-发布列表服务。
使用此功能本身并不会解析一个 IDE 分发版本。

### `productReleasesService`
{#ProductReleasesServiceAware-productReleasesService}

在任务预配置期间提供的共享服务。

{type="narrow"}
类型
: `Property<ProductReleasesService>`


## `RunnableIdeAware`
{#RunnableIdeAware}

<tldr>

**扩展**: [`AutoReloadAware`](#AutoReloadAware), [`CoroutinesJavaAgentAware`](#CoroutinesJavaAgentAware), [`PluginAware`](#PluginAware), [`RuntimeAware`](#RuntimeAware), [`SandboxAware`](#SandboxAware), `JavaForkOptions`

**由以下继承**: [`buildSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#buildSearchableOptions), [`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde), [`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend), [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend), [`runIdeSplitMode`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeSplitMode), [`testIdePerformance`](tools_intellij_platform_gradle_plugin_tasks.md#testIdePerformance)

**源码**：[`RunnableIdeAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/RunnableIdeAware.kt)

</tldr>

一个接口，用于运行客座 IDE 所需的各种接口集合。
继承自：
- [`AutoReloadAware`](#AutoReloadAware)
- [`CoroutinesJavaAgentAware`](#CoroutinesJavaAgentAware)
- [`PluginAware`](#PluginAware)
- [`RuntimeAware`](#RuntimeAware)
- [`SandboxAware`](#SandboxAware)
- `JavaForkOptions`

预配置启用断言，并提供 IDE、沙箱以及必需插件的 JVM 参数。
对于 `JavaExec` 任务，它还会设置 IDE 主类、启动类路径以及解析的 Java 启动器。
显式设置 `maxHeapSize`、`minHeapSize`、`-Xmx` 和 `-Xms` 会覆盖相应的分发 VM 参数。
分区模式启动配置使用前端特定的启动和 VM 参数，并且仅需要插件在其选定的安装侧存在。



## `RuntimeAware`
{#RuntimeAware}

<tldr>

**被继承于**：[`RunnableIdeAware`](#RunnableIdeAware)，[`TestableAware`](#TestableAware)，[`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)，[`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration)

**源码**：[`RuntimeAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/RuntimeAware.kt)

</tldr>

提供对 Java 运行时（即 JetBrains Runtime）的访问，该运行时由 `JavaRuntimePathResolver` 解析获得。


### `jetbrainsRuntimeConfiguration`
{#RuntimeAware-jetbrainsRuntimeConfiguration}

存储 JetBrains 运行时依赖文件。
它不应被直接访问。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `runtimeDirectory`
{#RuntimeAware-runtimeDirectory}

Java 运行时的父目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `runtimeArchitecture`
{#RuntimeAware-runtimeArchitecture}

当前用于运行 Gradle 的 Java 运行时的架构。
从 `os.arch` 系统属性初始化。

{type="narrow"}
类型
: `Property<String>`


### `runtimeMetadata`
{#RuntimeAware-runtimeMetadata}

通过在解析的 [`runtimeDirectory`](#RuntimeAware-runtimeDirectory) 中运行 Java 可执行文件获取的元数据。
这描述了所选的运行时，不一定是运行 Gradle 的 JVM。

{type="narrow"}
类型
: `MapProperty<String, String>`


### `runtimeLauncher`
{#RuntimeAware-runtimeLauncher}

一个使用解析的 [`runtimeDirectory`](#RuntimeAware-runtimeDirectory) 配置的自定义 `JavaLauncher` 实例。

{type="narrow"}
类型
: `Property<JavaLauncher>`



## `SandboxStructure`
{#SandboxStructure}

<tldr>

**被继承于**：[`SandboxAware`](#SandboxAware)，[`SplitModeAware`](#SplitModeAware)

**源码**：[`SandboxStructure`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/SandboxStructure.kt)

</tldr>

定义了由与 IDE 沙箱交互的任务使用的公共沙箱目录和标志。

### `sandboxDirectory`
{#SandboxStructure-sandboxDirectory}

包含运行中的 IDE 读取和生成内容的目录。
沙箱生产者通常使用 <path>[intellijPlatform.sandboxContainer]/[project.name]/[productCode]-[productVersion]</path>。

{type="narrow"}
类型
: `DirectoryProperty`

### `sandboxConfigDirectory`
{#SandboxStructure-sandboxConfigDirectory}

位于 [`sandboxDirectory`](#SandboxStructure-sandboxDirectory) 内部的一个配置目录。

{type="narrow"}
类型
: `DirectoryProperty`

### `sandboxPluginsDirectory`
{#SandboxStructure-sandboxPluginsDirectory}

位于 [`sandboxDirectory`](#SandboxStructure-sandboxDirectory) 内部的一个插件目录。

{type="narrow"}
类型
: `DirectoryProperty`

### `sandboxSystemDirectory`
{#SandboxStructure-sandboxSystemDirectory}

位于 [`sandboxDirectory`](#SandboxStructure-sandboxDirectory) 内部的一个系统目录。

{type="narrow"}
类型
: `DirectoryProperty`

### `sandboxLogDirectory`
{#SandboxStructure-sandboxLogDirectory}

位于 [`sandboxDirectory`](#SandboxStructure-sandboxDirectory) 内的日志目录。

{type="narrow"}
类型
: `DirectoryProperty`

### `testSandbox`
{#SandboxStructure-testSandbox}

定义当前沙箱是否与测试相关。

{type="narrow"}
类型
: `Property<Boolean>`


## `SandboxAware`
{#SandboxAware}

<tldr>

**依赖项**：传递给 [`applySandboxFrom()`](#SandboxAware-applySandboxFrom) 的生产者。

**被继承于**：[`RunnableIdeAware`](#RunnableIdeAware)，[`TestableAware`](tools_intellij_platform_gradle_plugin_task_awares.md#TestableAware)

**源码**：[`SandboxAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/SandboxAware.kt)

</tldr>

提供对沙箱容器及其内部特定目录的快速访问。

使用 [`intellijPlatform.sandboxContainer`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-sandboxContainer) 扩展属性和项目所应用的 IntelliJ 平台类型及版本获取沙箱容器路径。


### 沙箱后缀 {id="SandboxAware-sandboxSuffix"}
{#SandboxAware-sandboxSuffix}

`SandboxAware` 未声明 `sandboxSuffix` 属性。
在生产者上配置 [`PrepareSandboxTask.sandboxSuffix`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-sandboxSuffix)。


### `sandboxDirectory`
{#SandboxAware-sandboxDirectory}

包含运行中的 IDE 读取和生成内容的目录。

目录名称取决于当前运行任务所使用的平台类型和版本。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxConfigDirectory`
{#SandboxAware-sandboxConfigDirectory}

位于 [`sandboxDirectory`](#SandboxAware-sandboxDirectory) 内部的一个配置目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxPluginsDirectory`
{#SandboxAware-sandboxPluginsDirectory}

位于 [`sandboxDirectory`](#SandboxAware-sandboxDirectory) 内部的一个插件目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxSystemDirectory`
{#SandboxAware-sandboxSystemDirectory}

位于 [`sandboxDirectory`](#SandboxAware-sandboxDirectory) 内部的一个系统目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxLogDirectory`
{#SandboxAware-sandboxLogDirectory}

位于 [`sandboxDirectory`](#SandboxAware-sandboxDirectory) 内的日志目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `applySandboxFrom(TaskProvider)`
{#SandboxAware-applySandboxFrom}

用于将沙箱生产者（如 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 或 [`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox) 任务）中的沙箱配置应用到沙箱消费者的辅助方法。
它为生产者添加了对沙箱目录和 `testSandbox` 的依赖关系以及约定。
对于实现分离模式功能的消费者，它也传递分离模式和安装目标约定。
值在读取时才最终确定，因此应在消费者读取之前配置生产者。


### `applyFrontendSandboxFrom(TaskProvider)`
{#SandboxAware-applyFrontendSandboxFrom}

调用 [`applySandboxFrom()`](#SandboxAware-applySandboxFrom)，然后将配置、插件、系统和日志目录约定替换为生产者的前端目录。
对于插件目录，当有效安装目标为 `BOTH` 时，它使用共享后端目录。
这被用于分离模式前端消费者，例如 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend)。



## `SigningAware`
{#SigningAware}

<tldr>

**被继承于**：[`signPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin)，[`verifyPluginSignature`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginSignature)

**源码**：[`SigningAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/SigningAware.kt)

</tldr>

提供市场地方 ZIP 签名可执行文件的路径。
通过 `intellijPlatform.zipSigner()` 或 [`intellijPlatform.signing.cliPath`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-cliPath) 提供该路径。


### `zipSignerExecutable`
{#SigningAware-zipSignerExecutable}

市场地方 ZIP 签名可执行文件的路径。

{type="narrow"}
类型
: `RegularFileProperty`


## `SplitModeAware`
{#SplitModeAware}

<tldr>

**继承自**：[`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox)，[`prepareTestSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestSandbox)，[`prepareTestIdePerformanceSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTestIdePerformanceSandbox)，[`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde)，[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend)，[`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend)，[`runIdeSplitMode`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeSplitMode)

**源码**：[`SplitModeAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/SplitModeAware.kt)

</tldr>

支持在 [分离模式](split_mode_and_remote_development.md) 中检查插件，IDE 后端和 JetBrains 客户端前端在独立进程中运行。
使用 [`PluginInstallationTargetAware.pluginInstallationTarget`](#PluginInstallationTargetAware-pluginInstallationTarget) 选择插件安装的位置。

[分离模式](split_mode_and_remote_development.md) 需要 IntelliJ 平台版本 `241.14473` 或更高版本。


### `splitMode`
{#SplitModeAware-splitMode}

启用 IDE 运行时的分离模式。
[`SandboxAware`](#SandboxAware) 的消费者从其生产者继承此约定。
[`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend) 和 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend) 的沙箱生产者默认启用分离模式。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 任务特定；通常由 [`intellijPlatform.splitMode`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-splitMode) 用于沙箱生产者。


### `pluginInstallationTarget`
{#SplitModeAware-pluginInstallationTarget}

由 [`PluginInstallationTargetAware`](#PluginInstallationTargetAware) 声明，而非 `SplitModeAware` 本身声明。
请参阅 [`pluginInstallationTarget`](#PluginInstallationTargetAware-pluginInstallationTarget) 了解其值和任务特定的约定。

### `splitModeTarget`
{#SplitModeAware-splitModeTarget}

<secondary-label ref="deprecated"/>

[`pluginInstallationTarget`](#PluginInstallationTargetAware-pluginInstallationTarget) 的兼容性别名。
其值使用已弃用的 `SplitModeAware.SplitModeTarget` 枚举，包含 `BACKEND`、`FRONTEND` 和 `BOTH` 条目。
使用 `SplitModeAware.PluginInstallationTarget` 配合替换属性。

{type="narrow"}
类型
: `Property<SplitModeAware.SplitModeTarget>`

### `sandboxConfigFrontendDirectory`
{#SplitModeAware-sandboxConfigFrontendDirectory}

位于沙箱内的前端配置目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxPluginsFrontendDirectory`
{#SplitModeAware-sandboxPluginsFrontendDirectory}

位于沙箱内的前端插件目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxSystemFrontendDirectory`
{#SplitModeAware-sandboxSystemFrontendDirectory}

位于沙箱内的前端系统目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `sandboxLogFrontendDirectory`
{#SplitModeAware-sandboxLogFrontendDirectory}

位于沙箱内的前端日志目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `splitModeFrontendProperties`
{#SplitModeAware-splitModeFrontendProperties}

用于在 IDE 以分离模式启动时配置前端进程的属性文件路径。

{type="narrow"}
类型
: `Provider<RegularFile>`

默认值
: <path>[sandboxDirectory]/frontend.properties</path>


### `splitModeFrontendJoinLinkFile`
{#SplitModeAware-splitModeFrontendJoinLinkFile}

用于存储当前分离模式下前端连接链接的文件路径。
由 [`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend) 写入，被 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend) 在两者独立启动时读取。

{type="narrow"}
类型
: `Provider<RegularFile>`

默认值
: <path>[sandboxDirectory]/split-mode-frontend.join.link</path>


### `splitModeBackendPidFile`
{#SplitModeAware-splitModeBackendPidFile}

用于尽可能记录运行后端的 OS 进程标识符的路径。
后端启动前会检查该路径是否存在有效的 IDE 进程，当被管理的进程退出时会将其删除。

{type="narrow"}
类型
: `Provider<RegularFile>`

默认值
: <path>[sandboxDirectory]/split-mode-backend.pid</path>


### `splitModeFrontendPidFile`
{#SplitModeAware-splitModeFrontendPidFile}

提供前端 PID 文件的路径。
当前前端启动实现不会填充该文件；不应将其作为前端正在运行的证据。

{type="narrow"}
类型
: `Provider<RegularFile>`

默认值
: <path>[sandboxDirectory]/split-mode-frontend.pid</path>


### `effectivePluginInstallationTarget`
{#SplitModeAware-effectivePluginInstallationTarget}

解析有效的插件安装目标。
当可用时，[`pluginInstallationTarget`](#PluginInstallationTargetAware-pluginInstallationTarget) 属性优先于已弃用的 `splitModeTarget` 别名。
如果这两个属性都没有值，则有效目标为 `BACKEND`。

{type="narrow"}
类型
: `Provider<PluginInstallationTarget>`


### `validateSplitModeSupport()`
{#SplitModeAware-validateSplitModeSupport}

验证解析后的 IntelliJ 平台是否支持 Split Mode。

{type="narrow"}
抛出
: `IllegalArgumentException`



## `TestableAware`
{#TestableAware}

<tldr>

**被继承于**：[`prepareTest`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTest)，[`testIde`](tools_intellij_platform_gradle_plugin_tasks.md#testIde)，[`testUi`](tools_intellij_platform_gradle_plugin_tasks.md#testIdeUi)，[`testIdePerformance`](tools_intellij_platform_gradle_plugin_tasks.md#testIdePerformance)

**源码**：[`TestableAware`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/aware/TestableAware.kt)

</tldr>

提供测试任务所需的运行时、协程代理、沙箱和类路径能力。
它继承自 [`RuntimeAware`](#RuntimeAware)、[`CoroutinesJavaAgentAware`](#CoroutinesJavaAgentAware) 和 [`SandboxAware`](#SandboxAware)，但不继承 [`PluginAware`](#PluginAware) 或 [`RunnableIdeAware`](#RunnableIdeAware)。
普通的 `test` 任务通过 [`prepareTest`](tools_intellij_platform_gradle_plugin_tasks.md#prepareTest) 获取这些能力。

### `intellijPlatformClasspathConfiguration`
{#TestableAware-intellijPlatformClasspathConfiguration}

保存 `intellijPlatformClasspath` 配置。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `intellijPlatformTestClasspathConfiguration`
{#TestableAware-intellijPlatformTestClasspathConfiguration}

保存 `intellijPlatformTestClasspath` 配置。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `intellijPlatformTestRuntimeClasspathConfiguration`
{#TestableAware-intellijPlatformTestRuntimeClasspathConfiguration}

保存 `intellijPlatformTestRuntimeClasspath` 配置。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `pluginDirectory`
{#TestableAware-pluginDirectory}

指定插件构件在测试时存放的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[sandboxPluginsDirectory]/[intellijPlatform.projectName]</path>
