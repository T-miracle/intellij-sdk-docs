<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 为基于 IntelliJ 平台的 IDE 开发插件

<link-summary>配置插件项目，使其支持 IntelliJ IDEA 以外的 IntelliJ 平台系列 IDE。</link-summary>

插件项目可以针对任何（自定义）IDE，只要这些产品基于 [IntelliJ 平台](intellij_platform.md)。
这类插件的开发方式与针对 IntelliJ IDEA 的插件项目类似。

需要对项目的 Gradle 构建脚本和 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件进行修改，具体如下所述
并在 _Product Specific_ 中的各个产品页面上进行说明。
Gradle 构建脚本被修改以指定目标产品，从而确定插件可使用的 API。
<path>plugin.xml</path> 文件被修改以声明插件对其他插件和模块的依赖关系。

## IntelliJ Platform Gradle Plugin (2.x)

在 Gradle 构建脚本中通过 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-platforms) 中列出的内置扩展定义对特定 IDE 的依赖。
然后，必须在 <path>plugin.xml</path> 文件中定义对所需内置模块和插件的依赖。
对应产品的必要配置可在 _产品特定配置_ 中找到（例如，针对 [WebStorm](webstorm.md)）。

参阅 [](plugin_compatibility.md)。

## Gradle IntelliJ Plugin (1.x)
{id="gradle1"}

<primary-label ref="Obsolete"/>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

要创建一个新的 Gradle 插件项目，请参考 [](creating_plugin_project.md) 页面的教程。
该教程生成一个适用于作为起点的骨架 Gradle 项目。

