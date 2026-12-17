<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 外部系统集成

<link-summary>外部系统（例如、Maven、Gradle、sbt）支持的概述与介绍。</link-summary>

<tldr>

**外部系统扩展点**：[](intellij_platform_extension_point_list.md#external-system)

</tldr>

本页面提供了*外部系统*子系统的高层次概览。
存在多种项目管理系统（[Apache Maven](https://maven.apache.org/)、[Gradle](https://www.gradle.org/)、[sbt](https://www.scala-sbt.org/) 等），IntelliJ 平台提供了支持这些系统的机制。

大多数项目管理系统从集成角度来看都提供相似的功能集：

* 从外部系统配置（<path>pom.xml</path>，<path>build.gradle.kts</path> 等）中构建项目
* 提供可用任务列表
* 允许执行特定任务
* 以及更多功能

这意味着外部系统特定逻辑和通用 IDE 处理可以相互分离。
*外部系统*子系统提供一个 API，用于包装外部系统元素，并支持可扩展的 IDE 特定处理逻辑。

## 项目管理 {id="project-management"}

### 项目数据域 {id="project-data-domain"}

外部系统包装器必须能够基于给定的外部系统配置构建项目信息。
该信息通过以下基础类构建：

* [`DataNode`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/DataNode.java)
* [`Key`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/Key.java)
* [`ExternalEntityData`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/project/ExternalEntityData.java)

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

class "parent DataNode" as parent
class DataNode
together {
  class "child n DataNode" as child3
  class "..." as child2
  class "child 1 DataNode" as child1
  class Key
  class ExternalEntityData
}

' Define the class relationships
parent -- DataNode

ExternalEntityData --o DataNode
Key --o DataNode
DataNode -- child1
DataNode -- child2
DataNode -- child3

@enduml
```

`DataNode` 仅作为目标数据的容器（数据类型由 `Key` 定义）。
多个 `DataNode` 对象可能被组织在一个有向图中，其中每条边标识父-子关系。

例如，一个简单的单模块项目可能如下所示：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
skinparam DefaultTextAlignment center
hide empty members
hide circle

rectangle "DataNode<ProjectData>" as root
rectangle "DataNode<ModuleData>" as child1
rectangle "DataNode<LibraryData>\n(JUnit)" as child2
rectangle "DataNode<ContentRootData>" as child11
rectangle "DataNode<LibraryDependencyData>\n(JUnit)" as child12

' Define the class relationships
root -- child1
root -- child2

child1 -- child11
child1 -- child12

@enduml
```

IDE 提供了一组内置的 `Key` 和 `ExternalEntityData` 类，但任何外部系统集成或第三方插件开发者都可以通过定义自定义的 `Key` 和 `ExternalEntityData`，并将它们存储在适当 `DataNode` 的子节点中来扩展项目数据。

### 管理项目数据 {id="managing-project-data"}

基于外部系统配置构建的项目数据处理可以通过 [`ProjectDataService`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/service/project/manage/ProjectDataService.java) 完成。
这是一种知晓如何管理特定 `ExternalEntityData` 的策略。
例如，要从外部模型导入项目，应从顶层 `DataNode` 开始，该对象引用项目信息，然后使用相应服务导入其数据。

自定义服务可以通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.externalProjectDataService"/></include> 进行注册。

这将项目解析与管理分离。
这意味着可以为特定技术引入一组 `DataNode`、`Key` 和 `ProjectDataServices`，然后每个外部系统集成在需要时都可以基于它构建相应的数据。

### 从外部模型导入 {id="importing-from-external-model"}

IntelliJ 平台提供了从外部模型导入项目的 API：

* [`ProjectImportBuilder`](%gh-ic%/java/idea-ui/src/com/intellij/projectImport/ProjectImportBuilder.java)
* [`ProjectImportProvider`](%gh-ic%/java/idea-ui/src/com/intellij/projectImport/ProjectImportProvider.java)

有两个类基于*模板方法*模式来简化实现：

* [`AbstractExternalProjectImportBuilder`](%gh-ic%/java/idea-ui/src/com/intellij/openapi/externalSystem/service/project/wizard/AbstractExternalProjectImportBuilder.java)
* [`AbstractExternalProjectImportProvider`](%gh-ic%/java/idea-ui/src/com/intellij/openapi/externalSystem/service/project/wizard/AbstractExternalProjectImportProvider.java)

注意 [`AbstractExternalProjectImportBuilder`](%gh-ic%/java/idea-ui/src/com/intellij/openapi/externalSystem/service/project/wizard/AbstractExternalProjectImportBuilder.java) 是建立在“外部系统设置”控件之上的。

具体实现应相应地注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectImportBuilder"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectImportProvider"/></include> 中。

Gradle 项目导入提供者和构建器的示例：

* [`JavaGradleProjectImportProvider`](%gh-ic%/plugins/gradle/java/src/service/project/wizard/JavaGradleProjectImportProvider.kt)
* [`JavaGradleProjectImportBuilder`](%gh-ic%/plugins/gradle/java/src/service/project/wizard/JavaGradleProjectImportBuilder.kt)

## 自动导入 {id="auto-import"}

可以配置外部系统集成，以在外部项目配置文件被修改时自动刷新项目结构。

> 从 2020.1 版本开始，用户无法禁用自动导入。
>

### `ExternalSystemManager` 实现的自动导入 {id="auto-import-for-externalsystemmanager-implementation"}

通过外部系统 [`ExternalSystemManager`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/ExternalSystemManager.java) 实现 [`ExternalSystemAutoImportAware`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/ExternalSystemAutoImportAware.java) 来描述项目设置文件以进行跟踪。

> `ExternalSystemAutoImportAware.getAffectedExternalProjectPath()` 方法被频繁调用，因此期望它能尽快返回控制权。
> `CachingExternalSystemAutoImportAware` 辅助类可用于缓存，即`ExternalSystemManager` 实现 `ExternalSystemAutoImportAware` 的类可以包含一个字段如 `new CachingExternalSystemAutoImportAware(new MyExternalSystemAutoImportAware())`，并将 `ExternalSystemAutoImportAware.getAffectedExternalProjectPath()` 调用委托给该字段。
>
{style="note"}

### 独立外部系统的自动导入 {id="auto-import-for-standalone-external-systems"}

一些外部系统没有 `ExternalSystemManager`（例如 Maven），但它们仍可使用自动导入核心来跟踪设置文件的变更。
为此，实现 `ExternalSystemProjectAware` 以描述用于跟踪的设置文件，并提供一个重新加载项目模型的操作。
然后将实例注册到 `ExternalSystemProjectTracker` 以开始跟踪。

> 多个 `ExternalSystemProjectAware` 实例可以对应于同一个外部系统。
> 这允许根据设置文件集合的不同方式执行项目重新加载（按项目感知的设置文件、按模块、按外部项目等）。
>
{style="note"}

### 重新加载通知的图标 {id="icon-for-reload-notification"}

<primary-label ref="2020.1"/>

重新加载通知的图标可以按外部系统指定。
实现 [`ExternalSystemIconProvider`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/ui/ExternalSystemIconProvider.kt)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.externalIconProvider"/></include> 中注册到 <path>[plugin.xml](plugin_configuration_file.md)</path>。
另一种方式是，如果外部系统直接实现了 `ExternalSystemIconProvider`，则设置 `reloadIcon` 字段。

## 设置 {id="settings"}

所有外部系统设置控件均由 [`ExternalSystemSettingsControl`](%gh-ic%/platform/external-system-impl/src/com/intellij/openapi/externalSystem/util/ExternalSystemSettingsControl.java) 的实现表示。
存在通用和关联的项目级外部系统设置。
一个特定的外部系统设置界面包含以下项目：

* 通用系统设置
* 链接的外部项目列表
* 选定项目的项目级设置

建议从 [`AbstractExternalProjectSettingsControl`](%gh-ic%/platform/external-system-impl/src/com/intellij/openapi/externalSystem/service/settings/AbstractExternalProjectSettingsControl.java) 继承以实现项目级设置控制，因为它已经处理了其中部分功能。

**示例：**

* [`GradleSystemSettingsControl`](%gh-ic%/plugins/gradle/src/org/jetbrains/plugins/gradle/service/settings/GradleSystemSettingsControl.java) 处理 <control>General settings</control> 中的 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path>
* [`GradleProjectSettingsControl`](%gh-ic%/plugins/gradle/src/org/jetbrains/plugins/gradle/service/settings/GradleProjectSettingsControl.java) 处理 <ui-path>Settings | Build, Execution, Deployment | Build Tools | Gradle</ui-path> 中选定的 Gradle 项目设置

在导入外部项目界面中提供设置时也采用类似方法。
实现应继承 [`AbstractImportFromExternalSystemControl`](%gh-ic%/java/idea-ui/src/com/intellij/openapi/externalSystem/service/settings/AbstractImportFromExternalSystemControl.java)，并替代链接的外部项目列表，包含目标外部项目路径控制。

## 测试 {id="testing"}

<primary-label ref="2022.1"/>

从 [](intellij_artifacts.md) 中使用 `com.jetbrains.intellij.platform:external-system-test-framework`。

相关基类：

* [`ExternalSystemImportingTestCase`](%gh-ic%/platform/external-system-api/testFramework/src/com/intellij/platform/externalSystem/testFramework/ExternalSystemImportingTestCase.java)
* [`ExternalSystemTestCase`](%gh-ic%/platform/external-system-api/testFramework/src/com/intellij/platform/externalSystem/testFramework/ExternalSystemTestCase.java)
