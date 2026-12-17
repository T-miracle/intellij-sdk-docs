<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# XML 模型（DOM）

<link-summary>实现用于访问 XML 模型的 API。</link-summary>

IntelliJ 平台中的 _文档对象模型_（DOM）是用于操作基于 DTD 或模式的 XML 模型的 API。
它适用于提供框架或服务器集成，或提供 XML 文件编辑界面的插件。

读者应熟悉 Java 以及 IntelliJ 平台的 XML PSI。
(类 [`XmlTag`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlTag.java), [`XmlFile`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlFile.java), [`XmlTagValue`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlTagValue.java), 等),
以及 IntelliJ 平台插件开发基础 ([服务](plugin_services.md), [扩展点](plugin_extensions.md))。

## XML PSI 与 DOM {id="xml-psi-vs-dom"}

通过 PSI 操作 XML 通常意味着获取一个 `XmlFile`，获取其根标签，然后通过标签名称路径查找所需的子标签。
每处都手动输入这些字符串名称既繁琐又容易出错。
考虑以下 XML：

```xml
<root>
  <foo>
    <bar>42</bar>
    <bar>239</bar>
  </foo>
</root>
```

目标是读取第二个 `<bar>` 元素的内容，即 "239"。

如下链式调用是不正确的，因为每次调用都可能返回 `null`：

```java
file.getDocument()
    .getRootTag()
    .findFirstSubTag("foo")
    .findSubTags("bar")[1]
    .getValue()
    .getTrimmedText();
```

处理所有 `null` 值的代码如下所示：

```java
XmlFile file = ...;
XmlDocument document = file.getDocument();
if (document != null) {
  XmlTag rootTag = document.getRootTag();
  if (rootTag != null) {
    XmlTag foo = rootTag.findFirstSubTag("foo");
    if (foo != null) {
      XmlTag[] bars = foo.findSubTags("bar");
      if (bars.length > 1) {
        String s = bars[1].getValue().getTrimmedText();
        // do something
      }
    }
  }
}
```

