<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实体变更

<primary-label ref="2024.2"/>

<link-summary>了解如何在工作区模型中添加、修改和删除实体。</link-summary>

所有对
[`WorkspaceModel`](%gh-ic%/platform/backend/workspace/src/WorkspaceModel.kt)
的修改都通过存储的特殊可变版本执行，由
[`MutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
接口表示。
它可用于从头构建存储，或以需要在修改后读取其状态的方式修改现有存储。
**该接口的实例不是线程安全的。**

在 IDE 进程内，所有修改都必须调用
[`WorkspaceModel.update()`](%gh-ic%/platform/backend/workspace/src/WorkspaceModel.kt)。

存在两种主要的修改场景：轻量级操作和批量操作（用于复杂计算）。

## 轻量级操作 {id="lightweight-operations"}

### 添加实体 {id="adding-entities"}

要向存储中添加一个新实体，请通过调用其接口的 `companion` 对象
然后将其传递给
[`MutableEntityStorage.addEntity()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
功能：

```kotlin
// mandatory properties are passed as parameters
val module = ModuleEntity(moduleName, dependencies, entitySource) {
  // optional properties can be initialized in the lambda
  // passed as the last parameter
  type = ModuleTypeId.JAVA_MODULE
}

WorkspaceModel.getInstance(project).update("Add module") { builder ->
  builder.addEntity(module)
}
```

可以先准备整个实体树，然后将根节点添加到存储中，
并且 `MutableEntityStorage.addEntity()` 将会自动添加所有子节点。

### 修改和移除实体 {id="modifying-and-removing-entities"}

要修改或移除一个实体，需在
[`MutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
实例中找到其。
这可以通过以下方式实现：
- 解析其
  [`SymbolicEntityId`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)
  通过 [`SymbolicEntityId.resolve()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/SymbolicEntityId.kt)
- 解析一个
  [`EntityPointer`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityPointer.kt)
  通过 [`EntityPointer.resolve()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/EntityPointer.kt)
- 按另一个实体的子元素迭代

```kotlin
WorkspaceModel.getInstance(project).updateProjectModel("Update module") { builder ->
  val module = ModuleId(moduleName).resolve(builder) ?: ...
  val groupPath = module.groupPath ?: ...
  builder.removeEntity(groupPath)
  // a special extension function 'modifyEntity'
  // is generated for each entity type
  builder.modifyModuleEntity(module) {
    name = prefix + name
  }
}
```

### 添加和移除子实体 {id="adding-and-removing-child-entities"}

有两种等效的方式可以将子实体添加到现有的父实体中。

* 在创建子元素时指定父元素，并通过
  [`MutableEntityStorage.addEntity()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt):

```kotlin
val contentRoot = ContentRootEntity(url, emptyList(), entitySource) {
  this.module = module
}
builder.addEntity(contentRoot)
```

* 调用
  [`MutableEntityStorage.modifyEntity()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
  在父实体上并修改其属性以包含新子实体：

```kotlin
val contentRoot = ContentRootEntity(url, emptyList(), entitySource)
builder.modifyContentRootEntity(module) {
  this.contentRoots = this.contentRoots + contentRoot
}
```

要移除一个子实体，只需调用
[`MutableEntityStorage.removeEntity()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
对于它，其父级中的引用将自动更新。
此外，如果子接口中声明了对父级的引用为非空，则只需修改父实体中对子项的引用即可：

```kotlin
builder.modifyModuleEntity(module) {
  contentRoots = contentRoots.filter { it.url != contentUrlToRemove }
}
```

当对具有对父级空引用的子项执行此操作时，该子项将从父级中分离，但不会从存储中被删除。

## 批量操作 {id="batch-operations"}

除了对单个实体的操作外，
[`MutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
支持两种批量操作：`applyChangesFrom()` 和 `replaceBySource()`。

### 应用来自 {id="apply-changes-from"}

每个
[`MutableEntityStorage`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
记录其内部所作的变更：实体的添加、修改和删除。
在一个实例中所作的变更可通过调用其 `applyChangesFrom()` 函数应用到另一个实例。

下图展示了此操作的一个示意图。
黄色表示已变更的实体，红色表示已删除的实体，绿色表示新增的实体。

```mermaid
flowchart
    subgraph WorkspaceModel
        direction TB
        subgraph Original
            ModuleEntity --> ContentRootEntity1
            ModuleEntity --> ContentRootEntity2
            ContentRootEntity1 --> SourceRootEntity1
            ContentRootEntity2 --> SourceRootEntity2
            ContentRootEntity2 --> SourceRootEntity3
        end

        subgraph Result
            l[ModuleEntity]
            m[ContentRootEntity1]
            n[ContentRootEntity2]
            p[SourceRootEntity2]
            q[SourceRootEntity3]
            r[SourceRootEntity4]
            l --> m
            l --> n
            n --> p
            n --> q
            n --> r
            style l fill: #FF9
            style q fill: #FF9
            style r fill: #9F9
        end

    end

    subgraph MutableEntityStorage
        a[ModuleEntity]
        b[ContentRootEntity1]
        d[ContentRootEntity2]
        c[SourceRootEntity1]
        e[SourceRootEntity2]
        k[SourceRootEntity3]
        f[SourceRootEntity4]
        a --> b
        a --> d
        b --> c
        d --> e
        d --> k
        d --> f
        style c fill: #F99
        style a fill: #FF9
        style k fill: #FF9
        style f fill: #9F9

    end
  MutableEntityStorage ==  "applyChangesFrom()"  ==> Original
```

#### 使用场景 {id="use-cases"}

下面列出了一些示例使用场景。

##### 存储的并行填充 {id="parallel-filling-of-the-storage"}

当项目配置从 <path>\*.iml</path> 文件读取时，
IDE 为每个文件创建一个独立的空 `MutableEntityStorage`
并并发运行解析 <path>\*.iml</path> 文件并将实体加载到对应存储中的任务。
当任务完成时，其结果通过 `applyChangesFrom()` 合并到单一存储中。

##### 变更的累积 {id="accumulating-changes"}

用户在 <control>Project Structure</control> 对话框中进行修改。
这些变更不应立即应用，
因此它们被累积在构建器中，当用户点击 <control>Apply</control> 按钮时，再通过 `applyChangesFrom()` 添加到主存储中。

### 用源替换 {id="replace-by-source"}

根据谓词 on 部分替换存储内容
[`WorkspaceEntity.entitySource`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)。
该操作会更新受变更影响的存储部分，力求最小化实体中的变更数量。

工作区模型存储中的实体通常是从某些配置文件中加载的数据创建的。
当这些配置文件发生变化时，相应的实体必须在存储中更新。
要分析自从上一版本以来文件中具体发生了哪些变更，将会相当困难且容易出错，
因此采用了一种不同的方法。
每个实体必须指定其 `WorkspaceEntity.entitySource`，以说明该实体的来源。

下图展示了该操作的示意图
[`MutableEntityStorage.replaceBySource()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
操作。
颜色表示实体源的类型。
在此示例中，它通过谓词 `{ entitySource is YellowEntitySource }` 调用。
生成的存储显示，该函数会自动为匹配 `YellowEntitySource` 的实体计算变更
并且不会影响不匹配谓词的实体。

```mermaid
flowchart
    subgraph WorkspaceModel
        direction TB
        subgraph Original
            aa[ModuleEntity]
            bb[ContentRootEntity1]
            cc[ContentRootEntity2]
            dd[SourceRootEntity1]
            ee[SourceRootEntity2]
            ff[SourceRootEntity]
            aa --> bb
            aa --> cc
            bb --> dd
            cc --> ee
            cc --> ff
            style aa fill: #FF9
            style bb fill: #FF9
            style dd fill: #FF9
            style cc fill: #9F9
            style ee fill: #9F9
            style ff fill: #9F9
        end

        subgraph Result
            gg[ModuleEntity]
            hh[ContentRootEntity1]
            ii[ContentRootEntity3]
            jj[ContentRootEntity2]
            kk[SourceRootEntity]
            ll[SourceRootEntity1]
            mm[SourceRootEntity2]
            nn[SourceRootEntity3]
            oo[SourceRootEntity4]
            gg --> hh
            gg --> ii
            gg --> jj
            hh --> nn
            hh --> ll
            hh --> oo
            jj --> mm
            jj --> kk
            style gg fill: #FF9
            style hh fill: #FF9
            style nn fill: #FF9
            style ll fill: #FF9
            style oo fill: #FF9
            style ii fill: #FF9
            style jj fill: #9F9
            style mm fill: #9F9
            style kk fill: #9F9
        end

    end

    subgraph MutableEntityStorage
        a[ModuleEntity]
        b[ContentRootEntity3]
        d[ContentRootEntity1]
        e[SourceRootEntity1]
        k[SourceRootEntity3]
        f[SourceRootEntity4]
        a --> b
        a --> d
        d --> k
        d --> e
        d --> f
        style a fill: #FF9
        style b fill: #FF9
        style d fill: #FF9
        style k fill: #FF9
        style e fill: #FF9
        style f fill: #FF9

    end
    MutableEntityStorage ==  "`**replaceBySource()**`"  ==> Original
```

#### 使用场景 {id="replaceBySourceUseCases"}

{id="replaceBySourceUseCases"}

下面列出了一些示例使用场景。

##### 从外部系统导入项目模型 {id="importing-a-project-model-from-external-system"}

在 Maven 项目中，每当 IDE 检测到 <path>pom.xml</path> 文件发生变更时，就会创建项目模型。
新的项目模型通过 `replaceBySource()` 操作应用到主存储中。
这将仅影响从 Maven 创建的已变更实体。

##### 使用 JPS 构建系统 {id="working-with-jps-build-system"}

对于从 <path>.idea</path> 目录中的配置文件加载的实体，
[`WorkspaceEntity.entitySource`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)
指向对应的 XML 文件。
当 IDE 检测到某些配置文件发生变更时，
它会从创建和修改的文件中加载新实体到一个独立的 `MutableEntityStorage` 实例中。
然后它调用 `replaceBySource()`，传入一个过滤器，该过滤器接受对应于所有已创建、已修改和已删除文件的实体源
以及准备好的 `MutableEntityStorage` 实例。
