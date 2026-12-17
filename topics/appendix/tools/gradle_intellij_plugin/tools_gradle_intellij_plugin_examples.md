<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle IntelliJ Plugin (1.x) – 使用示例
<primary-label ref="Obsolete"/>

<link-summary>使用 Gradle IntelliJ Plugin (1.x) 的插件示例。</link-summary>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

JetBrains Marketplace 平台提供了 [IntelliJ 平台资源管理器](https://jb.gg/ipe)——一个用于浏览现有开源 IntelliJ 平台插件中扩展点的搜索工具。

其功能之一是能够按使用 [Gradle](https://jb.gg/ipe?buildSystem=gradle) 或 [Gradle KTS](https://jb.gg/ipe?buildSystem=gradle_kts) 构建脚本的插件进行过滤。

有关该插件的使用示例，参阅以下项目：

- [Erlang 插件](https://github.com/ignatov/intellij-erlang) 和其 [TeamCity 构建配置](https://teamcity.jetbrains.com/project.html?projectId=IntellijIdeaPlugins_Erlang&tab=projectOverview)
- [Perl5 插件](https://github.com/hurricup/Perl5-IDEA)
- [Bamboo Soy 插件](https://github.com/google/bamboo-soy) 和其 [Travis 配置文件](https://github.com/google/bamboo-soy/blob/master/.travis.yml)
- [AceJump 插件](https://github.com/johnlindquist/AceJump)
- [EmberJS 插件](https://github.com/Turbo87/intellij-emberjs)
- [Robot 插件](https://github.com/AmailP/robot-plugin)
- [SQLDelight Android Studio 插件](https://github.com/square/sqldelight/tree/master/sqldelight-idea-plugin)
- [idear 插件](https://github.com/breandan/idear)
- [SonarLint 插件](https://github.com/SonarSource/sonar-intellij)
- [IdeaVim 插件](https://github.com/JetBrains/ideavim) 和其 [TeamCity 构建配置](https://teamcity.jetbrains.com/project.html?projectId=IdeaVim&guest=1)
- [Adb Idea](https://github.com/pbreault/adb-idea) 配置为构建和运行于 Android Studio 的稳定版、Beta 版或预览版（Canary）
- [Gerrit](https://github.com/uwolfer/gerrit-intellij-plugin) 使用 Travis CI 的自动发布机制，将版本标签创建后发布到 GitHub 和 JetBrains 插件仓库
- [.ignore](https://github.com/JetBrains/idea-gitignore)
- [Minecraft Development](https://github.com/minecraft-dev/MinecraftDev)
    - 混合使用 Java、Kotlin 和 Groovy 代码
    - 使用 [Grammar-Kit]
    - 使用一个未随 IntelliJ IDEA 内置的 Kotlin 版本
- [Unity 3D 插件](https://github.com/JetBrains/resharper-unity) 用于 JetBrains Rider
- [AEM Tools 插件](https://github.com/aemtools/aemtools) 用于 Adobe Experience Manager 集成
    - 完全使用 Kotlin 编写
    - 使用模板语言
- [F# 插件](https://github.com/JetBrains/resharper-fsharp/tree/net222/rider-fsharp) 用于 JetBrains Rider
- [Rainbow Brackets](https://github.com/izhangzhihao/intellij-rainbow-brackets)
    - 完全使用 Kotlin 编写
    - 使用其他 IntelliJ IDEA 插件作为测试依赖
    - Circle CI 配置文件及 Travis CI 配置文件
    - 自动提交匿名反馈作为 GitHub 问题
- [Requirements](https://github.com/meanmail-dev/requirements)
    - 完全使用 Kotlin 编写
    - 使用其他 IntelliJ IDEA 插件作为测试依赖
    - 使用 [Grammar-Kit]
    - 使用一个未随 IntelliJ IDEA 内置的 Kotlin 版本
- [EduTools](https://github.com/JetBrains/educational-plugin)
    - 混合使用 Java 和 Kotlin 代码

[Grammar-Kit]: https://github.com/JetBrains/Grammar-Kit
