<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 外部构建 API 和插件
<primary-label ref="IntelliJIDEA"/>

<link-summary>使用外部构建 API。</link-summary>

> 为插件添加 JPS 支持需要 Java 插件存在才能正常工作。
> 请参阅 [插件依赖关系](plugin_dependencies.md) 了解如何设置插件所需的依赖关系。
>
{style="note"}

### 外部构建流程 {id="external-build-process-workflow"}

当用户调用涉及执行外部构建（Make、构建构件等）的操作时，将发生以下步骤：

* 在 IDE 进程中执行编译前任务。
* 一些依赖 PSI（例如 UI 设计器表单到源代码编译）的源码生成任务在 IDE 进程中执行。
* [`BuildTargetScopeProvider`](%gh-ic%/java/compiler/impl/src/com/intellij/compiler/impl/BuildTargetScopeProvider.java) 扩展点被调用以计算外部构建的作用域（基于目标模块和已知变更的构建目标集合）。
* 启动外部构建过程（或复用现有的构建进程后台进程）。
* 外部构建过程加载项目模型（<path>.idea</path>、<path>.iml</path> 文件等），由一个 [`JpsModel`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/JpsModel.java) 实例表示。
* 基于每个构建目标的依赖关系，计算出完整的构建目标树。
* 对于每个目标，计算出能够构建该目标的构建器集合。
* 对于每个目标和每个构建器，调用 `build()` 方法。
  如果在设置中启用了“并行编译独立模块”选项，此操作可以并行执行。
  对于模块级构建器，同一目标的构建器调用顺序由其类别决定；对于其他构建器，顺序未定义。
* 用于记录编译状态的缓存会被保存。
* 通过 [`CompileContext`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/incremental/CompileContext.java) API 报告的编译消息会被传输到 IDE 进程并在 UI 中显示（在 *Messages* 视图中）。
* 编译后任务在 IDE 进程中执行。

### 增量构建 {id="incremental-build"}

为了支持增量构建，构建过程使用多个缓存，并在构建调用之间持久化保存。
即使编译器不支持增量构建，仍需报告正确信息，以确保增量构建对其他编译器正常工作。

* [`SourceToOutputMapping`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/builders/storage/SourceToOutputMapping.java) 是源文件与输出文件之间的多对多关系（“哪些源文件用于生成指定的输出文件”）。
  它由对 `BuildOutputConsumer.registerOutputFile()` 和 `ModuleLevelBuilder.OutputConsumer.registerOutputFile()` 的调用填充。

IDE 监控项目内容的变化，并使用这些缓存中的信息来生成每次编译时的脏文件和已删除文件集合。
（脏文件需要重新编译，已删除文件需要删除其输出）。
构建器也可以报告额外的文件为脏文件（例如 如果某个方法被删除，构建器可以报告使用该方法的类为脏文件）。
模块级构建器可以将某些文件添加到脏文件作用域中；如果发生这种情况，并且构建器从其 `build()` 方法返回 `ADDITIONAL_PASS_REQUIRED`，则将为同一模块块启动新一轮的构建器执行，使用新的脏文件作用域。

构建器也可能希望其自定义缓存存储额外信息，以支持目标的增量编译（例如模块内 Java 文件之间的依赖关系）。
为了存储这些数据，可以将任意文件存入由 `BuildDataManager.getDataPaths().getTargetDataRoot()` 返回的目录中，或者使用更高层次的 API：`BuildDataManager.getStorage()`

为了在多个目标之间传递自定义数据，使用 `CompileContext.getUserData()` 和 `CompileContext.putUserData()`。

### 外部构建器中的服务与扩展 {id="services-and-extensions-in-external-builder"}

外部构建器进程使用标准的 Java [服务](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/util/ServiceLoader.html) 机制来支持插件。
存在多个服务接口（例如 [`BuilderService`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/incremental/BuilderService.java)），插件可以实现这些接口以扩展构建功能。
服务的实现需要通过创建包含实现类全限定名的 <path>META-INF/services/\$service-interface-fqn\$</path> 文件来注册。
E.g. `BuilderService` 的实现注册在 <path>META-INF/services/org.jetbrains.jps.incremental.BuilderService</path> 文件中。
这些文件没有扩展名，因此在 IDE 设置中将相应的模式映射到文本文件。

### 为外部构建器注册插件 {id="registering-a-plugin-for-external-builder"}

外部构建器插件的源代码应放在一个独立的模块中。
通常，此类模块的名称为'...-jps-plugin'，其源代码放置在主插件目录中的 <path>jps-plugin</path> 目录下。
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.compileServer.plugin"/></include> 将插件添加到外部构建过程的类路径中，插件 JAR 文件应命名为 <path>\$JPS_module_name\$.jar</path>。
<ui-path>Build | Prepare Plugin Module for Deployment</ui-path> 操作将自动将'jps-plugin'部分打包到一个独立的 JAR 文件中。

### 调试外部构建器插件 {id="debugging-a-plugin-for-external-builder"}

