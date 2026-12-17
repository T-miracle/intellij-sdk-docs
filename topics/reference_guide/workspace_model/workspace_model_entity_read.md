<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实体读取

<primary-label ref="2024.2"/>

<link-summary>了解如何从工作区模型中查询实体。</link-summary>

## 实体查询 {id="entities-querying"}

[`EntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)
可用于查询以下模型中的数据：
[`WorkspaceModel`](%gh-ic%/platform/backend/workspace/src/WorkspaceModel.kt)。

### 基本查询 {id="basic-request"}

要获取指定类型的所有实体，请使用
[`EntityStorage.entities()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)。

```kotlin
// Take a copy of the current storage
val currentSnapshot: ImmutableEntityStorage =
  WorkspaceModel.getInstance(project).currentSnapshot
// Search for the module with the given name throughout the whole list
val moduleEntity: ModuleEntity? =
  currentSnapshot.entities(ModuleEntity::class.java)
    .find { it.name == moduleName }

// Extension function shortcut for
// EntityStorage.entities(E::class.java)
currentSnapshot.entities<ModuleEntity>()
```

## 基于索引的查询 {id="index-based-queries"}

在实体的整个生命周期中，会创建和维护多个内部索引，以加快特定类型搜索的速度。

### `EntitySource` 索引 {id="entitysource-index"}

<tldr>

**引用**: [](workspace_model_entity_properties.md#entitysource)

</tldr>

该索引存储有关实体的
[`EntitySource`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntitySource.kt)
信息，并允许获取所有匹配给定谓词的实体。

```kotlin
val currentSnapshot: ImmutableEntityStorage =
  WorkspaceModel.getInstance(project).currentSnapshot
// Querying all entities of different types
// but with concrete entitySource
currentSnapshot.entitiesBySource { it is GradleEntitySource }.forEach {
  // ...
}
```

### `VirtualFileUrl` 索引 {id="virtualfileurl-index"}

<tldr>

**引用**: [](workspace_model_entity_properties.md#virtualfileurl)

</tldr>

[`EntityStorage.getVirtualFileUrlIndex()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)
可快速查找引用了指定 URL 的实体，URL 的类型为
[`VirtualFileUrl`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/url/VirtualFileUrl.java)。

```kotlin
val currentSnapshot: ImmutableEntityStorage =
  WorkspaceModel.getInstance(project).currentSnapshot
// Searching all entities with the given path
currentSnapshot.getVirtualFileUrlIndex()
  .findEntitiesByUrl(virtualFileUrl)
```

### `SymbolicEntityId` 索引 {id="symbolicentityid-index"}

<tldr>

**引用**: [](workspace_model_entity_properties.md#symbolicentityid)

</tldr>

可以按实体的符号 ID 查找该实体，ID 的类型为
[`SymbolicEntityId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)。

```kotlin
val moduleId = ModuleId("moduleName")
val entityStorage: ImmutableEntityStorage =
  WorkspaceModel.getInstance(project).currentSnapshot
entityStorage.resolve(moduleId)
```

### 任意数据 {id="arbitrary-data"}

提供一种将
[`WorkspaceEntity`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)
与外部数据类型关联的方式。
该关联在实体修改时保持不变，并在实体被删除时自动移除。
使用
[`MutableEntityStorage.getMutableExternalMapping()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
填充索引，使用
[`EntityStorage.getExternalMapping()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityStorage.kt)
访问索引。

#### 示例 {id="example"}

在以下示例中，存储在 `Foo` 实例中的数据与 `ModuleEntity` 关联。

##### 填充索引 {id="filling-the-index"}

```kotlin
// Сlass whose instances we want to store in the index
data class Foo(val someData: String)
// Unique identifier of the concrete mapping
val externalMappingKey = ExternalMappingKey.create<Foo>("intellij.foo")

val mutableEntityStorage = WorkspaceModel.getInstance(project)
  .currentSnapshot.toBuilder()
// Getting mutable instance of specific mapping
val mutableFooExternalMapping =
  mutableEntityStorage.getMutableExternalMapping(externalMappingKey)

val moduleEntity = mutableEntityStorage
  .entities(ModuleEntity::class.java).single()
// Associate data with specific `ModuleEntity`
mutableFooExternalMapping.addMapping(moduleEntity, Foo("someData"))
```

##### 获取数据 {id="getting-the-data"}

```kotlin
// Сlass whose instances we want to store in the index
data class Foo(val someData: String)

// Unique identifier of the concrete mapping
val externalMappingKey = ExternalMappingKey.create<Foo>("intellij.foo")

val entityStorage = WorkspaceModel.getInstance(project).currentSnapshot
// Immutable instance of specific mapping
val fooExternalMapping = entityStorage
  .getExternalMapping(externalMappingKey)

val moduleEntity = entityStorage
  .entities(ModuleEntity::class.java).single()
// Getting the data associated with specific `ModuleEntity`
val foo = fooExternalMapping.getDataByEntity(moduleEntity)
```
