<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Android Studio 插件开发

<link-summary>为 Android Studio 构建插件。</link-summary>

<tldr>

**IDE**: [首页](https://developer.android.com/studio), [版本](#android-studio-releases-listing)

**插件**: [JetBrains Marketplace](https://plugins.jetbrains.com/androidstudio)

</tldr>

Android Studio 插件扩展或增加 [Android Studio IDE](https://developer.android.com/studio) 的功能。

Android Studio 插件不是 Android 模块或应用程序，不能在 Android 操作系统（如智能手机或平板电脑）中运行。

## Android Studio 插件设置 {id="android-studio-plugin-setup"}

### IntelliJ 平台版本与 Android Studio 版本的匹配 {id="matching-versions-of-the-intellij-platform-with-the-android-studio-version"}

为保证 API 兼容性，插件开发中使用的 IntelliJ 平台 API 版本必须与目标 Android Studio 版本相匹配。
Android Studio 的版本号包含其构建时所使用的底层 IntelliJ 平台 API 版本。

要查找用于构建 Android Studio 的 IntelliJ 平台版本，请使用 Android Studio <control>About</control> 对话框界面：

![Android Studio 关于对话框示例](android_studio_build.png){width="600"}

实际的 Android Studio 版本并不完全反映（YEAR.MAJOR.MINOR）IntelliJ 平台的版本。
这里显示的 Android Studio 版本是 `2021.1.1 Patch 1`，但带有绿色矩形标记的 `2021.1` 部分指的是 IntelliJ IDEA 版本发布。

在这种情况下，（BRANCH.BUILD.FIX）IntelliJ 平台的版本是 `211.7628.21`——带有蓝色矩形标记的版本——对应于 IntelliJ IDEA 版本 `2021.1.3`。

在 Gradle 构建脚本中，应同时设置两个版本：构建号和发布号。
要根据构建号确定确切的发布号，请参阅 [](android_studio_releases_list.md)。

下面的 [](#gradle-build-script) 部分说明了如何将 IntelliJ 平台版本设置为与目标 Android Studio 版本匹配。

### Android Studio 版本发布列表 {id="android-studio-releases-listing"}

关于 Android Studio 所有版本的完整列表及详细信息，请参阅 [](android_studio_releases_list.md)。

### Gradle 构建脚本 {id="gradle-build-script"}

#### IntelliJ Platform Gradle Plugin (2.x)

使用 [`androidStudio()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `org.jetbrains.android` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

> 注意：Android 插件已不再随 IDE 内置。
>
> 使用 `plugin("org.jetbrains.android:$VERSION$")` 代替 `bundledPlugin(...)`。
>
{title="面向 2023.3 及更高版本"}

最小 <path>build.gradle.kts</path> 配置：

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    androidStudio("<versionNumber>")
    bundledPlugin("org.jetbrains.android")
  }
}
```

#### Gradle IntelliJ Plugin (1.x)

{collapsible="true" default-state="collapsed"}

针对非 IntelliJ IDEAIDE 开发的使用场景在 [针对其他基于 IntelliJ 平台的 IDE 的插件](dev_alternate_products.md#gradle1) 部分中进行了说明。
该部分中的具体示例讨论了为 PhpStorm 配置插件项目，因此本文将重点介绍 Android Studio 插件项目的相关细节。

以下是配置 Gradle 构建脚本以开发针对 Android Studio 的插件的步骤：

* 描述 [用于构建插件项目的 IntelliJ 平台](configuring_plugin_project.md#intellij-platform-configuration) 配置的 Gradle 插件属性必须显式设置。
  继续使用示例 [上述内容](#matching-versions-of-the-intellij-platform-with-the-android-studio-version)，将 [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) 的值设置为 `191.8026.42`。
  另一种方式是指定 [`intellij.localPath`](tools_gradle_intellij_plugin.md#intellij-extension-localpath) 来引用 Android Studio 的本地安装。
* 使用 Android 插件 API 的 Android Studio 插件项目必须声明对该插件的依赖，其 ID 为 `org.jetbrains.android`。
  在 Gradle 构建脚本中，使用 [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) 属性声明该依赖。
* 最佳实践是使用目标版本的 Android Studio 作为 IDE 开发实例。
  将开发实例设置为（用户特定的）目标 Android Studio 应用程序的绝对路径。

下面的代码片段是 Gradle 构建脚本中配置 Setup 和 Running DSL 的示例。

<tabs>
<tab title="Kotlin">

```kotlin
intellij {
  // Define IntelliJ Platform against which to build the plugin project.

  // Same IntelliJ IDEA version (2019.1.4) as target 3.5 Android Studio:
  version.set("191.8026.42")

  // Use IntelliJ IDEA CE because it's the basis of the IntelliJ Platform:
  type.set("IC")

  // Require the Android plugin:
  plugins.set(listOf("org.jetbrains.android"))
}

tasks {
  runIde {
    // Absolute path to installed target 3.5 Android Studio to use as
    // IDE Development Instance (the "Contents" directory is macOS specific):
    ideDir.set(file("/Applications/Android Studio.app/Contents"))
  }
}
```

</tab>
<tab title="Groovy">

```groovy
intellij {
  // Define IntelliJ Platform against which to build the plugin project.

  // Same IntelliJ IDEA version (2019.1.4) as target 3.5 Android Studio:
  version = '191.8026.42'

  // Use IntelliJ IDEA CE because it's the basis of the IntelliJ Platform:
  type = 'IC'

  // Require the Android plugin:
  plugins = ['org.jetbrains.android']
}

runIde {
  // Absolute path to installed target 3.5 Android Studio to use as
  // IDE Development Instance (the "Contents" directory is macOS specific):
  ideDir = file('/Applications/Android Studio.app/Contents')
}
```

</tab>
</tabs>

### plugin.xml

对 Android API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。

当使用 Android 插件的 API 时，需声明一个依赖：

```xml
<depends>org.jetbrains.android</depends>
```

如本指南 [插件依赖关系](plugin_compatibility.md#declaring-plugin-dependencies) 节所述，插件对 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中声明。
当使用 Android Studio 特有的功能（API）时，必须声明对 `com.intellij.modules.androidstudio` 的依赖。

否则，如果仅使用通用 IntelliJ 平台功能（API），则必须如 [插件与 IntelliJ 平台产品的兼容性](plugin_compatibility.md) 所述声明对 `com.intellij.modules.platform` 的依赖。

## Android 特定扩展点 {id="android-specific-extension-points"}

请参阅 [](android_plugin_extension_point_list.md)。

## 其他文章和资源 {id="additional-articles-and-resources"}

* 关于扩展 Android Lint 的讨论 - [如何在 IntelliJ IDEA 插件中注册 AndroidLintInspectionBase](https://intellij-support.jetbrains.com/hc/en-us/community/posts/360005018559-How-to-register-AndroidLintInspectionBase-in-IntellijIdea-Plugin)
* Grzegorz Matyszczak 的文章 [我如何使用自己的 Android Studio 插件自动化创建新屏幕的文件](https://proandroiddev.com/how-i-automated-creating-files-for-a-new-screen-with-my-own-android-studio-plugin-5d54b14ba6fa)
* Marcos Holgado 的文章系列 [编写 Android Studio 插件（第一部分）](https://proandroiddev.com/write-an-android-studio-plugin-part-1-creating-a-basic-plugin-af956c4f8b50)
* [Android 插件 README](%gh-ij-android%/README.md)

## Android Studio 的开源插件 {id="open-source-plugins-for-android-studio"}

在学习新的开发配置时，拥有参考项目会很有帮助：

* Android Studio 的 [ADB Idea](https://github.com/pbreault/adb-idea) 插件和 IntelliJ IDEA，可加速 Android 开发。
* Android Studio 的 [Android 后缀插件](https://github.com/takahirom/android-postfix-plugin)。
* [Flutter 插件](https://github.com/flutter/flutter-intellij).
* Bal Sikandar 的 [Android Studio 插件列表](https://github.com/balsikandar/Android-Studio-Plugins)。

## FAQ

### 如何同步 Gradle 项目 {id="how-to-sync-gradle-project"}

使用 [`GradleSyncInvoker.requestProjectSync()`](%gh-ij-android%/project-system-gradle/src/com/android/tools/idea/gradle/project/sync/GradleSyncInvoker.kt) 实现程序化同步。
