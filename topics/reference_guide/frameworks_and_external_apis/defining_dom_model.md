<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 定义 DOM 模型

<link-summary>注册 DOM 文件，并在 DOM 接口中表示标签内容、属性和子标签。</link-summary>

DOM 模型由一系列扩展 [`DomElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElement.java) 的接口组成，每个 XML 标签对应一个接口，以及一个文件描述文件，将根接口绑定到 XML 文件上。
本页介绍如何注册文件描述文件，以及如何在接口中声明标签内容、属性和子标签。
了解模型与 DOM 和 XML PSI 类之间关系的概览，请参阅 [关键类](xml_models_dom.md#key-classes) 图。

## 文件描述文件 {id="file-description"}

为了注册 DOM 文件，需扩展 [`DomFileDescription`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomFileDescription.java)，
并将其构造函数传入根元素接口和根标签名称。
在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册它
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.dom.fileMetaData"/></include>
并设置以下属性：

* `implementation`- `DomFileDescription` 的继承者。
* `rootTagName`- 无限定的根标签名称。
  如果根标签名称集合在提前未知时，请省略它；
  然后 IDE 调用 `DomFileDescription.isMyFile()` 来判断描述符是否适用于某个文件。
* `domVersion` - 每当决定描述符适用于哪些文件的逻辑发生变化时，就递增它。
* `stubVersion` - 如果模型使用了 [占位符](#dom-stubs)，则需指定它，并且每当 stub 结构发生变化时递增它。

为了将描述符限制在具有给定根标签名称的某些文件上，例如按命名空间，可重写 `isMyFile(XmlFile)`。

重写以下 `DomFileDescription` 方法以配置模型：

* `initializeFileDescription()` - 注册 [命名空间策略](#namespace-support) 和 [类型选择器](#type-choosers)。
* `createAnnotator()` - 提供 [高亮注解](dom_highlighting_and_resolving.md#highlighting-annotations)。
* `getIdentityScope()` - 定义 [元素名称必须唯一](dom_highlighting_and_resolving.md#automatic-highlighting) 所在的作用域。
* `getResolveScope()` - 定义 [引用被解析](dom_highlighting_and_resolving.md#resolving) 所在的作用域。
* `getFileIcon()` - 为文件提供图标。

## DOM 元素类型 {id="dom-element-types"}

DOM 接口中获取方法返回表示标签和属性的 DOM 元素。
以下图表展示了元素类型及其相互关系：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

package Plugin <<Rectangle>> {
  interface Foo
  interface Bar
}

package DOM <<Rectangle>> {
  interface DomElement
  interface GenericDomValue<T>
  interface GenericAttributeValue<T>
  abstract class Converter<T>
}

DomElement <|-- Foo
DomElement <|-- Bar
DomElement <|-- GenericDomValue
GenericDomValue <|-- GenericAttributeValue
GenericDomValue --> Converter: getConverter()

Foo --> Bar: getBar(), getBars()
Foo --> GenericDomValue: value-only sub-tags
Foo --> GenericAttributeValue: attributes

@enduml
```

* 带有属性或子标签的标签由一个扩展了 `DomElement` 的插件接口表示，例如 `Foo` 和 `Bar`。
  其getter方法返回其子标签的DOM元素，可以是单个元素，也可以是元素列表。
* 仅包含值的标签由 [`GenericDomValue<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericDomValue.java) 表示，因此插件无需为此定义接口。
* 属性由 [`GenericAttributeValue<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericAttributeValue.java) 表示，它扩展了 `GenericDomValue<T>`，并可访问底层 XML 属性。
* 两者通过 [`Converter<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Converter.java) 在 XML 文本和 `T` 之间转换值。

## 标签内容 {id="tag-content"}

XML PSI 将标签内容称为_tag value_，本页面也使用相同术语。
为了读取和修改标签值，需在接口中添加getter和setter方法：

```java
String getValue();
void setValue(String s);
```

`getValue()` 和 `setValue()` 是标签值访问器的默认名称。
若要使用自定义方法名称，请使用 [`@TagValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/TagValue.java) 注解方法：

```java
@TagValue
String getTagValue();

@TagValue
void setTagValue(String s);
```

这些访问器适用于 `String` 值，因为 XML 标签内容始终是文本。
模型也可以操作整数、布尔值、枚举、类名（以 [`PsiClass`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiClass.java) 表示）或 Java 类型（[`PsiType`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiType.java)）。
在这些情况下，请将访问器类型更改为所需类型。

### 自定义值类型 {id="custom-value-types"}

对于其他类型，需使用 [`@Convert`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Convert.java) 注解访问器方法，并指定一个扩展 `Converter<T>` 的类，其中 `T` 为自定义类型。
转换器负责在 `String` 和 `T` 之间转换值。
如果值无法转换（例如，“foo”到 `Integer`），转换器可以返回 `null`。
转换器类必须具有无参数构造函数。

对于枚举类型，默认转换器会查找 XML 中指定名称的枚举常量。
有时 XML 值不是有效的 Java 标识符。
例如，EJB 中的 CMP 版本可以是 "1.x" 或 "2.x"，这些不能作为枚举常量名称使用。
在这种情况下，让枚举实现 [`NamedEnum`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/NamedEnum.java)，并从 `getValue()` 返回与 XML 内容匹配的值：

```java
enum CmpVersion implements NamedEnum {
  CmpVersion_1_X ("1.x"),
  CmpVersion_2_X ("2.x");

  private final String value;

  CmpVersion(String value) {
    this.value = value;
  }

  public String getValue() {
    return value;
  }
}
```

### 仅包含值的标签 {id="value-only-tags"}

除了值之外，XML 标签还可以具有属性和子标签。
然而，许多标签（根据 DTD 或 Schema 规定）仅包含一个值。
DOM 使用 `GenericDomValue<T>` 表示此类标签，
它提供了以下方法：

* `getValue()` 和 `setValue()` - 获取和设置已转换为 `T` 的标签值。
* `getStringValue()` 和 `setStringValue()` - 获取和设置作为 `String` 的标签值，不转换为 `T`。
* `getRawText()` - 返回与 XML 中指定完全一致的标签值文本，不进行任何转换或替换。
* `getConverter()` - 返回用于在 `String` 和 `T` 之间转换值的 `Converter`。

在使用此接口时，请指定特定的 `T`。
`String` 访问器很有用，例如当 `T` 是 `PsiClass` 时，
且 UI 需要高亮无效值：
`getStringValue()` 从 XML 文件中返回字符串，即使无法解析为类，而转换器通过 `getErrorMessage()` 提供错误消息。

## 属性 {id="attributes"}

属性值可以读取和设置，并且可以有不同的类型。
DOM 使用 `GenericAttributeValue<T>` 表示属性，该类扩展了 `GenericDomValue<T>`
并额外提供了对底层 XML PSI 的访问：

* `getXmlAttribute()`- 返回底层的 [`XmlAttribute`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlAttribute.java)。
* `getXmlAttributeValue()`- 返回底层的 [`XmlAttributeValue`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlAttributeValue.java)。

例如，名为 `some-class` 且值类型为 `PsiClass` 的属性使用 [`@Attribute`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Attribute.java) 注解声明如下：

```java
@Attribute("some-class")
GenericAttributeValue<PsiClass> getMyAttributeValue();
```

返回的值支持获取和设置值、解析 `PsiClass`、获取其 `String` 表示等。
如果方法名根据 [名称策略](#name-strategy) 与属性名匹配，则可以省略该注解：

```java
GenericAttributeValue<PsiClass> getSomeClass();
```

如果属性类型不是 `PsiClass`，而是一个需要转换器的自定义 `T`，请在获取方法上标注 `@Convert`。

属性获取方法永远不会返回 `null`，即使 XML 中未指定该属性。
在这种情况下，其 `getValue()`、`getStringValue()` 和 `getXmlAttribute()` 方法返回 `null`，但 DOM 元素存在且有效。
要移除现有的底层属性，请调用 `DomElement.undefine()`：
XML 属性将被删除，而 `GenericAttributeValue` 仍然有效。

### 名称策略 {id="name-strategy"}

[`DomNameStrategy`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomNameStrategy.java) 指定了如何将不带 `get`、`set` 或 `is` 前缀的访问器名称转换为 XML 元素名称。
在 DOM 元素接口上使用 [`@NameStrategy`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/NameStrategy.java) 注解指定策略类。
该接口的所有后代和子元素均使用此策略。
默认策略为 [`HyphenNameStrategy`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/HyphenNameStrategy.java)，它使用连字符分隔单词，如上述示例所示。
另一种常见策略是 [`JavaNameStrategy`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/JavaNameStrategy.java)，它遵循 Java 命名约定。
在示例中，属性名将是 `someClass`。

## 子元素：固定数量 {id="children-fixed-number"}
{#children-fixed-number}

标签通常最多只有一个具有给定名称的子标签，
例如，在定义实体 EJB 的标签中，如 `<ejb-name>`、`<ejb-class>` 或 `<cmp-field>`。
要访问此类子元素，声明返回类型扩展 `DomElement` 的 getter 方法：

```java
GenericDomValue<String> getEjbName();
GenericDomValue<String> getEjbClass();
CmpField getCmpField();
```

为了明确指定此类子元素，使用 [`@SubTag`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/SubTag.java) 注解。
其 `value` 属性指定了标签名称。
如果未指定，则名称通过当前命名策略从方法名推导得出。

对于某些子标签，其存在比内容更重要，例如在 EJB 方法权限中的 `<unchecked>`：
如果子标签存在，则权限为未检查；否则为已检查。
使用 `GenericDomValue<Boolean>` 子元素来表示此类子标签。
默认情况下，其 `getValue()` 在标签值为"true"时返回 `true`，在标签值为"false"时返回 `false`，否则返回 `null`。
要更改此行为，请在 `@SubTag` 注解中指定 `indicator = true`。
然后 `getValue()` 在标签存在时返回 `true`，否则返回 `false`。

一些标签包含固定数量（大于一个）同名的子标签。
例如，一个 EJB 关系有两个角色，每个角色由一个 `<ejb-relationship-role>` 标签表示。
若将其表示为集合，则每次访问都需要检查元素数量。
相反，DOM 支持为每个子标签声明单独的获取方法，并指定其索引：

```java
@SubTag(value = "ejb-relationship-role", index = 0)
EjbRelationshipRole getEjbRelationshipRole1();

@SubTag(value = "ejb-relationship-role", index = 1)
EjbRelationshipRole getEjbRelationshipRole2();
```

第一个方法返回第一个 `<ejb-relationship-role>` 子标签的 DOM 元素，第二个方法返回第二个子标签的元素。
这样的子元素被称为 _fixed-number_ 子元素，因为 DTD 或 Schema 定义了给定名称的子标签具有固定数量。
大多数情况下，该数值为 1；对于 EJB 关系，为 2。
与属性类似，固定数量的子元素无论底层标签是否存在都存在。
要删除它们的标签，调用 `undefine()`。

可以像属性一样为 `GenericDomValue` 子元素指定转换器。

## 子元素：集合 {id="children-collections"}
{#children-collections}

DTD 和模式通常定义具有相同标签名且子元素数量无固定上限的子元素。
这类子元素的访问器返回一个 `Collection` 或 `List`，其类型扩展自 `DomElement`。
要使用名称策略推导标签名，请在方法名中使用复数形式，例如：

```java
List<Entity> getEntities();
```

要显式指定标签名，请使用 [`@SubTagList`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/SubTagList.java) 注解。

返回的集合不能直接修改。
要从集合中删除一个元素，请在其上调用 `undefine()`。
这会移除标签并使该元素无效（`DomElement.isValid()` 返回 `false`）。
此行为与固定数量的子元素和属性不同，后者在 `undefine()` 之后仍保持有效。
与之不同的是，集合子元素始终具有有效的底层 XML 标签。

DOM 内部创建所有元素，因此无法将现有的 DOM 元素添加到集合中。
取而代之的是，在父元素中声明方法以将子元素添加到集合中：

```java
// adds an element at the given index
Entity addEntity(int index);

// adds an element to the end of the collection
Entity addEntity();
```

注意方法名称中“Entity”的单数形式，因为这些方法添加的是单个元素。
返回的元素随后可以被修改：设置其值、子元素等。

### 混合集合 {id="mixed-collections"}

另一个常见情况是混合了不同名称标签的集合，且顺序任意。
要使用它，请为混合集合中的所有标签名定义集合获取方法，并为一个额外的获取方法添加注解 [`@SubTagsList`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/SubTagsList.java)：

```java
// <foo> elements
List<Foo> getFoos();

// <bar> elements
List<Bar> getBars();

// all <foo> and <bar> elements
@SubTagsList({ "foo", "bar" })
List<FooBar> getMergedListOfFoosAndBars();
```

该注解是必需的，因为 DOM 无法从一个方法名推导出多个标签名。

要向混合集合中添加元素，需为每个可能的标签名声明一个“add”方法：

```java
@SubTagsList(value = { "foo", "bar" }, tagName = "foo")
FooBar addFoo();

@SubTagsList(value = { "foo", "bar" }, tagName = "bar")
FooBar addBar(int index);
```

上一个示例中的 `index` 参数是合并集合中的索引，而不是 `<bar>` 标签集合中的索引。

## 映射摘要 {id="mapping-summary"}

以下表格总结了 XML 构造在 DOM 接口中是如何声明的，以及由此生成的 DOM 元素的行为。

| XML 构造 | 声明示例 | 若名称无法推导，则需要注解 | 元素在没有 XML 的情况下存在 | 在 `undefine()` 之后 |
|---|---|---|---|---|
| [标签值](#tag-content) | `String getValue()` | `@TagValue` | - | - |
| [属性](#attributes) | `GenericAttributeValue<T> getFoo()` | `@Attribute` | 是 | 保持有效 |
| [仅值子标签](#value-only-tags) | `GenericDomValue<T> getFoo()` | `@SubTag` | 是 | 保持有效 |
| [单个子标签](#children-fixed-number) | `Foo getFoo()` | `@SubTag` | 是 | 保持有效 |
| [第 N 个同名子标签](#children-fixed-number) | `Foo getFoo1()` | `@SubTag(value = "foo", index = 0)` | 是 | 保持有效 |
| [重复子标签](#children-collections) | `List<Foo> getFoos()` | `@SubTagList` | 否 | 变为无效 |
| [混合子标签](#mixed-collections) | `List<FooBar> getFooBars()` | `@SubTagsList`（始终必需） | 否 | 变为无效 |

## 必需子元素 {id="required-children"}

一个常见的错误情况是缺少必需的子标签或属性。
为了标记子元素为必需，需使用 [`@Required`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Required.java) 注解其getter方法。
对于集合类型的getter方法，此注解表示集合不能为空（对应于DTD中的 `+`）。
创建具有必需固定数量子元素或属性的新元素时，也会在 XML 中生成相应的标签或属性。
缺少必需的子元素是 [自动高亮](dom_highlighting_and_resolving.md#automatic-highlighting)。

## 类型选择器 {id="type-choosers"}

一个集合可以包含名称相同但结构不同，甚至类型不同的子标签，这些定义在DTD或Schema中。
例如，JSF管理bean可以有三种类型，均继承自 `ManagedBean`：

* `MapEntriesBean`，如果 `<managed-bean>` 标签包含 `<map-entries>` 子标签
* `ListEntriesBean`，如果它包含 `<list-entries>` 子标签
* `PropertyBean` 否则

由 `List<ManagedBean> getManagedBeans()` 返回的列表中的每个元素都应实现特定接口：
`MapEntriesBean`, `ListEntriesBean`, 或 `PropertyBean`。

根据其标签选择 DOM 元素实现的接口，扩展 [`TypeChooser`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/TypeChooser.java) 并实现其方法：

* `chooseType()` 为给定标签选择类型（通常为类）。
* `distinguishTag()` 会反向操作：它修改标签，使得之后从该标签创建的 DOM 元素实现相同的接口，并且不会丢失模型数据。
  （例如，在用户重新打开项目之后）。
* `getChooserTypes()` 返回 `chooseType()` 可能返回的所有类型。

为了注册 `TypeChooser`，在重写 `DomFileDescription.initializeFileDescription()` 方法中调用 `registerTypeChooser()`。

## 命名空间支持 {id="namespace-support"}

使用 [`@Namespace`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Namespace.java) 注解 DOM 模型
并通过 `DomFileDescription.registerNamespacePolicy()` 在 `DomFileDescription.initializeFileDescription()` 中注册命名空间键映射。

## 动态定义 {id="dynamic-definition"}

为了在运行时扩展现有的 DOM 模型，实现 [`DomExtender<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/reflect/DomExtender.java)。
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.dom.extender"/></include> 的 `extenderClass` 属性中注册它，其中 `domClass` 指定要扩展的 DOM 类 `T`。
[`DomExtensionsRegistrar`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/reflect/DomExtensionsRegistrar.java) 提供了注册动态属性和子元素的方法。

如果贡献的元素依赖于除纯 XML 文件内容之外的其他内容（如框架版本、类路径中的库等），则应从 `DomExtender.supportsStubs()` 返回 `false`。

## 实现 {id="implementation"}

某些模型需要与 XML 无直接关联但与程序逻辑相关的功能。
DOM 元素接口是此类功能最合适的放置位置。

在最简单的情况下，一个方法返回的值与本元素或其子元素中的某个 getter 方法返回的值相同。
声明此类方法，并使用 [`@PropertyAccessor`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/PropertyAccessor.java) 注解标注，指定属性名路径（getter 名称，不包含 `get` 或 `is` 前缀）：

```java
GenericDomValue<String> getVeryLongName();

@PropertyAccessor("very-long-name")
GenericDomValue<String> getName();
```

在这种情况下，第二个方法返回的值与第一个方法相同。
当注解中使用 "foo.bar.name" 路径时，DOM 会调用 `getFoo().getBar().getName()` 并返回结果。
这些注解在扩展与模型不一致的接口时非常有用，
或在从两个具有不同命名子元素但语义相同的模型接口中提取一个公共超接口时（例如，`<ejb-ref>` 和 `<ejb-local-ref>`）。

更常见的是，模型需要在代码中实现自定义逻辑。
将所需方法添加到接口中，然后创建一个实现该接口的抽象类，
并仅实现那些不直接关联到 XML 模型的新增方法。
该类必须具有无参数构造函数。

使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.dom.implementation"/></include> 注册该类。
DOM 在运行时会生成一个实现该接口并扩展该抽象类的类。

## DOM 模板 {id="dom-stubs"}

> 尽量少使用占位符，仅在 DOM 模型中访问频繁的部分使用，因为它们会增加磁盘空间占用和索引时间。
>
{style="note"}

可以对 DOM 元素进行占位，从而避免对 XML PSI 进行昂贵的访问。
（参阅 [](indexing_and_psi_stubs.md) 以了解自定义语言的类似功能）。
为了对性能相关的元素进行占位，需在它们的标签或属性获取方法上添加 [`@Stubbed`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Stubbed.java) 注解。
在 [文件描述](#file-description) 注册中设置 `stubVersion` 属性，
并在 DOM 层级中使用 `@Stubbed` 注解的频率发生变化时增加该属性值，以触发索引期间重新构建占位符。

## IDE 支持 {id="ide-support"}

_插件 DevKit_ 提供以下用于处理与 DOM 相关代码的功能：

* `DomElement` - 为继承类中定义的所有 DOM 相关方法提供隐式引用（以抑制“未使用方法”警告）
* [`DomElementVisitor`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElementVisitor.java)- 为继承类中所有与 DOM 相关的访问器方法提供隐式使用（以抑制“未使用方法”警告）
