<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台构件仓库

<link-summary>托管与 IntelliJ 平台相关的构件的仓库概述。</link-summary>

> 使用额外仓库时，请始终使用 HTTPS。
>
{style="warning"}

JetBrains 维护着托管与 IntelliJ 平台相关的构件的公共仓库，例如二进制文件和源代码。
这些仓库使插件开发者更容易获取构件。

IntelliJ 平台构件仓库包括：
* [发布仓库](https://www.jetbrains.com/intellij-repository/releases/) 用于发布版本，由 [构建号](build_number_ranges.md) 提供。
* [快照仓库](https://www.jetbrains.com/intellij-repository/snapshots/) 适用于 _BRANCH#-EAP-SNAPSHOT_、_EAP-CANDIDATE-SNAPSHOT_、_LATEST-EAP-SNAPSHOT_ 和 _EAP-SNAPSHOT_。

请参阅 [Maven 坐标](#specify-the-maven-coordinates-for-the-artifact) 部分以了解如何指定这些构件。

发布版和快照版仓库均包含两种内容：
* 用于跨平台 ZIP 分发的 IntelliJ 平台基础 IDE 的二进制文件和源代码构件，例如 IntelliJ IDEA、CLion、Rider 和 MPS。
  这些构件_不建议_直接从插件项目的 Gradle 构建脚本中访问。
  参阅 [](tools_intellij_platform_gradle_plugin_repositories_extension.md)。

  [](tools_gradle_intellij_plugin.md) 将为插件项目隐式按需访问这些资源。
* IntelliJ 平台各个模块的构件。
这些构件可以下载，或通过下方说明的 Gradle 构建脚本直接访问。

### 第三方依赖 {id="third-party-dependencies"}

IntelliJ 平台第三方依赖的构件托管在单独的 [intellij-dependencies](https://cache-redirector.jetbrains.com/intellij-dependencies) 仓库中。
当使用 IntelliJ 平台构件仓库中的个别模块时，应在 Maven POM 或 Gradle 构建脚本中添加对该仓库的链接。

> 构建脚本中对已弃用的 URL `https://jetbrains.bintray.com/intellij-third-party-dependencies` 的引用必须替换为 `https://cache-redirector.jetbrains.com/intellij-dependencies`。
>
{style="warning"}

## 使用 IntelliJ 平台模块构件 {id="using-intellij-platform-module-artifacts"}

通过在项目 Gradle 构建脚本中添加信息来使用 IntelliJ 平台模块构件。
关于 [Gradle 支持](https://www.jetbrains.com/help/idea/gradle.html) 的更多信息，请参阅 IntelliJ IDEA 帮助文档。

为模块设置依赖需要两种信息：
1. 指定构件对应的仓库 URL。
2. 指定构件的 [Maven 坐标](https://maven.apache.org/pom.html#Maven_Coordinates)。

### 指定仓库 URL {id="specify-the-repository-url"}

所需构件的 URL 需要添加到 Maven 或 Gradle 脚本中：
* 对于发布版本，使用：

  `https://www.jetbrains.com/intellij-repository/releases`
* 对于 EAP 快照版本，使用：

  `https://www.jetbrains.com/intellij-repository/snapshots`
* 对于 IntelliJ 平台中单个模块的依赖，也使用：

  `https://cache-redirector.jetbrains.com/intellij-dependencies`

### 指定构件的 Maven 坐标 {id="specify-the-maven-coordinates-for-the-artifact"}

使用 Maven 坐标描述所需的 IntelliJ 平台模块构件：_groupId_、_artifactId_ 和 _version_。
Maven 坐标基于模块的名称。

模块的 _groupId_ 是前缀 `com.jetbrains.` 与模块名称前两部分的组合。
例如，模块 `intellij.xml` 将具有 groupId `com.jetbrains.intellij.xml`。

_artifactId_ 是模块名称中由 "-" 分隔的第 _n_ 部分。
例如，模块 `intellij.xml` 将具有 artifactId `xml`。
存在一些特殊情况用于 artifactId 名称。
如果模块名称的第二部分是常见的组名，如 `platform`、`vcs` 或 `cloud`，则模块名称的第二部分被省略，artifactId 变为模块名称中第第三到第 _n_ 部分，由 "-" 分隔。
以 `camelCase` 格式表达的模块名称部分被分割，并在 artifactId 中作为（全部小写）`camel-case` 使用。

下表展示了一些模块名称及其对应的 groupId 和 artifactId。

| 模块名称                     | groupId                         | artifactId              |
|---------------------------------|---------------------------------|-------------------------|
| intellij.java.compiler.antTasks | com.jetbrains.intellij.java     | java-compiler-ant-tasks |
| intellij.java.debugger          | com.jetbrains.intellij.java     | java-debugger           |
| intellij.platform.util          | com.jetbrains.intellij.platform | util                    |
| intellij.platform.vcs.log       | com.jetbrains.intellij.platform | vcs-log                 |
| intellij.spring                 | com.jetbrains.intellij.spring   | spring                  |
| intellij.xml.impl               | com.jetbrains.intellij.xml      | xml-impl                |

构件 _version_ 可以通过多种方式指定，因为每个构件 [在仓库 URL 中](#specify-the-repository-url) 都有多个版本可用：
* 请将发布构建版本指定为 _MAJOR\[.MINOR]\[.FIX]_。
  例如 `14`，或 `14.1`，或 `14.1.1`
* 快照版本的指定方式为：
  * 最新分支构建的快照版本指定为 _BRANCH-EAP-SNAPSHOT_。
    例如 `193-EAP-SNAPSHOT`。
    每个产品每个分支仅有一个此类构建。
  * 下一个 EAP/发布构建可能来源于的分支的快照版本指定为 _BRANCH.BUILD-EAP-CANDIDATE-SNAPSHOT_。
    例如 `193.4386-EAP-CANDIDATE-SNAPSHOT`。
    此类构建有多个，每个产品每个分支的每次构建都有一个。
  * 产品的最新快照版本始终指定为 _LATEST-EAP-SNAPSHOT_。
    每个产品只有一种此类构建，且始终与产品最新分支的 _BRANCH-EAP-SNAPSHOT_ 相同。
  * 分支的快照指定为 _BRANCH.BUILD.FIX-EAP-SNAPSHOT_。
    例如 `193.4386.10-EAP-SNAPSHOT`。
    每个产品每个分支都有许多此类构建。

### 示例构件规范 {id="example-artifact-specification"}

例如，指定 `jps-model-serialization` 模块：
* _groupId_ = `com.jetbrains.intellij.platform`
* _artifactId_ = `jps-model-serialization`
* _classifier_ = `""`
* _packaging_ = `jar`

## IntelliJ 平台单个模块的 Gradle 示例 {id="gradle-example-for-an-individual-module-from-the-intellij-platform"}

本节展示在 Gradle 构建脚本中添加 IntelliJ 平台仓库和模块的示例。
示例说明了声明 `jps-model-serialization` 模块构件的构件 URL、Maven 坐标和版本。
示例包含两个部分：仓库和依赖部分。

### 仓库部分 {id="repositories-section"}

该代码片段选择了具有第一个 URL 的发布仓库，以及具有第二个 URL 的 IntelliJ 平台依赖项仓库。
需要第二个 URL，因为此示例选择了单独的模块。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
  maven("https://www.jetbrains.com/intellij-repository/releases")
  maven("https://cache-redirector.jetbrains.com/intellij-dependencies")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
  maven { url "https://www.jetbrains.com/intellij-repository/releases" }
  maven { url "https://cache-redirector.jetbrains.com/intellij-dependencies" }
}
```

</tab>
</tabs>

### 依赖部分 {id="dependencies-section"}

该代码片段指定了所需模块的构件。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
  implementation("com.jetbrains.intellij.platform:jps-model-serialization:182.2949.4")
  implementation("com.jetbrains.intellij.platform:jps-model-impl:182.2949.4")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
  implementation "com.jetbrains.intellij.platform:jps-model-serialization:182.2949.4"
  implementation "com.jetbrains.intellij.platform:jps-model-impl:182.2949.4"
}
```

</tab>
</tabs>

注意：
* 构件版本（`182.2949.4`）在两个语句中必须一致。
* 在本示例中 `jps-model-serialization` 声明了 API，`jps-model-impl` 提供了实现，因此两者都是必需的依赖项。
