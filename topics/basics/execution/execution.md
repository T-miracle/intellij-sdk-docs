<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 执行

<link-summary>运行配置的执行生命周期及用于执行进程的 API 说明。</link-summary>

IntelliJ 平台执行 API 允许 [运行外部进程](https://www.jetbrains.com/help/idea/running-applications.html) 在 IDE 内部运行，例如应用程序、测试、服务器或脚本。
这些进程可以从 [编辑器](editors.md)、[项目视图](project_view.md)、运行工具栏或自定义 [操作](action_system.md) 中启动。
执行的进程可以被停止、重新启动，其输出和日志可在运行控制台中查看。
可以从 UI 中管理并持久化 [运行配置](https://www.jetbrains.com/help/idea/run-debug-configuration.html)。

## 架构概览 {id="architecture-overview"}

关键执行 API 类被划分为两个组：
* [配置](#configuration-classes)
* [执行](#execution-classes)

以下图表展示了关键类之间的关系：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

package Configuration <<Rectangle>> {
interface RunProfile
interface RunConfiguration
interface RunProfileState
}

package Execution <<Rectangle>> {
abstract class Executor
interface ProgramRunner
class ExecutionEnvironment
class RunContentBuilder
abstract class ExecutionResult
interface ExecutionConsole
abstract class ProcessHandler
}

RunProfile <|.. RunConfiguration
RunProfile --> RunProfileState: creates

RunProfileState --> ExecutionResult: prepares

ExecutionResult o-- "1" ExecutionConsole
ExecutionResult o-- "1" ProcessHandler

ProgramRunner --> RunProfile: executes
ProgramRunner --> Executor
ProgramRunner --> ExecutionEnvironment
ProgramRunner -r-> RunContentBuilder

@enduml
```

### 配置类 {id="configuration-classes"}

[`RunProfile`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunProfile.java) 是可执行项的基础接口（例如，通过 `main()` 方法启动的应用程序、测试或测试套件，或连接到特定主机的远程调试会话）。
它负责构建将被运行的过程，并创建一个 `RunProfileState`。

[`RunProfileState`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunProfileState.java) 包含关于即将启动进程的信息，例如命令行、当前工作目录和环境变量。
`RunProfileState` 的存在使得扩展和其他组件能够修改运行配置并更改执行参数，以便在进程实际执行前进行调整。
请参阅 [标准运行配置状态类](#run-profile-state)。

[`RunConfiguration`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfiguration.java) 是一种特定类型的运行配置，用户可以从 UI 中管理并持久化保存。
请参阅 [运行配置](run_configurations.md) 部分以获取更多细节。

### 执行类 {id="execution-classes"}

[`Executor`](%gh-ic%/platform/execution/src/com/intellij/execution/Executor.java) 描述了执行运行配置的一种具体方式。
IntelliJ 平台提供的三个默认执行器为：
* [`DefaultRunExecutor`](%gh-ic%/platform/execution/src/com/intellij/execution/executors/DefaultRunExecutor.java) _(运行)_
* [`DefaultDebugExecutor`](%gh-ic%/platform/xdebugger-api/src/com/intellij/execution/executors/DefaultDebugExecutor.java) _(调试)_
* [`CoverageExecutor`](%gh-ic%/plugins/coverage-common/src/com/intellij/coverage/CoverageExecutor.java) _(带覆盖率运行)_

自定义实现很少需要（在实现性能分析器集成时，可能需要，例如）。
执行器实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.executor"/></include> 中。

[`ProgramRunner`](%gh-ic%/platform/execution/src/com/intellij/execution/runners/ProgramRunner.java) 负责以特定 `Executor` 对 `RunProfile` 进行 [执行流程](#execution-workflow)。
`ProgramRunner` 实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.programRunner"/></include> 中。

[`ExecutionEnvironment`](%gh-ic%/platform/execution/src/com/intellij/execution/runners/ExecutionEnvironment.java) 对象聚合了执行进程所需的所有对象和设置。
由 `ProgramRunner.execute()` 方法使用。

[`RunContentBuilder`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/runners/RunContentBuilder.java) 负责构建 <control>Run</control> 或 <control>Debug</control> 工具窗口的内容。
内容由 `ProgramRunner` 执行进程时构建。

[`ExecutionResult`](%gh-ic%/platform/execution/src/com/intellij/execution/ExecutionResult.java) 在执行前由 `RunProfileState` 准备，包含 `ExecutionConsole` 和 `ProcessHandler`。

[`ExecutionConsole`](%gh-ic%/platform/consoleView/src/com/intellij/execution/ui/ExecutionConsole.java) 是显示进程执行结果的组件。
它可以是一个控制台、测试结果视图，或其他类似的组件。

[`ProcessHandler`](%gh-ic%/platform/util/src/com/intellij/execution/process/ProcessHandler.java) 是附加到执行进程上的一个对象，用于控制和访问进程的信息。
请参阅 [标准进程处理器类](#process-handler)。

## 执行流程 {id="execution-workflow"}

一个标准的进程执行包含以下步骤：

1. 根据执行上下文：
    1. 对于由用户从 UI 启动的执行：用户选择一个 `RunConfiguration`（例如通过从运行配置下拉框中选择一项）和一个 `Executor`（例如通过点击 <control>Run</control> 工具栏按钮）。
    2. 对于程序化执行：创建一个 `RunProfile` 实例，并提供一个 `Executor`。
       可以通过 `ExecutorRegistry.getInstance().getExecutorById()` 访问特定的运行执行器。

    {style="alpha-lower"}
2. 选择将执行该进程的 `ProgramRunner`。
   从 `ProgramRunner.canRun(executorId, runProfile)` 中返回 true 的第一个 `ProgramRunner` 将从所有已注册的程序运行器中被选中。
3. 创建 `ExecutionEnvironment`。
   它聚合了运行该过程所需的所有信息，以及所选的 `ProgramRunner`、`Executor` 和 `RunProfile`。
4. 调用 `ProgramRunner.execute(executionEnvironment)`，并实际执行该过程。

`ProgramRunner.execute()` 的标准实现通过以下步骤来执行该过程：

1. 调用 `RunProfile.getState()` 方法以创建一个 `RunProfileState` 对象，该对象描述即将启动的过程。
   此阶段初始化启动过程所需的命令行参数、环境变量及其他信息。
2. 调用 `RunProfileState.execute(executor, programRunner)`。
   它启动该过程，将其输入和输出流连接到一个 `ProcessHandler` 对象，创建一个控制台以显示过程输出，并返回一个 `ExecutionResult` 对象，该对象聚合了 `ExecutionConsole` 和 `ProcessHandler`。
3. 创建并调用 `RunContentBuilder` 对象，以在 <control>Run</control> 或 <control>Debug</control> 工具窗口的标签页中显示执行控制台。

**示例：**
[`RunAnythingCommandProvider.runCommand()`](%gh-ic%/platform/execution-impl/src/com/intellij/ide/actions/runAnything/activity/RunAnythingCommandProvider.java)，它会程序化地执行用户在 <control>Run Anything</control> 弹出窗口中输入的命令

## 标准基础类 {id="standard-base-classes"}

### 运行配置状态 {id="run-profile-state"}

作为 `RunProfileState` 实现所使用的标准基础类是 [`CommandLineState`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/CommandLineState.java)。
它包含将运行进程和控制台组合成 `ExecutionResult` 的逻辑，但并不了解进程实际启动的方式。
为了启动进程，建议使用 [`GeneralCommandLine`](%gh-ic%/platform/platform-util-io/src/com/intellij/execution/configurations/GeneralCommandLine.java)，它负责设置命令行参数并执行进程。

另一种选择是，如果进程是基于 JVM 的，可扩展 [`JavaCommandLineState`](%gh-ic%/java/execution/impl/src/com/intellij/execution/configurations/JavaCommandLineState.java)。
它处理 JVM 命令行参数，并能处理诸如计算 JVM 类路径等细节。
注意，使用此类需要在 [](idea.md#java-plugin) 上配置 [依赖](plugin_dependencies.md)。

### 进程处理器 {id="process-handler"}

监控进程执行并捕获其输出的标准类是 [`OSProcessHandler`](%gh-ic%/platform/platform-util-io/src/com/intellij/execution/process/OSProcessHandler.java)。
一旦从 `GeneralCommandLine` 或 `Process` 对象创建了 `OSProcessHandler` 的实例，调用 `startNotify()` 方法以捕获其输出。
为了在控制台中显示进程的退出状态，将一个 [`ProcessTerminatedListener`](%gh-ic%/platform/ide-core/src/com/intellij/execution/process/ProcessTerminatedListener.java) 连接到 `OSProcessHandler`。

### 显示进程输出 {id="displaying-process-output"}

当使用 `CommandLineState` 处理进程执行时，会自动创建并附加一个控制台视图到进程的输出上。

或者，也可以通过以下步骤来处理：

1. [`TextConsoleBuilderFactory.createBuilder(project).getConsole()`](%gh-ic%/platform/consoleView/src/com/intellij/execution/filters/TextConsoleBuilderFactory.java) 创建一个 [`ConsoleView`](%gh-ic%/platform/consoleView/src/com/intellij/execution/ui/ConsoleView.java) 实例。
2. `ConsoleView.attachToProcess()` 将其附加到进程的输出上。

如果正在运行的进程使用 [ANSI 转义码用于着色其输出](https://en.wikipedia.org/wiki/ANSI_escape_code#Colors)，则使用 [`ColoredProcessHandler`](%gh-ic%/platform/platform-util-io/src/com/intellij/execution/process/ColoredProcessHandler.java) 在 IDE 控制台中显示颜色。

#### 控制台过滤器 {id="console-filters"}

控制台 [`Filter`](%gh-ic%/platform/consoleView/src/com/intellij/execution/filters/Filter.java) 可以将进程输出中的某些字符串转换为可点击的超链接。
若要为控制台附加过滤器，请使用 `CommandLineState.addConsoleFilters()` 或 [`TextConsoleBuilder.addFilter()`](%gh-ic%/platform/consoleView/src/com/intellij/execution/filters/TextConsoleBuilder.java)，如果控制台是手动创建的。
两个标准的过滤器实现是 [`RegexpFilter`](%gh-ic%/platform/consoleView/src/com/intellij/execution/filters/RegexpFilter.java) 和 [`UrlFilter`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/filters/UrlFilter.java)。

控制台过滤器也可以通过实现
[`ConsoleFilterProvider`](%gh-ic%/platform/consoleView/src/com/intellij/execution/filters/ConsoleFilterProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.consoleFilterProvider"/></include> 中注册提供。

## 监听执行事件 {id="listening-for-execution-events"}

实现 [`ExecutionListener`](%gh-ic%/platform/execution/src/com/intellij/execution/ExecutionListener.java) 并订阅 [`ExecutionManager.EXECUTION_TOPIC`](%gh-ic%/platform/execution/src/com/intellij/execution/ExecutionManager.kt)。
监听器允许监听进程执行生命周期的多个阶段。
