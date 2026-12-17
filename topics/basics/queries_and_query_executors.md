<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 查询与查询执行器

<web-summary>
使用查询 API 运行 IntelliJ 平台搜索（如引用或类继承者搜索），并通过查询执行器贡献额外的搜索结果。
</web-summary>

<link-summary>使用查询 API 运行搜索，并通过查询执行器贡献搜索结果。</link-summary>

IntelliJ 平台提供了针对代码常见问题的搜索功能，例如：哪些引用指向某个元素，哪些方法重写了某个方法，或哪些类继承自某个类。
IDE 功能如 _查找使用_、_重命名_ 和 _跳转到实现_ 都使用这些搜索功能，插件也可以运行这些搜索，例如检查某个声明是否被使用。

搜索仅在其实现所知晓的范围内查找结果。
为了让搜索在其他位置找到结果，例如从自定义配置文件中查找 Java 字段的引用，
插件会为搜索注册一个 _查询执行器_。
所有运行搜索的代码，包括 IDE 功能，都会获取执行器的结果以及内置结果。

## 查询模型 {id="query-model"}

一个搜索由三个部分组成：

* 调用者使用的 _搜索类_，用于启动搜索。
* 表示具有特定参数的单次搜索的 _query_。
* 找到结果的 _查询执行器_。

