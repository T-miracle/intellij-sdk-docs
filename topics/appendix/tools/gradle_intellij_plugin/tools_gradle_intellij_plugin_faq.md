<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle IntelliJ Plugin (1.x) – 常见问题解答
<primary-label ref="Obsolete"/>

<link-summary>使用 Gradle IntelliJ Plugin (1.x) 的常见问题解答</link-summary>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

### 如何针对 2022.3 平台进行配置？ {id="how-to-target-20223-platform"}

<include from="snippets.topic" element-id="gradlePluginVersion"/>

### 如何修改 runIde 任务的 JVM 参数？ {id="how-to-modify-jvm-arguments-of-runide-task"}

[`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务是一个 [Java 执行](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.JavaExec.html) 任务，可依据文档进行修改。

在启动 IDE 时添加一些 JVM 参数，请将 [`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务配置如下：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    jvmArgs("-DmyProperty=value")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
runIde {
  jvmArgs "-DmyProperty=value"
}
```

</tab>
</tabs>

### 如何修改 runIde 任务的系统属性？ {id="how-to-modify-system-properties-of-runide-task"}

使用 [完全相同的任务文档](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.JavaExec.html)，配置 [`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    systemProperty("name", "value")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
runIde {
  systemProperty("name", "value")
}
```

</tab>
</tabs>

### 如何禁用动态插件的自动重新加载？ {id="how-to-disable-automatic-reload-of-dynamic-plugins"}

请参阅 [](ide_development_instance.md#enabling-auto-reload) 以了解重要注意事项。

将 [`runIde`](tools_gradle_intellij_plugin.md#tasks-runide) 任务配置如下：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runIde {
    autoReloadPlugins.set(false)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
runIde {
  autoReloadPlugins = false
}
```

</tab>
</tabs>

### 如何禁用可搜索选项的构建？ {id="how-to-disable-building-searchable-options"}

可搜索选项的构建可作为任务进行禁用：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  buildSearchableOptions {
    enabled = false
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
buildSearchableOptions.enabled = false
```

</tab>
</tabs>

由于禁用了可搜索选项，插件提供的 [设置](settings.md) 将不会在 <ui-path>Settings</ui-path> 对话框中被搜索。
建议对于不打算提供自定义设置的插件禁用该任务。

### 如何查看沙箱实例的日志文件？ {id="how-to-show-log-file-of-sandbox-instance"}

查看运行中 IDE 日志最便捷的方式是在 <control>Run</control> 工具窗口中添加一个标签页，显示 <path>idea.log</path> 文件的内容。
在 Gradle `runIde` 运行配置中，根据 [沙箱位置](ide_development_instance.md#the-development-instance-sandbox-directory) 的说明添加日志文件路径，参阅 [查看日志](https://www.jetbrains.com/help/idea/setting-log-options.html)。

### 如何在插件分发包中添加自定义文件？ {id="how-to-add-a-custom-file-inside-plugin-distribution"}

[`prepareSandbox`](tools_gradle_intellij_plugin.md#tasks-preparesandbox) 任务是一个 [`Sync`](https://docs.gradle.org/current/dsl/org.gradle.api.tasks.Sync.html) 任务，可以据此进行修改。
以下内容应该可以正常工作：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  prepareSandbox {
    from("yourFile") {
      into("${intellij.pluginName.get()}/lib/")
    }
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
prepareSandbox {
  from("yourFile") {
    into "${intellij.pluginName.get()}/lib/"
  }
}
```

</tab>
</tabs>

### 任务 `setupDependencies` 在根项目中未找到 {id="task-setupdependencies-not-found-in-root-project"}

[`setupDependencies`](tools_gradle_intellij_plugin.md#tasks-setupdependencies) 任务旨在在 Gradle 的 after-sync 阶段从 IntelliJ 仓库获取目标 IDE 依赖项，但仅在 IntelliJ IDEA 环境下运行——以确保 IntelliJ SDK 类被解析并提供代码补全功能。
为此，使用了 [`gradle-idea-ext-plugin`](https://github.com/JetBrains/gradle-idea-ext-plugin)，它会修改 IDEA 项目中的 <path>.idea/workspace.xml</path> 文件，在 `after_sync` 事件上激活 [`setupDependencies`](tools_gradle_intellij_plugin.md#tasks-setupdependencies) 任务。

不幸的是，即使在项目中禁用了 `org.jetbrains.intellij` 插件，该条目仍会保留——[`setupDependencies`](tools_gradle_intellij_plugin.md#tasks-setupdependencies) 任务无法被正确解析，从而引发以下异常：

```text
Task 'setupDependencies' not found in root project 'projectName'.
```

为修复此问题，需手动编辑 <path>.idea/workspace.xml</path> 文件，移除相关条目，然后切换到 <control>Gradle</control> 工具窗口，选择根菜单项上下文菜单中的 <ui-path>Tasks Activation</ui-path> 操作，并将其移除。

### 如何将我的插件 API 源码暴露给依赖插件？ {id="how-to-expose-my-plugin-api-sources-to-dependent-plugins"}

请参阅 [](bundling_plugin_openapi_sources.md) 部分以获取详细信息。

### 插件验证器的下载目录设置为 [...], 但也在 [...] 中发现了已下载的 IDE {id="the-plugin-verifier-download-directory-is-set-to-but-downloaded-ides-were-also-found-in"}

自 `1.10.0` 版本起，[`runPluginVerifier`](tools_gradle_intellij_plugin.md#tasks-runpluginverifier) 任务使用 `XDG_CACHE_HOME` 环境变量（参阅 [XDG 基础目录](https://wiki.archlinux.org/title/XDG_Base_Directory) 以获取更多详情）来解析下载 IDE 的默认目录——而非用户的主目录。
建议将已存在的 IDE 存储文件，例如移动到 <path>~/.pluginVerifier/ides/</path> 目录下的 <path>\$XDG_CACHE_HOME\$/pluginVerifier/ides</path>，以避免重复下载。

若希望保留下载归档文件在原位置，需显式指定路径给 [`runPluginVerifier.downloadDir`](tools_gradle_intellij_plugin.md#tasks-runpluginverifier-downloaddir) 属性：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  runPluginVerifier {
    downloadDir.set(System.getProperty("user.home") + "/.pluginVerifier/ides")
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
runPluginVerifier {
  downloadDir = System.getProperty("user.home") + "/.pluginVerifier/ides"
}
```

</tab>
</tabs>


### JaCoCo 报告覆盖率为 0% {id="jacoco-reports-0-coverage"}

当目标为 IntelliJ SDK `2022.1+` 时，Gradle IntelliJ Plugin 使用以下系统属性指定的 `PathClassLoader` 类加载器：

```text
-Djava.system.class.loader=com.intellij.util.lang.PathClassLoader
```

因此，JaCoCo——以及其他依赖于引导类加载器中可用类的外部工具——无法发现插件类。

此外，如果启用了代码插桩（参见 [`intellij.instrumentCode`](tools_gradle_intellij_plugin.md#intellij-extension-instrumentcode)），则必须切换到编译并插桩后的输出，而不是默认的编译类文件。

对 Gradle 配置文件的以下修改：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
  withType<Test> {
    configure<JacocoTaskExtension> {
      isIncludeNoLocationClasses = true
      excludes = listOf("jdk.internal.*")
    }
  }

  jacocoTestReport {
    classDirectories.setFrom(instrumentCode)
  }

  jacocoTestCoverageVerification {
    classDirectories.setFrom(instrumentCode)
  }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
test {
  jacoco {
    includeNoLocationClasses = true
    excludes = ["jdk.internal.*"]
  }
}

jacocoTestReport {
  classDirectories.setFrom(instrumentCode)
}

jacocoTestCoverageVerification {
  classDirectories.setFrom(instrumentCode)
}
```

</tab>
</tabs>


### 异常 `SSLPeerUnverifiedException: peer not authenticated` {id="exception-sslpeerunverifiedexception-peer-not-authenticated"}

在使用 Java `11.0.2` 构建插件时，由于在 Gradle IntelliJ Plugin 中解析依赖（或执行任何其他网络请求）存在 [JDK-8220723](https://bugs.openjdk.org/browse/JDK-8220723) 问题，导致以下异常：

```text
Exception in thread "main" javax.net.ssl.SSLPeerUnverifiedException: peer not authenticated
```

为解决此问题，请将 Java 版本升级至所选主版本的最新补丁版本。


### 如何在文件系统中添加插件依赖？ {id="how-to-add-a-dependency-on-a-plugin-available-in-the-file-system"}

可以在文件系统中添加插件依赖——例如，从 JetBrains Marketplace 手动下载的插件更新，或在另一个项目中单独构建的插件。

为了配置依赖关系，请将 `File` 实例添加到 [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) 属性中，并将其指向已提取的插件目录，该目录包含 <path>lib</path> 目录。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
intellij {
    plugins.set(listOf(file("/path/to/plugin/")))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
intellij {
    plugins = [file("/path/to/plugin/")]
}
```

</tab>
</tabs>

也可以引用另一个 Gradle 项目的沙箱目录——要实现这一点，请指向 <path>/projects/plugin-name/build/idea-sandbox/plugins/plugin-name/</path> 目录。


### Kotlin 编译器抛出 `Out of memory. Java heap space` 错误 {id="kotlin-compiler-throws-out-of-memory-java-heap-space-error"}

请升级到 Kotlin 1.9.0。
如果使用 Kotlin 1.8.20，请参阅 [](using_kotlin.md#incremental-compilation) 部分。

<include from="snippets.topic" element-id="missingContent"/>

