<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实体属性

<primary-label ref="2024.2"/>

<link-summary>了解工作区模型中实体属性的类型和用途。</link-summary>

[实体](workspace_model_entity_declaration.md) 的属性由其接口中的属性声明。

## 支持的类型 {id="supported-types"}

下列类型的属性是被支持的：

* 原始类型（`Int`，`Boolean` 等）
* `String`
* `enum`
* 一个不可变的 `data class`，其属性为支持的类型
* 一个 `sealed` 类，其实现为不可变的数据类或具有支持类型属性的对象
* 支持类型的可空变体
* `List`、`Set` 或 `Map` 集合，其元素为支持的类型
* [`VirtualFileUrl`](#virtualfileurl)
* [`EntitySource`](#entitysource)
* [`SymbolicEntityId`](#symbolicentityid)
* a [指向另一个实体的引用](#parent-child-relationship)

## 属性种类 {id="property-kinds"}

存在三种类型的属性：必需属性、可选属性和可计算属性。

### 必需 {id="mandatory"}

如果一个属性没有默认值，则被视为必需属性。
创建实体时，必需属性的值必须通过传递参数给 `companion` 对象来提供。

### 可选 {id="optional"}

如果一个属性有默认值，则被视为可选属性。
可选属性可以在作为 `companion` 对象最后一个参数传递的lambda中进行初始化。
为了为属性提供默认值，需要为其定义一个getter，并使用
[`@Default`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/annotations/Default.kt)。
类型为可空的属性具有隐式的默认值 `null`，但其他类型（包括基本类型）没有隐式默认值。

### 可计算 {id="computable"}

如果一个属性的getter没有 `@Default` 注解，则被视为可计算属性。
可计算属性只能使用同一实体的其他属性或其他从该实体引用的实体的数据。
它们的值不会保存在存储中，而是在每次访问属性时进行计算。

## `VirtualFileUrl`

<tldr>

**另请参阅**：[](workspace_model_entity_read.md#virtualfileurl-index)

</tldr>

表示对文件或目录的引用。
工作区模型实体必须使用此类属性来存储对文件的引用，而不是将路径或 URL 作为 `String` 属性存储，
因为这会消耗更少的内存，并提供一种高效定位引用的方法。
[`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java)。

使用 [`VirtualFileUrlManager.getOrCreateFromUrl()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/url/VirtualFileUrlManager.kt)
或 [`VirtualFile.toVirtualFileUrl()`](%gh-ic%/platform/backend/workspace/src/VirtualFileUrls.kt)
扩展函数来创建一个实例。

[`VirtualFileUrl.virtualFile`](%gh-ic%/platform/backend/workspace/src/VirtualFileUrls.kt) 来自一个
[`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java) 来自 a
[`VirtualFileUrl`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/url/VirtualFileUrl.java)。

此外，当相应文件被移动或重命名时，也可以自动更新实体中的引用。
目前，它仅在特定类型的实体中实现
[`VirtualFileUrlWatcher`](%gh-ic%/platform/lang-impl/src/com/intellij/workspaceModel/ide/impl/legacyBridge/watcher/VirtualFileUrlWatcher.kt)。

### 查找 `VirtualFileUrl` {id="locating-virtualfileurl"}

[`EntityStorage.getVirtualFileUrlIndex()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)
可快速查找引用了指定 URL 的实体，URL 的类型为
[`VirtualFileUrl`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/url/VirtualFileUrl.java)。

```kotlin
val workspaceModel = WorkspaceModel.getInstance(project)
// Getting VirtualFileUrlManager
val virtualFileManager = workspaceModel.getVirtualFileUrlManager()
// Find or create VirtualFileUrl from the URL
val path = virtualFileManager.findByUrl("file:///foo/bar")
// Searching all entities with the path
workspaceModel.currentSnapshot.getVirtualFileUrlIndex()
  .findEntitiesByUrl(path)
```

## `EntitySource`

<tldr>

**另请参阅**：[](workspace_model_entity_read.md#entitysource-index)

</tldr>

描述了实体的来源位置。
它可能是：

- 磁盘上的配置文件（属性 [`EntitySource.virtualFileUrl`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntitySource.kt)）
  应该实现以指向该文件
- 一些标识来源的字符串
- 如果实体由某个算法自动生成且不使用外部数据，则可能是标记对象

每个实体必须通过以下方式指定其来源
[`WorkspaceEntity.entitySource`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt) 属性。
例如，位于 <path>.idea</path> 目录下的配置文件中加载的实体使用
[`JpsProjectFileEntitySource`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/jpsEntitySources.kt)。

实体来源的信息由以下组件使用
[`MutableEntityStorage.replaceBySource()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
函数。
另请参阅 [](workspace_model_entity_mutation.md#replace-by-source) 部分。

实体来源必须与实体一起可序列化，因此其实现有一些限制。
它必须是一个 `data class`，包含以下类型的只读属性：

* 原始类型
* `String`
* `enum`
* 另一个允许类型的 `List`
* 具有允许类型属性的另一个 `data class`
* 所有实现均满足这些要求的 `sealed abstract class`

## `SymbolicEntityId`

<tldr>

**另请参阅**：[](workspace_model_entity_read.md#symbolicentityid-index)

</tldr>

ID 应基于用户在 UI 或配置文件中指定的名称，而不是某些自动生成的 ID。
可被解释为具体实体类型的业务键。
[`SymbolicEntityId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)
对于实体，如果需要使其唯一，可能包含对其父实体 `SymbolicEntityId` 的引用。
例如，[`ModuleId`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/persistent_Id.kt)
仅包含模块名称，但
[`FacetId`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/persistent_Id.kt)
包含面相名称以及对所属模块 `ModuleId` 的引用。

工作区模型存储中不允许存在两个具有相同 `SymbolicEntityId` 的实体。
例如，[`SymbolicIdAlreadyExistsException`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/impl/exceptions/SymbolicIdAlreadyExistsException.kt)
当尝试添加一个时将被抛出
[`ModuleEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/module.kt)
具有已存在于中的 `ModuleId` 的
[`EntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)。

为实体指定一个 `SymbolicEntityId`，实体接口必须扩展
[`WorkspaceEntityWithSymbolicId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)
并提供其 `symbolicId` 属性的实现，该实现返回相应类的实例。
返回实例的类型参数 `<E>` 必须等于实体接口。
可以在实体的属性中使用 `SymbolicEntityId` 的具体实现，以创建指向相应类型实体的符号链接。

注意，与 [父-子关系](#parent-child-relationship)“硬”链接不同，符号链接无法保证可解析。
当被引用的实体被删除时，引用该实体的实体不会改变，其ID将解析为 `null`。
然而，如果在实体修改后其 `symbolicId` 发生变化，
所有其他实体中包含等于原ID的属性值都将自动被替换为新的ID。

存储维护一个索引，可用于通过符号链接快速查找所有引用给定实体的实体，详情请参阅
[`EntityStorage.referrers()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)
函数。

实现必须是一个 `data class`，包含以下类型的只读属性：

* 原始类型
* `String`
* `enum`
* 具有允许类型属性的另一个 `data class`
* 所有实现均满足这些要求的 `sealed abstract class`

## 实体之间的引用 {id="references-between-entities"}

从一个实体指向另一个实体有两种方式：使用父-子关系（硬链接）和通过符号引用（软链接）。

### 父-子关系 {id="parent-child-relationship"}

某些类型的实体可能通过“父-子”关系连接。
这在子实体接口中的一个属性中引入，该属性使用 [`Parent`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/annotations/Parent.kt) 注解指向父实体，
并在父实体接口中有一个属性指向可空的子实体。

例如，在项目模型中，源根定义在内容根内部，因此
[`ContentRootEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/roots.kt)
被定义为 `SourceRootEntity` 的父级。

在修改过程中，存储会自动维护这种关系的一致性：

* 如果父级实体被删除，其所有子级实体也将被一同删除
* 如果子级实体被删除，其父级实体中的相应属性将被更新，使其不再引用该被删除的实体

引用父级实体的属性可能具有类型：

* `@Parent ParentEntity` 表示父级是必需的
* `@Parent ParentEntity?` 表示父级是可选的

引用子级实体的属性可能具有类型：

* `ChildEntity?` 表示该类型有零个或一个子实体
* `List<ChildEntity>` 表示该类型有零个、一个或多个子实体

如果父实体是可选的，则可以创建一个不包含父实体的子实体，并为现有子实体设置指向父实体的引用为 `null`。
此外，如果从父实体的相应属性中移除了对子实体的引用，
则在子实体指定父实体为必填时会自动删除该子实体，如果父实体是可选的，则会将父引用设置为 `null`。

请参阅“实体间的父子关系”部分在
[`WorkspaceEntity`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)
代码文档中获取更多细节。

### 符号引用 {id="symbolic-references"}

如果一个实体描述的配置引用了另一个实体描述的配置，则可以使用符号引用。
可能出现被引用的配置不存在的情况：在这种情况下引用无法解析。

为了定义一个符号引用，被引用实体的接口必须扩展
[`WorkspaceEntityWithSymbolicId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt),
提供以下实现
[`SymbolicEntityId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)
并从其 `symbolicId` 属性中返回该实现。
指向该实体的实体必须在其一个属性中存储该 `SymbolicEntityId` 实现的实例。

例如，项目模型中的一个模块可能依赖于其他模块。
该功能由一个具有该类型的属性实现
[`ModuleId`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/persistent_Id.kt)
该属性存储在
[`ModuleDependencyItem`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/persistent_Id.kt)
`data class` 存储在
[`ModuleEntity.dependencies`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities/module.kt)
属性中。

包含 `SymbolicEntityId` 实现的属性值会在被引用实体的 `symbolicId` 属性修改后自动更新。