以下图表展示了这些部分，使用
[`ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java)
搜索类：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

class ReferencesSearch
class ExtensibleQueryFactory
class QueryFactory
interface Query
interface QueryExecutor
abstract class QueryExecutorBase
interface Processor

QueryFactory <|-- ExtensibleQueryFactory
ExtensibleQueryFactory <|-- ReferencesSearch
QueryFactory --> Query: creates
QueryFactory o-- "*" QueryExecutor
Query --> QueryExecutor: runs
QueryExecutor <|.. QueryExecutorBase
QueryExecutor --> Processor: passes results to

note bottom of ExtensibleQueryFactory
  takes executors from
  an extension point
end note

@enduml
```

### 搜索类 {id="search-class"}

调用方通过搜索类的静态 `search()` 方法启动搜索，例如，
[`ReferencesSearch.search(element)`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java).
方法接受搜索目标以及可选设置，例如搜索范围，
并将它们存储在参数对象中，例如，`ReferencesSearch.SearchParameters`。

搜索类是一个 [`QueryFactory`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryFactory.java)，它知道搜索的查询执行器。
大多数搜索类扩展
[`ExtensibleQueryFactory`](%gh-ic%/platform/core-api/src/com/intellij/psi/search/searches/ExtensibleQueryFactory.java),
该类从扩展点获取执行器，因此插件可以向搜索中添加执行器。
`search()` 方法将参数传递给 `QueryFactory.createQuery()`，后者创建查询。

### 查询 {id="query"}

一个 [`Query`](%gh-ic%/platform/core-api/src/com/intellij/util/Query.kt) 包含搜索的参数和执行器。
创建查询不会启动搜索。
搜索每次当调用者请求查询结果时才执行，并将结果逐个传递给调用者，直到找到为止。

### 查询执行器 {id="query-executors"}

一个 [`QueryExecutor`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryExecutor.java) 为一个搜索的参数查找结果。
其类型参数是搜索的结果类型和参数类，例如，`QueryExecutor<PsiReference, ReferencesSearch.SearchParameters>`。
执行器将每个结果传递给调用方提供的 [`Processor`](%gh-ic%/platform/util/base/src/com/intellij/util/Processor.java)。
当调用方不再需要更多结果时，处理器返回 `false`，然后执行器停止搜索。

查询按顺序运行其执行器，一旦处理器返回 `false`，则不再运行剩余的执行器。
以下图表展示了一个包含两个执行器的搜索，调用方在获得第二个结果后停止搜索：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14

participant "Caller" as Caller
participant "ReferencesSearch" as Search
participant "Query" as Query
participant "Executor 1" as E1
participant "Executor 2" as E2

Caller -> Search: search(element)
Search --> Caller: query

Caller -> Query: forEach(processor)
Query -> E1: execute(parameters, processor)
E1 -> Caller: processor.process(result 1)
Caller --> E1: true
E1 --> Query: true
Query -> E2: execute(parameters, processor)
E2 -> Caller: processor.process(result 2)
Caller --> E2: false
E2 --> Query: false
Query --> Caller: false

@enduml
```

## 内置搜索 {id="built-in-searches"}

IntelliJ 平台和内置插件提供了许多遵循此模型的搜索。
每个搜索都有其自身的参数类和扩展点。
最常用的搜索包括：

| 搜索                                                                                                                       | 查找                                           | 扩展点                                                                                                            |
|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| [`ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java)               | 对 PSI 元素的引用                     | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.referencesSearch"/></include>        |
| [`DefinitionsScopedSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/DefinitionsScopedSearch.java) | 元素的实现                   | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.definitionsScopedSearch"/></include> |
| [`MethodReferencesSearch`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/MethodReferencesSearch.java)   | 对 Java 方法的引用                     | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.methodReferencesSearch"/></include>  |
| [`ClassInheritorsSearch`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/ClassInheritorsSearch.java)     | Java 类的继承者                      | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.classInheritorsSearch"/></include>   |
| [`OverridingMethodsSearch`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/OverridingMethodsSearch.java) | 重写 Java 方法的方法                | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.overridingMethodsSearch"/></include> |
| [`AnnotatedElementsSearch`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/AnnotatedElementsSearch.java) | 被指定注解标注的 Java 元素 | <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.annotatedElementsSearch"/></include> |

Java 搜索需要 Java 插件的 [依赖](plugin_compatibility.md#java)。
为了查找其他搜索，请浏览 IntelliJ 平台源码中的继承者
[`ExtensibleQueryFactory`](%gh-ic%/platform/core-api/src/com/intellij/psi/search/searches/ExtensibleQueryFactory.java)
在 IntelliJ 平台源代码中。

插件以两种方式使用这些搜索：

* 它会运行这些操作以查找代码元素，如 [](#running-queries) 所述。
* 通过查询执行器扩展它们，如 [](#implementing-query-executors) 所述。

## 运行查询 {id="running-queries"}

要运行搜索，请调用其 `search()` 方法，
并通过以下方法之一从返回的 [`Query`](%gh-ic%/platform/core-api/src/com/intellij/util/Query.kt) 中请求结果：

* `findFirst()`: 返回第一个结果或 `null`，并停止搜索。
* `anyMatch()` 和 `allMatch()`：对结果进行谓词检查，并在结果已知时立即停止搜索。
* `forEach()` 将每个结果传递给 [`Processor`](%gh-ic%/platform/util/base/src/com/intellij/util/Processor.java)，后者返回 `false` 时停止搜索。
  如果处理器已停止搜索，该方法返回 `false`。
* `findAll()`：将所有结果收集到一个集合中。

每次调用都会重新运行搜索。
优先使用 `findFirst()`、`anyMatch()`、`allMatch()` 或 `forEach()` 而非 `findAll()`，因为它们在结果已知时停止搜索，并不会将所有结果保留在内存中。

> 不要将 `Query` 作为 `Iterable` 进行迭代，例如在 `for` 循环中。
> 在返回第一个结果之前会计算所有结果。
>
{style="warning"}

### 示例 {id="examples"}

以下示例检查项目中是否使用了某个元素：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val scope = GlobalSearchScope.projectScope(project)
val isUsed =
  ReferencesSearch.search(element, scope).findFirst() != null
```

</tab>
<tab title="Java" group-key="java">

```java
GlobalSearchScope scope = GlobalSearchScope.projectScope(project);
boolean isUsed =
    ReferencesSearch.search(element, scope).findFirst() != null;
```

</tab>
</tabs>

以下示例最多收集100个引用：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val references = mutableListOf<PsiReference>()
ReferencesSearch.search(element).forEach(Processor { reference ->
  references.add(reference)
  // return false to stop the search
  references.size < 100
})
```

</tab>
<tab title="Java" group-key="java">

```java
List<PsiReference> references = new ArrayList<>();
ReferencesSearch.search(element).forEach(reference -> {
  references.add(reference);
  // return false to stop the search
  return references.size() < 100;
});
```

</tab>
</tabs>

### 规则 {id="rules"}

搜索可能使用索引并解析大量文件，这需要时间：

* 在后台线程中运行搜索，例如在 [后台任务](background_processes.md) 中，绝不在 EDT 上运行。
  详情请参阅 [](threading_model.md)。
* 不依赖结果的顺序。
  为了检测此类依赖，IntelliJ 平台会在测试和 [内部模式](enabling_internal.md) 中随机化 `findAll()` 的结果。
* 搜索会在查询执行器之间检查 [取消](background_processes.md#handling-cancellation)。
  在长时间运行的处理器中调用 [`ProgressManager.checkCanceled()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/progress/ProgressManager.java)。
