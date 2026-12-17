<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台扩展

<link-summary>IntelliJ Platform Gradle Plugin 扩展。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

_IntelliJ 平台 Gradle 插件_ 引入了一个顶层 `intellijPlatform` 扩展。
它包含专门用于通用 Gradle 插件配置、<path>plugin.xml</path> 定义、发布、签名以及验证 IntelliJ 基于 IDE 输出插件的章节。


## IntelliJ 平台 {id="intellijPlatform"}
{#intellijPlatform}

在 IntelliJ Platform Gradle Plugin 被 [已应用](tools_intellij_platform_gradle_plugin.md#setup) 之后，`intellijPlatform` 扩展可用于配置插件及提供的任务的通用设置。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  buildSearchableOptions = true
  instrumentCode = true
  projectName = project.name
  sandboxContainer = layout.buildDirectory.dir("idea-sandbox")
  subscriptionKey = layout.projectDirectory.file("idea.key")

  pluginConfiguration {
    // ...
  }
  publishing {
    // ...
  }
  signing {
    // ...
  }
  pluginVerification {
    // ...
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  buildSearchableOptions = true
  instrumentCode = true
  projectName = project.name
  sandboxContainer = layout.buildDirectory.dir('idea-sandbox')
  subscriptionKey = layout.projectDirectory.file('idea.key')

  pluginConfiguration {
    // ...
  }
  publishing {
    // ...
  }
  signing {
    // ...
  }
  pluginVerification {
    // ...
  }
}
```

</tab>
</tabs>



### `platformPath`
{#intellijPlatform-platformPath}

提供对 IntelliJ 平台依赖构件路径的只读访问。

{type="narrow"}
访问
: 只读

类型
: `Path`

默认值
: 当前 IntelliJ 平台的路径


### `productInfo`
{#intellijPlatform-productInfo}

提供对当前项目中配置的 IntelliJ 平台依赖关联的 [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo) 对象的只读访问。

{type="narrow"}
访问
: 只读

类型
: [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo)

默认值
: 当前 IntelliJ 平台的 [`ProductInfo`](tools_intellij_platform_gradle_plugin_types.md#ProductInfo)


### `autoReload`
{#intellijPlatform-autoReload}

启用动态插件的自动重新加载。
动态插件在内容修改时将自动重新加载。

这可以显著加快开发周期，避免在代码更改后需要重新启动整个开发实例。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `true`

参阅：
- [](ide_development_instance.md#enabling-auto-reload)
- [Task Awares: `AutoReloadAware`](tools_intellij_platform_gradle_plugin_task_awares.md#AutoReloadAware)


### `buildSearchableOptions`
{#intellijPlatform-buildSearchableOptions}

<secondary-label ref="gradle-plugin-changed-2.15.0"/>

构建插件的 UI 组件索引（可搜索选项）。
控制 [`buildSearchableOptions`](tools_intellij_platform_gradle_plugin_tasks.md#buildSearchableOptions) 任务的执行。

当描述符分析未发现 `Configurable` 扩展点时，该任务将自动被跳过。
[`forceBuildSearchableOptions`](tools_intellij_platform_gradle_plugin_gradle_properties.md#forceBuildSearchableOptions)Gradle 属性会覆盖此优化以及显式的 `buildSearchableOptions = false` 设置。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `true`

参阅：
- [Gradle Property: `noSearchableOptionsWarning`](tools_intellij_platform_gradle_plugin_gradle_properties.md#noSearchableOptionsWarning)


### `instrumentCode`
{#intellijPlatform-instrumentCode}

启用编译类的 [代码注入](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode)。

控制 [`instrumentCode`](tools_intellij_platform_gradle_plugin_tasks.md#instrumentCode) 任务的执行。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `true`


### `projectName`
{#intellijPlatform-projectName}

定义项目名称，用于创建文件结构和构建归档。

{type="narrow"}
类型
: `Property<String>`

默认值
: `project.name`


### `sandboxContainer`
{#intellijPlatform-sandboxContainer}

<secondary-label ref="gradle-plugin-changed-2.12.0"/>
<secondary-label ref="gradle-plugin-changed-2.13.0"/>

测试和 IDE 实例读写数据的沙箱容器路径。

默认值从 <path>build/idea-sandbox/</path> 移动到 <path>.intellijPlatform/sandbox/</path>，位于构建目录之外。
默认沙箱在 `clean` 中得以保留；使用 [`cleanSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#cleanSandbox) 来移除它们。

本容器下的沙箱路径也包含项目名称。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[intellijPlatform.caching.path](#intellijPlatform-caching-path)/sandbox</path>

参阅：
- [Tasks: `prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox)
- [Task Awares: `SandboxAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SandboxAware)


### `subscriptionKey`
{#intellijPlatform-subscriptionKey}

<primary-label ref="gradle-plugin-2.19.0"/>
<secondary-label ref="incubating"/>

指定用于沙箱生成任务的 IntelliJ IDEA 订阅密钥文件。
密钥文件被复制到 <path>config/idea.key</path>，并在每个准备好的沙箱中从 <path>config/disabled_plugins.txt</path> 中移除 `com.intellij.modules.ultimate`。
每个单独的 [`PrepareSandboxTask`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox-subscriptionKey) 可以覆盖该项目级别的值。
通过 Gradle 属性提供的相对路径是相对于当前项目目录解析的。

{type="narrow"}
类型
: `RegularFileProperty`

默认值
: [`subscriptionKey`](tools_intellij_platform_gradle_plugin_gradle_properties.md#subscriptionKey) Gradle 属性


### `splitMode`
{#intellijPlatform-splitMode}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

> [分离模式](split_mode_and_remote_development.md) 需要 IntelliJ 平台版本 `241.14473` 或更高版本。
>
{style="warning"}

允许在远程开发模式下检查插件的运行情况，当一台机器运行后端部分，另一台机器运行前端部分（JetBrains 客户端）并连接到后端。

该属性允许以后端和前端部分在独立进程中运行 IDE。
使用 [`pluginInstallationTarget`](#intellijPlatform-pluginInstallationTarget) 指定开发的插件是安装在前端、后端，还是两者都安装。

专用的 [`runIdeBackend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeBackend) 和 [`runIdeFrontend`](tools_intellij_platform_gradle_plugin_tasks.md#runIdeFrontend) 任务可以分别启动两个进程。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

参阅：
- [Task Awares: `SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware)


### `pluginInstallationTarget`（以前称为 `splitModeTarget`） {id="intellijPlatform-pluginInstallationTarget"}
{#intellijPlatform-pluginInstallationTarget}

<primary-label ref="gradle-plugin-2.14.0"/>

> [分离模式](split_mode_and_remote_development.md) 需要 IntelliJ 平台版本 `241.14473` 或更高版本。
>
{style="warning"}

指定开发的插件应安装在产品中的哪个部分。
默认仅安装在后端，但 [分离插件](split_mode_and_remote_development.md) 通常使用 `BOTH`。
模块项目也可以配置此属性以控制哪个部分接收其插件依赖项。

{type="narrow"}
类型
: [`Property<PluginInstallationTarget>`](tools_intellij_platform_gradle_plugin_types.md#SplitModeAware-PluginInstallationTarget)

默认值
: [`PluginInstallationTarget.BACKEND`](tools_intellij_platform_gradle_plugin_types.md#SplitModeAware-PluginInstallationTarget)

参阅：
- [Task Awares: `SplitModeAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SplitModeAware)


### `splitModeTarget`
{#intellijPlatform-splitModeTarget}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

已弃用，推荐使用 [](#intellijPlatform-pluginInstallationTarget)，并保留作为兼容性别名。
新配置请使用 `pluginInstallationTarget`。

{type="narrow"}
类型
: `Property<SplitModeTarget>`

默认值
: `SplitModeTarget.BACKEND`（有效默认值）


## 原生变体 {id="intellijPlatform-nativeVariants"}
{#intellijPlatform-nativeVariants}

<primary-label ref="gradle-plugin-2.19.0"/>

`nativeVariants` 扩展配置了根据操作系统和架构特定的文件，这些文件会被添加到插件分发包中。
当插件打包原生可执行文件或库，并且在不同目标平台之间存在差异时，这非常有用。
构建变体存档需要 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件。

启用原生变体将激活 Linux、macOS 和 Windows 与 `x86_64` 和 `arm64` 架构的所有六种组合。
每个文件集合可以为空，但空集合不会禁用其对应的目标。

> 原生变体需要插件兼容性，在 IntelliJ 平台 2026.1（[`sinceBuild`](#intellijPlatform-pluginConfiguration-ideaVersion-sinceBuild) `261`）或更高版本中才能启动。
> 如果有效值 `sinceBuild` 不存在或低于 `261`，变体准备将失败。
>
{style="warning"}

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  pluginConfiguration.ideaVersion.sinceBuild = "261"

  nativeVariants {
    enabled = true

    linux {
      x86_64.from(layout.projectDirectory.dir("native/linux-x86_64"))
      arm64.from(layout.projectDirectory.dir("native/linux-arm64"))
    }
    mac {
      x86_64.from(layout.projectDirectory.dir("native/mac-x86_64"))
      arm64.from(layout.projectDirectory.dir("native/mac-arm64"))
    }
    windows {
      x86_64.from(layout.projectDirectory.dir("native/windows-x86_64"))
      arm64.from(layout.projectDirectory.dir("native/windows-arm64"))
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  pluginConfiguration.ideaVersion.sinceBuild = '261'

  nativeVariants {
    enabled = true

    linux {
      x86_64.from(layout.projectDirectory.dir('native/linux-x86_64'))
      arm64.from(layout.projectDirectory.dir('native/linux-arm64'))
    }
    mac {
      x86_64.from(layout.projectDirectory.dir('native/mac-x86_64'))
      arm64.from(layout.projectDirectory.dir('native/mac-arm64'))
    }
    windows {
      x86_64.from(layout.projectDirectory.dir('native/windows-x86_64'))
      arm64.from(layout.projectDirectory.dir('native/windows-arm64'))
    }
  }
}
```

</tab>
</tabs>

架构特定的文件集合也可以通过直接属性访问进行配置，例如使用 `windows.x86_64.from(...)`。

每个文件集合的内容被复制到对应分发版本的插件目录中，同时保留其相对路径。
修补后的变体 JAR 文件和特定变体的文件会覆盖共享插件沙箱中重复的路径。

每个变体还会获得一个组合后的插件 JAR 文件，其 <path>META-INF/plugin.xml</path> 描述文件已根据目标进行调整：

- 插件版本后缀为 `-<os>-<arch>`。
- 如果不存在，则会添加对 `com.intellij.modules.os.<os>` 和 `com.intellij.modules.arch.<arch>` 的依赖。

[`buildPluginVariants`](tools_intellij_platform_gradle_plugin_tasks.md#buildPluginVariants) 任务会构建所有六个分发版本。
单个 [`buildPluginVariants_<os>_<arch>`](tools_intellij_platform_gradle_plugin_tasks.md#buildPluginVariants-variant-tasks) 任务生成的归档文件带有 `-<os>-<arch>` 分类器，例如，<path>myPlugin-1.0.0-linux-x86_64.zip</path>。
对应的 [`preparePluginVariant_<os>_<arch>`](tools_intellij_platform_gradle_plugin_tasks.md#preparePluginVariant) 任务会准备修补后的插件 JAR 文件。

标准 `runIde` 和分离模式沙箱，普通的 Gradle`test` 沙箱，标准 `testIdePerformance` 沙箱以及自定义 `intellijPlatformTesting.runIde` 沙箱使用与 Gradle 主机操作系统和架构相匹配的变体。
在这些原生感知的沙箱中，匹配的文件被叠加到共享沙箱上，修补后的变体 JAR 会替换基础插件 JAR。
基础 [`prepareSandbox`](tools_intellij_platform_gradle_plugin_tasks.md#prepareSandbox) 和 [`buildPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#buildPlugin) 输出保持平台无关性。
自定义 `testIde`、`testIdeUi` 和 `testIdePerformance` 沙箱不会自动应用原生变体。


### `enabled`
{#intellijPlatform-nativeVariants-enabled}

支持创建和使用原生插件变体。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`


### 变体文件集合 {id="intellijPlatform-nativeVariants-fileCollections"}
{#intellijPlatform-nativeVariants-fileCollections}

每个支持的操作系统和架构组合暴露一个 `ConfigurableFileCollection`：

| 操作系统 | `x86_64` | `arm64` |
|------------------|----------|---------|
| Linux | `linux.x86_64` | `linux.arm64` |
| macOS | `mac.x86_64` | `mac.arm64` |
| Windows | `windows.x86_64` | `windows.arm64` |

{type="narrow"}
类型
: `ConfigurableFileCollection`

默认值
: 空文件集合


## 插件配置 {id="intellijPlatform-pluginConfiguration"}
{#intellijPlatform-pluginConfiguration}

配置插件定义，并将值存储在 `plugin.xml` 文件中。
传递给 `intellijPlatform.pluginConfiguration {}` 扩展点的数据会被传递给 [`patchPluginXml`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml) 任务，该任务会为 <path>plugin.xml</path> 文件添加新值。

需要已应用 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  pluginConfiguration {
    id = "my-plugin-id"
    name = "My Awesome Plugin"
    version = "1.0.0"
    description = "It's an awesome plugin!"
    changeNotes =
      """
      A descriptive release note...
      """.trimIndent()

    productDescriptor {
      // ...
    }
    ideaVersion {
      // ...
    }
    vendor {
      // ...
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  pluginConfiguration {
    id = 'my-plugin-id'
    name = 'My Awesome Plugin'
    version = '1.0.0'
    description = 'It\'s an awesome plugin!'
    changeNotes =
      """
      A descriptive release note...
      """.stripIndent()

    productDescriptor {
      // ...
    }
    ideaVersion {
      // ...
    }
    vendor {
      // ...
    }
  }
}
```

</tab>
</tabs>


参阅：
- [](#intellijPlatform-pluginConfiguration-productDescriptor)
- [](#intellijPlatform-pluginConfiguration-ideaVersion)
- [](#intellijPlatform-pluginConfiguration-vendor)


### `id`
{#intellijPlatform-pluginConfiguration-id}

插件的唯一标识符。
这应与完全限定的 Java 包结构保持一致，并且必须与现有插件的 ID 相区别。
此 ID 是一个技术描述符，不仅在 IDE 内部使用，也在 [JetBrains Marketplace](https://plugins.jetbrains.com/) 上使用。

请限制输入内容为字符、数字以及 `.`/`-`/`_` 符号，并尽量保持简洁。

提供的值将填充 [`<id>`](plugin_configuration_file.md#idea-plugin__id) 元素。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.pluginId`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-pluginId)


### `name`
{#intellijPlatform-pluginConfiguration-name}

插件的显示名称，对用户可见。
应使用标题格式（Title Case）。

提供的值将用于填充 [`<name>`](plugin_configuration_file.md#idea-plugin__name) 元素。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.pluginName`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-pluginName)


### `version`
{#intellijPlatform-pluginConfiguration-version}

插件版本，在插件设置对话框及其 JetBrains Marketplace 页面上显示。

对于上传到 JetBrains Marketplace 的插件，必须遵守 [语义化版本控制](https://plugins.jetbrains.com/docs/marketplace/semver.html)。

提供的值作为 [`<version>`](plugin_configuration_file.md#idea-plugin__version) 元素使用。

{type="narrow"}
类型
: `Property<String>`

默认值
: `project.version`，当项目版本为 `unspecified` 时为空。

参阅：
- [Tasks: `patchPluginXml.pluginVersion`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-pluginVersion)


### `description`
{#intellijPlatform-pluginConfiguration-description}

插件描述，显示在 JetBrains Marketplace 插件页面以及插件设置对话框中。
允许使用基本的 HTML 元素，如文本格式化、段落和列表。

描述内容会自动被包裹在 `<![CDATA[... ]]>` 中。

提供的值将用于填充 [`<description>`](plugin_configuration_file.md#idea-plugin__description) 元素。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.pluginDescription`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-pluginDescription)


### `changeNotes`
{#intellijPlatform-pluginConfiguration-changeNotes}

最新插件版本中新增功能、错误修复和变更的简要摘要。
这些变更说明将显示在 JetBrains Marketplace 插件页面以及插件设置对话框中。
允许使用基本的 HTML 元素，如文本格式化、段落和列表。

变更说明内容会自动被包裹在 `<![CDATA[... ]]>` 中。

提供的值将用于填充 [`<change-notes>`](plugin_configuration_file.md#idea-plugin__change-notes) 元素。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.changeNotes`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-changeNotes)

如果应用了 Gradle Changelog 插件（`org.jetbrains.changelog`），则该值默认为当前插件版本的渲染变更日志条目，或在无匹配版本时为未发布条目。
条目以 HTML 格式渲染，不包含标题或空的节。
IntelliJ Platform Gradle Plugin 还配置了 Changelog 插件对空组的默认设置以及来自 `pluginRepositoryUrl` 的仓库 URL。


## 产品描述符 {id="intellijPlatform-pluginConfiguration-productDescriptor"}
{#intellijPlatform-pluginConfiguration-productDescriptor}

[](#intellijPlatform-pluginConfiguration) 中描述 `product-descriptor` 元素的一部分。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    productDescriptor {
      code = "MY_CODE"
      releaseDate = "20240217"
      releaseVersion = "20241"
      optional = false
      eap = false
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    productDescriptor {
      code = 'MY_CODE'
      releaseDate = '20240217'
      releaseVersion = '20241'
      optional = false
      eap = false
    }
  }
}
```

</tab>
</tabs>


参阅：
- [如何为付费插件添加必需参数](https://plugins.jetbrains.com/docs/marketplace/add-required-parameters.html)


### `code`
{#intellijPlatform-pluginConfiguration-productDescriptor-code}

插件的产品代码，用于 JetBrains 销售系统中。
该值必须经 JetBrains 预先批准，并符合 [指定要求](https://plugins.jetbrains.com/docs/marketplace/add-required-parameters.html) 的要求。

提供的值用于 `<product-descriptor code="">` 元素的属性。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.productDescriptorCode`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-productDescriptorCode)
- [Plugin Configuration File: `product-descriptor`](plugin_configuration_file.md#idea-plugin__product-descriptor)


### `releaseDate`
{#intellijPlatform-pluginConfiguration-productDescriptor-releaseDate}

主版本的发布日期，格式为 `YYYYMMDD`。

提供的值用于 `<product-descriptor release-date="">` 元素的属性。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.productDescriptorReleaseDate`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-productDescriptorReleaseDate)
- [Plugin Configuration File: `product-descriptor`](plugin_configuration_file.md#idea-plugin__product-descriptor)


### `releaseVersion`
{#intellijPlatform-pluginConfiguration-productDescriptor-releaseVersion}

主版本，以特定的数值格式表示。

提供的值用于 `<product-descriptor release-version="">` 元素的属性。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.productDescriptorReleaseVersion`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-productDescriptorReleaseVersion)
- [Plugin Configuration File: `product-descriptor`](plugin_configuration_file.md#idea-plugin__product-descriptor)


### `optional`
{#intellijPlatform-pluginConfiguration-productDescriptor-optional}

表示插件是否为 [免费增值模式](https://plugins.jetbrains.com/docs/marketplace/freemium.html) 插件的布尔值。

提供的值用于 `<product-descriptor optional="">` 元素的属性。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 未设置

参阅：
- [Tasks: `patchPluginXml.productDescriptorOptional`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-productDescriptorOptional)
- [Plugin Configuration File: `product-descriptor`](plugin_configuration_file.md#idea-plugin__product-descriptor)


### `eap`
{#intellijPlatform-pluginConfiguration-productDescriptor-eap}

指定布尔值，用于确定插件是否为 EAP 版本。

提供的值用于 `<product-descriptor eap="">` 元素的属性。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: 未设置

参阅：
- [Tasks: `patchPluginXml.productDescriptorEap`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-productDescriptorEap)
- [Plugin Configuration File: `product-descriptor`](plugin_configuration_file.md#idea-plugin__product-descriptor)


## Idea 版本 {id="intellijPlatform-pluginConfiguration-ideaVersion"}
{#intellijPlatform-pluginConfiguration-ideaVersion}

[](#intellijPlatform-pluginConfiguration) 中描述 [`<idea-version>`](plugin_configuration_file.md#idea-plugin__idea-version) 元素的一部分。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    ideaVersion {
      sinceBuild = "241"
      untilBuild = "241.*"
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    ideaVersion {
      sinceBuild = '241'
      untilBuild = '241.*'
    }
  }
}
```

</tab>
</tabs>


参阅：

- [](build_number_ranges.md)

### `sinceBuild`
{#intellijPlatform-pluginConfiguration-ideaVersion-sinceBuild}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

插件兼容的最早 IDE 版本。

提供的值用于 `<idea-version since-build=""/>` 元素的属性。

当 [`nativeVariants`](#intellijPlatform-nativeVariants) 启用时，有效值必须解析为 `261`（IntelliJ 平台 2026.1）或更高版本。

默认值为当前所选 IntelliJ 平台的 `MAJOR` 构建号，例如 `233`，而不是 `MAJOR.MINOR`。

{type="narrow"}
类型
: `Property<String>`

默认值
: `MAJOR`

参阅：
- [Tasks: `patchPluginXml.sinceBuild`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-sinceBuild)


### `untilBuild`
{#intellijPlatform-pluginConfiguration-ideaVersion-untilBuild}

<secondary-label ref="gradle-plugin-changed-2.6.0"/>

插件兼容的最新 IDE 版本。
未定义的值表示从 `since-build` 中提到的版本开始兼容所有 IDE，
包括未来可能引起兼容性问题的构建版本。

提供的值用于 `<idea-version until-build=""/>` 元素的属性。

该扩展不再分配默认值（此前为 `MAJOR.*`）。
为了配置上层兼容性边界，请显式设置一个值，例如 `233.*`。

可通过提供 `provider { null }` 作为值来清除 `until-build` 属性：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  pluginConfiguration {
    ideaVersion {
      untilBuild = provider { null }
    }
  }
}
```

</tab>

<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  pluginConfiguration {
    ideaVersion {
      untilBuild = provider { null }
    }
  }
}
```

</tab>
</tabs>

{type="narrow"}
类型
: `Property<String>`

默认值
: 未设置

参阅：
- [Tasks: `patchPluginXml.untilBuild`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-untilBuild)


## 开发商 {id="intellijPlatform-pluginConfiguration-vendor"}
{#intellijPlatform-pluginConfiguration-vendor}

[](#intellijPlatform-pluginConfiguration) 中描述 [`<vendor>`](plugin_configuration_file.md#idea-plugin__vendor) 元素的一部分。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    vendor {
      name = "JetBrains"
      email = "hello@jetbrains.com"
      url = "https://www.jetbrains.com"
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  pluginConfiguration {
    // ...

    vendor {
      name = 'JetBrains'
      email = 'hello@jetbrains.com'
      url = 'https://www.jetbrains.com'
    }
  }
}
```

</tab>
</tabs>


### `name`
{#intellijPlatform-pluginConfiguration-vendor-name}

在 <control>Plugins</control> 设置对话框和 JetBrains Marketplace 插件页面中显示的开发商名称或组织 ID（如果已创建）。

提供的值将作为 [`<vendor>`](plugin_configuration_file.md#idea-plugin__vendor) 元素的值。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.vendorName`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-vendorName)


### `email`
{#intellijPlatform-pluginConfiguration-vendor-email}

开发商的电子邮件地址。

提供的值用于 `<vendor email="">` 元素的属性。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.vendorEmail`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-vendorEmail)


### `url`
{#intellijPlatform-pluginConfiguration-vendor-url}

开发商主页的 URL。

提供的值用于 `<vendor url="">` 元素的属性。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `patchPluginXml.vendorUrl`](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml-vendorUrl)



## 缓存 {id="intellijPlatform-caching"}
{#intellijPlatform-caching}

<primary-label ref="gradle-plugin-2.8.0"/>

配置与解析 IntelliJ 平台依赖关系以及存储插件生成构件相关的缓存。

缓存扩展提供：
- 项目缓存路径，由 IntelliJ Platform Gradle Plugin 使用。
- IDE 子扩展，用于控制已下载 IDE 的缓存（启用/禁用、存储路径、IDE 目录命名）。

示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  caching {
    ides {
      enabled.set(true)
      // path = layout.buildDirectory.dir("ides-cache")
      // Customize directory name for a resolved IDE
      name.set { requested -> "${requested.type}-${requested.version}-${requested.productMode}" }
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  caching {
    ides {
      enabled = true
      // path = layout.buildDirectory.dir('ides-cache')
      // Customize directory name for a resolved IDE
      name = { requested ->
        "${requested.type}-${requested.version}-${requested.productMode}".toString()
      } as kotlin.jvm.functions.Function1
    }
  }
}
```

</tab>
</tabs>



### `path`
{#intellijPlatform-caching-path}

提供对 IntelliJ 平台项目缓存位置的只读访问。

IntelliJ 平台缓存用于存储 IntelliJ Platform Gradle Plugin-特定的文件，例如：
- 为 [`localPlatformArtifacts()`](tools_intellij_platform_gradle_plugin_repositories_extension.md#additional-repositories) 本地 Ivy 仓库生成的 XML 文件
- 用于使用 [`CoroutinesJavaAgentAware`](tools_intellij_platform_gradle_plugin_task_awares.md#CoroutinesJavaAgentAware) 的任务中解析的协程 Java 代理文件
- 提取 IntelliJ 平台归档文件，而不是使用 Gradle 缓存
- 用于内置插件和模块依赖解析的序列化 IDE 布局索引

此路径为只读，并在扩展注册时最终确定。
请通过 [`org.jetbrains.intellij.platform.intellijPlatformCache`](tools_intellij_platform_gradle_plugin_gradle_properties.md#intellijPlatformCache)Gradle 属性进行配置，而不是在扩展中直接赋值。

{type="narrow"}
访问
: 只读

类型
: `DirectoryProperty`

默认值
: <path>[rootProject]/.intellijPlatform/</path>


## 缓存 IDEs {id="intellijPlatform-caching-ides"}
{#intellijPlatform-caching-ides}

<primary-label ref="gradle-plugin-2.8.0"/>

控制插件下载的 IntelliJ 平台 IDE 分发版本的缓存行为。

示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform.caching.ides {
  enabled = false
  path = layout.projectDirectory.dir(".intellijPlatform/ides")
  name = { requested -> "${requested.type}-${requested.version}-${requested.productMode}" }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform.caching.ides {
  enabled = false
  path = layout.projectDirectory.dir('.intellijPlatform/ides')
  name = { requested ->
    "${requested.type}-${requested.version}-${requested.productMode}".toString()
  } as kotlin.jvm.functions.Function1
}
```

</tab>
</tabs>


#### `enabled`
{#intellijPlatform-caching-ides-enabled}

<secondary-label ref="gradle-plugin-changed-2.10.5"/>

指示 IntelliJ 平台 IDE 的缓存是否在全球范围内启用。
单个依赖声明可以使用 `useCache` 覆盖该值。

默认值来自 [`intellijPlatformIdesCacheEnabled`](tools_intellij_platform_gradle_plugin_gradle_properties.md#intellijPlatformIdesCacheEnabled) Gradle 属性。
缓存默认情况下保持禁用。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: [`intellijPlatformIdesCacheEnabled`](tools_intellij_platform_gradle_plugin_gradle_properties.md#intellijPlatformIdesCacheEnabled) Gradle 属性（默认为 `false`）


#### `path`
{#intellijPlatform-caching-ides-path}

用于存储下载的 IDE 的缓存根目录。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[intellijPlatform.caching.path](#intellijPlatform-caching-path)/ides/</path>

参阅：
- [Gradle Property: `intellijPlatformIdesCache`](tools_intellij_platform_gradle_plugin_gradle_properties.md#intellijPlatformIdesCache)


#### `name`
{#intellijPlatform-caching-ides-name}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

返回给定请求的 IntelliJ 平台构件的缓存目录名称的函数。
默认值会附加后端和前端请求的低级产品模式，以保持其可写 IDE 家目录分离。
自定义命名函数也应区分产品模式。

{type="narrow"}
类型
: `Property<(RequestedIntelliJPlatform) -> String>`

默认值
: `$type-$version` 用于 `MONOLITH`；`$type-$version-backend` 或 `$type-$version-frontend` 其他情况

参阅：
- [Types: `RequestedIntelliJPlatform`](tools_intellij_platform_gradle_plugin_types.md#RequestedIntelliJPlatform)


## 发布 {id="intellijPlatform-publishing"}
{#intellijPlatform-publishing}

配置插件的发布流程。
所有值都会传递给 [](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin) 任务。
当应用 Gradle Changelog 插件时，`publishPlugin` 也依赖于 `patchChangelog`。

需要已应用 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  publishing {
    host = "https://plugins.jetbrains.com"
    token = providers.environmentVariable("PUBLISH_TOKEN")
    channels = listOf("default")
    ideServices = false
    hidden = false
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  publishing {
    host = 'https://plugins.jetbrains.com'
    token = providers.environmentVariable('PUBLISH_TOKEN')
    channels = ['default']
    ideServices = false
    hidden = false
  }
}
```

</tab>
</tabs>



### `host`
{#intellijPlatform-publishing-host}

用于发布插件的主机名。

{type="narrow"}
类型
: `Property<String>`

默认值
: `https://plugins.jetbrains.com`

参阅：
- [Tasks: `publishPlugin.host`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-host)


### `token`
{#intellijPlatform-publishing-token}

授权令牌。
默认值为 `PUBLISH_TOKEN` 环境变量。

{type="narrow"}
类型
: `Property<String>`

必填
: 是

默认值
: `PUBLISH_TOKEN` 环境变量

参阅：
- [Tasks: `publishPlugin.token`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-token)


### `channels`
{#intellijPlatform-publishing-channels}

一个用于上传插件的频道名称列表。

{type="narrow"}
类型
: `ListProperty<String>`

默认值：
: `listOf("default")`

参阅：
- [Tasks: `publishPlugin.channels`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-channels)


### `ideServices`
{#intellijPlatform-publishing-ideServices}

指定是否使用 [IDE 服务](https://www.jetbrains.com/ide-services/) 插件仓库服务。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

参阅：
- [Tasks: `publishPlugin.ideServices`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-ideServices)


### `hidden`
{#intellijPlatform-publishing-hidden}

发布插件更新并将其标记为隐藏，以在审批后防止公开可见。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

参阅：
- [Tasks: `publishPlugin.hidden`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin-hidden)
- [隐藏版本](https://plugins.jetbrains.com/docs/marketplace/hidden-plugin.html)


## 签名 {id="intellijPlatform-signing"}
{#intellijPlatform-signing}

插件签名配置。

需要已应用 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  signing {
    cliPath = file("/path/to/marketplace-zip-signer-cli.jar")
    keyStore = file("/path/to/keyStore.ks")
    keyStorePassword = "..."
    keyStoreKeyAlias = "..."
    keyStoreType = "..."
    keyStoreProviderName = "..."
    privateKey = "..."
    privateKeyFile = file("/path/to/private.pem")
    password = "..."
    certificateChain = "..."
    certificateChainFile = file("/path/to/chain.crt")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellijPlatform {
  // ...

  signing {
    cliPath = file('/path/to/marketplace-zip-signer-cli.jar')
    keyStore = file('/path/to/keyStore.ks')
    keyStorePassword = '...'
    keyStoreKeyAlias = '...'
    keyStoreType = '...'
    keyStoreProviderName = '...'
    privateKey = '...'
    privateKeyFile = file('/path/to/private.pem')
    password = '...'
    certificateChain = '...'
    certificateChainFile = file('/path/to/chain.crt')
  }
}
```

</tab>
</tabs>


参阅：
- [](plugin_signing.md)
- [Tasks: `signPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin)
- [Task Awares: `SigningAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SigningAware)
- [市场场 ZIP 签名工具](https://github.com/JetBrains/marketplace-zip-signer)


### `cliPath`
{#intellijPlatform-signing-cliPath}

本地 Marketplace ZIP 签名 CLI 工具的路径。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Task Awares: `SigningAware`](tools_intellij_platform_gradle_plugin_task_awares.md#SigningAware)


### `keyStore`
{#intellijPlatform-signing-keyStore}

KeyStore 文件路径。
指向 `ks` 命令行选项。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Tasks: `signPlugin.keyStore`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-keyStore)


### `keyStorePassword`
{#intellijPlatform-signing-keyStorePassword}

KeyStore 密码。
指向 `ks-pass` 命令行选项。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `signPlugin.keyStorePassword`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-keyStorePassword)


### `keyStoreKeyAlias`
{#intellijPlatform-signing-keyStoreKeyAlias}

KeyStore 密钥别名。
指向 `ks-key-alias` 命令行选项。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `signPlugin.keyStoreKeyAlias`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-keyStoreKeyAlias)


### `keyStoreType`
{#intellijPlatform-signing-keyStoreType}

KeyStore 类型。
指向 `ks-type` 命令行选项。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `signPlugin.keyStoreType`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-keyStoreType)


### `keyStoreProviderName`
{#intellijPlatform-signing-keyStoreProviderName}

JCA KeyStore 提供者名称。
指向 `ks-provider-name` 命令行选项。

{type="narrow"}
类型
: `Property<String>`

参阅：
- [Tasks: `signPlugin.keyStoreProviderName`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-keyStoreProviderName)


### `privateKey`
{#intellijPlatform-signing-privateKey}

PEM 格式下的编码私钥。
指向 `key` 命令行选项。

优先于 [](#intellijPlatform-signing-privateKeyFile) 属性。
当 `privateKeyFile` 未设置时，默认值为 `PRIVATE_KEY` 环境变量。

{type="narrow"}
类型
: `Property<String>`

默认值
: `PRIVATE_KEY` 环境变量

参阅：
- [Tasks: `signPlugin.privateKey`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-privateKey)


### `privateKeyFile`
{#intellijPlatform-signing-privateKeyFile}

包含 PEM 格式编码私钥的文件。
指向 `key-file` 命令行选项。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Tasks: `signPlugin.privateKeyFile`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-privateKeyFile)


### `password`
{#intellijPlatform-signing-password}

解密私钥所需的密码。
指向 `key-pass` 命令行选项。
默认值为 `PRIVATE_KEY_PASSWORD` 环境变量。

{type="narrow"}
类型
: `Property<String>`

默认值
: `PRIVATE_KEY_PASSWORD` 环境变量

参阅：
- [Tasks: `signPlugin.password`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-password)


### `certificateChain`
{#intellijPlatform-signing-certificateChain}

包含 X509 证书的字符串。
证书链中的第一个证书将被用作证书颁发机构（CA）。
指向 `cert` 命令行选项。

优先于 [](#intellijPlatform-signing-certificateChainFile) 属性。
当 `certificateChainFile` 未设置时，默认值为 `CERTIFICATE_CHAIN` 环境变量。

{type="narrow"}
类型
: `Property<String>`

默认值
: `CERTIFICATE_CHAIN` 环境变量

参阅：
- [Tasks: `signPlugin.certificateChain`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-certificateChain)


### `certificateChainFile`
{#intellijPlatform-signing-certificateChainFile}

包含 X509 证书的文件路径。
证书链中的第一个证书将被用作证书颁发机构（CA）。
指向 `cert-file` 命令行选项。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Tasks: `signPlugin.certificateChainFile`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-certificateChainFile)


## 验证插件 {id="intellijPlatform-pluginVerification"}
{#intellijPlatform-pluginVerification}

IntelliJ 插件验证 CLI 工具的配置。

需要已应用 [](tools_intellij_platform_gradle_plugin_plugins.md#platform) 插件。

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.intellij.platform.gradle.tasks.VerifyPluginTask

intellijPlatform {
  // ...

  pluginVerification {
    cliPath = file("/path/to/plugin-verifier-cli.jar")
    freeArgs = listOf("foo", "bar")
    failureLevel = VerifyPluginTask.FailureLevel.ALL
    verificationReportsDirectory = layout.buildDirectory.dir("reports/pluginVerifier")
    verificationReportsFormats = VerifyPluginTask.VerificationReportsFormats.ALL
    externalPrefixes = listOf("com.example")
    teamCityOutputFormat = false
    subsystemsToCheck = VerifyPluginTask.Subsystems.ALL
    useBundledRuntime = true
    ignoredProblemsFile = file("/path/to/ignoredProblems.txt")

    ides {
      // ...
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.tasks.VerifyPluginTask

intellijPlatform {
  // ...

  pluginVerification {
    cliPath = file('/path/to/plugin-verifier-cli.jar')
    freeArgs = ['foo', 'bar']
    failureLevel = VerifyPluginTask.FailureLevel.ALL
    verificationReportsDirectory = layout.buildDirectory.dir('reports/pluginVerifier')
    verificationReportsFormats = VerifyPluginTask.VerificationReportsFormats.ALL
    externalPrefixes = ['com.example']
    teamCityOutputFormat = false
    subsystemsToCheck = VerifyPluginTask.Subsystems.ALL
    useBundledRuntime = true
    ignoredProblemsFile = file('/path/to/ignoredProblems.txt')

    ides {
      // ...
    }
  }
}
```

</tab>
</tabs>


参阅：
- [](verifying_plugin_compatibility.md)
- [Tasks: `verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)
- [Task Awares: `PluginVerifierAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginVerifierAware)
- [](#intellijPlatform-pluginVerification-ides)
- [IntelliJ 插件验证命令行工具](https://github.com/JetBrains/intellij-plugin-verifier)


### `cliPath`
{#intellijPlatform-pluginVerification-cliPath}

用于的本地 IntelliJ 插件验证 CLI 工具路径。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Task Awares: `PluginVerifierAware`](tools_intellij_platform_gradle_plugin_task_awares.md#PluginVerifierAware)


### `failureLevel`
{#intellijPlatform-pluginVerification-failureLevel}

<secondary-label ref="gradle-plugin-changed-2.15.0"/>

定义当任何报告的问题匹配时，任务应失败的验证级别。

默认值还包括 `INTERNAL_API_USAGES` 和 `OVERRIDE_ONLY_API_USAGES`，以及 `COMPATIBILITY_PROBLEMS`。
因此，升级可能会因早期默认设置下未导致构建失败的问题而失败验证。

{type="narrow"}
类型
: [`ListProperty<FailureLevel>`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel)

默认值
: [`FailureLevel.COMPATIBILITY_PROBLEMS`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel), [`FailureLevel.INTERNAL_API_USAGES`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel), [`FailureLevel.OVERRIDE_ONLY_API_USAGES`](tools_intellij_platform_gradle_plugin_types.md#FailureLevel)

参阅：
- [Tasks: `verifyPlugin.failureLevel`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-failureLevel)


### `externalPrefixes`
{#intellijPlatform-pluginVerification-externalPrefixes}

外部库类前缀的列表。
插件验证器不会为这些包中的类报告 `No such class`。

{type="narrow"}
类型
: `ListProperty<String>`

参阅：
- [Tasks: `verifyPlugin.externalPrefixes`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-externalPrefixes)


### `freeArgs`
{#intellijPlatform-pluginVerification-freeArgs}

自由参数列表会直接传递给 IntelliJ 插件验证 CLI 工具。

它们可以与专用选项提供的参数一起使用。

{type="narrow"}
类型
: `ListProperty<String>`

参阅：
- [Tasks: `verifyPlugin.freeArgs`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-freeArgs)


### `ignoredProblemsFile`
{#intellijPlatform-pluginVerification-ignoredProblemsFile}

一个包含将在报告中忽略的问题列表的文件。

{type="narrow"}
类型
: `RegularFileProperty`

参阅：
- [Tasks: `verifyPlugin.ignoredProblemsFile`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-ignoredProblemsFile)


### `subsystemsToCheck`
{#intellijPlatform-pluginVerification-subsystemsToCheck}

应该检查 IDE 的哪些子系统。

{type="narrow"}
类型
: `Property<Subsystems>`

默认值
: [`Subsystems.ALL`](tools_intellij_platform_gradle_plugin_types.md#Subsystems)

参阅：
- [Tasks: `verifyPlugin.subsystemsToCheck`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-subsystemsToCheck)


### `teamCityOutputFormat`
{#intellijPlatform-pluginVerification-teamCityOutputFormat}

控制输出格式的标志。
如果设置为 `true`，则会将 [TeamCity](https://www.jetbrains.com/teamcity/) 兼容的输出返回到 stdout。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `false`

参阅：
- [Tasks: `verifyPlugin.teamCityOutputFormat`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-teamCityOutputFormat)


### `useBundledRuntime`
{#intellijPlatform-pluginVerification-useBundledRuntime}

<primary-label ref="gradle-plugin-2.19.0"/>

控制 IntelliJ 插件验证器是否使用每个已验证 IDE 内置的 JetBrains 运行时来解析插件类。
启用时，不会向验证器传递 `-runtime-dir` 选项。
任务所解析的运行时，通常与构建所关联的 IntelliJ 平台运行时一致，通过 `JAVA_HOME` 暴露，作为没有内置运行时的 IDE 的备用方案。

禁用时，该运行时会通过 `-runtime-dir` 传递，并用于所有已验证的 IDE，恢复 `2.19.0` 之前的运行行为。

此扩展属性为插件提供的 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务定义了约定。
显式设置任务的 [`useBundledRuntime`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-useBundledRuntime) 属性将优先于该约定。

{type="narrow"}
类型
: `Property<Boolean>`

默认值
: `true`

参阅：
- [Tasks: `verifyPlugin.useBundledRuntime`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-useBundledRuntime)


### `verificationReportsDirectory`
{#intellijPlatform-pluginVerification-verificationReportsDirectory}

用于保存验证报告的目录路径。

{type="narrow"}
类型
: `DirectoryProperty`

默认值
: <path>[buildDirectory]/reports/pluginVerifier</path>

参阅：
- [Tasks: `verifyPlugin.verificationReportsDirectory`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-verificationReportsDirectory)


### `verificationReportsFormats`
{#intellijPlatform-pluginVerification-verificationReportsFormats}

验证报告的输出格式。
当 `failureLevel` 包含 `FailureLevel.NOT_DYNAMIC` 时，会额外请求 Markdown 报告，因为它记录插件的动态资格性。

{type="narrow"}
类型
: `ListProperty<VerificationReportsFormats>`

默认值
: [`VerificationReportsFormats.PLAIN`](tools_intellij_platform_gradle_plugin_types.md#VerificationReportsFormats), [`VerificationReportsFormats.HTML`](tools_intellij_platform_gradle_plugin_types.md#VerificationReportsFormats)

参阅：
- [Tasks: `verifyPlugin.verificationReportsFormats`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin-verificationReportsFormats)


## 用于验证插件的 IDE {id="intellijPlatform-pluginVerification-ides"}
{#intellijPlatform-pluginVerification-ides}

<secondary-label ref="gradle-plugin-changed-2.14.0"/>

此扩展用于指定 IntelliJ 插件验证器命令行工具在验证插件时使用的 IDE。

提供一组辅助工具，将相关条目添加到配置中，该配置随后用于解析基于 IntelliJ 的 IDE 二进制版本发布信息。

当未显式配置 IDE 时，默认应用 `recommended()`。
使用 [`verifyPluginDefaultRecommendedIdes`](tools_intellij_platform_gradle_plugin_gradle_properties.md#verifyPluginDefaultRecommendedIdes)Gradle 属性禁用此默认回退。
显式调用 `create()`、`local()`、`current()`、`latest()`、`recommended()` 或 `select()` 将替代此自动回退。
即使禁用了回退，显式调用 `recommended()` 仍然有效。
保持推荐的默认值以满足常规兼容性检查需求。

> `recommended()`、`latest()` 和 `select()` 针对当前产品发布目录进行解析。
> 它们的目标 IDE 集可能会因目录条目被添加或删除而发生变化，即使构建配置或 Gradle 插件版本未发生更改。
> 在调查验证覆盖率或结果变化时，请检查已解析的 IDE 列表。
>
{title="插件验证器的 IDE 目录与实际版本不一致" style="warning"}

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform {
  // ...

  pluginVerification {
    // ...

    ides {
      create(IntelliJPlatformType.RustRover, "2023.3")
      local(file("/path/to/ide/"))
      current()
      latest()
      recommended()
      select {
        types = listOf(IntelliJPlatformType.PhpStorm)
        channels = listOf(ProductRelease.Channel.RELEASE)
        sinceBuild = "232"
        untilBuild = "241.*"
      }
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.intellij.platform.gradle.IntelliJPlatformType
import org.jetbrains.intellij.platform.gradle.models.ProductRelease

intellijPlatform {
  // ...

  pluginVerification {
    // ...

    ides {
      create IntelliJPlatformType.RustRover, "2023.3"
      local file('/path/to/ide/')
      current()
      latest()
      recommended()
      select {
        it.types = [IntelliJPlatformType.PhpStorm]
        it.channels = [ProductRelease.Channel.RELEASE]
        it.sinceBuild = '232'
        it.untilBuild = '241.*'
      }
    }
  }
}
```

</tab>
</tabs>


参阅：
- [](verifying_plugin_compatibility.md)
- [Tasks: `verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin)
- [Types: `IntelliJPlatformType`](tools_intellij_platform_gradle_plugin_types.md#IntelliJPlatformType)
- [Types: `ProductRelease.Channel`](tools_intellij_platform_gradle_plugin_types.md#ProductRelease-Channel)
- [Types: `ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters)

| 函数            | 说明                                                                                                                                                                                         |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `create(configure)` | 使用依赖配置块添加一个 IDE。                                                                                                                                               |
| `create(type, version, configure)` | 按产品类型或代码和版本添加一个 IDE，可选地包含依赖配置块。版本也可以是 `Provider<String>`；基于提供者的类型需要基于提供者的版本。 |
| `create(provider, configure)` | 使用 `Provider<List<String>>` 中的 `TYPE-VERSION` 表示法添加多个 IDE，可选地为配置块中的每一项进行映射。一个 `Provider<String>` 需要映射块。                    |
| `local(localPath)`  | 添加一个本地 IDE。可接受一个 `String`、`File`、`Directory`，或其中一个类型的提供者。                                                                                                       |
| `current()`         | 将当前目标的 IntelliJ 平台添加到验证 IDE 列表中。                                                                                                                         |
| `latest(configure)` | 为每个选定类型解析最新可用的 IDE 版本。                                                                                                                                   |
| `recommended()`     | 使用基于当前使用的 IntelliJ 平台的默认配置检索匹配的 IDE，并将其应用于 IntelliJ 插件验证器。                                                |
| `select(configure)` | 使用自定义 [`ProductReleasesFilterParameters`](tools_intellij_platform_gradle_plugin_types.md#ProductReleasesFilterParameters) 获取匹配的 IDE。 |

`latest()`、`recommended()` 和 `select()` 请求安装程序分发包。
`create()` 配置块支持 [依赖配置参数](tools_intellij_platform_gradle_plugin_dependencies_extension.md#dependency-configuration-parameters)，包括 `useInstaller` 和 `useCache`。
在 Groovy 中使用提供者列表时，必须显式提供映射闭包。

Kotlin DSL 提供 `orRecommended()` 用于 `Provider<String>` 和 `Provider<List<String>>` 值，在提供者无值时可回退到推荐的 IDE 列表。
存在但为空的列表不会触发此回退。
在 Groovy 中，调用 `orRecommended(provider)` 以获取列表提供者。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellijPlatform.pluginVerification.ides {
  create(
    providers.gradleProperty("verificationIdes")
      .map { it.split(',') }
      .orRecommended()
  )
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import static org.jetbrains.intellij.platform.gradle.extensions.ExtensionsKt.parseIdeNotation

intellijPlatform.pluginVerification.ides {
  create(orRecommended(
    providers.gradleProperty('verificationIdes')
      .map { it.split(',').toList() }
  )) { ide, notation ->
    def target = parseIdeNotation(notation)
    ide.type = target.first
    ide.version = target.second
  }
}
```

</tab>
</tabs>


<include from="snippets.topic" element-id="missingContent"/>
