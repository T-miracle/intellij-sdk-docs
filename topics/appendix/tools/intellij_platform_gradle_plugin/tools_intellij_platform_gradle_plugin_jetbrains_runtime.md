<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# JetBrains Runtime（JBR）

<link-summary>IntelliJ Platform Gradle Plugin 需要 JetBrains 运行时（JBR），可通过多种方式提供。</link-summary>

<include from="tools_intellij_platform_gradle_plugin.md" element-id="faq"/>

JetBrains 运行时（JBR）是 OpenJDK 的一个定制版本，专为基于 IntelliJ 的 IDE 优化。
它支持增强类重定义（DCEVM），包含 Java Chromium Embedded Framework（JCEF），并改进了字体渲染和键盘支持等方面，从而提升整体性能。
基于 IntelliJ 平台构建的 IDE 依赖 JBR 来运行。
因此，在使用 IntelliJ Platform Gradle Plugin 开发插件时，必须提供 JBR。

为获得最佳体验，建议使用 IntelliJ 平台开发时自带的 JBR。
如果不可用，则 即在针对 IntelliJ 平台快照或夜间版本时，有其他方式可以提供 JetBrains 运行时，以指定版本或变体。

用于运行 Gradle 的 JVM 与用于运行目标 IDE 的运行时以及用于编译插件的工具链是分离的。
Gradle 插件需要 Java 17 或更高版本，但目标 IDE 可能需要更新的 Java 版本。
请参阅 [](tools_intellij_platform_gradle_plugin.md#requirements)。

## 内置（默认） {id="bundled-default"}

由 JetBrainsCDN（download.jetbrains.com）提供的 IDE 发布版是操作系统特定的，并已包含 JetBrains 运行时（JBR）在归档文件中。
这是开发插件的推荐方式，因为它与用户收到的 JetBrainsIDE 版本完全一致。

要使用此方法，无需额外步骤，但需声明 IntelliJ 平台，参阅：[](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-platforms)。

## 通过 Maven 获取 IntelliJ 平台 {id="obtained-with-intellij-platform-from-maven"}

如果使用 IntelliJ Maven 仓库解析 IntelliJ 平台，则不包含 JetBrains 运行时（JBR）。
插件会尝试从 IDE 的元数据中自动解析一个独立的运行时。
如果元数据未指定运行时，请配置显式的运行时或工具链。

要选择 Maven 构件而非默认安装分发版，请将 `useInstaller = false` 设置如下所示。
请参阅 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-versions-multi-os-archives)。

下面的显式 [`jetbrainsRuntime()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#java-runtime) 声明展示了此默认行为。
它使用 IntelliJ 平台的 <path>dependencies.txt</path> 文件以及 `defaultRepositories()` 包含的运行时仓库。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
    jetbrainsRuntime()
    // ...
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%") {
      useInstaller = false
    }

    jetbrainsRuntime()

    // ...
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
    jetbrainsRuntime()
    // ...
  }
}

dependencies {
  intellijPlatform {
    intellijIdea('%ijPlatform%') {
      useInstaller = false
    }

    jetbrainsRuntime()

    // ...
  }
}
```

</tab>
</tabs>

**注意**：从 IntelliJ Platform Gradle Plugin 版本 `2.2.0` 开始，如果也指定了 `defaultRepositories()`，则在 `repositories` 块中显式指定 `jetbrainsRuntime()` 已不再必要。

## 显式声明 {id="declared-explicitly"}

选择一个与目标 IDE 兼容的显式运行时版本 [Java 要求](build_number_ranges.md#platformVersions)。
指定其版本、变体或确切构建号：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
    jetbrainsRuntime()
    // ...
  }
}

dependencies {
  intellijPlatform {
    intellijIdea("%ijPlatform%")

    jetbrainsRuntime(version, variant, architecture)
    // or
    jetbrainsRuntimeExplicit(explicitVersion)

    // ...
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
    jetbrainsRuntime()
    // ...
  }
}