**如果测试 IDE 版本为 IntelliJ IDEA16.0 或更高版本**

在测试 IDE 中启用“Debug Build Process”切换操作（可通过‘Find Action’访问）。
之后，每次编译运行时，构建过程都会在某个（随机的）端口上等待调试器连接，并在状态栏中显示该端口号。
在 IDE 的工作副本中，应创建一个“Remote”运行配置并指向该端口。
当频繁调试外部构建器时，复用已创建的“Remote”运行配置会更加方便。
在这种情况下，通过向插件运行配置中添加以下 VM 选项来固定端口号：

```text
-Dcompiler.process.debug.port=<port-number>
```

**如果测试 IDE 版本为 IntelliJ IDEA 15.0 或更早版本**

使用以下 VM 选项启动包含插件的 IDE：

```text
-Dcompiler.process.debug.port=<port-number>
```

之后，每当在测试 IDE 中运行编译时，构建过程都会在该端口上等待调试器连接，然后继续执行。
在 IDE 的工作副本中，应创建一个“Remote”运行配置并指向该端口。
指定端口 "-1" 将禁用调试模式。

### 外部构建过程的性能分析 {id="profiling-external-build-process"}

构建过程内置了自有的 CPU 性能分析能力。

<procedure title="为构建过程启用 CPU 分析">

1. _2023.2+_ 安装 [YourKit 性能测试插件用于 IDE 性能测试](https://plugins.jetbrains.com/plugin/20892-yourkit-profiler-for-ide-performance-testing) 插件
2. 将 <path>\$IDE_HOME\$/lib/yjp-controller-api-redist.jar</path> 和 <path>\$IDE_HOME\$/bin/yjpagent.*</path> 文件复制到 <path>\$IDE_SYSTEM_DIR\$/compile-server</path>
3. 在 <ui-path>Settings | Build, Execution, Deployment | Compiler | Java Compiler</ui-path> 中将 `-Dprofiling.mode=true` 添加到 <control>Additional command line parameters</control>
4. 确保 <control>Build project automatically</control> 在 <ui-path>Settings | Build, Execution, Deployment | Compiler</ui-path> 中已禁用

</procedure>

之后，每次构建过程运行都会生成一个存储在 <path>\$USER_HOME\$/Snapshots</path> 目录中的 CPU 快照。
快照的命名格式为 <path>ExternalBuild\-\$DATE\$.snapshot</path>。

指定 `-Dprofiling.mode=false` 将关闭性能分析。
请在构建应比实际运行快得多的情况下捕获若干快照。

请在问题跟踪器中创建一个 issue，并将其生成的 <path>*.snapshot</path> 文件附加到 issue 中，或将其上传为 [如此处所述](https://intellij-support.jetbrains.com/hc/en-us/articles/206869619) 并在 issue 中提供链接。
请同时提供用于构建过程的内存及其他 JVM 设置详情。

### 访问外部构建过程的日志 {id="accessing-external-build-process-logs"}

日志文件位于以下目录下：

```text
<ide-system-directory>/log/build-log
```

那里，可以找到 <path>build-log.log</path> 和 <path>build-log.properties</path> 两个文件。
<path>build-log.properties</path> 是 log4j 配置文件，其中可以调整日志级别和期望的日志类别。
该文件包含所有构建会话的日志信息，包括自动构建产生的日志。

在 IntelliJ 平台版本 14.1 之前，log4j 配置存储在 <path>build-log.xml</path> 中。

### 从外部构建访问项目模型和配置 {id="accessing-project-model-and-configuration-from-external-build"}

外部构建过程中项目的模型由 JPS（*JetBrains 项目系统*）提供。
项目由 [`JpsProject`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/JpsProject.java) 表示，模块由 [`JpsModule`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/JpsProject.java) 表示，依此类推。
假设编译器依赖于尚未添加到模型中的内容（如 例如 中的某些 facet 设置）。
在这种情况下，扩展 JPS 模型（以 `JpsOsmorcModuleExtension` 为参考实现），并提供 [`JpsModelSerializerExtension`](%gh-ic%/jps/model-serialization/src/org/jetbrains/jps/model/serialization/JpsModelSerializerExtension.java) 的实现以从项目文件加载配置。

#### 实现构建器 {id="implementing-builder"}

如果编译器不参与现有 [`BuildTarget`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/builders/BuildTarget.java) 的编译过程，请创建 `BuildTarget` 和 `BuildTargetType` 的新实现。
同时，在 IDE 侧注册 [`BuildTargetScopeProvider`](%gh-ic%/java/compiler/impl/src/com/intellij/compiler/impl/BuildTargetScopeProvider.java) 扩展点，以将必要的目标添加到构建作用域中。
构建器实现应继承 [`TargetBuilder`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/incremental/TargetBuilder.java) 或 [`ModuleLevelBuilder`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/incremental/ModuleLevelBuilder.java)，并通过 [`BuilderService`](%gh-ic%/jps/jps-builders/src/org/jetbrains/jps/incremental/BuilderService.java) 扩展点创建。
