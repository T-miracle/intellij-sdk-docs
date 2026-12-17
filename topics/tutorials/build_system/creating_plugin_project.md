<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 创建 IntelliJ 平台插件项目

<web-summary>
使用 IDE Plugin 向导创建并运行基于 Gradle 的 IntelliJ 平台插件。
</web-summary>

<link-summary>创建和运行基于 Gradle 的 IntelliJ 平台插件项目。</link-summary>

推荐使用 IntelliJ IDEA 的 _IDE Plugin_ 向导创建插件。
[安装并启用](https://www.jetbrains.com/help/idea/managing-plugins.html) _Gradle_ 和 _Plugin DevKit_ 插件后，即可使用该向导。

也可以通过网页上的 [IDE 插件生成器](https://plugins.jetbrains.com/generator) 创建项目。

> 本页介绍 IntelliJ IDEA 2026.1 及更新版本中的向导。
> 旧版 IDE 中的 <control>IDE Plugin</control> 向导可能提供不同的选项。
> 如果无法使用最新版 IDE，可以使用[网页生成器](https://plugins.jetbrains.com/generator)创建项目，再在 IDE 中打开。
>
{style="note"}

<procedure title="创建 IDE 插件" id="create-ide-plugin">

选择 <ui-path>File | New | Project...</ui-path> 打开 <control>[New Project](https://www.jetbrains.com/help/idea/new-project-wizard.html)</control> 向导，然后执行以下步骤：

1. 从左侧列表中选择 <control>IDE Plugin</control>。
2. 指定项目名称 <control>Name</control> 和位置 <control>Location</control>。
3. 在项目类型 <control>Type</control> 中选择 <control>Plugin</control>。
4. 填写 <control>Group</control>，通常使用反向公司域名，例如 `com.example.mycompany`。<br/>
   向导使用它设置 Gradle 构建脚本中的 `project.group`、项目的基础包名，并生成插件 ID。
5. 填写 <control>Artifact</control>，即项目构建产物的默认名称，不含版本号。<br/>
   向导使用它设置 <path>settings.gradle.kts</path> 中的 `rootProject.name` 和插件名称，并生成插件 ID。
6. 选择符合所需 Java 版本的 <control>JDK</control>。<br/>
   向导会将它用作运行 Gradle 的默认 JRE 和编译插件源码的 JDK。
   当前生成的项目面向与 JDK 21 兼容的平台版本。
   > 如果计划支持更早的平台版本，请配置与[目标平台版本](build_number_ranges.md#platformVersions)兼容的 JDK。
   >
   {style="note"}
7. 选中 <control>Add sample code</control>，生成工具窗口示例代码。
8. 点击 <control>Next</control>。
9. 在 <control>Features</control> 中选择要包含的功能。<br/>
   > 新插件项目应支持[远程开发模式](split_mode_and_remote_development.md)。
   > 强烈建议选中 <control>Split Mode (Remote Dev)</control>。
   >
   {style="note"}
10. 点击 <control>Create</control> 生成项目。

</procedure>

生成的项目结构见 <path>README.md</path> 中的 _Project structure_ 一节。

## 运行插件 {id="running-the-plugin"}

> 如果创建项目时没有选中 <control>Add sample code</control>，请先添加示例代码。
> 例如，可以按照 [](creating_actions_tutorial.md) 教程添加一个菜单操作。
>
{style="note"}

<tabs>

<tab title="经典插件">

向导生成了 _Run IDE with Plugin_ [运行配置](https://www.jetbrains.com/help/idea/run-debug-configuration.html)。
可以通过 <ui-path>Run | Run...</ui-path> 执行它，也可以在 <control>Gradle</control> 工具窗口的 <control>Run Configurations</control> 节点下找到它。

要直接执行 Gradle 的 `runIde` 任务，请在 <control>Gradle</control> 工具窗口的 <control>Tasks</control> 节点下查找 <control>runIde</control>。
如果列表中没有此任务，请点击窗口顶部[工具栏](https://www.jetbrains.com/help/idea/jetgradle-tool-window.html#gradle_toolbar)上的 <control>Sync All Gradle Projects</control>。
然后双击任务运行插件。

</tab>

<tab title="分离模式（远程开发）插件">

通过 <ui-path>Run | Run...</ui-path> 执行向导生成的 _Run IDE with Plugin (Split Mode)_ [运行配置](https://www.jetbrains.com/help/idea/run-debug-configuration.html)。

也可以分别运行 _Run IDE with Plugin (Backend)_ 和 _Run IDE with Plugin (Frontend)_。

要直接执行 Gradle 任务，请在 <control>Gradle</control> 工具窗口的 <control>Tasks</control> 节点下查找 <control>runIdeBackend</control> 和 <control>runIdeFrontend</control>。
如果列表中没有这些任务，请点击窗口顶部[工具栏](https://www.jetbrains.com/help/idea/jetgradle-tool-window.html#gradle_toolbar)上的 <control>Sync All Gradle Projects</control>。
然后分别双击任务。

</tab>

</tabs>

如需在独立的 IDE 实例中调试插件，请参阅博客文章 [如何调试自己的 IntelliJ IDEA 实例](https://medium.com/agorapulse-stories/how-to-debug-your-own-intellij-idea-instance-7d7df185a48d)。

> 有关使用 Gradle 项目的更多信息，请观看[在 IntelliJ IDEA 中使用 Gradle](https://www.youtube.com/watch?v=6V6G3RyxEMk) 视频教程，或参阅 IntelliJ IDEA 帮助中的 [Gradle 任务](https://www.jetbrains.com/help/idea/work-with-gradle-tasks.html)。
>
