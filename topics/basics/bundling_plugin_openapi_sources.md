<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 随插件分发 API 源代码

<link-summary>为其他插件公开插件的 API 源。</link-summary>

如果插件对外提供 API，建议将 API 源代码打包到插件的 ZIP 分发包中。
这样，使用这些 API 的开发者就可以直接查看源代码。

如果第三方插件使用了 [](tools_intellij_platform_gradle_plugin.md) 或 [](tools_gradle_intellij_plugin.md)（1.7.0+），
并且添加了一个依赖关系到将源代码打包在 ZIP 分发包中的插件，那么这些源代码会自动附加到插件库中，并在开发者浏览 API 类时在 IDE 中可见。

## API 源码位置 {id="api-sources-location"}

API 源码 JAR 文件必须位于插件 ZIP 发布中的 <path>example-plugin.zip!/plugin/lib/src</path> 目录，例如：

```plantuml
@startuml

skinparam TitleFontName JetBrains Sans
skinparam TitleFontStyle plain
skinparam TitleFontSize 16
skinparam DefaultTextAlignment left

title
  example-plugin.zip // (Plugin distribution file) //
  |_ example-plugin
    |_ lib
      |_ example-plugin.jar // (Plugin) //
      |_ src
        |_ example-plugin-api-src.jar // (API sources JAR) //
end title
@enduml
```

插件分发的 ZIP 文件可以包含多个源码 JAR 文件，对于这些源码 JAR 的命名没有严格的规定。

## 定义插件 API {id="defining-plugin-api"}

通常，以下类被视为插件 API：

- [扩展点](plugin_extension_points.md) 及相关类
- [监听器](plugin_listeners.md) 及相关类
- [服务](plugin_services.md) 和提供对插件数据/行为访问的实用程序

请记住，API 应该是稳定的，并且很少发生更改，因为每次不兼容的更改都会破坏客户端插件。
还建议将插件代码组织成具有清晰责任的多个模块，例如：

- `example-plugin-api` - 包含 API 的模块
- `example-plugin-impl` - 包含插件特性代码的模块，这些代码不适用于客户端插件

定义 API 的一般规则是包括可能被客户端插件代码消耗的类。

当然，更复杂的插件可能需要更细粒度的结构。
请参阅 [Gradle IntelliJ Plugin - 使用示例](tools_gradle_intellij_plugin_examples.md)。

## 在 Gradle 构建脚本中捆绑 API 源码 {id="bundling-api-sources-in-gradle-build-script"}

在最简单的情况下，如果项目仅包含一个模块且插件 API 明确隔离在某个包中，例如`com.example.plugin.openapi`，包括源 JAR 可以通过在 Gradle 构建脚本的 `tasks` 部分添加以下片段来实现：

<tabs>
<tab title="Kotlin">

```kotlin
tasks {
  val createOpenApiSourceJar by registering(Jar::class) {
    // Java 源代码
    from(sourceSets.main.get().java) {
      include("**/com/example/plugin/openapi/**/*.java")
    }
    // Kotlin 来源
    from(kotlin.sourceSets.main.get().kotlin) {
      include("**/com/example/plugin/openapi/**/*.kt")
    }
    destinationDirectory.set(layout.buildDirectory.dir("libs"))
    archiveClassifier.set("src")
  }

  buildPlugin {
    dependsOn(createOpenApiSourceJar)
    from(createOpenApiSourceJar) { into("lib/src") }
  }
}
```

</tab>
<tab title="Groovy">

```groovy
task createOpenApiSourceJar(type: Jar) {
  // Java 源代码
  from(sourceSets.main.java) {
    include '**/com/example/plugin/openapi/**/*.java'
  }
  // Kotlin 源代码
  from(sourceSets.main.kotlin) {
    include '**/com/example/plugin/openapi/**/*.kt'
  }
  destinationDirectory = layout.buildDirectory.dir('libs')
  archiveClassifier = 'src'
}

buildPlugin {
  dependsOn(createOpenApiSourceJar)
  from(createOpenApiSourceJar) { into 'lib/src' }
}
```

</tab>
</tabs>


上述配置将创建一个包含 `com.example.plugin.openapi` 包中的 Java 和 Kotlin 源文件的源码 JAR 文件，并将其添加到最终的插件 ZIP 发布中，位置为所需的 <path>example-plugin.zip!/example-plugin/lib/src</path> 目录。

如果插件是一个 Gradle 项目且没有明确的开放 API 包隔离，建议重构插件项目为 Gradle 多项目变体，并创建一个专用的开放 API 子项目，该子项目包含所有需要包含在主插件 Gradle 项目生成的最终分发包中的 API 源文件。
