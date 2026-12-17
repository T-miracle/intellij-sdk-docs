<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 组件模型

<web-summary>
IntelliJ 平台如何在应用、项目和模块容器中托管插件的服务、扩展和监听器，如何创建它们，以及何时释放它们。
</web-summary>

<link-summary>应用、项目和模块容器如何创建、提供并释放插件的服务、扩展和监听器。</link-summary>

插件不会直接创建其主对象。
插件声明 [服务](plugin_services.md)，[扩展](plugin_extensions.md)，和 [监听器](plugin_listeners.md)
在其 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中或通过注解，
并且 IntelliJ 平台的 _容器_ 在首次需要时创建它们，传递它们的依赖项，并在不再需要时释放它们。

存储对象的容器定义了：

* 插件代码如何获取该对象。
* 该对象在构造函数中接收哪些参数。
* 该对象的生命周期以及它能够安全引用的其他对象。

这些规则适用于每个插件。
违反这些规则会导致关闭项目后出现内存泄漏、卸载插件时出错以及 IDE 启动变慢。

> _组件模型_ 这个名称源自于插件组件，这些组件在 IntelliJ 平台早期版本中被容器立即创建。
> [组件](plugin_components.md) 已被弃用。
> 新插件使用服务、扩展和监听器代替。
>
{style="note"}

## 容器 {id="containers"}

每个容器都实现了 [`ComponentManager`](%gh-ic%/platform/extensions/src/com/intellij/openapi/components/ComponentManager.java)。
有三种类型的容器：

* [`Application`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java) 容器在整个 IDE 会话中仅存在一次。
  插件代码通过 [`ApplicationManager.getApplication()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ApplicationManager.java) 获取它。
* 每个打开的 [项目](project.md) 都有一个 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java) 容器。
  由返回的_默认项目_
  [`ProjectManager.getDefaultProject()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManager.java)
  返回的 _default project_ 也是一个项目容器：它存储新项目模板的设置。
  `Project.isDefault()` 为它返回 `true`。
