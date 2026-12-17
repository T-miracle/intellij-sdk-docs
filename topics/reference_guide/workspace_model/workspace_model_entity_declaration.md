<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实体声明

<primary-label ref="2024.2"/>

<link-summary>工作区实体的声明</link-summary>

工作区模型允许定义实体的类型。

> 定义自定义实体目前尚不支持第三方插件，详见 [](#generating-entity-implementations)。
>
{style="warning" title="自定义实体"}

为了声明一个实体类型，必须创建一个 Kotlin 接口，该接口直接或间接继承
[`WorkspaceEntity`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt)。
该实体接口只能包含只读属性。

会自动生成一个嵌套的 `Builder` 接口（为这些属性提供设值方法），以及一个 `companion` 对象，用于创建实体实例（参阅 [](#generating-entity-implementations)）。
平台目前提供了一些预定义的实体类型
（参阅 [`entities`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities) 包）
但这些类型仅应用于与使用项目模型 API 的代码进行互操作。

插件应在需要存储框架特定数据时定义并使用自己的实体类型。

## 示例 {id="examples"}

### 默认字段和可计算字段 {id="default-and-computable-fields"}

请参阅 [](workspace_model_entity_properties.md#property-kinds)。

```kotlin
interface GradleEntity : WorkspaceEntity {
  val test: String

  // Field with default value
  val version: Int
    @Default get() = 5
  val description: Description

  // Computable field
  val name: String
    get() = description.name
}

data class Description(
  val name: String,
  val valid: Boolean,
  val modifications: Int
)
```

### 父 &rarr; 子引用 {id="parent-child-references"}

请参阅 [](workspace_model_entity_properties.md#parent-child-relationship)。

```kotlin
interface MavenEntity : WorkspaceEntity {
  val version: Int
  val name: String
  val root: VirtualFileUrl

  val kotlinEntities: List<@Child KotlinEntity>
}

interface KotlinEntity : WorkspaceEntity {
  val name: String
  val maven: MavenEntity
}
```

### 使用 `SymbolicEntityId` 实现软引用 {id="soft-reference-using-symbolicentityid"}

参阅 [](workspace_model_entity_properties.md#symbolicentityid) 和 [](workspace_model_entity_properties.md#symbolic-references)。

```kotlin
interface MavenEntity : WorkspaceEntityWithSymbolicId {
  val version: Int
  val name: String
  override val symbolicId: MavenId
    get() = MavenId(true, name)
}

interface KotlinEntity : WorkspaceEntity {
  val name: String
  val mavenId: MavenId
}

data class MavenId(
  val valid: Boolean,
  override val presentableName: String
) : SymbolicEntityId<MavenEntity>
```

### 通过扩展属性进行引用 {id="reference-via-extension-property"}

由于引用必须在两个实体上声明，因此需要一种选项，用于从另一个模块声明对实体的引用。
这可以通过在模块外部的实体上声明一个扩展属性来实现。
该属性必须使用 [`WorkspaceEntity.extension()`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/WorkspaceEntity.kt) 委托才能正确工作。

示例：一个 `KotlinEntity` 声明对位于另一个模块中的 `MavenEntity` 的引用：

<compare type="top-bottom" first-title="Maven 模块" second-title="Kotlin 模块">

<code-block lang="kotlin">
interface MavenEntity: WorkspaceEntity {
  val version: Int
  val name: String
}
</code-block>

<code-block lang="kotlin">
interface KotlinEntity: WorkspaceEntity {
  val name: String
  val maven: MavenEntity
}
val MavenEntity.kotlinEntity: @Child KotlinEntity
  by WorkspaceEntity.extension()
</code-block>

</compare>

### 继承 {id="inheritance"}

对于继承，超类型实体必须使用
[`Abstract`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/annotations/Abstract.kt) 注解进行标记。

请参阅 [`PackagingElementEntity`](%gh-ic%/platform/workspace/jps/src/com/intellij/java/workspace/entities/artifact.kt)，
更多示例可参阅
[`com.intellij.platform.workspace.jps.entities`](%gh-ic%/platform/workspace/jps/src/com/intellij/platform/workspace/jps/entities)
包。

## 生成实体实现 {id="generating-entity-implementations"}

> 该功能目前不可用于第三方插件，仅在 IntelliJ IDEA 项目本身中启用。
>
{style="warning"}

在定义实体接口后，使用 <control>Generate Workspace Model Implementation</control> 操作生成一些代码，
可从 <control>Project</control> 工具窗口中模块的上下文菜单中获取，或通过 <ui-path>Help | Find Action</ui-path>
在当前打开的文件上获取。

实体实现也可以通过接口名称元素上的 <control>Generate implementation</control> 快速修复来生成，
该功能由检查 <ui-path>Plugin DevKit | Workspace model | Generate implementation</ui-path> 提供。

除了为 <path>gen</path> 源文件夹中的接口生成实现外，该操作还会为实体添加 `Builder` 接口以及位于实体所在文件中的一些额外方法。

所有生成的代码块均被注释包围：

```kotlin
//region generated code
//endregion
```

不要编辑生成的代码块。
如果生成的代码有问题，请尝试重新执行该操作。
