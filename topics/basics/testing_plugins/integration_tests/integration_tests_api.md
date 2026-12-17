<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 集成测试：API 交互

<primary-label ref="2024.2"/>

<link-summary>介绍如何在集成测试中与 API 交互。</link-summary>

> 本页面是 [](integration_tests.md) 教程的一部分。

关于介绍和依赖项设置，请参阅 [](integration_tests_intro.md)。

## Java 管理扩展 {id="java-management-extension"}

IDE 和测试在不同的进程中运行，这意味着需要一种它们之间的通信方式。

Driver 框架使用 [Java 管理扩展](https://en.wikipedia.org/wiki/Java_Management_Extensions)（Java Management Extensions，简称 JMX）。
JMX 支持多种连接器来管理 JVM 的状态。
Driver 框架使用标准的 Java 远程方法调用（RMI）协议。
该协议允许测试在运行 IDE 的 JVM 中访问对象并调用方法。

RMI 协议的架构如下：

```plantuml
@startuml
box "Test Process" #F0F0F0
    participant "Test (Client)" as Test
end box

box "IDE Process" #F0F0F0
    participant "IDE (Server)" as IDE
    participant "RMI registry" as Registry
end box

Test ->> Registry: 1. Look up remote object
Registry -->> Test: 2. Return stub reference

note over Test
    Stub is obtained
    for remote reference
end note

activate Test
Test ->> IDE: 3. Remote method call via stub
IDE ->> IDE: 4. Process request and invoke actual method
IDE -->> Test: 5. Return serialized result
deactivate Test

note over Test,IDE
    Each remote call involves:
    - Serialization of parameters
    - Network transfer
    - Deserialization
    - Method invocation
    - Serialization of result
end note
@enduml
```

当测试需要在远程对象上调用方法时：

1. 测试在 RMI 注册表（IDE）中查找远程对象。
2. IDE 返回一个指向存根（stub）的引用，该存根实现了与远程对象相同的接口。
3. 当客户端在存根上调用方法时：
    1. 存根序列化方法调用，包括任何参数。
    2. 它将序列化数据通过网络发送到远程服务器。
    3. IDE 内部的 RMI 运行时反序列化请求，并在实际远程对象上调用相应的方法。
    4. 方法执行完毕，结果被序列化并通过存根发送回客户端。
    5. 该存根将响应反序列化并将其结果返回给调用者。

因此，存根使远程调用看起来像本地方法调用，而调用者无需关心底层网络通信、数据转换或请求处理。

## 创建存根 {id="creating-stubs"}

为了实际演示其工作方式，将以下代码添加到插件中：

```kotlin
package com.example.demo

import com.intellij.openapi.components.Service

object PluginStorage {
  @JvmStatic
  fun getPluginStorage() = Storage(
    "static method", listOf("static1", "static2")
  )
}

@Service
class PluginService {
  fun someMethod(): Unit = Unit
  fun getAnswer(): Int = 42
}

@Service(Service.Level.PROJECT)
class PluginProjectService {
  fun getStrings(): Array<String> = arrayOf("foo", "bar")
}

data class Storage(val key: String, val attributes: List<String>)
```

该文件包含一个类及其静态方法 `getPluginStorage`，以及两个 [轻量级服务](plugin_services.md#light-services)——一个应用级 `PluginService` 和一个项目级 `PluginProjectService`。

测试需要调用这些类的方法并验证其返回值。
为此，必须创建以下存根：

```kotlin
import com.intellij.driver.client.Remote

@Remote("com.example.demo.PluginStorage", plugin = "com.example.demo")
interface PluginStorage {
  fun getPluginStorage(): Storage
}

@Remote("com.example.demo.PluginService", plugin = "com.example.demo")
interface PluginService {
  fun getAnswer(): Int
}

@Remote("com.example.demo.PluginProjectService", plugin = "com.example.demo")
interface PluginProjectService {
  fun getStrings(): Array<String>
}

@Remote("com.example.demo.Storage", plugin = "com.example.demo")
interface Storage {
  fun getAttributes(): List<String>
  fun getKey(): String
}
```

如上所示，存根是为类定义的接口，其中包含在测试中将被使用的那些方法。
对于测试中未使用的类方法，不应创建存根。

第一个参数是使用 [`Remote`](%gh-ic%/platform/remote-driver/client/src/com/intellij/driver/client/Remote.kt) 注解对应的类的完整限定名。
使用字符串可以避免生产代码和测试代码之间引入依赖。

`plugin` 参数指定了插件的 ID，其中类的位置。
由于基于 IntelliJ 的 IDE 为每个插件使用独立的 [类加载器](plugin_class_loaders.md)，因此该参数是必需的，IDE 侧调用方法的代码（Invoker）需要知道在何处查找这些类。

`@Remote` 注解在 IntelliJ IDEA 中有内置支持：

![](remote-support.png){width="717"}

重命名和移动目标类的重构操作会相应更新该注解。
可以使用编辑器边栏图标导航到存根对应的目标类。

## 从测试中调用 IDE 方法 {id="calling-ide-methods-from-tests"}

完整的 API 测试：

```kotlin
@Test
fun testStubs() {
  Starter.newContext(
    "testExample",
    TestCase(
      IdeInfo.IdeaUltimate,
      GitHubProject.fromGithub(
        branchName = "master",
        repoRelativeUrl = "JetBrains/ij-perf-report-aggregator"
      )
    ).withVersion(checkNotNull(System.getProperty("ide.test.version")))
  )
    .apply {
      val pathToPlugin = checkNotNull(System.getProperty("path.to.build.plugin"))
      PluginConfigurator(this).installPluginFromPath(Path.of(pathToPlugin))
    }.runIdeWithDriver().useDriverAndCloseIde {
      val storage = utility<PluginStorage>().getPluginStorage()
      val key = storage.getKey()
      val attributes = storage.getAttributes()
      Assertions.assertEquals("static method", key)
      Assertions.assertEquals(listOf("static1", "static2"), attributes)
      val answer = service<PluginService>().getAnswer()
      Assertions.assertEquals(42, answer)
      waitForProjectOpen()
      val project = singleProject()
      val strings = service<PluginProjectService>(project).getStrings()
      Assertions.assertArrayEquals(arrayOf("foo", "bar"), strings)
    }
}
```

内置的 `testUi` 任务将 `path.to.build.plugin` 设置为由 `buildPlugin` 生成的分发归档文件。
`installPluginFromPath(Path)` 解压该归档文件；仅在已解压的插件目录时使用 `installPluginFromDir(Path)`。

有两个 [`Driver`](%gh-ic%/platform/remote-driver/client/src/com/intellij/driver/client/Driver.kt) 扩展方法可用于调用方法：`service()` 和 `utility()`。
第一个会返回一个服务实例，第二个会返回任意类的实例。

项目级服务需要一个 `Project` 代理。
要获取它，请使用 `singleProject` 方法，其实现方式与上述示例相同：

```kotlin
service<ProjectManager>().getOpenProjects().singleOrNull()
```

> 服务和工具代理可以在每次调用时获取，客户端无需缓存它们。
>
{style="note"}

## 上下文和远程引用 {id="contexts-and-remote-references"}

为防止内存泄漏，Driver 使用 `java.lang.ref.WeakReference` 来管理调用结果。

请考虑以下示例：

```kotlin
val roots = driver.service(ProjectRootManager::class, driver.singleProject()).getContentRoots()
val name = roots[0].getName() // may throw an error
```

在许多情况下，它会抛出异常：

```text
Weak reference to variable x expired. Please use `Driver.withContext { }` for hard variable references.
```

为了在多次调用间保持结果的有效性，需将其包装在上下文中：

```kotlin
driver.withContext {
  val roots = service<ProjectRootManager>(singleProject()).getContentRoots()
  val name = roots[0].getName()

  // results computed inside are guaranteed to be alive until the end of the block
}
```

上下文可以嵌套，且可以在辅助方法中独立使用，例如：

```kotlin
fun Driver.importGradleProject(project: Project? = null) {
  withContext {
    val forProject = project ?: singleProject()
    utility(ImportGradleProjectUtil::class).importProject(forProject)
  }
}
```

## JMX/RMI 限制 {id="jmxrmi-limitations"}

使用 JMX/RMI 的主要不便之处在于，所有在测试中使用的对象都需要创建代理。
另一方面，它们不需要修改生产代码。

与任何协议一样，JMX/RMI 也存在其局限性：

* 参数和返回值只能是：
    * 原始类型及其包装类：`Integer`, `Short`, `Long`, `Double`, `Float`, 和 `Byte`。
    * `String`.
    * `@Remote` 引用。
    * 原始值数组或 `String` 或 `@Remote` 引用。
    * 原始值列表或 `String` 或 `@Remote` 引用。
* 只能调用公共方法。
* JMX/RMI 无法与挂起方法进行交互。