* 一个 [`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java) 容器为项目中的每个 [模块](module.md) 存在。

容器形成一个层次结构：
应用程序容器是所有项目容器的父容器，每个项目容器又是其模块容器的父容器。
容器永远不会超过其父容器的生命周期：关闭一个项目会释放其模块，退出 IDE 会关闭所有项目。

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

interface ComponentManager
interface Application
interface Project
interface Module

ComponentManager <|-- Application
ComponentManager <|-- Project
ComponentManager <|-- Module

Application "1" o-- "*" Project : parent of
Project "1" o-- "*" Module : parent of

@enduml
```

每个容器持有插件在其层级上声明的对象，并为其提供一些基础设施：

| 容器   | 服务                                                                                                         | 具有区域的扩展点扩展 | 监听器                | 消息总线和协程作用域 |
|-------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------|--------------------------|---------------------------------|
| 应用程序 | `<applicationService>`, [`@Service`](%gh-ic%/platform/core-api/src/com/intellij/openapi/components/Service.java) | `IDEA_APPLICATION`（默认）             | `<applicationListeners>` | 是                             |
| 项目     | `<projectService>`, `@Service(Service.Level.PROJECT)`                                                            | `IDEA_PROJECT`                           | `<projectListeners>`     | 是                             |
| 模块      | `<moduleService>` ([不推荐](plugin_services.md#types))                                                  | `IDEA_MODULE`（已弃用）               | –                        | 否                              |

大多数扩展点是应用级别的，包括针对项目特定功能的扩展点，例如 [代码检查](code_inspections_and_intentions.md)。
它们的扩展以项目作为方法参数接收，因此单个扩展实例服务于所有打开的项目。
关于每个容器的消息总线，请参阅 [](messaging_infrastructure.md)。
关于应用程序和项目容器的协程作用域，请参阅 [](coroutine_scopes.md)。

## 创建对象 {id="creating-objects"}

当 IntelliJ 平台创建一个容器时，该容器会注册插件声明的在该层级上启用的服务、扩展和监听器。
除了已弃用的组件外，此时不会创建任何实例。
它们在首次使用时创建：

* 当插件或平台代码首次 [获取它](plugin_services.md#retrieving-a-service) 时创建一个服务。
* 当代码首次请求时创建扩展点的扩展，例如通过
  [`ExtensionPointName.getExtensionList()`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ExtensionPointName.kt).
* 当首次向其主题发送消息时创建一个监听器。

因此，插件的对象在被使用之前不会产生任何开销。
不要在 IDE 启动时提前创建它们，例如通过在 IDE 启动时检索服务以“准备就绪”，因为这会减慢所有插件用户的启动速度。

容器会在第一个请求该服务的线程中创建该服务的实例，其他请求相同服务的线程则会等待直到服务准备就绪。
创建过程无法取消，如果创建服务需要再次引用同一个服务，例如通过另一个服务，容器将报告错误。
保持构造函数快速，并且不要在构造函数中获取其他服务，请参阅 [](#getting-objects-on-demand)。

### 构造函数参数 {id="constructor-parameters"}

容器调用一个构造函数，该构造函数接受容器支持的参数列表之一，用于对象类型和容器级别：

| 对象                | 应用程序              | 项目                                                            | 模块           |
|-----------------------|--------------------------|--------------------------------------------------------------------|------------------|
| 服务               | `()`, `(CoroutineScope)` | `()`, `(Project)`, `(CoroutineScope)`, `(Project, CoroutineScope)` | `()`, `(Module)` |
| 扩展或监听器 | `()`                     | `()`, `(Project)`                                                  | `()`, `(Module)` |

一个 `Project` 或 `Module` 参数接收创建实例的容器。
一个 `CoroutineScope` 参数接收一个 [服务作用域](coroutine_scopes.md#service-scopes)，当容器被释放或插件被卸载时，IntelliJ 平台会取消该参数。

在构造函数中注入其他服务已被弃用，且不支持轻量级服务，请参阅 [](#why-there-is-no-dependency-injection)。

> 使用检查 <control>Plugin DevKit | Code | Non-default constructors for service and extension class</control> 来突出显示包含不支持参数的构造函数。

## 获取对象 {id="retrieving-objects"}

从与对象声明级别匹配的容器中获取对象：

* 来自 `Application` 的应用级服务，例如在 Kotlin 中使用 `ApplicationManager.getApplication().getService()` 或 `service<T>()`。
* 来自 `Project` 所属的项目级服务，例如在 Kotlin 中使用 `project.getService()` 或 `project.service<T>()`。
* 对应用级扩展点的扩展，带有
  [`ExtensionPointName.getExtensionList()`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ExtensionPointName.kt),
  以及对项目级扩展点的扩展，带有
  [`ProjectExtensionPointName.getExtensions(project)`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ProjectExtensionPointName.kt).

从错误的容器中获取服务不会失败，但也不会按预期工作：

* 项目容器会通过其父容器找到在 <path>plugin.xml</path> 中声明的应用级服务，但会记录错误日志。
* 容器在代码获取服务时会创建一个轻量级服务，无论该服务在 `@Service` 注解中属于哪一层级。
  例如，从项目容器中获取应用级轻量级服务时，会为该项目创建一个独立实例。

使用检查项 <control>Plugin DevKit | Code | Incorrect service retrieving</control> 来突出显示此类调用。

当代码必须不创建尚未存在的服务时，例如，仅在服务被使用时才清理其数据，
调用 [`ComponentManager.getServiceIfCreated()`](%gh-ic%/platform/extensions/src/com/intellij/openapi/components/ComponentManager.java)（`serviceIfCreated<T>()` 在 Kotlin 中）。

每次代码需要对象时都获取一个实例，不要将其保留在字段中以供后续使用。
原因源自下一部分中描述的对象生命周期，详见 [](#getting-objects-on-demand)。

## 生命周期 {id="lifetimes"}

一个对象的生命周期与它的容器和插件的生命周期相同。
IntelliJ 平台在首次使用时创建该对象，如 [](#creating-objects) 所述，并在以下两种情况之一中结束其生命周期：
当容器被释放时，或当插件被卸载时。

### 释放容器 {id="disposing-a-container"}

当用户关闭项目时，IntelliJ 平台会释放其项目和模块容器。
当用户退出 IDE 时，IntelliJ 平台会释放所有项目容器，然后释放应用程序容器。
一个容器会经历以下步骤：

1. 容器会释放其作为父容器注册的对象 [Disposable](disposers.md) 以及与消息总线的连接。
   从现在起，[`ComponentManager.isDisposed()`](%gh-ic%/platform/extensions/src/com/intellij/openapi/components/ComponentManager.java) 返回 `true`。
2. 容器会取消其协程作用域，以及注入到其服务中的作用域。
3. 容器会释放其创建的实现 [`Disposable`](%gh-ic%/platform/util/src/com/intellij/openapi/Disposable.java) 的服务，并释放其持有的所有实例。

扩展和监听器不会被释放，参阅 [](disposers.md#automatically-disposed-objects)。

释放对插件代码有两方面影响。

首先，异步代码可以在项目关闭过程中继续运行。
从释放开始的那一刻起，`getService()` 会抛出 `CancellationException`。
将其视为任何其他 [取消](background_processes.md#handling-cancellation)，绝不要捕获或记录它。
在 IDE 日志中出现一个 [`AlreadyDisposedException`](%gh-ic%/platform/core-api/src/com/intellij/serviceContainer/AlreadyDisposedException.java) 通常意味着代码捕获了该异常并记录它，而不是重新抛出它。

> 使用检查 <control>Plugin DevKit | Code | Cancellation exception handled incorrectly</control> 来突出显示此类代码。

启动协程 [在服务作用域中](launching_coroutines.md#launching-coroutine-from-service-scope)，以便当项目关闭时 IntelliJ 平台能够取消它们。
对于 [`Application.invokeLater()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java)，将 `project.getDisposed()` 作为 `expired` 条件传递，以便 IntelliJ 平台在项目被释放后不会执行代码。

第二，对象不得持有容器中生命周期更短的对象的引用。
例如，一个应用级服务将 `Project` 存储在字段中，会一直将关闭的项目保留在内存中，直到 IDE 退出。
应将项目作为方法参数传递，或者将项目特定状态移至项目级服务中。

### 卸载插件 {id="unloading-a-plugin"}

当用户安装、更新或卸载一个 [动态插件](dynamic_plugins.md) 时，IntelliJ 平台会卸载该插件而无需重启 IDE。
每个容器随后会注销该插件的服务、扩展和监听器，
释放该插件创建的实现 `Disposable` 的服务，
并取消该插件的协程作用域。
容器和其他插件的对象仍然保留。

仅当没有剩余对象引用该插件的类时，才能卸载该插件。
因此：

* 应将插件的资源注册到该插件自身服务的父级可释放对象中，而不是注册到 `Application` 或 `Project` 中。
  请参阅 [](disposers.md#choosing-a-disposable-parent)。
* 应将监听器和回调注册到插件的父级可释放对象或协程作用域中，以确保在插件被卸载后，IntelliJ 平台和其他插件不会保留对其的引用。

为查找保留了关闭项目或未加载插件实例的对象，请参阅 [](disposers.md#diagnosing-disposer-leaks) 和 [](dynamic_plugins.md#diagnosing-leaks)。

## 按需获取对象 {id="getting-objects-on-demand"}

插件代码不得在字段、属性、静态变量或 Kotlin 对象中保留服务或扩展的实例。
相反，它应在使用它们的方法中每次运行时获取这些对象。

方法运行期间在局部变量中保留实例是完全可以的，因为该变量不会超出方法调用的生命周期。
一个捕获变量并在之后运行的 lambda 或匿名类（例如回调）会像字段一样保留实例。
应在回调内部获取该对象。

以下示例在方法中获取服务并将其保留在局部变量中：

<tabs group="languages">

<tab title="Java" group-key="java">

```java
@Service(Service.Level.PROJECT)
public final class MyProjectService {
  private final Project myProject;

  MyProjectService(Project project) {
    myProject = project;
  }

  public void update() {
    // get the service when it is needed:
    // a local variable is fine, a field is not
    MyCacheService cache = MyCacheService.getInstance(myProject);
    cache.invalidate();
    cache.rebuild();
  }
}
```

</tab>

<tab title="Kotlin" group-key="kotlin">

```kotlin
@Service(Service.Level.PROJECT)
class MyProjectService(private val project: Project) {
  fun update() {
    // get the service when it is needed:
    // a local variable is fine, a property is not
    val cache = project.service<MyCacheService>()
    cache.invalidate()
    cache.rebuild()
  }
}
```

</tab>

</tabs>

存储在字段中的引用会固定在代码获取它时存在的实例。
然而，容器控制实例的生命周期，并可在任何时候终止该实例，如 [](#lifetimes) 所述：

* 用户关闭项目后，项目级服务保留在字段中的对象处于已释放状态且状态过时，仍会将已关闭的项目保留在内存中。
  新的 `getService()` 调用会抛出 `CancellationException`，调用代码会像处理其他取消情况一样处理该异常。
* 插件卸载后，字段中引用其服务或扩展会阻止插件类的卸载。
  插件重新加载后，容器会创建新实例，而字段仍引用旧实例。
* [动态扩展点](plugin_extension_points.md#dynamic-extension-points) 的扩展列表在插件加载或卸载时会发生变化。
  字段中保存的列表会遗漏新扩展，仍保留被移除的扩展。
* 在测试中，[`ComponentManager.replaceService()`](%gh-ic%/platform/testFramework/common/src/ServiceContainerUtil.kt) 从测试框架中会用测试实现替换服务，以支持单个测试。
  在替换之前初始化的字段会绕过该替换。
* 当拥有者被创建时，将其赋值给字段的服务会与拥有者一起创建，即使拥有者从未使用它。
  这会减慢 IDE 启动和项目打开的速度。

再次获取对象的成本很低：
在第一次调用之后，`getService()` 会返回其类找到的现有实例，而 `ExtensionPointName.getExtensionList()` 会返回缓存的列表。

### 为何没有依赖注入 {id="why-there-is-no-dependency-injection"}

许多框架会将对象的依赖项作为构造函数参数注入。
IntelliJ 平台的早期版本也对组件和服务使用了这种注入方式，但由于以下原因，IntelliJ 平台已弃用该方式：

* 注入会将实例的所有依赖项与实例一起创建。
  创建一个服务会创建其整个依赖树，即使使用该依赖的代码从未运行。
* 注入的依赖被存储在字段中，因此它们会面临所有 [字段中保留引用](#getting-objects-on-demand) 的问题。
* 两个相互依赖的服务无法通过相互注入来创建。
  通过按需获取服务，只要其构造函数不相互获取，它们就能正常工作。

容器只会注入生命周期至少与它创建的实例一样长的对象：
`Project` 或 `Module` 所拥有的实例，以及实例本身的协程作用域。
因此，项目级服务可以将其 `Project` 保留在字段中，如上例所示。

## 选择层级 {id="choosing-a-level"}

服务、扩展点或监听器的层级由其处理的数据决定：

* 对属于项目的状态，使用项目级服务，即使每个项目都使用相同的逻辑。
  对于整个 IDE 共享的状态，例如不依赖项目的缓存，使用应用级服务。
* 避免使用模块级服务，因为每个打开项目的每个模块都会拥有自己的实例。
  使用项目级服务，并为其方法添加模块参数。
  轻量级服务在模块级别不可用。
* 对于新的扩展点，使用默认的应用级服务，并将 `Project` 作为方法参数传递。
  参阅 [](plugin_configuration_file.md#idea-plugin__extensionPoints__extensionPoint) 中的 `area` 属性。
* 对于特定项目的事件，注册项目级监听器。
  其实例在构造函数中接收 `Project`。
  若要在项目级监听器中接收应用程序级主题的事件，该主题必须 [广播](messaging_infrastructure.md#broadcasting) 连接到子总线。