* 搜索可以在调用 `forEach()` 的线程之外调用传递给 `forEach()` 的处理器，
  因此处理器不得依赖调用线程，例如线程局部值。
  搜索不会同时在多个线程上调用处理器，因此处理器无需同步。

## 实现查询执行器 {id="implementing-query-executors"}

搜索的结果是其所有查询执行器结果的集合。
为了使搜索在更多位置找到结果，请实现一个查询执行器，其结果类型和参数类与搜索一致。
并在 [](#built-in-searches) 中列出的搜索扩展点中注册该执行器。
每次搜索运行时，搜索都会调用执行器，因此执行器必须快速检查参数是否相关，否则立即返回。

扩展 [`QueryExecutorBase`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/QueryExecutorBase.java)
不直接实现 [`QueryExecutor`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryExecutor.java)，而是实现 `processQuery()`：

* 将 `true` 传递给构造函数，在 [读操作](threading_model.md#read-actions) 中运行 `processQuery()`。
  如果搜索尚未在读操作中运行，`QueryExecutorBase` 将启动一个读操作并执行以下操作：
  * 如果执行器未实现 [`DumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbAware.java)
    且搜索参数返回了一个项目从
    [`QueryParameters.getProject()`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryParameters.java),
    它会等待直到 [索引](indexing_and_psi_stubs.md#dumb-mode) 完成。
  * 如果 `QueryParameters.isQueryValid()` 返回 `false`，则跳过该执行器，例如因为被搜索的元素已失效。
* 与 `QueryExecutor.execute()` 不同，`processQuery()` 不会返回值。
  相反，`QueryExecutorBase` 会跟踪处理器是否停止了搜索，因此执行器无法因意外返回 `false` 而中断整个搜索。

仅当执行器自身管理读操作时，才应直接实现 `QueryExecutor`，例如，为了避免在整个搜索过程中持有读锁。

执行器的行为取决于搜索的参数。
以下部分展示了引用搜索的情况。

### 贡献引用 {id="contributing-references"}

[`ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java) 是最常被扩展的搜索类型。
其执行器会扩展 `QueryExecutorBase<PsiReference, ReferencesSearch.SearchParameters>`，并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.referencesSearch"/></include> 中。
`ReferencesSearch.SearchParameters` 提供以下数据：

* `getElementToSearch()` 返回被搜索引用的元素。
* `getEffectiveSearchScope()` 返回搜索的范围。
  它是用户选择的作用域，限制在元素的 [使用作用域](find_usages.md) 范围内，因此在大多数情况下请使用 `getScopeDeterminedByUser()`。
* `getOptimizer()` 返回搜索的 [`SearchRequestCollector`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/SearchRequestCollector.java)。
  与其自行搜索文本出现位置，执行器可以请求一个带有 `searchWord()` 的单词搜索。
  IntelliJ 平台会将所有执行器的请求一起处理，从而避免重复扫描相同文件。
  默认情况下，单词搜索会在找到的出现位置报告指向搜索元素的引用。

以下执行器通过请求搜索别名文本，查找在 <path>plugin.xml</path> 文件中声明的插件别名的引用：

```kotlin
internal class PluginAliasReferencesQueryExecutor :
  QueryExecutorBase<PsiReference, ReferencesSearch.SearchParameters>(true) {

  override fun processQuery(
    params: SearchParameters,
    consumer: Processor<in PsiReference>
  ) {
    val target = params.elementToSearch as? XmlTag ?: return
    val plugin = DomUtil.getDomElement(target) as? IdeaPlugin
      ?: return
    val scope = params.effectiveSearchScope
    plugin.modules
      .mapNotNull { it.value.stringValue }
      .forEach { alias ->
        params.optimizer.searchWord(alias, scope, true, target)
      }
  }
}
```

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册该执行器：

```xml
<extensions defaultExtensionNs="com.intellij">
  <referencesSearch
    implementation="com.example.PluginAliasReferencesQueryExecutor"/>
</extensions>
```

**示例：**
- [`PluginAliasReferencesQueryExecutor`](%gh-ic%/plugins/devkit/devkit-core/src/references/PluginAliasReferencesQueryExecutor.kt) 请求对插件别名进行单词搜索
- [`GradlePropertyReferencesSearcher`](%gh-ic%/plugins/gradle/java/properties/src/findUsages/GradlePropertyReferencesSearcher.java) 请求对插件别名进行带有自定义结果处理器的单词搜索
- [`JavaFxControllerFieldSearcher`](%gh-ic%/plugins/javaFX/src/org/jetbrains/plugins/javaFX/fxml/refs/JavaFxControllerFieldSearcher.java) 直接实现 `QueryExecutor` 并自行管理读操作

## 提供自定义搜索 {id="providing-custom-searches"}

相同的模型允许插件提供自己的搜索，其他插件可以使用查询执行器扩展该搜索。
创建一个扩展
[`ExtensibleQueryFactory`](%gh-ic%/platform/core-api/src/com/intellij/psi/search/searches/ExtensibleQueryFactory.java),
的搜索类，并将专用 [扩展点](plugin_extension_points.md) 的名称传递给构造函数。
使用 [`QueryExecutor`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryExecutor.java) 接口注册扩展点：

```xml
<extensionPoints>
  <extensionPoint
      name="mySearch"
      interface="com.intellij.util.QueryExecutor"
      dynamic="true"/>
</extensionPoints>
```

提供静态 `search()` 方法，用于创建参数并返回 `createQuery()` 的结果，或 `createUniqueResultsQuery()` 以去除重复结果。
在参数类中实现 [`QueryParameters`](%gh-ic%/platform/core-api/src/com/intellij/util/QueryParameters.java)，
以便
[`QueryExecutorBase`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/QueryExecutorBase.java)
可以等待索引完成并跳过无效查询。
参阅 [`OverridingMethodsSearch`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/OverridingMethodsSearch.java) 以获取示例。

为了在不运行执行器的情况下返回 [`Query`](%gh-ic%/platform/core-api/src/com/intellij/util/Query.kt)，例如从返回 `Query` 的 API 方法中，
使用 [`CollectionQuery`](%gh-ic%/platform/core-api/src/com/intellij/util/CollectionQuery.java)
或者 [`EmptyQuery`](%gh-ic%/platform/core-api/src/com/intellij/util/EmptyQuery.java).

## 搜索器 {id="searchers"}

除了查询执行器，IntelliJ 平台还提供
[`Searcher`](%gh-ic%/platform/indexing-api/src/com/intellij/model/search/Searcher.kt) 用于向搜索提供结果的API，
主要用于 [](symbols.md) 的搜索。
代替运行搜索，搜索器返回要运行的查询，这些查询使用
[`SearchService`](%gh-ic%/platform/indexing-api/src/com/intellij/model/search/SearchService.kt) 构建，IntelliJ平台随后执行它们。
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.searcher"/></include> 中注册搜索器，设置 `forClass` 属性为搜索的参数类。

[`ReferencesSearch`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java) 也会运行为 `ReferencesSearch.SearchParameters` 注册的搜索器。
为这样的搜索器实现 [`ReferenceSearcher`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferenceSearcher.java)。
