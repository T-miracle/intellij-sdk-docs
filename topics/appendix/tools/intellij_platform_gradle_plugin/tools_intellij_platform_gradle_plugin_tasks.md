<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 任务

<link-summary>IntelliJ Platform Gradle Plugin 任务。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

IntelliJ Platform Gradle Plugin 引入了一组用于处理基于 IntelliJ 的 IDE 插件开发活动的任务，例如构建、验证、测试和发布插件归档。

任务的可用性取决于已应用的 [插件](tools_intellij_platform_gradle_plugin_plugins.md)。
一些已注册的任务会通过配置标志被跳过，而自定义测试任务必须显式注册。

任务可以相互依赖，实现 [](tools_intellij_platform_gradle_plugin_task_awares.md)，并且可以独立配置。
缓存是任务特定的：交互式 IDE 运行、测试和报告不会被追踪，而归档任务和其他工具可能禁用构建缓存。
然而，大多数情况都将由 [](tools_intellij_platform_gradle_plugin_extension.md) 覆盖。

## 任务组 {id="task-groups"}

<secondary-label ref="gradle-plugin-changed-2.19.0"/>

插件将其注册的任务组织到专用的 Gradle 组中，这些组在 <control>Gradle</control> 工具窗口和 `gradle tasks` 输出中可见：