DOM 简化了这段代码。
它只需要定义扩展 [`DomElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElement.java) 的接口，例如：

```java
interface MyRoot extends com.intellij.util.xml.DomElement {
  Foo getFoo();
}

interface Foo extends com.intellij.util.xml.DomElement {
  List<Bar> getBars();
}

interface Bar extends com.intellij.util.xml.DomElement {
  String getValue();
}
```

接下来，将根标签名称绑定到 `MyRoot` 接口上，使用一个 [文件描述](defining_dom_model.md#file-description)。
[`DomManager`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomManager.java) 然后提供文件元素。
以下代码获取 "239" 的值：

```java
DomManager manager = DomManager.getDomManager(project);
DomFileElement<MyRoot> fileElement = manager.getFileElement(file, MyRoot.class);
if (fileElement != null) {
  List<Bar> bars = fileElement.getRootElement().getFoo().getBars();
  if (bars.size() > 1) {
    String s = bars.get(1).getValue();
    // do something
  }
}
```

`DomManager.getFileElement()` 在文件未由指定根接口描述的文件描述时返回 `null`。
模型通常在多个地方使用，每次重新创建都会效率低下。
DOM 缓存了模型，因此后续对 `getFileElement()` 的调用将返回相同的实例。
这使得可以一次性获取根元素并复用它。

在文件元素之下，代码对 `NullPointerException` 是安全的：
DOM 保证每次访问标签子元素的方法都返回非空元素，即使对应的子标签不存在。
基于接口，DOM 在运行时生成访问正确子标签和创建模型元素的代码。
子标签名称和元素类型从方法名称、返回类型以及方法注解（如有）中推导得出。
在大多数情况下，注解可以省略，如上面的例子所示。

## 架构概览 {id="architecture-overview"}

### 层 {id="layers"}

DOM 是 XML PSI 之上的一个层：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
skinparam DefaultTextAlignment center

rectangle "Plugin code and IDE features\n(inspections, references, completion, UI)" as Clients
rectangle "DOM\n(DomFileElement, DomElement)" as Dom
rectangle "XML PSI\n(XmlFile, XmlTag, XmlAttribute)" as Psi
rectangle "XML file text" as Text
rectangle "Model definition (plugin)\n(DOM interfaces, DomFileDescription)" as Definition

Clients -down-> Dom: typed getters\nand setters
Dom -down-> Psi: reads and\nmodifies
Psi -down-> Text: parsed from\nand written to
Definition -left-> Dom: defines

@enduml
```

* **XML 文件文本**：文件内容，由用户编辑或代码修改后的内容。
* **XML PSI**：IntelliJ 平台将文件文本解析为一组 [PSI](psi.md) 元素的树结构：
  `XmlFile`，`XmlTag`，[`XmlAttribute`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlAttribute.java) 等。
  当文本内容发生变化时，树结构会增量更新。
* **DOM**：DOM 不会自行解析 XML。
  它在 PSI 树之上创建 DOM 元素，并通过读取和修改底层 PSI 元素来实现插件的接口。
  因此，设值操作会修改 XML PSI，从而影响文件文本，因此必须在写操作中调用，如同对任何 [PSI 修改](modifying_psi.md) 一样。
  当 PSI 被更新后，文件文本中的变更将在模型中可见。
  DOM 元素可以存在，即使其底层的 PSI 元素不存在，例如，对于文件中未指定的属性。
* **模型定义**：插件提供了 DOM 接口以及一个 [文件描述](defining_dom_model.md#file-description)，将它们绑定到 XML 文件上。
* **插件代码与 IDE 功能**：插件使用带类型的 DOM 元素，而不是 XML PSI。
  IDE 在 XML 编辑器中使用相同的模型来处理 [错误高亮和解析引用](dom_highlighting_and_resolving.md)。

### 关键类 {id="key-classes"}

以下图表展示了关键的 DOM 类：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

package Plugin <<Rectangle>> {
  interface MyRoot
  class MyFileDescription
}

package DOM <<Rectangle>> {
  class DomFileDescription<T>
  abstract class DomManager
  interface DomFileElement<T>
  interface DomElement
}

package "XML PSI" <<Rectangle>> {
  interface XmlFile
  interface XmlElement
  interface XmlTag
  interface XmlAttribute
}

DomFileDescription <|-- MyFileDescription
MyFileDescription --> MyRoot: binds the root tag to
DomElement <|-- MyRoot

DomManager --> DomFileElement: getFileElement()
DomFileElement --> MyRoot: getRootElement()

XmlElement <|-- XmlTag
XmlElement <|-- XmlAttribute

DomFileElement ..> XmlFile: getFile()
DomElement ..> XmlElement: getXmlElement()

@enduml
```

* 插件通过扩展 `DomElement` 来定义 `MyRoot` 和其他模型接口。
  并注册 `MyFileDescription`，将根标签名绑定到 `MyRoot`。
* `DomManager` 是入口点：
  `getFileElement()` 返回 `XmlFile` 的 [`DomFileElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomFileElement.java)，
  其 `getRootElement()` 返回根 DOM 元素。
* 虚线箭头指向底层的 XML PSI 元素：文件、标签或属性。
  它们可能在文件中不存在相应的标签或属性时被 `null`。

包含仅值的属性和标签由特殊的 `DomElement` 继承者表示，
详见 [](defining_dom_model.md#dom-element-types)。

## DOM 主题 {id="dom-topics"}

* [](defining_dom_model.md) 描述了如何注册 DOM 文件，以及如何在 DOM 接口中表示标签内容、属性和子标签。
* [](working_with_dom_elements.md) 描述了 DOM 元素的运行时 API：PSI 连接、有效性、反射、事件、访问者以及跨多个文件的模型。
* [](dom_highlighting_and_resolving.md) 描述了 DOM 元素间错误高亮和引用解析。
* [](dom_based_gui.md) 描述了用于构建与 DOM 绑定的 Swing 表单的已弃用 API。

## 示例插件 {id="sample-plugins"}

以下内置的开源插件大量使用了 DOM：

- [Android](%gh-ij-android%/README.md)
- [Ant](%gh-ic%/plugins/ant)
- [Plugin DevKit](%gh-ic%/plugins/devkit/devkit-core)
- [Maven](%gh-ic%/plugins/maven)

请参阅 [IntelliJ Platform Explorer](https://jb.gg/ipe?extensions=com.intellij.dom.fileMetaData) 了解使用 DOM 的第三方插件。
