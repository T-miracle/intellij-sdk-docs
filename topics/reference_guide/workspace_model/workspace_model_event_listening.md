<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 事件监听

<primary-label ref="2024.2"/>

<link-summary>监听工作区模型的变更事件。</link-summary>

插件可以订阅来自工作区模型的 [流](#subscription-via-kotlin-flow) 事件。

### `EntityChange` 事件 {id="entitychange-events"}

顺序为
[`EntityChange`](%gh-ic%/platform/workspace/storage/src/com/intellij/platform/workspace/storage/MutableEntityStorage.kt)
events 是预定义的：

1. `EntityChange.Removed`
2. `EntityChange.Replaced`
3. `EntityChange.Added`

`Added` 和 `Removed` 事件是直接的，并在实体添加或移除时生成。

`Replaced` 事件在实体在存储新版本中任一字段值发生变化时生成。
该事件在两种情况下生成：

- "原始" 字段变更（`Int`，`String`，`data class` 等）
- 对其他实体的引用变更

引用的变更可能通过修改被引用的实体间接发生。
例如，当移除一个子实体时，会生成两个事件：`Removed` 对应子实体，`Replaced` 对应父实体。
当添加一个新的子实体时，将再次生成两个事件：`Added` 用于子实体，`Replaced` 用于父实体。

#### 示例 {id="examples"}

##### 示例 1 {id="example-1"}

假设实体的结构如下：`A` &rarr; `B` &rarr; `C`。
其中 `A` 是根实体，`B` 是它的子实体，`C` 是 `B` 的子实体。

- 修改 `C` 的原始字段：[**Replaced(C)**]
- 移除 `C`：[**Replaced(B)**, **Removed(C)**]
- 移除 `B` 与 `C` 之间的引用：[**Replaced(B)**, **Replaced(C)**]
- 移除 `B`：[**Replaced(A)**, **Removed(B)**, **Removed(C)**] – `C` 将被级联移除

##### 示例 2 {id="example-2"}

假设实体的结构如下：
初始状态：`A` &rarr; `B` `C`
修改后状态：`A` `C` &rarr; `B`

将子实体 `B` 从 `A` 移动到 `C`：[**Replaced(A)**, **Replaced(B)**, **Replaced(C)**]

## 通过 Kotlin Flow 订阅 {id="subscription-via-kotlin-flow"}

使用 [](kotlin_coroutines.md)，
可以通过 [Kotlin 流](https://kotlinlang.org/docs/flow.html) 暴露出的事件进行订阅
[`WorkspaceModel.eventLog`](%gh-ic%/platform/backend/workspace/src/WorkspaceModel.kt)
属性中。

流（Flows）允许执行增量计算：
基于初始存储计算信息，并根据更新进行修改。
这对于工作区模型相关缓存的增量更新非常有用。

如果订阅应在项目打开后设置，
使用 [`ProjectActivity`](plugin_components.md#project-open)。
请注意，可能会错过模型的最初几次更新，这是预期行为，因为初始存储版本会提供。

由于该监听器是异步的，因此无法保证基于
[`WorkspaceFileIndex`](%gh-ic%/platform/projectModel-impl/src/com/intellij/workspaceModel/core/fileIndex/WorkspaceFileIndex.kt)
或项目模型构建的索引会被更新。

### 增量计算 {id="incremental-computation"}

为了执行增量计算，需要最后已知的存储版本以及更新事件。
可通过收集索引事件获得。
假设某个索引已构建并持续更新：

```kotlin
workspaceModel.eventLog.collectIndexed { index, event ->
  if (index == 0) {
    buildIndex(event.storageAfter)
  } else {
    updateIndex(event)
  }
}
```