- <control>intellij platform</control>– 构建和运行任务，例如 [`buildPlugin`](#buildPlugin)、[`runIde`](#runIde)、[`signPlugin`](#signPlugin) 和 [`publishPlugin`](#publishPlugin)。
- <control>intellij platform verification</control>– 验证任务，例如 [`verifyPlugin`](#verifyPlugin)、[`verifyPluginProjectConfiguration`](#verifyPluginProjectConfiguration)、[`verifyPluginStructure`](#verifyPluginStructure) 和 [`verifyPluginSignature`](#verifyPluginSignature)。
- <control>intellij platform info</control>– 信息性任务，用于打印解析数据，例如 [`printBundledPlugins`](#printBundledPlugins)、[`printBundledModules`](#printBundledModules) 和 [`printProductsReleases`](#printProductsReleases)。

中间和内部任务，例如 [`prepareSandbox`](#prepareSandbox) 或 [`instrumentCode`](#instrumentCode)，未分配到任何组，显示在 Gradle 的其他任务下。
运行 `./gradlew tasks --all` 以将其包含在任务列表中。



## `buildPlugin`
{#buildPlugin}

<link-summary>构建插件并准备 ZIP 归档用于测试和部署。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`jarSearchableOptions`](#jarSearchableOptions)、[`prepareSandbox`](#prepareSandbox)

**扩展**：[`Zip`][gradle-zip-task]

**源码**：[`BuildPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/BuildPluginTask.kt)

</tldr>

构建插件并准备 ZIP 归档用于测试和部署。

它接收包含构建项目及其所有模块和依赖项的 [`prepareSandbox`](#prepareSandbox) 任务输出，以及 [`jarSearchableOptions`](#jarSearchableOptions) 任务的输出。

生成的归档文件存储在 <path>[buildDirectory]/distributions/[`archiveFile`](#buildPlugin-archiveFile)</path> 中，
其名称和位置可通过 [`archiveFile`](#buildPlugin-archiveFile) 基础任务提供的属性进行控制。
[`Zip`](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.bundling.Zip.html) 的基础任务。
默认情况下，`archiveBaseName` 从 [`intellijPlatform.projectName`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-projectName) 设置，而不是来自 <path>plugin.xml</path> 中的显示名称。

<include from="plugin_content.md" element-id="doNotRepackageLibraries"/>


### `archiveFile`
{#buildPlugin-archiveFile}

指定代表任务生成的输出文件的归档文件。

{type="narrow"}
类型
: `RegularFileProperty`



## `buildPluginVariants`
{#buildPluginVariants}

<primary-label ref="gradle-plugin-2.19.0"/>

<link-summary>为所有操作系统和架构特定的插件分发包进行构建。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖项**：启用原生变体时，依赖六个 [`buildPluginVariants_<os>_<arch>`](#buildPluginVariants-variant-tasks) 任务

**扩展**：[`DefaultTask`][gradle-default-task]

**源码**：[`BuildPluginVariantsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/BuildPluginVariantsTask.kt)

</tldr>

构建适用于 Linux、macOS 和 Windows 的插件分发包，针对 `x86_64` 和 `arm64` 架构的固定矩阵。
该任务仅在 [`intellijPlatform.nativeVariants.enabled`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants-enabled) 为 `true` 时运行其变体任务。
它不会改变由 [`buildPlugin`](#buildPlugin) 产生的基础归档文件。

每个变体归档文件都写入 <path>[buildDirectory]/distributions</path>，并带有 `-<os>-<arch>` 分类器，例如，<path>myPlugin-1.0.0-linux-arm64.zip</path>。
其插件描述文件版本会获得相同的后缀，并声明相应的 `com.intellij.modules.os.<os>` 和 `com.intellij.modules.arch.<arch>` 依赖项。
在 [`intellijPlatform.nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants) 中配置的目标文件会被复制到插件分发包中。
准备好的变体 JAR 文件和目标特定文件优先于基础沙箱中的重复路径。


### `buildPluginVariants_<os>_<arch>`
{#buildPluginVariants-variant-tasks}

以下 [`BuildPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/BuildPluginTask.kt) 实例会生成单独的归档文件：

| 目标          | 任务                                      | 归档分类器  |
|-----------------|-------------------------------------------|---------------------|
| Linux x86_64    | `buildPluginVariants_linux_x86_64`        | `linux-x86_64`      |
| Linux arm64     | `buildPluginVariants_linux_arm64`         | `linux-arm64`       |
| macOS x86_64    | `buildPluginVariants_mac_x86_64`          | `mac-x86_64`        |
| macOS arm64     | `buildPluginVariants_mac_arm64`           | `mac-arm64`         |
| Windows x86_64  | `buildPluginVariants_windows_x86_64`      | `windows-x86_64`    |
| Windows arm64   | `buildPluginVariants_windows_arm64`       | `windows-arm64`     |

即使某个目标没有配置原生文件，也会注册全部六个任务。禁用原生变体时，Gradle 会跳过这些任务。


### `archiveFiles`
{#buildPluginVariants-archiveFiles}

六个目标任务生成的变体 ZIP 构件。
该集合在原生变体禁用时仍声明所有六个输出路径；集合中的路径并不能说明该归档已被构建。

{type="narrow"}
类型
: `ConfigurableFileCollection`



## `buildSearchableOptions`
{#buildSearchableOptions}

<link-summary>为插件构建 UI 组件（可搜索选项）的索引。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`prepareSandbox`](#prepareSandbox)

**扩展**：[`JavaExec`][gradle-javaexec-task]，[`RunnableIdeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RunnableIdeAware)

**源码**：[`BuildSearchableOptionsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/BuildSearchableOptionsTask.kt)

</tldr>

为插件构建 UI 组件（可搜索选项）的索引。
该任务会启动一个无头 IDE 实例，以收集插件的 [设置](settings.md) 所提供的所有可用选项。

当主插件描述文件和插件模块描述符未声明 `Configurable` 扩展点时，该任务将自动被跳过。
使用 [`forceBuildSearchableOptions`](tools_intellij_platform_gradle_plugin_gradle_properties.md#forceBuildSearchableOptions) Gradle 属性可以强制执行该任务，即使根据插件描述文件的分析结果应当跳过它。
未强制执行时，执行还需要启用 [`intellijPlatform.buildSearchableOptions`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-buildSearchableOptions)。
force 属性优先于描述符检测和该扩展标志。
相同条件控制 [`prepareJarSearchableOptions`](#prepareJarSearchableOptions) 和 [`jarSearchableOptions`](#jarSearchableOptions)。

在运行已定义 [`intellijPlatform.pluginConfiguration.productDescriptor`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor) 的插件任务时，将记录有关付费插件在无头 IDE 中运行可能存在问题的警告。
可通过 [`paidPluginSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#paidPluginSearchableOptionsWarning)Gradle 属性静默关闭此警告。


### `outputDirectory`
{#buildSearchableOptions-outputDirectory}

指定生成可搜索选项的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/tmp/buildSearchableOptions</path>


### `showPaidPluginWarning`
{#buildSearchableOptions-showPaidPluginWarning}

当由付费插件执行任务时，会发出警告。
可通过 [`paidPluginSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#paidPluginSearchableOptionsWarning)Gradle 属性禁用。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`paidPluginSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#paidPluginSearchableOptionsWarning) 且 `productDescriptor` 已定义


### `pluginXmlService`
{#buildSearchableOptions-pluginXmlService}

由插件提供的共享描述符解析服务。
这是任务基础设施，不是用户配置选项。

{type="narrow"}
类型
: `Property<PluginXmlService>`


## `cleanSandbox`
{#cleanSandbox}

<link-summary>清理当前 Gradle 项目生成的沙箱数据。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**扩展**: [`Delete`][gradle-delete-task]

**源码**：[`CleanSandboxTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/CleanSandboxTask.kt)

</tldr>

清理 [`prepareSandbox`](#prepareSandbox) 为当前项目创建的沙箱目录。
此操作会移除所选产品/版本目录下的所有后缀沙箱，但不会移除整个沙箱容器或其他产品/版本目录。



## `composedJar`
{#composedJar}

<link-summary>通过合并基础 JAR、已仪器化类以及声明的子模块，生成最终 JAR。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：所选的 [`jar`][gradle-jar-task] 或 [`instrumentedJar`](#instrumentedJar)，以及组合后的插件模块

**扩展**：[`Jar`][gradle-jar-task]，[`ModuleAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ModuleAware)

**源码**：[`ComposedJarTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/ComposedJarTask.kt)

</tldr>

通过合并基础 `jar` 或 [`instrumentedJar`](#instrumentedJar) 任务的输出，生成最终 JAR。
依赖于是否启用了代码仪器化（由 [`intellijPlatform.instrumentCode`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-instrumentCode) 控制）。

最终 JAR 还会与使用 [`pluginComposedModule`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 依赖辅助工具标记的插件模块合并。
对于模块项目，归档基础名称由根项目名称和点分隔的项目路径组合而成，归档版本为空。
对于分发项目，基础名称是 `project.name`，版本来自 `intellijPlatform.pluginConfiguration.version`。


### `archiveFile`
{#composedJar-archiveFile}

指定代表任务生成的输出文件的归档文件。

{type="narrow"}
类型
: `RegularFileProperty`



## `dumpBundledModules`
{#dumpBundledModules}

<link-summary>将内置模块的 ID 和名称写入一个文件供 Plugin DevKit 使用。</link-summary>

<tldr>

**扩展**：[`DefaultTask`][gradle-default-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`DumpBundledModulesTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/DumpBundledModulesTask.kt)

</tldr>

将所选 IDE 的内置模块以排序、去重的制表符分隔的 ID/名称对形式写入，每行一个。
在 `2.20.1` 中，此未分组的 Plugin DevKit 工具始终运行，并且仅在内容发生变化时重新写入输出。
在 `2.20.1` 之后的开发构建中，该任务是可缓存的，当 IDE 布局指纹和输出未改变时可以 `UP-TO-DATE`。
它使用与 [`printBundledModules`](#printBundledModules) 相同的缓存 IDE 布局索引。

### `outputFile`
{#dumpBundledModules-outputFile}

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/tmp/dumpBundledModules/bundled-modules.txt</path>

### `ideLayoutIndexCacheDirectory`
{#dumpBundledModules-ideLayoutIndexCacheDirectory}

用于缓存布局索引快照的 `DirectoryProperty`，通常与依赖解析及相应的打印任务共享。


## `dumpBundledPlugins`
{#dumpBundledPlugins}

<link-summary>将内置插件的 ID 和名称写入一个文件供 Plugin DevKit 使用。</link-summary>

<tldr>

**扩展**：[`DefaultTask`][gradle-default-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`DumpBundledPluginsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/DumpBundledPluginsTask.kt)

</tldr>

使用与 [`printBundledPlugins`](#printBundledPlugins) 相同的索引，按排序且去重的方式写入插件 ID/名称对，每行一对，以制表符分隔。
在 `2.20.1` 中，该未分组的工具始终运行，并仅重写已变更的内容。
在 `2.20.1` 之后的开发构建中，该功能可被缓存，并在 IDE 布局指纹和输出未改变时可被 `UP-TO-DATE`。

### `outputFile`
{#dumpBundledPlugins-outputFile}

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/tmp/dumpBundledPlugins/bundled-plugins.txt</path>

### `ideLayoutIndexCacheDirectory`
{#dumpBundledPlugins-ideLayoutIndexCacheDirectory}

与依赖解析共享的缓存布局索引快照的 `DirectoryProperty`，以及对应的打印任务。


## `dumpProductsReleases`
{#dumpProductsReleases}

<link-summary>将已知的 IntelliJ 平台产品版本写入文件以供 Plugin DevKit 使用。</link-summary>

<tldr>

**扩展**：[`DefaultTask`][gradle-default-task]，[`ProductReleasesServiceAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProductReleasesServiceAware)

**源码**：[`DumpProductsReleasesTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/DumpProductsReleasesTask.kt)

</tldr>

按排序且去重的方式写入产品代码、版本和渠道值，每行一个版本。
包含从最低支持平台构建中所有产品类型和渠道，而非使用当前插件的兼容性边界或仅选择最新版本。
该未分组、未追踪的工具仅重写变更内容。
在 `2.20.1` 之后的开发构建中，远程发布列表输入会被重用长达六小时；`--refresh-dependencies` 会更早地重新验证它们。
此新鲜度窗口适用于远程发布列表输入，不适用于任务执行或每次发布查找。

### `outputFile`
{#dumpProductsReleases-outputFile}

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/tmp/dumpProductsReleases/product-releases.txt</path>


## `generateManifest`
{#generateManifest}

<link-summary>生成包含项目配置所有相关信息的 <path>MANIFEST.MF</path> 文件。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**扩展**：[`DefaultTask`][gradle-default-task]，[`KotlinMetadataAware`](tools_intellij_platform_gradle_plugin_task_awares.md#KotlinMetadataAware)

**源码**：[`GenerateManifestTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/GenerateManifestTask.kt)

</tldr>

生成包含项目配置所有相关信息的 <path>MANIFEST.MF</path> 文件。

该清单包含 `Created-By`, `Version`, `Build-JVM`, `Build-OS`, `Build-Plugin`, `Build-Plugin-Version`，
`Platform-Type`, `Platform-Version`, `Platform-Build`, `Kotlin-Available`, `Kotlin-Stdlib-Bundled` 和 `Kotlin-Version` 条目。

为了将生成的清单文件应用于额外的 [`Jar`][gradle-jar-task] 任务，请调用 `JarCompanion.applyPluginManifest()`。

该文件被包含在由 [`composedJar`](#composedJar), [`instrumentedJar`](#instrumentedJar), 和 [`Jar`][gradle-jar-task] 任务生成的输出 JAR 文件中。


### `pluginVersion`
{#generateManifest-pluginVersion}

IntelliJ Platform Gradle Plugin 版本。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`initializeIntelliJPlatformPlugin.pluginVersion`](#initializeIntelliJPlatformPlugin-pluginVersion)


### `gradleVersion`
{#generateManifest-gradleVersion}

当前使用的 Gradle 版本。

{type="narrow"}
类型
: `Property<String>`

默认值
: 当前 Gradle 版本


### `platformType`
{#generateManifest-platformType}

当前 IntelliJ 平台的产品代码，例如 `IC` 或 `IU`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 选定的 IntelliJ 平台产品代码


### `platformVersion`
{#generateManifest-platformVersion}

当前 IntelliJ 平台的发布版本，例如 `2025.3`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 选定的 IntelliJ 平台产品版本


### `platformBuild`
{#generateManifest-platformBuild}

当前 IntelliJ 平台的构建号，例如 `253.12345.67`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 选定的 IntelliJ 平台构建号


### `version`
{#generateManifest-version}

插件版本。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.version`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-version)


### `generatedManifest`
{#generateManifest-generatedManifest}

生成的 <path>MANIFEST.MF</path> 文件的位置。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/tmp/generateManifest/MANIFEST.MF</path>


## `generateLexer`
{#generateLexer}

<primary-label ref="gradle-plugin-2.12.0"/>

<link-summary>为 IntelliJ 平台 GrammarKit 项目生成使用 JFlex 的词法分析器。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`JavaExec`][gradle-javaexec-task]

**源码**：[`GenerateLexerTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/GenerateLexerTask.kt)

</tldr>

使用 JFlex 从 `.flex` 定义文件生成词法分析器。


### `sourceFile`
{#generateLexer-sourceFile}

用于生成词法分析器的源 Flex 文件。

{type="narrow"}
类型
: `RegularFileProperty`


### `targetRootOutputDir`
{#generateLexer-targetRootOutputDir}

生成词法分析器的根输出目录。
词法分析器文件在与 [`packageName`](#generateLexer-packageName) 匹配的子目录下创建，除非 `packageName` 为空。
当未使用旧版 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated) 且未设置 [`pathToClass`](#generateLexer-pathToClass) 时，该任务独占此目录，声明整个目录为其输出，并可直接传递给 `sourceSets.main.java.srcDir(tasks.generateLexer)`，以便 Gradle 推断任务依赖关系。
当此目录与其他生成器共享时，请设置 `pathToClass`。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/generated/sources/grammarkit-lexer/java/main</path>


### `pathToClass`
{#generateLexer-pathToClass}

生成的词法分析器类相对于 [`targetRootOutputDir`](#generateLexer-targetRootOutputDir) 的位置，或在使用旧版 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated) 时相对于该属性的位置。
设置此属性会将任务切换到共享根模式：仅将此文件声明为输出并在清理时移除，其他根目录下的文件保持不变。

该值必须包含生成的文件名以及任何包目录，例如 `com/example/MyLexer.java`。

{type="narrow"}
类型
: `Property<String>`

必填
: 否


### `packageName`
{#generateLexer-packageName}

词法分析器文件生成的 Java 包名。
默认情况下，任务会尝试从 [`sourceFile`](#generateLexer-sourceFile) 中检测包声明。
将此属性设置为空字符串（`""`）以在根输出目录中生成词法分析器。

{type="narrow"}
类型
: `Property<String>`

默认值
: 从 [`sourceFile`](#generateLexer-sourceFile) 中检测到，或在未找到包声明时为空字符串


### `targetOutputDir`
{#generateLexer-targetOutputDir-deprecated}

<secondary-label ref="deprecated"/>

生成词法分析器的旧输出目录。
当设置此属性时，会优先于 [`targetRootOutputDir`](#generateLexer-targetRootOutputDir)，Java 文件直接创建在该目录下，且 [`packageName`](#generateLexer-packageName) 被忽略。

该目录中的过时文件不会被删除，除非 [`purgeOldFiles`](#generateLexer-purgeOldFiles) 明确设置为 `true`。

{type="narrow"}
类型
: `DirectoryProperty`


### `skeleton`
{#generateLexer-skeleton}

通过 `--skel` 选项传递的骨架文件的可选路径。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: 未设置；除非配置，否则不传递 `--skel` 选项


### `purgeOldFiles`
{#generateLexer-purgeOldFiles}

在生成词法分析器之前清除之前生成的词法分析器输出。
启用清理且未设置 [`pathToClass`](#generateLexer-pathToClass) 时，任务会删除当前使用的整个输出目录。若存在 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated)，则删除该目录，否则删除 [`targetRootOutputDir`](#generateLexer-targetRootOutputDir)。
当 `pathToClass` 被设置时，仅在活动输出目录中删除该生成文件，以安全地共享根目录。
当使用已弃用的 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated) 时，除非显式将此属性设置为 `true`，否则不会清除旧文件。
将此属性设置为 `false` 以禁用清理操作。

{type="narrow"}
类型
: `Property<Boolean>`


### `targetFile(...)`
{#generateLexer-targetFile}

<secondary-label ref="deprecated"/>

旧的辅助方法返回以下 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated) 处的预期词法分析器文件。
请使用 [`pathToClass`](#generateLexer-pathToClass) 代替。
使用 [`targetRootOutputDir`](#generateLexer-targetRootOutputDir) 时，将 `pathToClass` 中的包目录包含在内。
使用旧版 [`targetOutputDir`](#generateLexer-targetOutputDir-deprecated) 时，`pathToClass` 相对于该目录，而 [`packageName`](#generateLexer-packageName) 被忽略。


## `generateParser`
{#generateParser}

<primary-label ref="gradle-plugin-2.12.0"/>

<link-summary>为 IntelliJ 平台项目生成带有 GrammarKit 的解析器。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`JavaExec`][gradle-javaexec-task]

**源码**：[`GenerateParserTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/GenerateParserTask.kt)

</tldr>

从 `.bnf` 定义文件生成解析器和 PSI 文件，使用 GrammarKit。


### `sourceFile`
{#generateParser-sourceFile}

用于生成解析器的源 BNF 文件。

{type="narrow"}
类型
: `RegularFileProperty`


### `targetRootOutputDir`
{#generateParser-targetRootOutputDir}

生成解析器和 PSI 文件的根输出目录。
当 [`pathToParser`](#generateParser-pathToParser) 和 [`pathToPsiRoot`](#generateParser-pathToPsiRoot) 未设置时，该任务独占此目录，将整个目录声明为输出，并可直接传递给 `sourceSets.main.java.srcDir(tasks.generateParser)`，以便 Gradle 推断任务依赖关系。
当此目录与其他生成器共享时，需同时设置路径属性。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/generated/sources/grammarkit-parser/java/main</path>


### `pathToParser`
{#generateParser-pathToParser}

生成的解析器类相对于 [`targetRootOutputDir`](#generateParser-targetRootOutputDir) 的位置。
当此属性与 [`pathToPsiRoot`](#generateParser-pathToPsiRoot) 一起设置时，任务将切换到共享根模式，此时仅将配置的解析器文件和 PSI 目录声明为输出，并在清理时移除。
如果设置了此属性，则必须同时设置 [`pathToPsiRoot`](#generateParser-pathToPsiRoot)。

{type="narrow"}
类型
: `Property<String>`


### `pathToPsiRoot`
{#generateParser-pathToPsiRoot}

生成的 PSI 根目录相对于 [`targetRootOutputDir`](#generateParser-targetRootOutputDir) 的位置。
当此属性与 [`pathToParser`](#generateParser-pathToParser) 一起设置时，任务将切换到共享根模式，此时仅将配置的解析器文件和 PSI 目录声明为输出，并在清理时移除。
如果设置了此属性，则必须同时设置 [`pathToParser`](#generateParser-pathToParser)。

{type="narrow"}
类型
: `Property<String>`


### `parserFile()`
{#generateParser-parserFile}

根据 [`pathToParser`](#generateParser-pathToParser) 计算出的位于 [`targetRootOutputDir`](#generateParser-targetRootOutputDir) 下的解析器文件。


### `psiDir()`
{#generateParser-psiDir}

根据 [`pathToPsiRoot`](#generateParser-pathToPsiRoot) 计算出的位于 [`targetRootOutputDir`](#generateParser-targetRootOutputDir) 下的 PSI 目录。


### `purgeOldFiles`
{#generateParser-purgeOldFiles}

在生成之前清除之前生成的解析器和 PSI 文件。
没有显式路径时，该任务拥有并移除整个 [`targetRootOutputDir`](#generateParser-targetRootOutputDir)。
当同时设置 [`pathToParser`](#generateParser-pathToParser) 和 [`pathToPsiRoot`](#generateParser-pathToPsiRoot) 时，仅移除配置的解析器文件和 PSI 目录，以安全地共享根目录。
将此属性设置为 `false` 以禁用清理操作。

{type="narrow"}
类型
: `Property<Boolean>`


## `generateSplitModeRunConfigurations`
{#generateSplitModeRunConfigurations}

<primary-label ref="gradle-plugin-2.14.0"/>

<link-summary>为分离模式下的前端和后端运行生成共享的 IntelliJ IDEA 运行配置。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**扩展**：[`DefaultTask`][gradle-default-task]

**源码**：[`GenerateSplitModeRunConfigurationsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/GenerateSplitModeRunConfigurationsTask.kt)

</tldr>

为分离模式下的前端和后端运行生成共享的 IntelliJ IDEA 运行配置，以及一个启动两个运行的复合运行配置。
生成的 Gradle 运行配置会调用 [`runIdeBackend`](#runIdeBackend) 和 [`runIdeFrontend`](#runIdeFrontend) 并使用 `--purge-old-log-directories`。
复合配置启动这两个任务，而不是 [`runIdeSplitMode`](#runIdeSplitMode) 的聚合任务。
执行过程会重写三个配置的输出文件。

该工具任务被故意未分组，以便可以直接调用，而无需在标准 Gradle 任务列表中增加额外条目。


### `projectPath`
{#generateSplitModeRunConfigurations-projectPath}

用于限定生成任务路径的 Gradle 项目路径。

{type="narrow"}
类型
: `Property<String>`

默认值
: 当前项目路径


### `backendConfigurationFile`
{#generateSplitModeRunConfigurations-backendConfigurationFile}

生成的后端运行配置文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[projectDirectory]/.run/runIdeBackend.run.xml</path>


### `frontendConfigurationFile`
{#generateSplitModeRunConfigurations-frontendConfigurationFile}

生成的前端运行配置文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[projectDirectory]/.run/runIdeFrontend.run.xml</path>


### `compoundConfigurationFile`
{#generateSplitModeRunConfigurations-compoundConfigurationFile}

生成的复合运行配置文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[projectDirectory]/.run/runIdeSplitMode.run.xml</path>



## `initializeIntelliJPlatformPlugin`
{#initializeIntelliJPlatformPlugin}

<link-summary>初始化 IntelliJ Platform Gradle Plugin</link-summary>

<tldr>

**适用于**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)，[](tools_intellij_platform_gradle_plugin_plugins.md#module)，[](tools_intellij_platform_gradle_plugin_plugins.md#base)，[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`DefaultTask`][gradle-default-task]，[`ModuleAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ModuleAware)

**源码**：[`InitializeIntelliJPlatformPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/InitializeIntelliJPlatformPluginTask.kt)

</tldr>

检查是否存在更新的 IntelliJ Platform Gradle Plugin 版本。
任务预配置会将此依赖添加到非模块项目的感知任务中；它并非所有 Gradle 任务或仅元数据的 JSON 报告的依赖项。
对于模块项目、离线模式、禁用状态或锁文件已记录今日日期的情况，该检查将被跳过。
提示存在可用更新，但不会更新构建配置。

自身更新检查可通过 [`selfUpdateCheck`](tools_intellij_platform_gradle_plugin_gradle_properties.md#selfUpdateCheck) Gradle 属性禁用。


### `offline`
{#initializeIntelliJPlatformPlugin-offline}

判断操作是否在离线模式下运行，并依赖于 Gradle 启动参数。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `StartParameter.isOffline`

参阅：
- [StartParameter](https://docs.gradle.org/current/javadoc/org/gradle/StartParameter.html)
- [命令行执行选项](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_execution_options)


### `selfUpdateCheck`
{#initializeIntelliJPlatformPlugin-selfUpdateCheck}

表示检查自更新功能是否启用的属性。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`selfUpdateCheck`](tools_intellij_platform_gradle_plugin_gradle_properties.md#selfUpdateCheck)


### `selfUpdateLock`
{#initializeIntelliJPlatformPlugin-selfUpdateLock}

记录上次成功版本检查的日期，限制每天仅进行一次检查。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[intellijPlatform.caching.path]/self-update.lock</path>


### `pluginVersion`
{#initializeIntelliJPlatformPlugin-pluginVersion}

表示插件当前的版本。

{type="narrow"}
类型
: `Property<String>`


### `latestPluginVersion`
{#initializeIntelliJPlatformPlugin-latestPluginVersion}

表示插件的最新版本。

{type="narrow"}
类型
: `Property<String>`


### `module`
{#initializeIntelliJPlatformPlugin-module}

定义当前项目仅应用了 [模块插件](tools_intellij_platform_gradle_plugin_plugins.md#module)，但未应用 [平台插件](tools_intellij_platform_gradle_plugin_plugins.md#platform)。

{type="narrow"}
类型
: `Property<Boolean>`



## `instrumentCode`
{#instrumentCode}

<link-summary>执行代码注入。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖**：源集的 `classes` 任务

**扩展**：[`DefaultTask`][gradle-default-task]，[`JavaCompilerAware`](tools_intellij_platform_gradle_plugin_task_awares.md#JavaCompilerAware)

**源码**：[`InstrumentCodeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/InstrumentCodeTask.kt)

</tldr>

使用 IntelliJ 平台依赖提供的 Ant 任务执行代码注入。
代码注入扫描编译后的 Java 和 Kotlin 类，查找 JetBrains 注解的使用，并将其替换为相应的功能。
同时编译 GUI Designer 表单，并生成注入后的副本，而不会修改原始类目录。

该任务通过 [`intellijPlatform.instrumentCode`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-instrumentCode) 扩展属性控制，默认启用。
为了正确运行插桩，必须存在 Java 编译器依赖项。
此行为默认由插件实现；之前的 `instrumentationTools()` 辅助类已被移除，不再需要调用它。
如果需要，仍可通过 [`javaCompiler()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#code-instrumentation) 手动配置该依赖项。
该依赖项通过 [`intellijDependencies()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#additional-repositories) 仓库解析，可单独添加或使用 [`defaultRepositories()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#default-repositories) 辅助类添加。

参阅：
- [](#instrumentedJar)


### `sourceSetCompileClasspath`
{#instrumentCode-sourceSetCompileClasspath}

指定项目源集的编译类路径。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值
: 源集的 `compileClasspath`


### `classesDirs`
{#instrumentCode-classesDirs}

指定包含编译后类的目录列表。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值
: 项目源集的 `classesDirs`。


### `formsDirs`
{#instrumentCode-formsDirs}

指定包含 GUI 设计器形式文件的目录列表。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值：
: 项目源集的 `.form` 文件。


### `sourceDirs`
{#instrumentCode-sourceDirs}

指定源代码的位置。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值
: 源集的 `allJava.srcDirs`


### `instrumentationLogs`
{#instrumentCode-instrumentationLogs}

在运行 Ant 任务时启用 `INFO` 日志记录。

{type="narrow"}
类型
: `Property<Boolean>`

默认值：
: 当 Gradle 的日志级别为 `INFO` 时使用 `true`；否则使用 `false`。


### `outputDirectory`
{#instrumentCode-outputDirectory}

指定被仪器化的类的输出目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/instrumented/[taskName]</path>


## `instrumentTestCode`
{#instrumentTestCode}

[`InstrumentCodeTask`](#instrumentCode) 实例用于 `test` 源集。
它依赖于 `testClasses`，并将输出写入 <path>[buildDirectory]/instrumented/instrumentTestCode</path>。
普通的 [`test`](#test) 和自定义的 [`testIde`](#testIde) 任务在原始测试类之前使用其输出。
仪器化由相同的 `intellijPlatform.instrumentCode` 标志控制。
注册也会为注册时存在的其他源集创建相应的 `instrument<SourceSet>Code` 任务。



## `instrumentedJar`
{#instrumentedJar}

<link-summary>创建一个包含被仪器化类的 JAR 文件。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖**：`jar`、[`instrumentCode`](#instrumentCode)

**扩展**：[`Jar`][gradle-jar-task]

**源码**：[`InstrumentedJarTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/InstrumentedJarTask.kt)

</tldr>

创建当前模块的 `jar` 任务输出的副本，并添加被仪器化的类。
归档分类器默认为 `instrumented`，被仪器化的类优先于基础 JAR 条目。



## JSON 报告任务 {id="json-reports"}
{#json-reports}

<primary-label ref="gradle-plugin-2.20.0"/>

以下非交互式任务会为人员、CI 以及命令行代理写入项目和 SDK 观察数据。

> 在 `2.20.0` 中，收集 UI 测试依赖声明以生成配置报告时，即使在仅声明模式下也可能触发 IDE 解析。
> 此特定的依赖解析问题已在 `2.20.1` 中修复。
>
{style="note"}

它们也适用于模块项目。
解析 JSON 文件，而非 Gradle 的控制台输出。

| 任务 | <path>[buildDirectory]/reports/intellij-platform</path> 中的默认文件 | 观察开销 |
|------|-------------------------------------------------------------------------|------------------|
| [`intellijPlatformInfo`](#intellijPlatformInfo) | <path>info.json</path> | 元数据；可选的 IDE/插件解析 |
| [`intellijPlatformProjectGraph`](#intellijPlatformProjectGraph) | <path>projectgraph.json</path> | 元数据 |
| [`intellijPlatformDistribution`](#intellijPlatformDistribution) | <path>distribution.json</path> | 元数据；可选的现有归档检查 |
| [`intellijPlatformDependencyGraph`](#intellijPlatformDependencyGraph) | <path>dependencygraph.json</path> | 元数据；可选的依赖解析 |
| [`intellijPlatformTestMatrix`](#intellijPlatformTestMatrix) | <path>testmatrix.json</path> | 元数据 |
| [`intellijPlatformCompatibilityMatrix`](#intellijPlatformCompatibilityMatrix) | <path>compatibilitymatrix.json</path> | 元数据 |
| [`intellijPlatformDoctor`](#intellijPlatformDoctor) | <path>doctor.json</path> | 选定的 IDE 及修补后的描述文件 |
| [`intellijPlatformDiscover`](#intellijPlatformDiscover) | <path>discover.json</path> | 选定的 IDE 用于目录；发布列表用于发布版本 |
| [`intellijPlatformSdk`](#intellijPlatformSdk) | <path>sdk.json</path> | 选定的 IDE 及主编译类路径 |

这些任务不会编译源代码、准备沙箱、运行测试或 IDE、签名、发布或编辑项目源代码。
Doctor 可以运行 `patchPluginXml`，其输出写入到 <path>build</path>。
解析过程可以下载元数据或构件并写入缓存；Gradle 的 `--offline` 具有优先级。
仅元数据模式会故意保留延迟依赖和编译器设置未解析，而不是获取 IDE 或 JDK 来填充缺失字段。

所有报告均使用由 [`AgentReportTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/AgentReportTask.kt) 定义的版本 1 封装结构：

```json
{
  "schemaVersion": 1,
  "reportType": "info",
  "gradlePluginVersion": "…",
  "projectPath": ":plugin",
  "status": "complete",
  "data": {},
  "issues": [],
  "unavailable": []
}
```

报告是 UTF-8 的 JSON，具有确定的顺序、显式的空值，且不包含时间戳。
它们以原子方式写入，始终执行，不会从构建缓存中恢复，并支持配置缓存。
消费者必须忽略 schema 版本中未知的附加字段。

`status` 区分了 `complete`、`partial` 和 `failed` 的观察结果。
每个 `unavailable` 条目标识一个观察结果、一个状态（`notRequested`、`notResolved` 或 `unavailable`）以及原因。
未被主动请求的解析结果并非操作失败。
`issues` 中的发现具有稳定的ID、严重性、消息、抑制状态，以及可选的修复方案、文档和诊断证据。
配置的目标和现有报告目录并不能证明验证已成功。

处理操作失败的流程可以在Gradle失败前写入报告；请始终同时检查Gradle结果以及JSON文件。
在无效选项、构建脚本或插件应用失败、未捕获的异常或目标不可写的情况下，无法保证报告的生成。
在自动化场景中，请使用一个特定于调用的 `--output=<path>` 条目，且该条目尚未存在，并且仅在确认调用已写入该条目后才进行消费。
在重复使用的输出路径上可能存在来自先前构建调用的遗留文件，即使当前构建失败。
请参阅 [](tools_intellij_platform_gradle_plugin_recipes.md#diagnose-gradle-configuration) 了解诊断流程。
报告中排除了任意环境变量、凭据、发布令牌和签名配置，但路径可能识别本地机器，分享前应进行审查。
请参阅 [CLI 报告](%gh-ijpgp%/CLI_REPORTS.md) 了解完整的数据契约。

### 常用属性 {id="json-reports-properties"}
{#json-reports-properties}

| 属性 | 类型 | 习惯或用途 |
|----------|------|-----------------------|
| `outputFile` | `RegularFileProperty` | 上表中的报告路径；`--output=<path>` 可覆盖该路径，相对于当前项目 |
| `projectPath` | `Property<String>` | 当前 Gradle 项目路径 |
| `pluginVersion` | `Property<String>` | 当前 IntelliJ Platform Gradle Plugin 版本 |

所有九个任务均扩展了 `AgentReportTask`。
Info、Project Graph、Distribution、Dependency Graph、Test Matrix 和 Compatibility Matrix 类型也暴露一个 `snapshot: Property<String>`，其中包含插件提供的序列化配置元数据。
以下快照和其他基础设施属性由插件填充，不应作为报告输入进行编辑。

请将 `<invocation-id>` 替换为每次调用的唯一值：

```bash
./gradlew :plugin:intellijPlatformInfo --output="build/reports/<invocation-id>/project context.json"
```


## `intellijPlatformCompatibilityMatrix`
{#intellijPlatformCompatibilityMatrix}

<link-summary>报告声明了兼容性边界并配置了目标，但未进行验证。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformCompatibilityMatrixTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformCompatibilityMatrixTask.kt)

</tldr>

报告原始描述符边界、配置的开发/测试/验证器目标、基于映射的 Java/Kotlin 要求以及原生变体限制。
它不解析 IDE、不运行插件验证器、不消费验证结果，也不从报告目录推断成功。
原始边界可能与实际 DSL 和 patch-task 重写值不同。
目标仍为 `untested`，且 `verifiedSuccess` 为空。
仅包含安全可观察的声明；局部、延迟及推荐验证器选择仍可能未解析。

使用 [公共报告属性](#json-reports-properties)，包括插件提供的 `snapshot`。


## `intellijPlatformDependencyGraph`
{#intellijPlatformDependencyGraph}

<link-summary>报告声明的依赖关系，支持组件和边的可选解析。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformDependencyGraphTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformDependencyGraphTask.kt)

</tldr>

将声明的依赖关系、约束、排除项和配置角色与解析后的组件及关系分离。
默认情况下，不会实现延迟声明或解析配置。
通过 `--resolve`，查询 Gradle 的解析结果中的可解析配置，包括选定变体、选择原因以及未解析的边。
可获取元数据；解析回调可能执行额外操作，但报告不会仅仅为了描述图结构而下载构件文件。

| 属性 | 类型 | 默认 / 命令行选项 |
|----------|------|-------------------------------|
| `resolve` | `Property<Boolean>` | `false`; `--resolve` |
| `configurationName` | `Property<String>` | 空值选择所有配置；`--configuration=<exact-name>` |
| `dependencyFilter` | `Property<String>` | 空值选择所有依赖；`--dependency=<case-sensitive-substring>` |

依赖过滤仅改变显示方式，不影响解析或冲突选择。
匹配的边、端点以及图根被保留，但不一定保留每一条祖先路径。
过滤无法隐藏解析失败。
未知配置、显式选择的不可解析配置（`--resolve`）或解析失败会先写入失败报告，然后终止任务。

```bash
./gradlew :plugin:intellijPlatformDependencyGraph --resolve --configuration=runtimeClasspath
```


## `intellijPlatformDiscover`
{#intellijPlatformDiscover}

<link-summary>发现内置插件、模块或产品版本作为过滤后的 JSON 目录。</link-summary>

<tldr>

**扩展**：`AgentReportTask`，[`ProductReleasesServiceAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProductReleasesServiceAware)，[`ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters)

**源码**：[`IntelliJPlatformDiscoverTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformDiscoverTask.kt)

</tldr>

按确定性顺序返回所有匹配项；消费者可在本地对结果进行切片。
插件/模块发现会解析选定的 IDE 并暴露 ID、名称、别名、归档路径、原始文件以及依赖引用。
重复的 ID 或别名仍保持为独立条目。
引用是报告本地的，目录成员关系不建立兼容性。

| 属性 | 类型 | 默认 / 命令行选项 |
|----------|------|-------------------------------|
| `kind` | `Property<String>` | `plugins`; `--kind=plugins`, `--kind=modules`, 或 `--kind=releases` |
| `query` | `Property<String>` | 空；`--query=<text>` 执行不区分大小写的子字符串匹配 |
| `sinceBuild` | `Property<String>` | 未设置；`--since-build=<build-or-version>` |
| `untilBuild` | `Property<String>` | 未设置；`--until-build=<build-or-version>` 支持尾部通配符 |

发布发现使用发布过滤器 `types` 和 `channels` 属性，默认为所有产品代码和渠道。
`type(String)` 和 `channel(String)` 选项方法通过 `--type=IU,PS` 和 `--channel=RELEASE,EAP` 接受逗号分隔的值。
它们拒绝不支持的产品代码或渠道。
查询匹配目录 ID/名称/别名或发布标记、版本、构建号和渠道。

`--kind=releases` 使用缓存的产品列表，不会解析 IDE。
离线缓存未命中或任何其他空发布结果都会产生一个空的 `partial` 报告，且不会导致任务失败；空插件/模块匹配被视为成功的空目录。
请求的发现失败会在失败 Gradle 之前写入失败报告。

基础设施属性是 `platformFiles: ConfigurableFileCollection`（发布发现时为空）和 `ideLayoutIndexCacheDirectory: DirectoryProperty`（共享布局索引缓存）。

```bash
./gradlew :plugin:intellijPlatformDiscover --kind=releases --type=IU --channel=RELEASE --since-build=251 --until-build=251.*
```


## `intellijPlatformDistribution`
{#intellijPlatformDistribution}

<link-summary>报告打包声明，并可选地检查现有插件 ZIP 文件。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformDistributionTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformDistributionTask.kt)

</tldr>

将声明的打包配置、描述文件关系、计划路径和原生覆盖层与观察到的现有文件分离。
它不解析运行时依赖项、补丁描述符、编译或构建归档。
可以读取现有的补丁描述符，但无法确定其新鲜度。
延迟提供者、未解析文件以及任意用户复制规范不被视为有效的完整分发计划。

| 属性 | 类型 | 默认 / 命令行选项 |
|----------|------|-------------------------------|
| `inspect` | `Property<Boolean>` | `false`；`--inspect` 检查已配置的现有 `buildPlugin` ZIP |
| `archivePath` | `Property<String>` | 未设置；`--archive=<existing-zip>` 选择一个相对于项目或绝对路径，并隐含触发检查 |

检查不会引入对 `buildPlugin` 的依赖。
它在不提取的情况下枚举 ZIP/JAR 条目和描述文件，并仅比较可观察的计划路径，而不是字节或存档新鲜度。
检查受限于条目、描述文件、XML 以及展开的嵌套 JAR 大小限制；它并非完整的存档验证。
缺失、格式错误、不安全或过大请求的存档会导致报告失败和任务失败。
成功的检查仍可能留下报告 `partial`。

```bash
./gradlew :plugin:intellijPlatformDistribution --archive="build/distributions/plugin.zip" --offline
```


## `intellijPlatformDoctor`
{#intellijPlatformDoctor}

<link-summary>向已解析的 IDE 提供可操作的配置诊断。</link-summary>

<tldr>

**扩展**：`AgentReportTask`，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)，[`KotlinMetadataAware`](tools_intellij_platform_gradle_plugin_task_awares.md#KotlinMetadataAware)，[`PluginAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginAware)

**源码**：[`IntelliJPlatformDoctorTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformDoctorTask.kt)

</tldr>

解析选定的 IDE 并读取有效修补后的描述文件，而无需编译。
它与 [`verifyPluginProjectConfiguration`](#verifyPluginProjectConfiguration) 共享配置规则评估器，但明确保留运行时供应商检查 `notRequested`，以避免获取运行时。
模块项目跳过描述文件检查。

发现内容包括稳定 ID、受影响的设置、建议修复、观察值/预期值、证据、来源、适用的 IDE 描述，以及在可用时的合格重运行命令。
位置标识已知文件或有效设置，而非虚构的源行。
诊断类别（`warning`、`incompatibility` 或 `blockingConfigurationError`）与严重性不同。

| 属性 | 类型 | 习惯 / 命令行选项 |
|----------|------|----------------------------------|
| `failOn` | `Property<String>` | `none`; `--fail-on=none`, `--fail-on=warning`, 或 `--fail-on=error` |
| `mutedMessages` | `ListProperty<String>` | `verifyPluginProjectConfigurationMutedMessages` Gradle 属性 |
| `sourceCompatibility` | `Property<String>` | `compileJava.options.release`，若不可用则回退至 `compileJava.sourceCompatibility` |
| `targetCompatibility` | `Property<String>` | `compileJava.options.release`，若不可用则回退至 `compileJava.targetCompatibility` |
| `cacheIgnored` | `Property<Boolean>` | 是否在现有根 <path>.gitignore</path> 中提到了现有的默认根缓存；不适用时设为未设置 |

发现默认不会导致任务失败。
请求的 `failOn` 阈值在生成报告后应用于未抑制的发现。
静音发现仍保留在 JSON 中的 `suppressed: true`；类别不改变此策略。
不会自动应用任何修复。


## `intellijPlatformInfo`
{#intellijPlatformInfo}

<link-summary>报告项目上下文和可用的工作流，但默认不解析 IDE。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformInfoTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformInfoTask.kt)

</tldr>

报告项目/插件身份、模块状态、可直接观察的请求 IDE 身份、Java/Kotlin 设置、允许列表的开关、依赖声明以及项目限定的操作命令。
编译器设置将声明的常量与未解析的有效值区分开来，原始选择器如 `latest` 仍保持为选择器，而不是触发释放查找。
`capabilities` 条目描述了任务的先决条件和潜在执行成本，包括自定义测试和原生变体构建；它们不证明执行。

### `resolve`
{#intellijPlatformInfo-resolve}

支持 IDE 和插件构件的解析，向报告中添加 `resolvedIde` 和 `resolvedPlugins`。
这可以下载构件，并尊重 `--offline`。
请求解析失败会写入失败报告，然后使任务失败。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

命令行选项
: `--resolve`

插件提供 `platformFiles` 和 `pluginFiles` 作为 `ConfigurableFileCollection` 基础设施属性，除非请求解析，否则为空。


## `intellijPlatformProjectGraph`
{#intellijPlatformProjectGraph}

<link-summary>报告当前构建项目、源根以及声明的项目依赖。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformProjectGraphTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformProjectGraphTask.kt)

</tldr>

报告项目、构建文件、已应用插件类、源/资源根以及项目依赖边，不进行依赖解析或编译。
配置名称区分普通库、插件模块和组合模块。
项目和源集角色是推断的约定，而非权威声明。
包含的构建在可观察时被识别，但其项目模型和外部插件来源不会被遍历。

使用 [公共报告属性](#json-reports-properties)，包括插件提供的 `snapshot`。
使用限定根任务路径以避免 Gradle 的无限定多项目任务选择：

```bash
./gradlew :intellijPlatformProjectGraph --offline
```


## `intellijPlatformSdk`
{#intellijPlatformSdk}

<link-summary>映射所选 SDK 的所有者、存档、编译类路径以及本地源。</link-summary>

<tldr>

**扩展**: `AgentReportTask`, [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`IntelliJPlatformSdkTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformSdkTask.kt)

</tldr>

解析所选 IDE 及有效主编译类路径，无需编译源代码。
报告包含绝对 SDK 根路径和目标身份，内置插件/模块所有者，相对于 SDK 的归档文件，以及分类为 `sdk`、`project` 或 `external` 的类路径条目。
SDK 类路径条目使用报告本地引用指向其所有者。
源代码是存在于 <path>src.zip</path>、<path>sources.zip</path> 和 <path>lib/src</path> 处的现有归档文件，而非从 `downloadSources` 推断得出，也不由本任务下载。

### `owner`
{#intellijPlatformSdk-owner}

按精确 ID 或别名过滤显示的所有者，不过滤类路径条目，也不改变其完整目录所有者引用。
引用因此可能指向被过滤报告中排除的所有者；请获取未过滤的报告以解析所有引用。
未知所有者会产生一个空的所有者列表。

{type="narrow"}
类型
: `Property<String>`

命令行选项
: `--owner=<id-or-alias>`

基础设施属性是 `compileClasspath: ListProperty<String>`（观察到的文件路径），`rootProjectDirectory: DirectoryProperty`，以及 `ideLayoutIndexCacheDirectory: DirectoryProperty`（共享布局-索引缓存）。
未解析的编译类路径在失败任务前会生成一个 `partial` 报告。
缺少本地源归档会使报告 `partial`，但不会导致报告本身失败。


## `intellijPlatformTestMatrix`
{#intellijPlatformTestMatrix}

<link-summary>配置了 JVM、IDE、UI 和性能测试工作流，但不实际运行它们，仅生成报告。</link-summary>

<tldr>

**源码**：[`IntelliJPlatformTestMatrixTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/agent/IntelliJPlatformTestMatrixTask.kt)

</tldr>

列出已配置的任务、框架、常规源集关联、先决条件、结果位置以及可观察的执行/过滤命令。
普通的 JVM、IDE、启动 UI 和性能工作流被区分开，并附带其潜在的执行开销。
它不会运行测试、准备沙箱、解析测试类路径或运行时，也不会从现有目录推断结果。
源集关联和输出路径可能仍然不可用，且所有执行状态仍为 `untested`。

使用 [公共报告属性](#json-reports-properties)，包括插件提供的 `snapshot`。


## `jar`
{#jar}

标准 Gradle [`Jar`][gradle-jar-task] 任务配置了来自 `intellijPlatform.projectName` 的 `archiveBaseName` 和分类器 `base`。
它依赖于 [`generateManifest`](#generateManifest)，包含生成的清单文件，并排除 <path>classpath.index</path> 文件。
该基础存档是 [`instrumentedJar`](#instrumentedJar) 和 [`composedJar`](#composedJar) 的输入，而非最终的插件分发包。

**源码**：[`JarCompanion`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/companion/JarCompanion.kt)


## `jarSearchableOptions`
{#jarSearchableOptions}

<link-summary>创建一个包含可搜索选项的 JAR 文件，用于随插件分发。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`prepareJarSearchableOptions`](#prepareJarSearchableOptions)

**扩展**：[`Jar`][gradle-jar-task]

**源码**：[`JarSearchableOptionsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/JarSearchableOptionsTask.kt)

</tldr>

创建一个包含可搜索选项的 JAR 文件，用于随插件分发。
归档分类器默认为 `searchableOptions`。
该任务及其输出构件的启用条件与 [`buildSearchableOptions`](#buildSearchableOptions) 相同。


### `destinationDirectory`
{#jarSearchableOptions-destinationDirectory}

指定 JAR 文件将被创建的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/libs</path>


### `noSearchableOptionsWarning`
{#jarSearchableOptions-noSearchableOptionsWarning}

指定在未找到可搜索选项时是否发出警告。
检查会识别 JAR 输入中的 `*.searchableOptions.xml` 和 `*-searchableOptions.json` 文件。
可通过 [`noSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#noSearchableOptionsWarning) Gradle 属性禁用。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`noSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#noSearchableOptionsWarning)



## `patchPluginXml`
{#patchPluginXml}

<link-summary>使用提供的值修补 <path>plugin.xml</path> 文件。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**扩展**：[`DefaultTask`][gradle-default-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`PatchPluginXmlTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PatchPluginXmlTask.kt)

</tldr>

使用带有 [`intelliJPlatform.pluginConfiguration`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration) 扩展名的值修补 <path>plugin.xml</path> 文件。
仅配置的值会替换描述文件内容，除非缺少 `untilBuild`，此时会移除 `until-build` 属性。
当配置值需要时，会创建缺失的元素。
替换不同且非空的元素或属性值时会发出警告。
空或 `unspecified` 的项目版本不会覆盖描述文件的版本。
修补后的描述文件由 `processResources` 在 <path>META-INF</path> 中包含。


### `inputFile`
{#patchPluginXml-inputFile}

指定输入 <path>plugin.xml</path> 文件。
该约定会选择主源集资源目录中第一个存在的 <path>META-INF/plugin.xml</path>，其位置可能与以下标准位置不同。
如果未配置或未找到输入文件，该任务将被跳过。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>src/main/resources/META-INF/plugin.xml</path>


### `outputFile`
{#patchPluginXml-outputFile}

指定修补后的输出文件 <path>plugin.xml</path>，默认情况下该文件写入 <path>build</path> 目录内的一个临时任务特定目录中。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/tmp/patchPluginXml/plugin.xml</path>


### `pluginId`
{#patchPluginXml-pluginId}

指定一个唯一的插件标识符，该标识符应类似于 Java 包名的全限定名，并且不能与现有插件的 ID 冲突。
该 ID 是一个技术值，用于在 IDE 和 [JetBrains Marketplace](https://plugins.jetbrains.com/) 中识别插件。
提供的值将被分配给 [`<id>`](plugin_configuration_file.md#idea-plugin__id) 元素。

请仅使用字符、数字以及 `.`/`-`/`_` 符号，并保持其长度合理。


{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.id`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-id)


### `pluginName`
{#patchPluginXml-pluginName}

指定用户可见的插件名称。
应使用标题格式（Title Case）。
提供的值将被分配给 [`<name>`](plugin_configuration_file.md#idea-plugin__name) 元素。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.name`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-name)


### `pluginVersion`
{#patchPluginXml-pluginVersion}

指定在 <control>Plugins</control> 设置对话框中以及在 [JetBrains Marketplace](https://plugins.jetbrains.com) 插件页面上显示的插件版本。
上载到 [JetBrains Marketplace](https://plugins.jetbrains.com) 的插件必须遵循 [语义化版本控制](https://plugins.jetbrains.com/docs/marketplace/semver.htm)。
提供的值将被分配给 [`<version>`](plugin_configuration_file.md#idea-plugin__version) 元素。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.version`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-version)


### `pluginDescription`
{#patchPluginXml-pluginDescription}

指定在 <control>Plugins</control> 设置对话框中以及在 [JetBrains Marketplace](https://plugins.jetbrains.com) 插件页面上显示的插件描述。
简单的 HTML 元素，如文本格式化、段落、列表等，是被允许的。
描述内容会自动被包裹在 `<![CDATA[... ]]>` 中。
提供的值将被分配给 [`<description>`](plugin_configuration_file.md#idea-plugin__description) 元素。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.description`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-description)


### `changeNotes`
{#patchPluginXml-changeNotes}

本插件版本中新增功能、修复的缺陷和变更的简要摘要。
变更说明显示在 [JetBrains Marketplace](https://plugins.jetbrains.com) 插件页面和 <control>Plugins</control> 设置对话框中。
简单的 HTML 元素，如文本格式化、段落、列表等，是被允许的。

变更说明内容会自动被包裹在 `<![CDATA[... ]]>` 中。
提供的值将被分配给 [`<change-notes>`](plugin_configuration_file.md#idea-plugin__change-notes) 元素。

为了维护并生成最新的变更日志，建议使用 [Gradle 变更日志插件](https://github.com/JetBrains/gradle-changelog-plugin)。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.changeNotes`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-changeNotes)


### `productDescriptorCode`
{#patchPluginXml-productDescriptorCode}

用于 JetBrains 销售系统中的插件产品代码。
代码必须事先与 JetBrains 协商，并遵循 [要求](https://plugins.jetbrains.com/docs/marketplace/add-required-parameters.html)。
提供的值将被赋给 [`<product-descriptor code="">`](plugin_configuration_file.md#idea-plugin__product-descriptor) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.productDescriptor.code`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor-code)


### `productDescriptorReleaseDate`
{#patchPluginXml-productDescriptorReleaseDate}

重大版本发布的日期，格式为 `YYYYMMDD`。
提供的值将被赋给 [`<product-descriptor release-date="">`](plugin_configuration_file.md#idea-plugin__product-descriptor) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.productDescriptor.releaseDate`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor-releaseDate)


### `productDescriptorReleaseVersion`
{#patchPluginXml-productDescriptorReleaseVersion}

指定插件的主要版本号，采用 [JetBrains Marketplace](https://plugins.jetbrains.com/docs/marketplace/add-required-parameters.html) 上付费插件所使用的特殊数字格式。
提供的值将被赋给 [`<product-descriptor release-version="">`](plugin_configuration_file.md#idea-plugin__product-descriptor) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.productDescriptor.releaseVersion`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor-releaseVersion)


### `productDescriptorOptional`
{#patchPluginXml-productDescriptorOptional}

指定布尔值，用于确定该插件是否为 [免费增值模式](https://plugins.jetbrains.com/docs/marketplace/freemium.html) 插件。
提供的值将被赋给 [`<product-descriptor optional="">`](plugin_configuration_file.md#idea-plugin__product-descriptor) 元素的属性。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.pluginConfiguration.productDescriptor.optional`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor-optional)


### `productDescriptorEap`
{#patchPluginXml-productDescriptorEap}

指定布尔值，用于确定插件是否为 EAP 版本。
提供的值将被赋给 [`<product-descriptor eap="">`](plugin_configuration_file.md#idea-plugin__product-descriptor) 元素的属性。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.pluginConfiguration.productDescriptor.eap`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-productDescriptor-eap)


### `sinceBuild`
{#patchPluginXml-sinceBuild}

指定插件兼容的最低 IDE 版本。
提供的值将被赋给 [`<idea-version since-build="..."/>`](plugin_configuration_file.md#idea-plugin__idea-version) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.ideaVersion.sinceBuild`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-ideaVersion-sinceBuild)


### `untilBuild`
{#patchPluginXml-untilBuild}

指定插件兼容的最高 IDE 版本。
`until-build` 属性可以通过设置 `provider { null }` 为值来取消设置。
然而，如果 `until-build` 未定义，则默认假设该插件与从 `since-build` 指定版本开始的所有 IDE 版本兼容，这可能导致未来构建中的不兼容错误。

提供的值将被赋给 [`<idea-version until-build="..."/>`](plugin_configuration_file.md#idea-plugin__idea-version) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.ideaVersion.untilBuild`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-ideaVersion-untilBuild)


### `vendorName`
{#patchPluginXml-vendorName}

在 <control>Plugins</control> 设置对话框以及 [JetBrains Marketplace](https://plugins.jetbrains.com) 插件页面中指定供应商名称或组织 ID（如果已创建）。
提供的值将被分配给 [`<vendor>`](plugin_configuration_file.md#idea-plugin__vendor) 元素。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.vendor.name`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-vendor-name)


### `vendorEmail`
{#patchPluginXml-vendorEmail}

指定供应商的电子邮件地址。
提供的值将被赋给 [`<vendor email="">`](plugin_configuration_file.md#idea-plugin__vendor) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.vendor.email`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-vendor-email)


### `vendorUrl`
{#patchPluginXml-vendorUrl}

指定供应商主页的链接。
提供的值将被赋给 [`<vendor url="">`](plugin_configuration_file.md#idea-plugin__vendor) 元素的属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.vendor.url`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-vendor-url)



## `prepareJarSearchableOptions`
{#prepareJarSearchableOptions}

<link-summary>收集使用 `buildSearchableOptions` 生成的内容用于 `jarSearchableOptions`。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`buildSearchableOptions`](#buildSearchableOptions)、[`prepareSandbox`](#prepareSandbox)

**扩展**：[`DefaultTask`][gradle-default-task]，[`PluginAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginAware)

**源码**：[`PrepareJarSearchableOptionsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareJarSearchableOptionsTask.kt)

</tldr>

收集使用 `buildSearchableOptions` 生成的内容用于 `jarSearchableOptions`。
该任务在主插件描述文件存在时，使用其过滤可搜索选项文件，并且在插件模块项目中查找任何可搜索选项描述文件。
这也支持组合多模块构建，其中根项目不定义其自身的 <path>plugin.xml</path>。
以 <path>.searchableOptions.xml</path> 结尾的 XML 文件仅在对应 JAR 存在于 `libContainer` 时保留，并放置在 <path>search</path> 下。
以 <path>-searchableOptions.json</path> 结尾的 JSON 文件会根据插件 ID 和内容模块名称进行匹配，并放置在 JAR 根目录下。
该任务使用与 [`buildSearchableOptions`](#buildSearchableOptions) 相同的启用条件。


### `inputDirectory`
{#prepareJarSearchableOptions-inputDirectory}

指定从何处读取准备好的可搜索选项的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`buildSearchableOptions.outputDirectory`](#buildSearchableOptions-outputDirectory)


### `outputDirectory`
{#prepareJarSearchableOptions-outputDirectory}

指定过滤内容放置的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/tmp/prepareJarSearchableOptions</path>


### `libContainer`
{#prepareJarSearchableOptions-libContainer}

指定当前沙箱内的 <path>lib</path> 目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[prepareSandbox.pluginDirectory]/lib</path>


### `searchableOptionsDescriptors`
{#prepareJarSearchableOptions-searchableOptionsDescriptors}

插件描述文件用于将生成的可搜索选项与插件 ID 和模块名称匹配。
默认值包含主源集以及通过插件模块依赖附加的模块项目中的描述文件。

{type="narrow"}
类型
: `ConfigurableFileCollection`

### `pluginXmlService`
{#prepareJarSearchableOptions-pluginXmlService}

由插件提供的共享描述文件解析服务，而非用户配置选项。

{type="narrow"}
类型
: `Property<PluginXmlService>`



## `preparePluginVariant_<os>_<arch>`
{#preparePluginVariant}

<primary-label ref="gradle-plugin-2.19.0"/>

<link-summary>创建一个与操作系统和架构特定的插件 JAR。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`composedJar`](#composedJar)

**扩展**：[`DefaultTask`][gradle-default-task]

**源码**：[`PreparePluginVariantTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PreparePluginVariantTask.kt)

</tldr>

六个 `preparePluginVariant_<os>_<arch>` 任务创建被相应 [`buildPluginVariants_<os>_<arch>`](#buildPluginVariants-variant-tasks) 任务消费的插件 JAR。
它们注册在相同的 Linux、macOS 和 Windows `x86_64`/`arm64` 矩阵中，并且仅在 [`intellijPlatform.nativeVariants.enabled`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants-enabled) 为 `true` 时运行。

在创建变体 JAR 之前，每个任务都会验证有效的 [`patchPluginXml.sinceBuild`](#patchPluginXml-sinceBuild) 值。
该值必须解析为 `261`（IntelliJ 平台 2026.1）或更高版本，因为早期平台版本中无法使用注入的操作系统和架构模块依赖。

每个任务复制共享的 [`composedJar`](#composedJar)，将 `-<os>-<arch>` 追加到 <path>META-INF/plugin.xml</path> 中的版本，并添加匹配的操作系统和架构模块依赖。
生成的 JAR 文件存储在 <path>[buildDirectory]/intermediates/pluginVariants/[os]-[arch]</path> 下。
该任务在创建变体前会清空其输出目录；请勿与其他输出共享该目录。


### `inputJar`
{#preparePluginVariant-inputJar}

用作变体源的共享组合插件 JAR。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`composedJar.archiveFile`](#composedJar-archiveFile)


### `pluginVersion`
{#preparePluginVariant-pluginVersion}

插件版本写入变体的 <path>META-INF/plugin.xml</path> 文件中。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.pluginConfiguration.version`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-version) 加上 `-<os>-<arch>` 后缀


### `operatingSystem`
{#preparePluginVariant-operatingSystem}

用于 `com.intellij.modules.os.<os>` 依赖的目标操作系统标识符。
写入描述文件的版本由 [`pluginVersion`](#preparePluginVariant-pluginVersion) 独立控制。

{type="narrow"}
类型
: `Property<String>`

默认值
: `linux`、`mac` 或 `windows`，由插件为每个注册的任务从固定变体中配置


### `architecture`
{#preparePluginVariant-architecture}

用于 `com.intellij.modules.arch.<arch>` 依赖的目标架构标识符。
写入描述文件的版本由 [`pluginVersion`](#preparePluginVariant-pluginVersion) 独立控制。

{type="narrow"}
类型
: `Property<String>`

默认值
: `x86_64` 或 `arm64`，由插件注册的每个任务从固定变体中配置


### `outputDirectory`
{#preparePluginVariant-outputDirectory}

包含准备好的变体 JAR 的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/intermediates/pluginVariants/[os]-[arch]</path>


## `prepareSandbox`
{#prepareSandbox}

<link-summary>准备一个沙箱环境，其中包含插件及其依赖项的安装。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：[`composedJar`](#composedJar)

**扩展**：[`Sync`][gradle-sync-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)，[`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware)，[`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware)

**源码**：[`PrepareSandboxTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareSandboxTask.kt)

</tldr>

准备一个沙箱环境，其中包含插件及其依赖项的安装。
沙箱隔离了由 [`runIde`](#runIde)、[`prepareTest`](#prepareTest) 和 [`testIdePerformance`](#testIdePerformance) 使用的 IDE 和测试实例。
沙箱目录在由 [`intellijPlatform.sandboxContainer`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-sandboxContainer) 配置的容器内创建。

基于 [`PrepareSandboxTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareSandboxTask.kt) 的任务是 _沙箱生产者_，可以与 _沙箱消费者_ 关联。
要定义消费者任务，请实现 [`SandboxAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SandboxAware)，然后调用 `applySandboxFrom()`，将生产者的 `TaskProvider` 作为参数传入。
生产者将运行时依赖项复制到 <path>lib</path>，插件模块复制到 <path>lib/modules</path>，外部插件依赖项复制到沙箱插件目录。
同时禁用 IDE 更新检查，并写入禁用插件列表。

当启用原生变体时，原生感知的沙箱生产者会使用与当前操作系统和架构匹配的变体。
对于这些沙箱，匹配的 [`preparePluginVariant_<os>_<arch>`](#preparePluginVariant) 输出会替代基础插件 JAR，且在 [`intellijPlatform.nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants) 中配置的目标文件会被叠加到沙箱插件目录上。
基础 `prepareSandbox` 任务保持平台无关性，并提供基础 [`buildPlugin`](#buildPlugin) 归档；除 `intellijPlatformTesting.runIde` 之外的自定义测试沙箱也保持平台无关性。


### 原生感知沙箱任务 {id="prepareSandbox-runIde"}
{#prepareSandbox-runIde}

该插件为这些沙箱生产者启用当前主机变体：

| 沙箱任务                              | 消费者                                                                                  |
|-------------------------------------------|-------------------------------------------------------------------------------------------|
| `prepareSandbox_runIde`                   | [`runIde`](#runIde)                                                                       |
| `prepareSandbox_runIdeBackend`            | [`runIdeBackend`](#runIdeBackend) 和 [`runIdeSplitMode`](#runIdeSplitMode)                 |
| `prepareSandbox_runIdeFrontend`           | [`runIdeFrontend`](#runIdeFrontend) 和 [`runIdeSplitMode`](#runIdeSplitMode)               |
| [`prepareTestSandbox`](#prepareTestSandbox) | 普通 Gradle [`test`](#test)                                                         |
| [`prepareTestIdePerformanceSandbox`](#prepareTestIdePerformanceSandbox) | 标准 [`testIdePerformance`](#testIdePerformance)                  |
| `prepareSandbox_<customRunIdeTask>`        | 使用 `intellijPlatformTesting.runIde` 注册的条目                                  |


### `sandboxSuffix`
{#prepareSandbox-sandboxSuffix}

指定后缀，例如测试相关任务或自定义任务使用的后缀。

该后缀来源于任务名称：`prepareTestSandbox` 生成 `-test`，而 `prepareSandbox_runIde` 生成 `_runIde`。
它被附加到产品/版本沙箱目录下的 `config`、`plugins`、`system` 和 `log` 目录名称之后。

{type="narrow"}
类型
: `Property<String>`

默认值
: 由任务名称派生而来，例如 `""`、`-test` 或 `-testIdePerformance`


### `defaultDestinationDirectory`
{#prepareSandbox-defaultDestinationDirectory}

指定插件文件默认复制的目标沙箱目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`SandboxAware.sandboxPluginsDirectory`](tools_intellij_platform_gradle_plugin_task_awares.md#SandboxAware-sandboxPluginsDirectory)，或当 [`pluginInstallationTarget`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware-pluginInstallationTarget) 为 `FRONTEND` 时为 [`SplitModeAware.sandboxPluginsFrontendDirectory`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware-sandboxPluginsFrontendDirectory)


### `pluginName`
{#prepareSandbox-pluginName}

指定沙箱中插件目录的名称。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.projectName`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-projectName)


### `pluginDirectory`
{#prepareSandbox-pluginDirectory}

指定插件构件应放置的目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`defaultDestinationDirectory`](#prepareSandbox-defaultDestinationDirectory)/[`pluginName`](#prepareSandbox-pluginName)


### `disabledPlugins`
{#prepareSandbox-disabledPlugins}

一个内部字段，用于存储当前沙箱中需要禁用的插件列表。
该属性通过 [](tools_intellij_platform_gradle_plugin_testing_extension.md#plugins) 类的 `disablePlugin()` 和 `disablePlugins()` 方法进行控制。

{type="narrow"}
类型
: `SetProperty<String>`


### `subscriptionKey`
{#prepareSandbox-subscriptionKey}

<primary-label ref="gradle-plugin-2.19.0"/>
<secondary-label ref="incubating"/>

指定此沙箱中使用的 IntelliJ IDEA 订阅密钥文件。
密钥文件被复制到 <path>config/idea.key</path>，同时从 <path>config/disabled_plugins.txt</path> 中移除 `com.intellij.modules.ultimate`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.subscriptionKey`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-subscriptionKey)


### `pluginJar`
{#prepareSandbox-pluginJar}

指定复制到沙箱中的输出归档文件作为插件构件的主构件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`composedJar.archiveFile`](#composedJar-archiveFile)


### `pluginsClasspath`
{#prepareSandbox-pluginsClasspath}

指定由任务的 IntelliJ 平台插件配置提供的外部插件依赖文件。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `runtimeClasspath`
{#prepareSandbox-runtimeClasspath}

<secondary-label ref="gradle-plugin-changed-2.19.0"/>

复制到沙箱插件的 <path>lib</path> 目录中的依赖项。
普通沙箱使用 `intellijPlatformSandboxRuntimeClasspath`，而测试沙箱使用 `intellijPlatformTestSandboxRuntimeClasspath`。
这些专用配置允许 [仅沙箱模式的依赖排除](tools_intellij_platform_gradle_plugin_dependencies_extension.md#sandbox-runtime-classpaths) 的使用，而无需修改项目的编译或测试类路径。
插件模块和组合模块从该集合中排除，因为它们是单独打包的。

{type="narrow"}
类型
: `ConfigurableFileCollection`



## `prepareTest`
{#prepareTest}

<link-summary>准备测试任务。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：[`prepareTestSandbox`](#prepareTestSandbox)

**扩展**：[`DefaultTask`][gradle-default-task]，[`TestableAware`](tools_intellij_platform_gradle_plugin_task_awares.md#TestableAware)

**源码**：[`PrepareTestTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareTestTask.kt)

</tldr>

保存用于配置普通 [`test`](#test) 任务的运行时、类路径和沙箱能力，且不改变其任务类型。
`test` 任务依赖于此准备任务。



## `prepareTestSandbox`
{#prepareTestSandbox}

<link-summary>准备测试任务沙箱。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：[`composedJar`](#composedJar)

**扩展**：[`Sync`][gradle-sync-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)，[`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware)，[`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware)

**源码**：[`PrepareSandboxTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareSandboxTask.kt)

</tldr>

配置了与 [`prepareSandbox`](#prepareSandbox) 任务实例协同工作的 [`test`](#test) 任务。



## `prepareTestIdePerformanceSandbox`
{#prepareTestIdePerformanceSandbox}

<link-summary>准备用于 `testIdePerformance` 任务的沙箱环境。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`composedJar`](#composedJar)

**扩展**：[`Sync`][gradle-sync-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)，[`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware)，[`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware)

**源码**：[`PrepareSandboxTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrepareSandboxTask.kt)

</tldr>

配置了与 [`prepareSandbox`](#prepareSandbox) 任务实例协同工作的 [`testIdePerformance`](#testIdePerformance) 任务。


## `printBundledModules`
{#printBundledModules}

<link-summary>打印当前目标 IntelliJ 平台中可用的内置模块列表。</link-summary>

<tldr>

**适用于**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)，[](tools_intellij_platform_gradle_plugin_plugins.md#module)，[](tools_intellij_platform_gradle_plugin_plugins.md#base)，[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`DefaultTask`][gradle-default-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`PrintBundledModulesTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrintBundledModulesTask.kt)

</tldr>

打印当前目标 IntelliJ 平台中可用的内置模块列表。
输出以 `Bundled modules for <name> <version> (<build>):` 开头，随后是按顺序排列的唯一模块 ID，每行一个。
该任务使用与内置模块依赖解析相同的缓存 IDE 布局索引，因此模块 ID 和别名能够保持一致。


### `ideLayoutIndexService`
{#printBundledModules-ideLayoutIndexService}

用于解析当前目标 IDE 缓存 IDE 布局索引的共享服务。
这是一个内部实现属性，不是支持的任务配置 API。

{type="narrow"}
类型
: `Property<IdeLayoutIndexService>`


### `ideLayoutIndexCacheDirectory`
{#printBundledModules-ideLayoutIndexCacheDirectory}

从提取的 IDE 分布式版本生成的布局索引快照的磁盘缓存位置。

{type="narrow"}
类型
: `DirectoryProperty`


## `printBundledPlugins`
{#printBundledPlugins}

<link-summary>打印当前目标 IntelliJ 平台中可用的内置插件列表。</link-summary>

<tldr>

**适用于**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)，[](tools_intellij_platform_gradle_plugin_plugins.md#module)，[](tools_intellij_platform_gradle_plugin_plugins.md#base)，[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`DefaultTask`][gradle-default-task]，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`PrintBundledPluginsTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrintBundledPluginsTask.kt)

</tldr>

打印当前目标 IntelliJ 平台中可用的内置插件列表。
该任务使用与内置插件依赖解析相同的缓存 IDE 布局索引。


### `ideLayoutIndexService`
{#printBundledPlugins-ideLayoutIndexService}

用于解析当前目标 IDE 缓存 IDE 布局索引的共享服务。
这是一个内部实现属性，不是支持的任务配置 API。

{type="narrow"}
类型
: `Property<IdeLayoutIndexService>`


### `ideLayoutIndexCacheDirectory`
{#printBundledPlugins-ideLayoutIndexCacheDirectory}

从提取的 IDE 分布式版本生成的布局索引快照的磁盘缓存位置。

{type="narrow"}
类型
: `DirectoryProperty`



## `printProductsReleases`
{#printProductsReleases}

<link-summary>打印符合标准的二进制产品发布列表。</link-summary>

<tldr>

**适用于**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)，[](tools_intellij_platform_gradle_plugin_plugins.md#module)，[](tools_intellij_platform_gradle_plugin_plugins.md#base)，[](tools_intellij_platform_gradle_plugin_plugins.md#grammarkit)

**扩展**：[`DefaultTask`][gradle-default-task]，[`ProductReleasesServiceAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProductReleasesServiceAware)，[`ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters)

**源码**：[`PrintProductsReleasesTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PrintProductsReleasesTask.kt)

</tldr>

打印默认情况下与当前选定的 IntelliJ 平台匹配的二进制产品发布列表以及
[`intellijPlatform.pluginConfiguration.ideaVersion.sinceBuild`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-ideaVersion-sinceBuild)
和 [`intellijPlatform.pluginConfiguration.ideaVersion.untilBuild`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-ideaVersion-untilBuild) 属性。

通过使用提供的属性自定义用于获取发布列表的过滤器。
[`ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters).
`types` 默认为当前产品，`channels` 为所有发布渠道，`sinceBuild`/`untilBuild` 为插件配置的兼容性边界。
结果包含从匹配列表中选择的最新发布，而非所有已知发布。


### `productsReleases`
{#printProductsReleases-productsReleases}

用于存储要打印的产品发布列表的属性，也可用于获取结果列表。

{type="narrow"}
类型
: `ListProperty<String>`

默认值
: 通过任务过滤器由 `ProductReleasesService` 选择的依赖项说明

参阅：
- [Types: `ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters)



## `processResources`
{#processResources}

标准 Gradle `processResources` 任务包含 [`patchPluginXml`](#patchPluginXml) 输出在 <path>META-INF</path> 下，当原始资源路径相同时保留修补后的描述文件。
输出提供者提供补丁任务依赖。

**源码**：[`ProcessResourcesCompanion`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/companion/ProcessResourcesCompanion.kt)


## `publishPlugin`
{#publishPlugin}

<link-summary>将插件发布到远程插件仓库。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖项**：当启用原生变体时依赖 [`buildPluginVariants`](#buildPluginVariants)；否则依赖 [`buildPlugin`](#buildPlugin) 和 [`signPlugin`](#signPlugin)

**扩展**：[`DefaultTask`][gradle-default-task]

**源码**：[`PublishPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/PublishPluginTask.kt)

</tldr>

向远程插件仓库发布一个或多个插件归档，例如 [JetBrains Marketplace](https://plugins.jetbrains.com)。
当 [`intellijPlatform.nativeVariants.enabled`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants-enabled) 为 `true` 时，将由 [`buildPluginVariants`](#buildPluginVariants) 生成的六个归档全部上传。
原生变体归档不会被 `publishPlugin` 自动签名。
当 Gradle 使用 `--offline` 标志时跳过发布。
每个归档被上传到每个配置的频道；字面频道名 `default` 选择仓库的默认频道。

参阅：
- [将插件上传至 JetBrains 市场](publishing_plugin.md#uploading-a-plugin-to-jetbrains-marketplace)
- [使用 Gradle 发布插件](publishing_plugin.md#publishing-plugin-with-gradle)
- [插件上传 API](https://plugins.jetbrains.com/docs/marketplace/plugin-upload.html)


### `archiveFiles`
{#publishPlugin-archiveFiles}

指定要发布到远程仓库的 ZIP 归档文件。
配置复数 `archiveFiles` 集合，而不是单数 `archiveFile` 属性。
启用原生变体时，集合包含所有 [`buildPluginVariants.archiveFiles`](#buildPluginVariants-archiveFiles)。
否则，当前选择使用 `signPlugin.didWork`：`true` 选择 [`signPlugin.signedArchiveFile`](#signPlugin-signedArchiveFile)，而 `false` 选择 [`buildPlugin.archiveFile`](#buildPlugin-archiveFile)。
这包括被标记为“已更新”而跳过的签名任务；仅存在已签名归档文件不足以选中它。

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值
: 当启用原生变体时为 [`buildPluginVariants.archiveFiles`](#buildPluginVariants-archiveFiles)；否则为 [`signPlugin.signedArchiveFile`](#signPlugin-signedArchiveFile) 或 [`buildPlugin.archiveFile`](#buildPlugin-archiveFile)

参阅：
- [Extension: `intellijPlatform.signing`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing)
- [Extension: `intellijPlatform.nativeVariants`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-nativeVariants)


### `host`
{#publishPlugin-host}

指定插件仓库的 URL 主机。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.publishing.host`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-publishing-host)


### `token`
{#publishPlugin-token}

指定授权令牌。

{type="narrow"}
类型
: `Property<String>`

必填
: 是

默认值
: [`intellijPlatform.publishing.token`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-publishing-token)


### `channels`
{#publishPlugin-channels}

指定作为插件上传目标的 [JetBrains Marketplace](https://plugins.jetbrains.com) 频道名称列表。

{type="narrow"}
类型
: `ListProperty<String>`

默认值
: [`intellijPlatform.publishing.channels`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-publishing-channels)


### `hidden`
{#publishPlugin-hidden}

发布插件更新并标记为 [隐藏](https://plugins.jetbrains.com/docs/marketplace/hidden-plugin.html)，以在审批后防止公开可见。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.publishing.hidden`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-publishing-hidden)


### `ideServices`
{#publishPlugin-ideServices}

指定是否应使用 IDE 服务插件仓库服务。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.publishing.ideServices`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-publishing-ideServices)



## `runIde`
{#runIde}

<link-summary>使用当前选定的 IntelliJ 平台运行 IDE 实例，并加载已构建的插件。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`patchPluginXml`](#patchPluginXml)、[`prepareSandbox_runIde`](#prepareSandbox-runIde)

**扩展**: [`JavaExec`][gradle-javaexec-task], [`RunnableIdeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RunnableIdeAware), [`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware), [`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware), [`ComposeHotReloadAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ComposeHotReloadAware), [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`RunIdeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/RunIdeTask.kt)

</tldr>

使用当前选定的 IntelliJ 平台运行 IDE 实例，并加载已构建的插件。
它直接扩展了 [`JavaExec`][gradle-javaexec-task] Gradle 任务，允许进行广泛的配置（系统属性、内存管理等）。

该任务针对项目依赖中指定的 IntelliJ 平台和插件进行运行。
要注册自定义任务，请使用 [`intellijPlatformTesting.runIde`](tools_intellij_platform_gradle_plugin_testing_extension.md)。

当 [`splitMode`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware-splitMode) 启用时，任务将以分离模式启动 IDE。
使用 [`runIdeSplitMode`](#runIdeSplitMode) 可在一次 Gradle 调用中管理两个进程，或使用 [`runIdeBackend`](#runIdeBackend) 和 [`runIdeFrontend`](#runIdeFrontend) 分别启动它们。
可使用 [`generateSplitModeRunConfigurations`](#generateSplitModeRunConfigurations) 生成共享的 IDE 运行配置。
当启用分离模式时，不支持直接 `args`；请改用 `argumentProviders`。

启动时，任务会在生命周期级别记录沙箱日志文件的路径（沙箱日志目录中的 <path>idea.log</path>），前缀为 `IDE logs:`。
在分离模式下，后端和前端进程分别报告其路径，前缀为 `IDE logs (backend):` 和 `IDE logs (frontend):`。


### `executionMode`
{#runIde-executionMode}

选择任务使用的启动配置文件。

{type="narrow"}
类型
: `Property<RunIdeTask.ExecutionMode>`

默认值
: `STANDARD`

值
: `STANDARD`, `SPLIT_MODE_BACKEND`, `SPLIT_MODE_FRONTEND`


### `splitModeServerPort`
{#runIde-splitModeServerPort}

<secondary-label ref="gradle-plugin-changed-2.17.0"/>

分离模式下后端和前端任务使用的后端服务器端口。
设置为 `0` 时，会从 `5990..6989` 中选择并记录一个随机空闲端口，若无可用端口则使用操作系统分配的临时端口作为后备。
解析后的值在该执行过程中保持稳定。

{type="narrow"}
类型
: `Property<Int>`

默认值
: `5990`


### `execOperations`
{#runIde-execOperations}

Gradle 注入的 `ExecOperations` 服务，用于启动受管理的进程。
这是任务基础设施，不是用户配置选项。


### `splitModeFrontendJoinLink`
{#runIde-splitModeFrontendJoinLink}

一种高级覆盖选项，用于在直接启动 [`runIdeFrontend`](#runIdeFrontend) 时传递给前端进程的连接链接。
通常，设置 [`splitModeServerPort`](#runIde-splitModeServerPort) 并先启动 [`runIdeBackend`](#runIdeBackend) 即可满足需求。

{type="narrow"}
类型
: `Property<String>`


### `purgeOldLogDirectories`
{#runIde-purgeOldLogDirectories}

<primary-label ref="gradle-plugin-2.15.0"/>

在启动 IDE 前，移除过时的沙箱日志目录。
这对于分离模式运行配置非常有用，其中前端和后端日志会附加到 IDE 运行配置上。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

命令行选项
: `--purge-old-log-directories`


### `splitModeFrontendBootstrapClasspath`
{#runIde-splitModeFrontendBootstrapClasspath}

用于直接前端启动的引导文件。
插件从分发包的 `thinClient` 启动元数据中派生这些内容，若无则回退到 <path>lib/platform-loader.jar</path>。

{type="narrow"}
类型
: `ConfigurableFileCollection`


## `runIdeBackend`
{#runIdeBackend}

<primary-label ref="gradle-plugin-2.14.0"/>

<link-summary>以分离模式运行 IDE 后端进程。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`patchPluginXml`](#patchPluginXml)、[`prepareSandbox_runIdeBackend`](#prepareSandbox-runIde)

**扩展**: [`JavaExec`][gradle-javaexec-task], [`RunnableIdeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RunnableIdeAware), [`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware), [`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware), [`ComposeHotReloadAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ComposeHotReloadAware), [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`RunIdeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/RunIdeTask.kt)

</tldr>

以分离模式运行 IDE 后端进程。
该任务将前端连接链接写入 [`splitModeFrontendJoinLinkFile`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware-splitModeFrontendJoinLinkFile)，然后由 [`runIdeFrontend`](#runIdeFrontend) 消费。
启动 `serverMode -p <port>`，默认情况下在后端沙箱中安装插件。
后端进程 PID 会尽力记录，进程退出时会移除。
记录到的实时 IDE 进程会导致立即失败；未被证实的占用端口仅产生警告。
使用退出码 `88` 的后端重启请求，将使用原始 Gradle JVM 配置重新启动，最多重启十次。
分离模式启动器使用固定的开发凭证并禁用连接超时；它们不是生产环境远程开发服务器配置。

通过 `args` 直接传递参数不支持用于分离模式后端任务。
请使用 `argumentProviders` 代替。


## `runIdeFrontend`
{#runIdeFrontend}

<primary-label ref="gradle-plugin-2.14.0"/>

<link-summary>以分离模式运行 JetBrains 客户端前端进程。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`patchPluginXml`](#patchPluginXml)、[`prepareSandbox_runIdeFrontend`](#prepareSandbox-runIde)

**扩展**: [`JavaExec`][gradle-javaexec-task], [`RunnableIdeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RunnableIdeAware), [`SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware), [`PluginInstallationTargetAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginInstallationTargetAware), [`ComposeHotReloadAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ComposeHotReloadAware), [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`RunIdeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/RunIdeTask.kt)

</tldr>

以分离模式运行 JetBrains 客户端前端进程。
该任务等待由 [`runIdeBackend`](#runIdeBackend) 写入的连接链接，或在显式配置时使用 [`splitModeFrontendJoinLink`](#runIde-splitModeFrontendJoinLink)。
若未配置连接链接，最多等待30秒以获取可用后端，然后失败。
从完整IDE分发包中启动 `thinClient`，默认将其插件安装到前端沙箱中。
当启用JVM调试且使用默认端口时，前端使用端口 `5007` 而非后端的 `5005`。
该进程未启用Compose热重载。

通过 `args` 直接传递参数不支持用于分离模式前端任务。
请使用 `argumentProviders` 代替。


## `runIdeSplitMode`
{#runIdeSplitMode}

<primary-label ref="gradle-plugin-2.17.0"/>

<link-summary>在单次 Gradle 调用中运行 IDE 后端和 JetBrains 客户端前端。</link-summary>

<tldr>

**可用性：** [](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**：[`prepareSandbox_runIdeBackend`](#prepareSandbox-runIde)、[`prepareSandbox_runIdeFrontend`](#prepareSandbox-runIde)

**扩展：** [`RunIdeTask`](#runIde)

**源码**：[`RunIdeSplitModeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/RunIdeSplitModeTask.kt)

</tldr>

启动后端，最多等待 30 秒以获取其连接链接，然后使用独立的前端沙箱启动前端。
它使用 [`runIde`](#runIde) 属性，并默认启用分离模式。
在前端重新配置之前捕获后端启动，因此后端重启会保留其原始设置。
前端成功完成后，任务会等待后端退出。
退出码 `193` 仅在相关进程已启动后才被视为预期的关闭。

该聚合任务禁用了前端 JVM 调试；前端调试请使用 [`runIdeFrontend`](#runIdeFrontend)。
Compose Hot Reload 仅适用于后端。

```bash
./gradlew runIdeSplitMode --purge-old-log-directories
```



## `runIdeForUiTests`
{#runIdeForUiTests}

<secondary-label ref="unavailable"/>

<link-summary>使用当前选定的 IntelliJ 平台运行 IDE 实例，并加载已构建的插件和 Robot Server 插件。</link-summary>

使用当前选定的 IntelliJ 平台运行 IDE 实例，并加载已构建的插件和 Robot Server 插件。

该任务默认不可用，需要手动注册，应用以下代码：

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
          "-Drobot-server.port=8082",
          "-Dide.mac.message.dialogs.as.sheets=false",
          "-Djb.privacy.policy.text=<!--999.999-->",
          "-Djb.consents.confirmation.enabled=false",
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

## `signPlugin`
{#signPlugin}

<link-summary>使用 Marketplace ZIP Signer 库，使用提供的密钥对插件分发 ZIP 归档文件进行签名。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`buildPlugin`](#buildPlugin)

**扩展**：[`JavaExec`][gradle-javaexec-task]，[`SigningAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SigningAware)

**源码**：[`SignPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/SignPluginTask.kt)

</tldr>

使用提供的密钥，使用 [市场场 ZIP 签名工具](https://github.com/JetBrains/marketplace-zip-signer) 库对插件分发 ZIP 归档文件进行签名。
通过 [`intellijPlatform.signing`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing) 配置一个 KeyStore 或 PEM 私钥及证书链。
KeyStore 优先级更高，无需单独配置 PEM 凭证。
对于 PEM 签名，私钥密码是可选的，仅在私钥加密时需要。
内联私钥和证书链值可接受 PEM 文本或 Base64 编码内容，并优先于其文件属性。

对于由 [`buildPlugin`](#buildPlugin) 生成的标准归档文件，一旦指定了 [`privateKey`](#signPlugin-privateKey)（或 [`privateKeyFile`](#signPlugin-privateKeyFile)）和 [`certificateChain`](#signPlugin-certificateChain)
（或 [`certificateChainFile`](#signPlugin-certificateChainFile)），
该任务将在 [`publishPlugin`](#publishPlugin) 执行之前自动运行。
配置 [`keyStore`](#signPlugin-keyStore) 也将启用签名。
若未指定 KeyStore 或不完整 PEM 私钥/证书对，该任务将被跳过。

详情请参阅 [](plugin_signing.md)。


### `archiveFile`
{#signPlugin-archiveFile}

指定未签名的 ZIP 归档输入文件。
对应于 CLI 选项 `in`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`buildPlugin.archiveFile`](#buildPlugin-archiveFile)


### `signedArchiveFile`
{#signPlugin-signedArchiveFile}

指定签名后的 ZIP 归档输出文件。
对应于 CLI 选项 `out`。

预定义为带有 `-signed` 名称后缀的 ZIP 归档文件名。
输出文件将放置在输入 [`archiveFile`](#signPlugin-archiveFile) 的同目录下。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`signPlugin.archiveFile`](#signPlugin-archiveFile) 名称后附加 `-signed` 后缀


### `keyStore`
{#signPlugin-keyStore}

指定 KeyStore 文件路径。
对应于 CLI 选项 `ks`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.signing.keyStore`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-keyStore)


### `keyStorePassword`
{#signPlugin-keyStorePassword}

指定 KeyStore 文件的密码。
对应于 CLI 选项 `ks-pass`。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.keyStorePassword`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-keyStorePassword)


### `keyStoreKeyAlias`
{#signPlugin-keyStoreKeyAlias}

指定 KeyStore 的密钥别名。
对应于 CLI 选项 `ks-key-alias`。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.keyStoreKeyAlias`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-keyStoreKeyAlias)


### `keyStoreType`
{#signPlugin-keyStoreType}

指定 KeyStore 类型。
对应于 CLI 选项 `ks-type`。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.keyStoreType`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-keyStoreType)


### `keyStoreProviderName`
{#signPlugin-keyStoreProviderName}

指定 JCA KeyStore 提供商名称。
对应于 CLI 选项 `ks-provider-name`。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.keyStoreProviderName`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-keyStoreProviderName)


### `privateKey`
{#signPlugin-privateKey}

指定 PEM 格式下的编码私钥。
对应于 CLI 选项 `key`。

优先于 [`privateKeyFile`](#signPlugin-privateKeyFile) 属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.privateKey`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-privateKey)


### `privateKeyFile`
{#signPlugin-privateKeyFile}

指定包含 PEM 格式编码私钥的文件。
对应于 CLI 选项 `key-file`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.signing.privateKeyFile`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-privateKeyFile)


### `password`
{#signPlugin-password}

指定解密私钥所需的密码。
对应于 CLI 选项 `key-pass`。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.password`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-password)


### `certificateChain`
{#signPlugin-certificateChain}

指定包含 X509 证书的字符串。
该参数对应于 CLI 选项 `cert`。

优先于 [`certificateChainFile`](#signPlugin-certificateChainFile) 属性。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.certificateChain`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-certificateChain)


### `certificateChainFile`
{#signPlugin-certificateChainFile}

指定包含 X509 证书的文件路径。
对应于 CLI 选项 `cert-file`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.signing.certificateChainFile`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-certificateChainFile)



## `test`
{#test}

<secondary-label ref="gradle-plugin-changed-2.20.0"/>

<link-summary>用于运行 IntelliJ 平台测试的基线 Gradle 测试任务。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：[`prepareTest`](#prepareTest)

**扩展**：[`Test`][gradle-test-task]

**源码**：[`TestCompanion`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/companion/TestCompanion.kt)

</tldr>

使用 [`TestCompanion`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/companion/TestCompanion.kt) 配置的基线 Gradle `test` 任务，用于在 IntelliJ 平台、沙箱环境中运行测试，并设置所有系统属性。

该任务保留 Gradle 的 `Test` 类型，并使用 [`prepareTest`](#prepareTest) 实现 IntelliJ 平台和沙箱功能。

在目标 IDE 的 <path>product-info.json</path> 中声明的内置插件会自动添加到测试类路径中，前提是满足 [`testIdeBundledPluginsClasspathExcludes`](tools_intellij_platform_gradle_plugin_gradle_properties.md#testIdeBundledPluginsClasspathExcludes)、类冲突检测以及传递性排除。
显式声明的插件和模块、被测试插件及其插件依赖的强制依赖项及其依赖项，即使在排除情况下也会被保留。
会考虑所需的内容模块描述文件，包括在 <path>lib/modules</path> 中位于分拆 JAR 中的描述文件。
当需要时，使用 `testBundledPlugin()` 显式声明插件，使用 `--info` 来检查排除原因。
之前的 `testIdeBundledPluginsClasspathEnabled` 开关已不再使用。

类路径从被仪器化的测试和被测试插件的库开始，然后再包含其他插件库和平台类路径。
仅包含来自插件库目录的 JAR 文件。
测试 JVM 会收到 `GRADLE_USER_HOME` 以及一个指向所选 IDE 的 `idea.home.path`。



## `testIde`
{#testIde}

<link-summary>使用自定义的 IntelliJ 平台运行测试，该平台已安装开发的插件。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**扩展**：[`Test`][gradle-test-task]，[`TestableAware`](tools_intellij_platform_gradle_plugin_task_awares.md#TestableAware)，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`TestIdeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/TestIdeTask.kt)

</tldr>

使用自定义的 IntelliJ 平台运行测试，该平台已安装开发的插件。
它直接扩展了 [Test][gradle-test-task] Gradle 任务，允许进行广泛的配置（系统属性、内存管理等）。

[`TestIdeTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/TestIdeTask.kt) 是一个仅用于处理自定义 `testIde` 任务的类。
默认情况下不会注册名为 `testIde` 的任务。

要注册一个额外的自定义测试任务，请使用 [`intellijPlatformTesting.testIde`](tools_intellij_platform_gradle_plugin_testing_extension.md)。

关于 [`test`](#test) 所描述的类路径顺序和内置插件选择规则，同样适用于这些任务。



## `testIdePerformance`
{#testIdePerformance}

<secondary-label ref="incubating"/>

<link-summary>在安装了开发插件的 IntelliJ 平台上运行性能测试。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`prepareTestIdePerformanceSandbox`](#prepareTestIdePerformanceSandbox)

**扩展**：[`JavaExec`][gradle-javaexec-task]，[`RunnableIdeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RunnableIdeAware)，[`TestableAware`](tools_intellij_platform_gradle_plugin_task_awares.md#TestableAware)，[`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware)

**源码**：[`TestIdePerformanceTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/TestIdePerformanceTask.kt)

</tldr>

在安装了开发插件的 IDE 上运行性能测试。

该任务针对项目依赖中指定的 IntelliJ 平台和插件进行运行。
为了注册一个额外的自定义任务，请使用 [`intellijPlatformTesting.testIdePerformance`](tools_intellij_platform_gradle_plugin_testing_extension.md)。
该实现处于孵化阶段，需要为 `testDataDirectory`、`artifactsDirectory` 和 `profilerName` 显式指定值；目前没有任何活跃的约定。
它为每个顶层 <path>.ijperf</path> 脚本启动一个 IDE 进程，并将构件存储在以该脚本命名的目录下。
如果脚本的声明超时时间被超过，任务将在收集到失败结果后失败。


### `testDataDirectory`
{#testIdePerformance-testDataDirectory}

包含测试项目和 `.ijperf` 文件的目录路径。

{type="narrow"}
类型
: `DirectoryProperty`


### `artifactsDirectory`
{#testIdePerformance-artifactsDirectory}

存储性能测试构件（如 IDE 日志、快照和截图）的目录路径。
在执行前必须创建该目录：当前属性被标注为输入目录。

{type="narrow"}
类型
: `DirectoryProperty`


### `profilerName`
{#testIdePerformance-profilerName}

执行期间使用的分析器名称。

{type="narrow"}
类型
: `Property<ProfilerName>`

必填
: 是；例如，设置 `ProfilerName.ASYNC` 或 `ProfilerName.YOURKIT`



## `testUi`
{#testIdeUi}

<primary-label ref="gradle-plugin-2.20.0"/>
<secondary-label ref="incubating"/>

<link-summary>使用开发的插件和 UI 测试的 Starter 框架运行 IDE 实例。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖**: [`buildPlugin`](#buildPlugin) 通过默认的 `archiveFile`

**扩展**: [`Test`][gradle-test-task], [`TestableAware`](tools_intellij_platform_gradle_plugin_task_awares.md#TestableAware)

**源码**：[`TestIdeUiTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/TestIdeUiTask.kt)

</tldr>

使用开发的插件和 UI 测试的 Starter 框架运行 IDE 实例。
注册的任务名称是 `testUi`，不是 `testIdeUi`；任务类型仍为 `TestIdeUiTask`。
创建或复用与任务名称匹配的源集：标准任务使用 <path>src/testUi</path>，自定义 `extraUi` 任务使用 <path>src/extraUi</path>。
依赖使用该源集的配置，例如 `testUiImplementation` 和 `testUiRuntimeOnly`。

Starter 和 Driver 依赖会自动提供，并包含 IDE 预设的排除项。
编译包含 IntelliJ 平台类路径；主机测试 JVM 在源集运行时类路径之后追加所选 IDE 的类路径。
启用 JUnit Platform，且不过滤引擎。
如果 Starter 包含 Vintage 引擎，请显式将 JUnit 4 添加到源集的运行时仅配置中，因为它被排除在 Starter 的依赖图之外。
显式 `classpath` 和 `testClassesDirs` 重写仍被支持。

测试 JVM 接收 `path.to.build.plugin` 指向 `archiveFile`，且默认值 `ide.test.version` 为所选产品版本，除非显式设置。
该任务未关联到 `check`、`test` 或 `build`；需显式调用。

```bash
./gradlew testUi
```

> 在 `2.20.0` 中，将 UI 测试与 Checkstyle 结合可能导致任务排序问题。
> 详情请参阅 [#2287](https://github.com/JetBrains/intellij-platform-gradle-plugin/issues/2287)。
>
{style="note"}


### `archiveFile`
{#testIdeUi-archiveFile}

指定代表待测试输入文件的归档文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`buildPlugin.archiveFile`](#buildPlugin-archiveFile)




## `verifyPlugin`
{#verifyPlugin}

<link-summary>运行 IntelliJ 插件验证器 CLI 工具，以检查与指定 IDE 版本的二进制兼容性。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`buildPlugin`](#buildPlugin)

**扩展**：[`JavaExec`][gradle-javaexec-task]，[`RuntimeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RuntimeAware)，[`PluginVerifierAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginVerifierAware)，[`ProblemsAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProblemsAware)，[`ProductReleasesServiceAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProductReleasesServiceAware)

**源码**：[`VerifyPluginTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginTask.kt)

</tldr>

运行 [IntelliJ 插件验证器](verifying_plugin_compatibility.md) CLI 工具，以检查与指定 IDE 版本的二进制兼容性。
至少需要一个已解析的目标 IDE。
通过每个插件的 <path>verification-verdict.txt</path> 报告来决定通过或失败，而不是依赖控制台格式化，包括 TeamCity 输出。
如果未生成可读的结论，则任务会失败，而不是报告成功。
检查结果也通过 Gradle 的 Problems API 报告。

由于缓存原因，Gradle 可能不会立即获取最新的 插件验证器 发布版本（%plugin-verifier-version%）。
在这种情况下，[刷新依赖](https://docs.gradle.org/current/userguide/dependency_caching.html#sec:refreshing-dependencies)
需要手动更新。

参阅：
- [Extension: `intellijPlatform.pluginVerification`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification)
- [Types: `FailureLevel`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel)
- [Types: `Subsystems`](tools_intellij_platform_gradle_plugin_types.md#Subsystems)
- [Types: `VerificationReportsFormats`](tools_intellij_platform_gradle_plugin_types.md#VerificationReportsFormats)
- [验证插件兼容性](verifying_plugin_compatibility.md)
- [IntelliJ 插件验证器](https://github.com/JetBrains/intellij-plugin-verifier)


### `ides`
{#verifyPlugin-ides}

指定 IntelliJ 插件验证器 CLI 工具用于二进制插件验证的 IntelliJ 平台 IDE。
IDE 列表通过 [`intellijPlatform.pluginVerification.ides`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ides) 扩展进行管理。

{type="narrow"}
类型
: `ConfigurableFileCollection`


### `archiveFile`
{#verifyPlugin-archiveFile}

指定用于验证的插件输入 ZIP 归档文件。
未设置的输入被视为无源代码（`@SkipWhenEmpty`），而不是验证成功。
必须存在一个配置的归档；在调用 CLI 之前，该任务会检查这一点。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`buildPlugin.archiveFile`](#buildPlugin-archiveFile)


### `externalPrefixes`
{#verifyPlugin-externalPrefixes}

指定来自外部库的类前缀列表。
插件验证器不会为这些包中的类报告 `No such class` 错误。

{type="narrow"}
类型
: `ListProperty<String>`

默认值
: [`intellijPlatform.pluginVerification.externalPrefixes`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-externalPrefixes)


### `failureLevel`
{#verifyPlugin-failureLevel}

指定当任何报告的问题匹配时，任务在哪个验证级别下失败。

{type="narrow"}
类型
: [`ListProperty<FailureLevel>`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel)

默认值
: [`intellijPlatform.pluginVerification.failureLevel`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-failureLevel)


### `freeArgs`
{#verifyPlugin-freeArgs}

表示直接传递给 IntelliJ 插件验证器 CLI 工具的一组自由参数。
这些参数与专用选项提供的参数一起使用。

请参阅 [](tools_intellij_platform_gradle_plugin_faq.md#mutePluginVerifierProblems) 以获取示例用法。

{type="narrow"}
类型
: `ListProperty<String>`

默认值
: [`intellijPlatform.pluginVerification.freeArgs`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-freeArgs)


### `ignoredProblemsFile`
{#verifyPlugin-ignoredProblemsFile}

指定一个包含将在报告中被忽略的问题列表的文件。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.pluginVerification.ignoredProblemsFile`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-ignoredProblemsFile)


### `offline`
{#verifyPlugin-offline}

指示操作是否在离线模式下执行。
这取决于 Gradle 中指定的启动参数。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `StartParameter.isOffline`

参阅：
- [StartParameter](https://docs.gradle.org/current/javadoc/org/gradle/StartParameter.html)
- [命令行执行选项](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_execution_options)


### `subsystemsToCheck`
{#verifyPlugin-subsystemsToCheck}

指定 IDE 中应检查的子系统。

{type="narrow"}
类型
: [`Property<Subsystems>`](tools_intellij_platform_gradle_plugin_types.md#Subsystems)

默认值
: [`intellijPlatform.pluginVerification.subsystemsToCheck`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-subsystemsToCheck)


### `teamCityOutputFormat`
{#verifyPlugin-teamCityOutputFormat}

指定是否使用 TeamCity 兼容的输出格式。
若设置为 `true`，将以兼容 [TeamCity](https://www.jetbrains.com/teamcity/) 的格式输出，输出目标为 stdout。

[`NOT_DYNAMIC`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel) 的失败级别不能与 `teamCityOutputFormat = true`（即使通过 [`FailureLevel.ALL`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel) 选择）同时使用，因为动态插件的资格状态既不会持久化到报告文件中，也不会作为 TeamCity 服务消息发出。
若两者均设置，[`verifyPlugin`](#verifyPlugin) 任务将因配置错误而快速失败。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.pluginVerification.teamCityOutputFormat`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-teamCityOutputFormat)


### `verificationReportsDirectory`
{#verifyPlugin-verificationReportsDirectory}

指定验证报告将被保存的目录路径。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`intellijPlatform.pluginVerification.verificationReportsDirectory`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-verificationReportsDirectory)


### `verificationReportsFormats`
{#verifyPlugin-verificationReportsFormats}

指定验证报告的输出格式。
当 `failureLevel` 包含 `NOT_DYNAMIC` 时，还需请求 `MARKDOWN`，因为验证器会将动态插件的状态及其原因持久化到该报告中。
对于较早版本的 CLI 且不包含该 Markdown 部分的情况，任务将回退到纯控制台标题以显示动态状态。
使用支持 Markdown 动态状态部分的命令行工具，实现与格式无关的 `NOT_DYNAMIC` 检测。

{type="narrow"}
类型
: [`ListProperty<VerificationReportsFormats>`](tools_intellij_platform_gradle_plugin_types.md#VerificationReportsFormats)

默认值
: [`intellijPlatform.pluginVerification.verificationReportsFormats`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-verificationReportsFormats)


### `listIdes`
{#verifyPlugin-listIdes}

列出用于验证的 IDE 列表，但不实际运行验证过程。
此操作跳过验证器调用，而非 Gradle 任务依赖：目标 IDE 的解析和归档生成仍可进行。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

命令行选项
: `--list-ides`


### `useBundledRuntime`
{#verifyPlugin-useBundledRuntime}

<primary-label ref="gradle-plugin-2.19.0"/>

使用每个已验证 IDE 内置的 JetBrains 运行时来解析插件类。
当启用时，CLI 不接收 `-runtime-dir`；任务解析的运行时仅通过 `JAVA_HOME` 作为 fallback 提供，用于没有内置运行时的 IDE。
设置为 `false` 可强制通过 `-runtime-dir` 为每个目标 IDE 提供任务的 `runtimeDirectory`。
此设置控制验证类解析，而非运行 Gradle 的 JVM。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatform.pluginVerification.useBundledRuntime`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginVerification-useBundledRuntime) (`true`)


### `problemsReportFile`
{#verifyPlugin-problemsReportFile}

验证失败时生成的 Problems API HTML 报告文件的默认路径。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/reports/problems/problems-report.html</path>


## `verifyPluginProjectConfiguration`
{#verifyPluginProjectConfiguration}

<link-summary>验证插件项目的配置。</link-summary>

<tldr>

**可用性**: [](tools_intellij_platform_gradle_plugin_plugins.md#platform), [](tools_intellij_platform_gradle_plugin_plugins.md#module)

**依赖于**：[`patchPluginXml`](#patchPluginXml)

**扩展**: [`DefaultTask`][gradle-default-task], [`IntelliJPlatformVersionAware`](tools_intellij_platform_gradle_plugin_task_awares.md#IntelliJPlatformVersionAware), [`KotlinMetadataAware`](tools_intellij_platform_gradle_plugin_task_awares.md#KotlinMetadataAware), [`RuntimeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#RuntimeAware), [`PluginAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginAware), [`ModuleAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ModuleAware), [`ProblemsAware`](tools_intellij_platform_gradle_plugin_task_awares.md#ProblemsAware)

**源码**：[`VerifyPluginProjectConfigurationTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginProjectConfigurationTask.kt)

</tldr>

验证插件项目配置：
- 非模块项目必须可获取有效的插件描述文件，且 `since-build` 中不能包含通配符。
- [`patchPluginXml.sinceBuild`](#patchPluginXml-sinceBuild) 属性的值不得低于目标 IntelliJ 平台的主要版本。
- `until-build` 属性应在 IntelliJ 平台 `2024.3+`（`243+`）中被移除。
- Java/Kotlin `sourceCompatibility` 和 `targetCompatibility` 属性应与 [`patchPluginXml.sinceBuild`](#patchPluginXml-sinceBuild) 所要求的 Java 版本以及当前使用的 IntelliJ 平台版本保持一致。
- Kotlin API 版本应与 [`patchPluginXml.sinceBuild`](#patchPluginXml-sinceBuild) 所要求的版本以及当前使用的 IntelliJ 平台版本保持一致。
- 使用的 Kotlin 语言版本不得低于目标平台内置的版本，且 IntelliJ 平台 2025.1+ 要求 Kotlin 2.0.0 或更高版本。
- 使用的 IntelliJ 平台版本应为 `2023.3`（`233`）或更高版本。
- 对于 [](using_kotlin.md#kotlin-standard-library) 的依赖应被排除。
- 不应显式添加 Kotlin 协程库，因为 IntelliJ 平台已提供该库。
- 对于非模块项目，仅当两者都存在时，才会检查默认 <path>[rootProject]/.intellijPlatform</path> 缓存目录中的 `.intellijPlatform` 条目在 <path>.gitignore</path> 中。不会检查自定义缓存位置。
- 选择的 Java 运行时应为 JetBrains 运行时（JBR）。

这些诊断是警告，而非验证失败。
描述文件检查不适用于模块项目。
该任务使用与 [`intellijPlatformDoctor`](#intellijPlatformDoctor) 相同的配置规则评估器，但额外检查运行时供应商。

关于特定 IntelliJ SDK 中使用的 Java 版本的详细信息，请参阅 [](build_number_ranges.md)。

参阅：
- [](build_number_ranges.md)
- [](using_kotlin.md#kotlin-standard-library)
- [](using_kotlin.md#incremental-compilation)


### `rootDirectory`
{#verifyPluginProjectConfiguration-rootDirectory}

指定根项目路径。

{type="narrow"}
类型
: `Property<File>`

默认值
: <path>[rootProject]</path>


### `intellijPlatformCache`
{#verifyPluginProjectConfiguration-intellijPlatformCache}

指定 IntelliJ 平台缓存目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`intellijPlatform.caching.path`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-caching-path)


### `gitignoreFile`
{#verifyPluginProjectConfiguration-gitignoreFile}

指定位于 <path>[rootDirectory]</path> 中的 `.gitignore` 文件，用于跟踪内容变更。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: 若存在则设置 <path>[rootProject]/.gitignore</path>；否则不设置


### `sourceCompatibility`
{#verifyPluginProjectConfiguration-sourceCompatibility}

用于诊断的有效 Java 源代码级别，优先使用 `compileJava.options.release` 而非 `compileJava.sourceCompatibility`。

{type="narrow"}
类型
: `Property<String>`

默认值
: `compileJava.options.release`，或在未配置发布版本时使用 `compileJava.sourceCompatibility`。


### `targetCompatibility`
{#verifyPluginProjectConfiguration-targetCompatibility}

用于诊断的有效 Java 目标级别，优先使用 `compileJava.options.release` 而非 `compileJava.targetCompatibility`。

{type="narrow"}
类型
: `Property<String>`

默认值
: `compileJava.options.release`，或在未配置发布版本时使用 `compileJava.targetCompatibility`。


### `mutedMessages`
{#verifyPluginProjectConfiguration-mutedMessages}

在验证期间静默的消息模式列表。
每个模式使用大小写敏感的 `contains` 检查与消息文本进行匹配。
此设置过滤聚合控制台警告；结构化的 Problems API 检查结果仍会被报告。

{type="narrow"}
类型
: `ListProperty<String>`

默认值
: [`verifyPluginProjectConfigurationMutedMessages`](tools_intellij_platform_gradle_plugin_gradle_properties.md#verifyPluginProjectConfigurationMutedMessages)


### `kotlinPluginAvailable`
{#verifyPluginProjectConfiguration-kotlinPluginAvailable}

表示 Kotlin Gradle 插件已加载并可用。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: Kotlin Gradle 插件的存在性。


### `kotlinApiVersion`
{#verifyPluginProjectConfiguration-kotlinApiVersion}

由 [`KotlinMetadataAware`](tools_intellij_platform_gradle_plugin_task_awares.md#KotlinMetadataAware) 提供的 Kotlin 编译 `apiVersion`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则使用配置的 Kotlin 编译选项。


### `kotlinLanguageVersion`
{#verifyPluginProjectConfiguration-kotlinLanguageVersion}

Kotlin 编译的 `languageVersion`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则使用配置的 Kotlin 编译选项。


### `kotlinVersion`
{#verifyPluginProjectConfiguration-kotlinVersion}

指定项目中使用的 Kotlin 版本。

{type="narrow"}
类型
: `Property<String>`

默认值
: `kotlin.coreLibrariesVersion`


### `kotlinJvmTarget`
{#verifyPluginProjectConfiguration-kotlinJvmTarget}

Kotlin 编译的 `jvmTarget`。

{type="narrow"}
类型
: `Property<String>`

默认值
: 如果可用，则使用配置的 Kotlin 编译选项。


### `kotlinStdlibDefaultDependency`
{#verifyPluginProjectConfiguration-kotlinStdlibDefaultDependency}

指定在 <path>gradle.properties</path> 文件中定义的 `kotlin.stdlib.default.dependency` 属性值。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `kotlin.stdlib.default.dependency` Gradle 属性


### `kotlinxCoroutinesLibraryPresent`
{#verifyPluginProjectConfiguration-kotlinxCoroutinesLibraryPresent}

指示解析后的组合 JAR 依赖图是否包含 Kotlin 协程组件，包括间接依赖。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 存在一个模块名称以 `kotlinx-coroutines` 开头的 `org.jetbrains.kotlinx` 组件


### `pluginXmlService`
{#verifyPluginProjectConfiguration-pluginXmlService}

由插件提供的共享描述文件解析服务，而非用户配置选项。

{type="narrow"}
类型
: `Property<PluginXmlService>`


## `verifyPluginSignature`
{#verifyPluginSignature}

<link-summary>使用 Marketplace ZIP Signer 库验证插件归档文件的签名。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**扩展**：[`JavaExec`][gradle-javaexec-task]，[`SigningAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SigningAware)

**源码**：[`VerifyPluginSignatureTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginSignatureTask.kt)

</tldr>

使用 [市场场 ZIP 签名工具](https://github.com/JetBrains/marketplace-zip-signer) 库验证插件归档文件的签名。
默认输入是常规文件路径，而非对 `signPlugin` 的构建输出依赖。
首先运行签名，或显式连接提供者，特别是在自定义归档名称或位置时：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.verifyPluginSignature {
    inputArchiveFile.set(tasks.signPlugin.flatMap { it.signedArchiveFile })
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.named('verifyPluginSignature') {
  inputArchiveFile.set(tasks.named('signPlugin').flatMap { it.signedArchiveFile })
}
```

</tab>
</tabs>

参阅：
- [](plugin_signing.md)
- [市场场 ZIP 签名工具](https://github.com/JetBrains/marketplace-zip-signer)


### `inputArchiveFile`
{#verifyPluginSignature-inputArchiveFile}

指定用于验证的已签名 ZIP 归档文件。
该参数对应于 CLI 选项 `in`。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: <path>[buildDirectory]/distributions/[intellijPlatform.projectName]-[intellijPlatform.pluginConfiguration.version]-signed.zip</path>


### `certificateChain`
{#verifyPluginSignature-certificateChain}

指定包含 X509 证书的字符串。
该参数对应于 CLI 选项 `cert`。

优先于 [`certificateChainFile`](#verifyPluginSignature-certificateChainFile) 属性。
内容被原样写入临时 PEM 文件，并随 `-cert` 传递；与签名不同，此任务不会解码 Base64 内容。

{type="narrow"}
类型
: `Property<String>`

默认值
: [`intellijPlatform.signing.certificateChain`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-certificateChain)


### `certificateChainFile`
{#verifyPluginSignature-certificateChainFile}

指定包含 X509 证书的文件路径。
文件路径通过 `cert`CLI 选项传递。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`intellijPlatform.signing.certificateChainFile`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing-certificateChainFile)



## `verifyPluginStructure`
{#verifyPluginStructure}

<link-summary>验证 <path>plugin.xml</path> 描述文件的完整性与内容，以及插件归档结构。</link-summary>

<tldr>

**可用性**：[](tools_intellij_platform_gradle_plugin_plugins.md#platform)

**依赖于**：[`prepareSandbox`](#prepareSandbox)

**扩展**：[`DefaultTask`][gradle-default-task]

**源码**：[`VerifyPluginStructureTask`](%gh-ijpgp%/src/main/kotlin/org/jetbrains/intellij/platform/gradle/tasks/VerifyPluginStructureTask.kt)

</tldr>

验证 <path>plugin.xml</path> 描述文件的完整性与内容，以及插件归档结构。

参阅：
- [](plugin_configuration_file.md)


### `ignoreFailures`
{#verifyPluginStructure-ignoreFailures}

当 `true` 时，防止验证发现导致构建失败。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`


### `ignoreUnacceptableWarnings`
{#verifyPluginStructure-ignoreUnacceptableWarnings}

当 `true` 时，容忍不可接受的警告；当 `false` 时，除非启用了 `ignoreFailures`，否则构建会失败。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`


### `ignoreWarnings`
{#verifyPluginStructure-ignoreWarnings}

当 `true` 时，容忍普通警告；当 `false` 时，除非启用了 `ignoreFailures`，否则构建会失败。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `true`


### `pluginDirectory`
{#verifyPluginStructure-pluginDirectory}

指定用于验证的构建插件文件的位置。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: [`prepareSandbox.pluginDirectory`](#prepareSandbox-pluginDirectory)



[gradle-default-task]: https://docs.gradle.org/current/javadoc/org/gradle/api/DefaultTask.html
[gradle-delete-task]: https://docs.gradle.org/current/dsl/org.gradle.api.tasks.Delete.html
[gradle-jar-task]: https://docs.gradle.org/current/dsl/org.gradle.jvm.tasks.Jar.html
[gradle-javaexec-task]: https://docs.gradle.org/current/dsl/org.gradle.api.tasks.JavaExec.html
[gradle-sync-task]: https://docs.gradle.org/current/dsl/org.gradle.api.tasks.Sync.html
[gradle-test-task]: https://docs.gradle.org/current/dsl/org.gradle.api.tasks.testing.Test.html
[gradle-zip-task]: https://docs.gradle.org/current/dsl/org.gradle.api.tasks.bundling.Zip.html
