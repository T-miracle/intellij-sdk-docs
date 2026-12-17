<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 存根索引（Stub Index）

<link-summary>创建包含 PSI 树片段的存根索引，从而在不解析文件的情况下搜索 PSI 元素。</link-summary>

## 存根树 {id="stub-trees"}

存根树是文件 PSI 树的子集，以紧凑的二进制格式序列化并存储。
文件的 PSI 树可以基于解析文件得到的 AST，也可以基于从磁盘反序列化的存根树。
在两者之间切换是透明的。

存根树仅保留部分 PSI 节点。
通常，只需保留其他文件解析本文件中的声明时需要的节点。
访问存根树以外的节点，或执行存根树无法支持的操作（例如读取 PSI 元素的文本），都会触发文件解析，底层实现也会随之从存根切换到 AST。

存根树中的每个存根都是只包含数据的普通 JavaBean。
存根存储了对应 PSI 元素状态的子集，例如元素的名称、修饰符标志如 public 或 final 等。
存根也保存对其在树中父节点的指针以及其子节点存根的列表。

为了支持自定义语言的存根，首先决定 PSI 树中的哪些元素应被存储为存根。
通常，对于其他文件中可见的方法或字段，需要.stub。
通常，对于像语句或局部变量这样的元素，无需创建存根，因为它们不具备外部可见性。

### 实现 {id="implementation"}

