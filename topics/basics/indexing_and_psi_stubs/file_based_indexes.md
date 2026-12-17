<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 基于文件的索引

<link-summary>基于文件的索引简介，允许以高性能方式存储文件中某些值的存在信息，并通过键进行访问。</link-summary>

基于文件的索引基于 [映射/归约架构](https://en.wikipedia.org/wiki/MapReduce)。
每个索引都有特定类型的键和特定类型的值。

关键字是后续用于从索引中检索数据的标识。

*示例*：在单词索引中，关键字就是单词本身。

值是任意数据，与索引中的关键字相关联。

*示例*：在单词索引中，值是一个掩码，表示该单词出现的上下文（代码、字符串字面量或注释）。

在最简单的情况下，当需要知道某些数据存在于哪些文件中时，值的类型为 `Void`，且不存储在索引中。

当索引实现对文件进行索引时，它会接收文件内容，并返回一个从文件中发现的关键字到对应值的映射。

在访问索引时，指定感兴趣的关键字，即可获得该关键字出现的文件列表，以及每个文件对应的值。

> 在某些情况下，使用 [Gists](indexing_and_psi_stubs.md#gists) 可以被视为一种替代方案。
>

## 实现基于文件的索引 {id="implementing-a-file-based-index"}

> 一个相对简单的基于文件的索引实现是 [UI 设计器绑定表单索引](%gh-ic%/plugins/ui-designer/src/com/intellij/uiDesigner/binding/FormClassIndex.java)，用于存储 [GUI 设计器](https://www.jetbrains.com/help/idea/gui-designer-basics.html) <path>.form</path> 文件的绑定实现类的 FQN。
>

每个具体的索引实现是一个扩展 [`FileBasedIndexExtension`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/FileBasedIndexExtension.java) 的类，并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileBasedIndex"/></include> 中。

基于文件的索引实现由以下主要部分组成：

* `getIndexer()` 返回实际负责根据文件内容构建一组键/值对的 [`DataIndexer`](%gh-ic%/platform/util/src/com/intellij/util/indexing/DataIndexer.java) 实现。
* `getKeyDescriptor()` 返回负责比较键并将其存储在序列化二进制格式中的 [`KeyDescriptor`](%gh-ic%/platform/util/src/com/intellij/util/io/KeyDescriptor.java)。
   最常用的一种实现是 [`EnumeratorStringDescriptor`](%gh-ic%/platform/util/src/com/intellij/util/io/EnumeratorStringDescriptor.java)，其设计用于高效存储标识符。
* `getValueExternalizer()` 返回负责将值存储在序列化二进制格式中的 [`DataExternalizer`](%gh-ic%/platform/util/src/com/intellij/util/io/DataExternalizer.java)。
* `getInputFilter()` 允许仅对特定集合的文件进行索引限制。
  考虑使用 [`DefaultFileTypeSpecificInputFilter`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/DefaultFileTypeSpecificInputFilter.java)。
* `getName()` 返回一个唯一的索引 ID。
  考虑使用完整的索引类名，以避免其他插件定义相同 ID 的索引冲突，例如&nbsp;`com.example.myplugin.indexing.MyIndex`。
* `getVersion()` 返回索引实现的版本。
  如果当前版本与构建时使用的索引实现版本不同，索引将自动重建。

如果文件没有需要关联的值（即 值类型是 `Void`），可通过扩展 [`ScalarIndexExtension`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/ScalarIndexExtension.java) 简化实现。
对于每个文件仅有一个值的情况，应从 [`SingleEntryFileBasedIndexExtension`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/SingleEntryFileBasedIndexExtension.java) 扩展。

请参阅 [提升索引性能](indexing_and_psi_stubs.md#improving-indexing-performance)。

> **关键实现说明**
>
> 值类必须正确实现 `equals()` 和 `hashCode()`，以便从二进制数据反序列化的值与原始值相等。
>
> `DataIndexer.map()` 返回的数据必须仅依赖于传入方法的输入数据，且不得依赖任何外部文件。
> 否则，当外部数据发生变化时，索引将无法正确更新，且会包含过时的数据。
>
> 请设置系统属性 `intellij.idea.indices.debug`/`intellij.idea.indices.debug.extra.sanity` 为 `true`，以在开发期间启用额外的调试断言，用于验证索引实现的正确性。
>
{style="warning"}

## 访问基于文件的索引 {id="accessing-a-file-based-index"}

通过 [`FileBasedIndex`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/FileBasedIndex.java) 进行文件索引的访问。

> 请注意，在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 期间，索引访问是被限制的。
>
{style="note"}

支持以下主要操作：

* `getAllKeys()` 和 `processAllKeys()` 可以获取在指定项目中文件中发现的所有键，这些键是项目的一部分。
  为优化性能，建议从 `FileBasedIndexExtension.traceKeyHashToVirtualFileMapping()` 返回 `true`（详情请参阅其 Javadoc）。

> 返回的数据保证包含当前项目内容中发现的所有键，但也可能包含当前项目中未发现的额外键。
>
{style="note"}

* `getValues()` 允许获取与特定键关联的所有值，但不包含这些值所在的文件。
* `getContainingFiles()` 允许收集特定键在哪些文件中被遇到的所有文件。
* `processValues()` 允许遍历所有遇到特定键的文件，并同时访问关联的值。

### 嵌套索引访问 {id="nested-index-access"}

在嵌套调用中访问索引数据（通常来自多个索引）时，可能会有限制。

<tabs>

<tab title="2023.1 及以后版本">

~~嵌套索引访问现在是可能的。~~

**注意：请勿立即使用** 这在某些条件下已知会引发问题，请关注 [问题](https://youtrack.jetbrains.com/issue/IJPL-265/Nested-index-lookups-still-leads-to-deadlocks)。

</tab>

<tab title="2022.3 及更早版本">

> 禁止嵌套索引访问，因为它可能导致死锁。
> 首先从索引 _A_ 收集所有必要数据，然后在访问索引 _B_ 时处理结果。
>
{style="warning"}

</tab>
</tabs>

## 标准索引 {id="standard-indexes"}

IntelliJ 平台包含多个标准的基于文件的索引。
对插件开发者最有用的索引是：

### 词索引 {id="word-index"}
通常，应通过 [`PsiSearchHelper`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/PsiSearchHelper.java) 的辅助方法间接访问索引。

### 文件名索引 {id="file-name-index"}
[`FilenameIndex`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FilenameIndex.java) 提供了一种快速查找所有匹配特定文件名的文件的方法。

### 文件类型索引 {id="file-type-index"}
[`FileTypeIndex`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FileTypeIndex.java) 具有类似的目标：它允许快速查找所有特定 [`FileType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/FileType.java) 类型的文件。

## 额外索引根目录 {id="additional-index-roots"}

为了将额外的文件或目录加入索引，需实现 [`IndexableSetContributor`](%gh-ic%/platform/indexing-api/src/com/intellij/util/indexing/IndexableSetContributor.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.indexedRootsProvider"/></include> 中注册。
