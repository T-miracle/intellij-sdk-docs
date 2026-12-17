<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# DOM 元素的操作

<link-summary>访问 XML PSI、结构、有效性及其他 DOM 元素的运行时特性，并将多个 DOM 文件合并为一个模型。</link-summary>

本页描述了在运行时处理 [定义的 DOM 模型](defining_dom_model.md) 时最实用的 [`DomElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElement.java) 和 [`DomManager`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomManager.java) 方法。

## PSI 连接 {id="psi-connection"}

DOM 与 XML PSI 密切关联。
`DomElement.getXmlTag()` 返回底层 [`XmlTag`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlTag.java) 实例，该实例可以 `null` 用于固定数量的子元素和属性。
[`GenericAttributeValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericAttributeValue.java) 还提供 `getXmlAttribute()`，而 `getXmlElement()` 在一般情况下返回底层 XML 元素。
要获取 XML PSI 元素对应的 DOM 元素，请使用 `DomManager.getDomElement()`。

要为没有底层 XML 元素的 DOM 元素创建底层 XML 元素，请调用 `ensureTagExists()`。
要删除该元素，请调用 `undefine()`，它始终会删除底层的 XML 元素（标签或属性）。
如果该元素是集合的子元素，则该元素及其整个子树将变得无效。

## 树结构 {id="tree-structure"}

`getParent()` 返回元素在DOM树中的父元素。

`<T extends DomElement> T getParentOfType(Class<T> requiredClass, boolean strict)` 返回给定类的最近祖先元素。
如果 `strict` 是 `false` 且当前DOM元素是 `requiredClass` 的实例，则该方法返回元素本身。

`getRoot()` 返回 [`DomFileElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomFileElement.java)，即每个DOM树的根节点。

## 有效性 {id="validity"}

如果元素被显式删除或由于外部 PSI 变更而被删除，则该元素变为无效。
固定数量的子元素和属性在 XML 变更的情况下尽可能保持有效。
它们仅在其集合子祖先被删除时才变为无效。

新创建的DOM元素始终有效，因此其 `isValid()` 方法返回 `true`。

元素的有效性至关重要，因为除了 `isValid()` 之外，无法在无效元素上调用任何方法。

## DOM反射 {id="dom-reflection"}

DOM 提供了反射功能，称为 _通用信息_，允许通过标签名访问子元素，而无需调用getter方法。
请参阅 [`DomGenericInfo`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/reflect/DomGenericInfo.java) 和 `getGenericInfo()` 方法在 `DomElement` 与 `DomManager` 中以获取更多信息。
`DomElement.getXmlElementName()` 返回对应标签或属性的名称。

## 展示 {id="presentation"}

`DomElement.getPresentation()` 返回一个 [`ElementPresentation`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ElementPresentation.java) 实例，
该实例提供可呈现的元素类型、名称，以及可选的图标。
呈现信息来自呈现工厂对象，
这些对象必须在 [`ElementPresentationManager`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ElementPresentationManager.java) 中尽早注册。
可以指定某一类所有元素的类型名和图标，以及针对特定对象获取类型名、图标和可呈现名称的方式。
如果未指定，则可呈现名称来自对象上带有 [`@NameValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/NameValue.java) 注解的、返回 `String` 或 [`GenericValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericValue.java) 的方法。
如果不存在这样的方法，可呈现名称为 `null`。
对于 `DomElement`，可呈现名称也可通过 `DomElement.getGenericInfo().getElementName()` 获取。

## 事件 {id="events"}

为了接收关于 DOM 模型每次变更的通知，请将一个 [`DomEventListener`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomEventListener.java) 添加到 `DomManager` 中。
DOM 支持以下事件：标签值更改、元素定义/未定义/更改，以及集合子元素添加/移除。

## 访问者 {id="visitor"}

DOM 提供了一个访问者 [`DomElementVisitor`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElementVisitor.java)，该访问者被 `DomElement.accept()` 和 `acceptChildren()` 方法所接受。
`DomElementVisitor` 仅声明一个方法：`visitDomElement(DomElement)`。
它不为特定类型声明 `visitT(T)` 方法，因为只有插件知晓其 DOM 接口。
相反，在访问者实现中声明这些方法，DOM 会调用它们。
这些方法也可以命名为 `visit()`，只需指定参数类型即可。
例如，一个用于 `Foo` 和 `Bar` DOM 元素类的访问者可以如下所示：

```java
class MyVisitor implements DomElementVisitor {
  void visitDomElement(DomElement element) {}
  void visitFoo(Foo foo) {}
  void visitBar(Bar bar) {}
}
```

## 模拟与稳定元素 {id="mock-and-stable-elements"}

DOM 元素不必与物理文件绑定。
`DomManager.createMockElement()` 为给定模块创建指定类的虚拟元素。
该元素可以是物理的，也可以不是。
对于物理元素，DOM 会创建一个模拟文档，因此 <control>Undo</control> 在文档传递给文件编辑器时是可用的。

`DomElement.copyFrom()` 通过替换其 XML 标签将数据从一个 `DomElement` 复制到另一个，因此所有旧数据都将丢失。
然而，元素的固定数量子元素不会变为无效：它们只会获得新的标签值、属性值等。

将 `createMockElement()` 与 `copyFrom()` 结合使用，有助于在对话框中编辑元素内容：
创建一个元素的模拟副本，在对话框中编辑它，如果用户确认更改，则将其复制回主模型。
`DomElement.createMockCopy()` 是创建此类副本的快捷方式。

IntelliJ 平台的 XML 解析器是增量的：文本中的更改不会导致整个文件被重新解析。
然而，由于对 XML 文件的手动编辑，即使在这些元素之外，DOM 元素仍可能变得无效。
如果文件编辑器依赖于这样的元素，其标签页可能会被关闭，从而干扰用户。
例如，用户打开一个名为“SomeEntity”的实体bean的编辑器，然后将 XML 中的标签名从 `entity` 改为 `session`，再改回 `entity`。
没有任何 DOM 元素能经受这样的变更，但编辑器应保持打开状态。
为处理这种情况，使用 `DomManager.createStableValue(Factory factory)`。
它创建一个 DOM 元素，将所有调用委托给工厂返回的真实元素。
当真实元素变得无效时，DOM 会再次调用工厂，如果工厂返回一个有效元素，则该元素将成为新的代理。
在 EJB 示例中，工厂会再次查找名为 "SomeEntity" 的实体bean。

稳定的 DOM 元素也实现了 [`StableElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/StableElement.java)，提供了以下方法：

* `DomElement getWrappedElement()` - 返回当前所有方法调用被委托的目标元素。
* `void invalidate()` - 使包装的元素无效。
  下一个方法调用将导致工厂创建一个新的代理。
* `void revalidate()` - 调用工厂，如果返回的新元素（不同于当前包装的元素），则使旧元素无效并采用新元素。

## 多文件间的模型 {id="models-across-multiple-files"}

许多框架需要一组 XML 配置文件（_fileset_）共同构成一个模型，因此解析和导航操作需在所有相关 DOM 文件之间进行。
根据插件的不同，文件集可以隐式提供（基于项目中现有的框架设置）或由用户配置（通常通过一个专用的 [`Facet`](%gh-ic%/platform/lang-core/src/com/intellij/facet/Facet.java)）。

扩展 [`DomModelFactory`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/model/impl/DomModelFactory.java)
（或 [`BaseDomModelFactory`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/model/impl/BaseDomModelFactory.java) 用于非 [`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java) 作用域）
并提供 [`DomModel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/model/DomModel.java) 的实现。
通常，`DomModel` 的实现也提供搜索和工具方法。