> 当使用 [Grammar-Kit](https://github.com/JetBrains/Grammar-Kit) 生成语言 PSI 时，请参阅 [存根索引支持](https://github.com/JetBrains/Grammar-Kit/blob/master/HOWTO.md#35-stub-indices-support) 部分以了解如何将语法与存根集成。
>
{style="note"}

<procedure id="stubs-setup" title="配置存根">

以下步骤对于每个支持存根的语言仅需执行一次：

1. 将语言的文件元素类型（即从 `ParserDefinition.getFileNodeType()` 返回的元素类型）更改为继承 [`IStubFileElementType`](%gh-ic%/platform/core-impl/src/com/intellij/psi/tree/IStubFileElementType.java) 的类，并重写其 `getExternalId()` 方法（另见下一项）。
2. 在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中，定义 <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.stubElementTypeHolder"/></include> 扩展点，并指定包含语言解析器使用的 `IElementType` 常量的接口。

   定义所有存根元素类型共用的 `externalIdPrefix`（参见 [](#adding-stub-elements)）。
   请参阅 [`StubElementTypeHolderEP`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/StubElementTypeHolderEP.java) 文档以了解重要要求。

**示例：**
- [`JavaStubElementTypes`](%gh-ic%/java/java-psi-impl/src/com/intellij/psi/impl/java/stubs/JavaStubElementTypes.java) 在 [`intellij.java.psi.impl.xml`](%gh-ic%/java/java-psi-impl/resources/intellij.java.psi.impl.xml) 中注册
- 参阅 [`Angular2MetadataElementTypes`](%gh-ij-plugins%/Angular/angular-backend/src/org/angular2/entities/metadata/Angular2MetadataElementTypes.kt) 中的 Kotlin 示例

</procedure>

<procedure id="adding-stub-elements" title="添加存根元素">

对于需要存储在存根树中的每个元素类型，执行以下步骤：

1. 为存根定义一个接口，继承自 [`StubElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/StubElement.java)（[示例](%gh-ic-251-master%/plugins/properties/properties-psi-api/src/com/intellij/lang/properties/psi/PropertyStub.java)）。
2. 提供该接口的实现（[`example`](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/psi/impl/PropertyStubImpl.java)）。
3. 确保 PSI 元素的接口扩展了 [`StubBasedPsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/StubBasedPsiElement.java)，并以存根接口的类型为参数（[示例](%gh-ic-251-master%/plugins/properties/properties-psi-api/src/com/intellij/lang/properties/psi/Property.java)）。
4. 确保 PSI 元素的实现类扩展了 [`StubBasedPsiElementBase`](%gh-ic%/platform/core-impl/src/com/intellij/extapi/psi/StubBasedPsiElementBase.java)，并以存根接口的类型为参数（[`example`](%gh-ic-251-master%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/psi/impl/PropertyImpl.java)）。
   提供一个接受 `ASTNode` 的构造函数，以及一个接受存根的构造函数。
5. 创建一个实现 [`IStubElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/IStubElementType.java) 的类，并将其参数化为存根接口和实际 PSI 元素接口（[示例](%gh-ic-251-master%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/parsing/PropertyStubElementType.java)）。
   实现 `createPsi()` 和 `createStub()` 方法，用于从存根创建 PSI 元素，以及从 PSI 元素创建存根。
   实现 `serialize()` 和 `deserialize()` 方法，用于将数据存储到二进制流中。

   根据语言中常见的 `externalIdPrefix` 重写 `getExternalId()`（参阅 [](#stubs-setup)）。

   对于始终为叶节点的存根，让 `isAlwaysLeaf()` 返回 `true`（2023.3）。
   对于不自身序列化任何数据的“容器”存根节点，可实现 [`EmptyStubSerializer`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/EmptyStubSerializer.java) 以优化存储（2023.3）。
6. 在解析时，将实现 `IStubElementType` 的类作为元素类型常量使用（[`example`](%gh-ic-251-master%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/parsing/PropertiesElementTypes.java)）。
7. 确保 PSI 元素接口中的所有方法在适当情况下访问存根数据，而非 PSI 树（[示例：`Property.getKey()` 的实现](%gh-ic-251-master%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/psi/impl/PropertyImpl.java)）。

</procedure>

默认情况下，如果一个 PSI 元素扩展了 `StubBasedPsiElement`，则该类型的所有元素都将存储在存根树中。
为了更精确地控制哪些元素应被存储，可重写 `IStubElementType.shouldCreateStub()`，并为不应包含在存根树中的元素返回 `false`。
排除操作不是递归的：如果返回 `false` 的某些元素本身又是基于存根的 PSI 元素，它们仍会包含在存根树中。


### 序列化数据 {id="serializing-data"}

对于在存根中序列化字符串数据，例如 元素名称，使用 [`StubOutputStream`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/StubOutputStream.java) `writeName()` 和 `readName()`。
这些方法确保每个唯一标识符仅在数据流中存储一次。
这减少了序列化存根树数据的大小。
参阅 [`DataInputOutputUtil`](%gh-ic%/platform/util/src/com/intellij/util/io/DataInputOutputUtil.java)。

如果更改存根的二进制格式（例如存储额外数据或新增元素），请递增该语言的 `IStubFileElementType.getStubVersion()` 返回的存根版本号。
这会使存根和 [存根索引](#stub-indexes) 被重新构建，并避免存储数据格式与尝试加载它的代码之间的不匹配。

必须确保存根树中的所有信息只依赖于构建存根时读取的文件内容，而不依赖任何外部文件或其他数据。
否则，当外部依赖发生变化时，存根树不会被重新构建，从而导致存根树中出现过时且错误的数据。

> 请参阅 [](indexing_and_psi_stubs.md#improving-indexing-performance)。
>

## 存根索引 {id="stub-indexes"}

在构建存根树时，插件可以同时将一些关于存根元素的数据放入多个索引中，这些数据随后可用于通过相应键查找 PSI 元素。
与基于文件的索引不同，存根索引不支持将自定义数据作为值存储；值始终是 PSI 元素。
存根索引中的键通常是字符串（例如类名）；如果需要，也支持其他数据类型。

一个存根索引是一个类，它扩展了 [`AbstractStubIndex`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/stubs/AbstractStubIndex.java)。
在最常见的场景中，当键类型为 `String` 时，应使用更具体的基类，即 [`StringStubIndexExtension`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/stubs/StringStubIndexExtension.java)。
存根索引实现类在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.stubIndex"/></include> 中注册。

为了将数据放入索引中，需实现 `IStubElementType.indexStub()`（[example: `JavaClassElementType.indexStub()`](%gh-ic%/java/java-psi-impl/src/com/intellij/psi/impl/java/stubs/JavaClassElementType.java)）。
此方法接受一个 [`IndexSink`](%gh-ic%/platform/core-api/src/com/intellij/psi/stubs/IndexSink.java) 作为参数，并为每个应存储该元素的索引中的索引 ID 和键进行添加。

### 访问存根索引 {id="accessing-stub-indexes"}

为了访问索引中的数据，需要在实现管理的单例实例上调用以下实例方法：

#### 键 {id="keys"}

`AbstractStubIndex.getAllKeys()/processAllKeys()` 返回指定项目中索引的所有键的列表（遍历所有键）（例如，项目中发现的所有类名列表）。

> 返回的键可能包含过时/已过期的数据。
> 参阅 [](#elements) 以获取或验证给定键在指定作用域中的实际现有元素
> （例如，在遍历所有键以收集相关的补全变体时）。
>
{style="warning" title="过期数据"}

#### 元素 {id="elements"}

[`StubIndex.getElements()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/stubs/StubIndex.java) 返回对应于特定键的 PSI 元素集合（例如，具有指定短名称的类）在指定作用域中。

**示例：** [`JavaAnnotationIndex`](%gh-ic%/java/java-indexing-impl/src/com/intellij/psi/impl/java/stubs/index/JavaAnnotationIndex.java)

## 相关论坛讨论 {id="related-forum-discussions"}

* [声明创建的生命周期](https://intellij-support.jetbrains.com/hc/en-us/community/posts/206121959-Lifecycle-of-stub-creation/comments/206143885)