最佳实践是使用 [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type) 属性来指定目标产品。
例如，`PY` 用于 PyCharm 专业版。
使用 `intellij.type` 属性进行配置的说明见下文 [](#using-a-product-specific-attribute) 部分。

注意：并非所有产品都由 [](tools_gradle_intellij_plugin.md) 定义了 `intellij.type` 属性，例如 [Android Studio](android_studio.md) 和 [PhpStorm](phpstorm.md)。
请参阅其各自页面的配置和
[](#configuring-gradle-build-script-using-the-intellij-idea-product-attribute) 如下所示。

本文中描述的所有 Gradle 配置属性均在 [](configuring_plugin_project.md) 和 [](tools_gradle_intellij_plugin.md) 中有深入讨论。

> 若要针对多个产品（例如，IntelliJ IDEA 和 PyCharm）使用相同的插件，请参阅 [](plugin_compatibility.md) 页面。
>
{style="note"}

### 使用产品特定属性 {id="using-a-product-specific-attribute"}

如果 [](tools_gradle_intellij_plugin.md) 直接支持目标产品，则会定义一个 [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type) 属性。
将目标指定为产品特定的 `intellij.type` 属性具有两个优势：

* 插件可用的 API 将仅限于目标产品中定义的内容
  （除非指定了额外的插件依赖）。
* 插件运行时的默认 [](ide_development_instance.md) 将为目标产品。

以下是一个 Gradle 构建脚本片段，用于将插件项目设置为目标 [PyCharm](pycharm.md)。
[](tools_gradle_intellij_plugin.md) 将获取匹配的 PyCharm 专业版构建，以定义可用的 API，并使用该 PyCharm 版本（以及相关的 JetBrains 运行时）作为开发实例。
在 Gradle 构建脚本中无需设置额外的产品特定配置：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellij {
  type.set("PY")
  version.set("2019.2.3")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellij {
  type = 'PY'
  version = '2019.2.3'
}
```

</tab>
</tabs>

### 使用 IntelliJ IDEA 产品属性 {id="using-the-intellij-idea-product-attribute"}

如果 [](tools_gradle_intellij_plugin.md) 本身不直接支持基于 IntelliJ 平台的产品，Gradle 构建脚本仍可配置以针对目标产品。
在这种情况下，构建脚本会以 IntelliJ IDEA 为基础来获取可用的 API。
这种做法有一个缺点，插件项目可能会意外引入目标产品并不提供的 API。
然而，在目标产品本身中测试插件项目有助于发现此类错误。

需要额外配置以匹配 IntelliJ IDEA 的版本与目标产品的版本。
在使用此方法进行项目配置时，理解构建号之间的关系至关重要：

* _targetIDE_ 是插件预期运行的（版本特定的）基于 IntelliJ 平台的 IDE，例如 Android Studio 或 PhpStorm。
* _baseIntelliJPlatformVersion_ 是在 _targetIDE_ 构建中使用的（版本特定的）IntelliJ 平台。
  IntelliJ 平台由特定版本的 IntelliJ IDEA 定义。
  Gradle 插件属性 [`intellij.version`](configuring_plugin_project.md#intellij-platform-configuration) 被设置为 _baseIntelliJPlatformVersion_。

为保证 API 兼容性，_targetIDE_ 中使用的 IntelliJ 平台版本决定了开发插件时所使用的 _baseIntelliJPlatformVersion_。

#### IntelliJ 平台版本与目标 IDE 版本的匹配 {id="matching-versions-of-the-intellij-platform-with-the-target-ide-version"}

根据产品不同，_targetIDE_ 中使用的 _baseIntelliJPlatformVersion_ 可能不明显。
请参阅 _Product Specific_ 中各产品的页面以获取例外情况。

要找到用于构建 _targetIDE_ 的 IntelliJ 平台版本，请使用 _targetIDE_ 的 <control>About</control> 对话框。
在 <control>Build #</control> 旁边是 _targetIDE_ 的 *BRANCH.BUILD.FIX* 版本。
在下面所示的例子中，*BRANCH.BUILD.FIX* 版本为 `192.7142.41`，产品版本为 `2019.2.4`。
用于构建该产品版本的 IntelliJ 平台版本是 *BRANCH.BUILD*，或 `192.7142`。

![PhpStorm 启动画面示例](phpstorm_build.png){width="500"}

如果在 <control>About</control> 屏幕上无法明确看到产品版本，请参阅 _Product Specific_ 中的各个产品页面。

[其他 IntelliJ IDEA 版本](https://www.jetbrains.com/idea/download/other.html) 页面是查找每个产品版本构建号的一种方式。
其他方法包括在 [Toolbox 应用](https://www.jetbrains.com/toolbox-app/) 中悬停产品版本号，或检查 <control>About</control> 屏幕中的 IntelliJ IDEA。
在此示例中，`2019.2.4` 的 IntelliJ IDEA 构建号为 `192.7142.36`。
尽管 *FIX* 版本不同，但在不同产品之间这并不罕见，且构建仍保持兼容性。
*BRANCH* 和 *BUILD* 编号一致，因此在此 PhpStorm 示例中：

* _targetIDE_ 为 PhpStorm，构建号为 `192.7142.41`，
* _baseIntelliJPlatformVersion_ 为构建 `192.7142.36`

该信息用于配置插件项目的 Gradle 构建脚本和 <path>plugin.xml</path> 文件。

#### 使用 IntelliJ IDEA 产品属性配置 Gradle 构建脚本 {id="configuring-gradle-build-script-using-the-intellij-idea-product-attribute"}

配置使用 _baseIntelliJPlatformVersion_ 的 Gradle 插件项目需要修改 Gradle 构建脚本中的某些默认设置。
需要在两个位置进行修改：[`intellij`](tools_gradle_intellij_plugin.md#configuration-intellij-extension) 扩展和 [`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务。

描述 [用于构建插件项目的 IntelliJ 平台](configuring_plugin_project.md#intellij-platform-configuration) 配置的 Gradle 插件属性必须在 `intellij` 任务中显式设置。
[`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type) 是 `IU`，因为尽管 IntelliJ IDEA 定义了 IntelliJ 平台，但 PHP 插件仅与 IntelliJ IDEAUltimate 版本兼容。
[`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) 是_baseIntelliJPlatformVersion_。

任何针对 _targetIDE_-特定插件或模块的 [依赖项](configuring_plugin_project.md#plugin-dependencies) 必须在 [`intellij`](tools_gradle_intellij_plugin.md#configuration-intellij-extension) 扩展点中声明。
使用 Gradle 插件属性 [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) 来声明依赖关系。
请参阅 _Product Specific_ 中针对 _targetIDE_ 插件或模块名称的具体产品页面。

最佳实践是修改 [`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务，使其使用 _targetIDE_ 的本地安装作为 [](ide_development_instance.md)。
将 [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir) 属性设置为 _targetIDE_ 应用程序的（用户特定的）绝对路径。
精确的路径格式因操作系统而异。

该代码片段是为在针对 _targetIDE_ 开发插件的 Gradle 构建脚本中配置 Setup 和 Running DSLs 提供的示例。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellij {
  // Define IntelliJ Platform against which to build the plugin project.
  type.set("IU")

  // Use the IntelliJ Platform BRANCH.BUILD version matching
  // "targetIDE" (PhpStorm):
  version.set("192.7142.36")   // baseIntelliJPlatformVersion

  // Require the targetIDE plugin or library. Use the stable version
  // compatible with intellij.version and intellij.type specified above:
  plugins.set(listOf("com.jetbrains.php:192.6603.42"))
}

runIde {
  // Absolute path to the installed targetIDE to use as IDE Development
  // Instance (the "Contents" directory is macOS specific):
  ideDir.set(file("/Users/$USERNAME$/Library/Application Support/JetBrains/Toolbox/apps/PhpStorm/ch-0/192.7142.41/PhpStorm.app/Contents"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellij {
  // Define IntelliJ Platform against which to build the plugin project.
  type = 'IU'

  // Use the IntelliJ Platform BRANCH.BUILD version matching
  // "targetIDE" (PhpStorm):
  version = '192.7142.36'      // baseIntelliJPlatformVersion

  // Require the targetIDE plugin or library. Use the stable version
  // compatible with intellij.version and intellij.type specified above:
  plugins = ['com.jetbrains.php:192.6603.42']
}

runIde {
  // Absolute path to the installed targetIDE to use as IDE Development
  // Instance (the "Contents" directory is macOS specific):
  ideDir = file('/Users/$USERNAME$/Library/Application Support/JetBrains/Toolbox/apps/PhpStorm/ch-0/192.7142.41/PhpStorm.app/Contents')
}
```

</tab>
</tabs>

### 配置 plugin.xml {id="configuring-pluginxml"}

如本指南 [](plugin_compatibility.md#declaring-plugin-dependencies) 页面所述，插件对 [](plugin_compatibility.md#modules-specific-to-functionality) 的依赖必须在 <path>plugin.xml</path> 中声明。
当使用目标产品特有的功能（API）时，必须声明对目标产品模块的依赖，如下代码片段所示。
否则，如果仅使用通用 IntelliJ 平台功能（API），则必须如 [](plugin_compatibility.md) 所述声明对 `com.intellij.modules.platform` 的依赖。

> 在插件项目仅声明对其他插件依赖的特定情况下，也必须声明对 `com.intellij.modules.platform` 的依赖。
> 否则，该插件项目被视为遗留项目，仅在 IntelliJ IDEA 中加载。
>
{style="note"}

继续以开发 PhpStorm 插件为例：

```xml
<!-- Targeting PhpStorm, so is dependent on the PHP plugin -->
<depends>com.jetbrains.php</depends>
<depends>com.intellij.modules.platform</depends>
```
