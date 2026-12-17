<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工作区模型

<primary-label ref="2024.2"/>

<link-summary>介绍工作区模型，用于表示项目的结构</link-summary>

工作区模型表示项目的结构以及所有元素，例如 [模块](module.md)，[库](library.md)，[SDKs](sdk.md)，[面相（facets）](facet.md)，
以及其他可配置的项目组件。
它为描述用户工作区的实体提供通用存储，同时保持与 [](project_model.md) 的完整 [互操作性](#interoperability)。

<include from="project.md" element-id="useWorkspaceModelAPI"/>

## 为何需要新的 API？ {id="why-a-new-api"}

在 IntelliJ 平台中，过去 15 年来用于表示 [项目模型](project_model.md)（模块配置、库、面相、构件等）的方法存在多个问题。

### 结构 {id="structure"}

不同的项目模型部分存储在独立的项目级和模块级服务中
([`ModuleManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/module/ModuleManager.kt),
[`ModuleRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootManager.java),
[`LibraryTable`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/LibraryTable.java),
等等）。

它们是独立实现的，项目模型没有单一入口点。
这会导致代码重复，并使项目模型元素的批量修改变得复杂，
因为需要手动跟踪模型元素的可修改实例
或创建特殊包装器来实现（参阅 [`IdeModifiableModelsProvider`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/service/project/IdeModifiableModelsProvider.java)）。

### 序列化 {id="serialization"}

无法将项目模型的全部内容序列化为二进制格式以进行缓存或传递给另一个进程。

### 复用 {id="reuse"}

项目模型接口（[`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)，
[`Library`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/Library.java),
[`Facet`](%gh-ic%/platform/lang-core/src/com/intellij/facet/Facet.java),
等）高度耦合于仅在 IDE 进程及其组件管理系统中可用的 API。
这些接口无法在其他进程中复用（例如在构建过程中或在从 Gradle 导入数据的进程中）
或当项目尚未初始化时（例如在 <control>New Project</control> 对话框中）。

因此，项目模型元素需要独立的表示形式：

- [`JpsProject`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/JpsProject.java),
  [`JpsModule`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/module/JpsModule.java),
  [`JpsLibrary`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/library/JpsLibrary.java),
  等等用于构建过程
- [`ProjectData`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/project/ProjectData.java),
  [`ModuleData`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/project/ModuleData.java),
  [`LibraryData`](%gh-ic%/platform/external-system-api/src/com/intellij/openapi/externalSystem/model/project/LibraryData.java),
  等等用于导入过程

每当项目模型中的内容发生变化时，所有这些位置都必须被更新。
工作区模型使用其独立的存储机制，该机制与平台无关，并可在不同位置复用。

### 灵活性 {id="flexibility"}

项目模型概念是在 [IntelliJ IDEA](idea.md) 中创建的，当时 IntelliJ 平台尚未支持多种语言。
许多通用接口如
[`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java) 和
[`Library`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/Library.java)
仍包含 Java 特定属性。
这使得它们在其他语言和技术中复用变得困难，且没有简单的方法来创建语言特定的概念并将其用于模型中。

## 概念与实现 {id="concepts-and-implementation"}

工作区模型引入了一个统一的数据结构，用于存储项目配置，并且无需从 IDE 进程中使用。
实现严重依赖于 [持久数据结构](https://en.wikipedia.org/wiki/Persistent_data_structure)，它允许在交互过程中使用模型快照而无需担心其会被修改。

### 实体 {id="entities"}

存储中的实体类型由扩展
[`WorkspaceEntity`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)（参阅 [](workspace_model_entity_declaration.md)）的接口表示。
所有操作都可以在实体上执行。
实体的属性只能是受限的一组类型，详情参阅 [](workspace_model_entity_properties.md)。

### 存储 {id="storage"}

它们的实例存储在 [`VersionedEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/VersionedEntityStorage.kt) 中，
这提供了对当前 [`ImmutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt) 的访问，
一个不会因存储的进一步修改而受影响的存储状态的不可变快照。

### 修改 {id="modification"}

通过修改实体进行
[`MutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt).
对原始实体的副本进行修改，因此不会影响旧的快照（参阅 [](workspace_model_entity_mutation.md)）。

### 关系 {id="relationships"}

实体通过可选的 [父-子关系](workspace_model_entity_properties.md#parent-child-relationship) 组织成一个直接的有向无环图。
存储保持这些关系的一致性：如果子实体对父实体有非空引用，则当父实体被删除或指向不同的子实体时，该引用将被移除。

实体之间的 [符号（软）引用](workspace_model_entity_properties.md#symbolic-references) 是支持的。
也可以将任意类型的对象 [链接对象](workspace_model_entity_read.md#arbitrary-data) 与实体关联。

## 与项目模型 API 的互操作性 {id="interoperability"}

{id="interoperability"}

新的 [项目模型](project_model.md) 接口实现将数据存储在工作区模型的相应实体中。

以下表格映射到相应的工作区模型 API 及使用示例。

| 项目结构元素               | 项目模型 API                                                                                    | 工作区模型 API                                                                                                | 工作区模型 API 使用方式             |
|-----------------------------------------|------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [](module.md)                           | [`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)                    | [`ModuleEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/module.kt)        | [](workspace_model_usages.md#module)  |
| [内容根](module.md#content-roots) | [`ContentEntry`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentEntry.java) | [`ContentRootEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/roots.kt)    | [](workspace_model_usages.md#roots)   |
| [源根](module.md#source-roots)   | [`SourceFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/SourceFolder.java) | [`SourceRootEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/roots.kt)     | [](workspace_model_usages.md#roots)   |
| [](sdk.md)                              | [`Sdk`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/projectRoots/Sdk.java)            | [`SdkEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/sdk.kt)              |                                       |
| [](library.md)                          | [`Library`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/Library.java) | [`LibraryEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/dependencies.kt) | [](workspace_model_usages.md#library) |
| [](facet.md)                            | [`Facet`](%gh-ic%/platform/lang-core/src/com/intellij/facet/Facet.java)                              | [`FacetEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/facet.kt)          |                                       |

[`WorkspaceModel`](%gh-ic%/platform/backend/workspace/src/WorkspaceModel.kt)
允许像使用 [](project_model.md) API 一样执行操作，
但通过单一入口点，参阅 [](workspace_model_usages.md)。