dependencies {
  intellijPlatform {
    intellijIdea '%ijPlatform%'

    jetbrainsRuntime(version, variant, architecture)
    // or
    jetbrainsRuntimeExplicit(explicitVersion)

    // ...
  }
}
```

</tab>
</tabs>

**注意**：从 IntelliJ Platform Gradle Plugin 版本 `2.2.0` 开始，如果也指定了 `defaultRepositories()`，则在 `repositories` 块中显式指定 `jetbrainsRuntime()` 已不再必要。

提供 `version`、`variant` 和 `architecture` 参数以及 `explicitVersion`，用于解析在 [GitHub 发布版本](https://github.com/JetBrains/JetBrainsRuntime/releases/) 页面上发布的 JetBrains 运行时存档。

为了正确理解该模式，请参考存档名称的格式：

```text
jbr_[prefix]-[jdk]-[os]-[arch]-b[build].tar.gz
```

e.g.:

```text
jbr_jcef-21.0.3-osx-aarch64-b446.1.tar.gz
```

可以拆分为以下部分：

- `prefix` = `jcef`
- `jdk` = `21.0.3`
- `os` = `osx`
- `arch` = `aarch64`
- `build` = `446.1`

注意，`version` 参数实际上是以 `[jdk]b[build]` 格式组合的 JDK 和构建号。

辅助方法的第二个参数是变体（默认为 `jcef`），而不是操作系统。
它从运行 Gradle 的主机中推导出操作系统，并默认将架构设置为主机架构。

在 Apple Silicon macOS 主机上，以下 Kotlin 声明会解析 `jbr_jcef-21.0.3-osx-aarch64-b446.1.tar.gz` 存档：
- `jetbrainsRuntime("21.0.3b446.1", "jcef", "aarch64")`
- `jetbrainsRuntime("21.0.3b446.1")`（使用默认变体和架构）
- `jetbrainsRuntimeExplicit("jbr_jcef-21.0.3-osx-aarch64-b446.1")`

在 Groovy 中，将所有三个参数传递给 `jetbrainsRuntime()`，使用 `null` 作为默认值，例如 `jetbrainsRuntime("21.0.3b446.1", null, null)`。

请参阅 [JetBrains 运行时发布页面](https://github.com/JetBrains/JetBrainsRuntime/releases) 以获取可用版本的列表。

## Foojay 工具链插件 {id="foojay-toolchains-plugin"}

自 Gradle `8.4` 以来，可以指定 JetBrains 作为已知的 JVM 提供商，并指示 Gradle 在可用的工具链中搜索 JetBrains 运行时（参见 [JVM 项目工具链](https://docs.gradle.org/current/userguide/toolchains.html)）。

除了 [Foojay 工具链插件](https://github.com/gradle/foojay-toolchains) 之外，如果合适的 JVM 不存在，Gradle 还可以从远程仓库解析 JetBrains 运行时：

请保持从目标 IntelliJ 平台自动选择的工具链语言版本。
下面的示例仅设置了供应商；必须显式指定 `languageVersion` 以匹配目标 IDE 的 Java 要求。
Java 17 仅适用于需要它的目标，例如 2023.3 和 2024.1；参阅 [平台版本](build_number_ranges.md#platformVersions)。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

<path>build.gradle.kts</path>
```kotlin
kotlin {
  jvmToolchain {
    vendor = JvmVendorSpec.JETBRAINS
  }
}
```

<path>settings.gradle.kts</path>
```kotlin
plugins {
  id("org.gradle.toolchains.foojay-resolver-convention") version "..."
}
```

</tab>
<tab title="Groovy" group-key="groovy">

<path>build.gradle</path>
```groovy
java {
  toolchain {
    vendor = JvmVendorSpec.JETBRAINS
  }
}
```

<path>settings.gradle</path>
```groovy
plugins {
  id 'org.gradle.toolchains.foojay-resolver-convention' version '...'
}
```

</tab>
</tabs>


运行时解析器并不一定选择最新可用的 JetBrains 运行时。它会依次检查：显式运行时依赖、目标 IDE 所捆绑的运行时、匹配的 JVM 工具链，最后才是运行 Gradle 的 JVM。

## 项目 SDK {id="project-sdk"}

项目 SDK 并不是 IDE 任务所使用的运行时的直接覆盖。如果 Gradle 使用项目 SDK 运行，该 JVM 仅作为在运行时依赖、捆绑运行时和匹配工具链之后的最终后备选项。
命令行和 CI 构建使用运行 Gradle 的 JVM，不会接收 IDE 的项目 SDK 设置。
