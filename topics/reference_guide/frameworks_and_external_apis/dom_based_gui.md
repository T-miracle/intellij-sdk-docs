<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 基于 DOM 的 GUI

<primary-label ref="Deprecated"/>

<link-summary>构建 Swing 表单以及与 DOM 模型绑定的文件编辑器。</link-summary>

> 该 API 已不再维护，未来版本中可能会被移除。
>
{style="warning"}

DOM UI API 将 Swing 组件连接到 [DOM 模型](defining_dom_model.md)，用于在表单和自定义 [文件编辑器](editors.md) 中编辑 XML 文件。
读者应熟悉 Swing。

## 表单 {id="forms"}

基于 DOM 的表单支持两种操作：将数据从 XML 加载到 UI（_重置_）和将 UI 数据保存到 XML（_提交_）。
[`Committable`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/Committable.java) 声明了相应的方法：`reset()` 和 `commit()`。
为了将表单划分为更小的部分，使用 [`CompositeCommittable`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/CompositeCommittable.java)，它实现了组合模式。
IDE 在编辑器标签切换或撤销时会自动调用 `commit()` 和 `reset()`。
因此，只需将整个 Swing 结构组织为 `CompositeCommittable` 对象的树形结构即可。

DOM 控件是特殊的 `Committable` 实现。
它们都实现了 [`DomUIControl`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomUIControl.java)。
它们不是 Swing 组件，而是连接 DOM 模型与 Swing 组件的桥梁。
DOM 元素通常在控件的构造函数中指定。
Swing 组件可以通过两种方式获取：

* 请求 DOM 控件为其创建。
* 调用控件的 `bind()` 方法，将其绑定到一个匹配类型的现有 Swing 组件上（具体取决于被编辑的值类型）。
  这种方式对于在 IntelliJ IDEA GUI 设计器中创建的表单尤为方便。

之后，Swing 组件会与 DOM 同步，并突出显示由 [`DomElementsAnnotator`](dom_highlighting_and_resolving.md#highlighting-annotations) 报告的错误。

为了在特定 DOM 控件提交后执行操作（例如，启用或禁用某些组件或更改其值），
调用控件的 `addCommitListener()` 方法并重写 [`CommitListener.afterCommit()`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/CommitListener.java)。
此方法在与 `commit()` 相同的写操作中被调用，因此其中所做的任何 XML 修改都会合并到撤销队列的提交中。

## 简单控件 {id="simple-controls"}

简单控件编辑 [`GenericDomValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericDomValue.java) 值：文本、类名、枚举和布尔值。
它们以一个 [`DomWrapper`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomWrapper.java) 对象作为构造函数参数，该对象在 DOM 模型中设置和获取值。

有三种主要的 `DomWrapper` 实现：

* [`DomFixedWrapper<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomFixedWrapper.java) 将调用转发到 `GenericDomValue<T>`。
* [`DomStringWrapper`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomStringWrapper.java) 将调用转发到 `GenericDomValue` 的字符串访问器。
* [`DomCollectionWrapper`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomCollectionWrapper.java) 获取和设置给定 `GenericDomValue` 集合中第一个元素的值。

一些包含文本字段的控件会额外接受一个布尔构造函数参数 `commitOnEveryChange`。
仅在小型对话框中使用，因为每次更改都提交会显著减慢 IDE 的速度。

大多数情况下，这些控件是由 [`DomUIFactory.createControl(GenericDomValue)`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomUIFactory.java) 创建的。
此方法通过 [DOM 反射](working_with_dom_elements.md#dom-reflection) 选择要创建的控件。
以下部分描述了在需要直接创建时使用的简单控件。

### `BooleanControl`

[`BooleanControl`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/BooleanControl.java) 用于编辑布尔值。
该控件与 `JCheckBox` 绑定。

![BooleanControl](booleancontrol.gif)

### `ComboControl`

[`ComboControl`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/ComboControl.java) 绑定到一个不可编辑的 `JComboBox`，因此允许从有限集合中选择一个值。
该集合可以由一个枚举定义，或者通过传递给构造函数的 `Factory<List<String>>` 定义，该值可以返回任意值（例如，数据库名称的列表）。
默认情况下，无效值（在 XML 中指定但未在传递给控件的列表中出现）以红色显示。
由于组合框通常使用自定义 `CellRenderer`，该控件提供了 `isValidValue(String)` 方法。
如果它返回 `false` 作为渲染值，则在自定义渲染器中高亮该值，或委托给默认渲染器。

![ComboControl](combocontrol.gif)

### `BooleanEnumControl`

如果只有两个选项，复选框比组合框更方便。
[`BooleanEnumControl`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/BooleanEnumControl.java) 绑定到复选框，但不再使用“true”和“false”，而是编辑任意两个 `String` 值或两个枚举常量。
对于枚举类型，`invertedOrder` 参数指定了哪个常量对应已选中状态。
默认情况下，`invertedOrder` 为 `false`，因此第一个常量对应未选中状态，第二个常量对应选中状态。
如果参数为 `true`，则状态会互换。

## 基于编辑器的控件 {id="editor-based-controls"}

基于编辑器的控件使用 IntelliJ 平台的 [`Editor`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Editor.java) 而非标准 `JTextField`。
由于 `Editor` 无法通过 Open API 直接实例化，这些控件绑定到特殊的 `JPanel` 继承类。
以及它们的 `bind()` 方法会向面板中添加必要的内容。

### `TextControl`

[`TextControl`](%gh-ic%/xml/dom-impl/src/com/intellij/util/xml/ui/TextControl.java) 编辑简单的字符串值。
该控件绑定到一个 [`TextPanel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/TextPanel.java) 组件。
如果控件绑定到 [`MultiLineTextPanel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/MultiLineTextPanel.java) 的继承类，它会显示一个大型编辑器。
如果没有空间容纳大型编辑器，请将控件绑定到一个 [`BigTextPanel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/BigTextPanel.java)。
它显示一个文本编辑器和一个浏览按钮，该按钮会打开一个包含大型编辑器的对话框，用于处理较长的字符串。

### `PsiClassControl`

[`PsiClassControl`](%gh-ic%/java/xml.dom.impl/src/com/intellij/util/xml/ui/PsiClassControl.java) 是一个单行编辑器，带有浏览按钮，点击后会打开标准的类选择对话框。
该控件仅接受类名。
它绑定到 [`PsiClassPanel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/PsiClassPanel.java)。

![PsiClassControl](psiclasscontrol.gif)

### `PsiTypeControl`

[`PsiTypeControl`](%gh-ic%/java/xml.dom.impl/src/com/intellij/util/xml/ui/PsiTypeControl.java) 与 `PsiClassControl` 类似，但还支持 Java 原始类型和数组。
它绑定到 [`PsiTypePanel`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/PsiTypePanel.java)。

## 集合控件 {id="collection-control"}

[`DomCollectionControl<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomCollectionControl.java) 是一个表格，其中每一行代表一个集合的子元素，而 `T` 是集合元素的类型。
它需要 [`DomElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElement.java)，即集合的父对象，集合的描述（子标签名或来自 DOM 反射的 [`DomCollectionChildDescription`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/reflect/DomCollectionChildDescription.java)），以及一个 [`ColumnInfo`](%gh-ic%/platform/platform-api/src/com/intellij/util/ui/ColumnInfo.java) 数组。
将它们传递给构造函数，或在 `DomCollectionControl` 继承类中重写 `createColumnInfos()`。

`ColumnInfo<Item, Aspect>` 是与表格模型进行面向对象操作的方式。
`Item` 是集合元素的类型，而 `Aspect` 是列值的类型：`String`、[`PsiClass`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiClass.java)、`Boolean` 等。
列信息提供了列名、列类、值读取（`Aspect valueOf(Item)`）、值写入（`setValue(Item item, Aspect aspect)`）、
单元格渲染器（`getRenderer(Item)`），单元格可编辑性（`isCellEditable(Item)`），单元格编辑器（`getEditor(Item)`）等。

许多列信息是预定义的，因此创建新的列通常没有必要。

如果集合的子元素是 `GenericDomValue` 对象，通常可以直接在表格中编辑它们。
为此，可以使用 [`StringColumnInfo`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/StringColumnInfo.java)、[`BooleanColumnInfo`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/BooleanColumnInfo.java)，或更通用的 [`GenericValueColumnInfo`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/GenericValueColumnInfo.java)。
然而，这样的集合很少见。

更常见的是，集合元素更复杂，具有多个 `GenericDomValue` 子元素。
在这种情况下，为每个子元素创建一列使用 [`ChildGenericValueColumnInfo<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/ChildGenericValueColumnInfo.java)。
它需要一个 [`DomFixedChildDescription`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/reflect/DomFixedChildDescription.java)（来自 DOM 反射），一个渲染器和一个编辑器。

主渲染器选项是 `DefaultTableCellRenderer` 和 IntelliJ 平台的 [`BooleanTableCellRenderer`](%gh-ic%/platform/core-ui/src/ui/BooleanTableCellRenderer.java)。
编辑器与简单的 DOM 控件非常相似：[`BooleanTableCellEditor`](%gh-ic%/platform/util/ui/src/com/intellij/ui/BooleanTableCellEditor.java)，`DefaultCellEditor(JTextField)`，[`ComboTableCellEditor`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/ComboTableCellEditor.java) 等。
`DomUIFactory.createCellEditor()` 会自动创建适当的编辑器（包括 `PsiClass` 的编辑器）。

集合控件绑定到 [`DomTableView`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomTableView.java)。
它有一个工具栏，包含 <control>Add</control> 和 <control>Delete</control> 按钮。
为了自定义工具栏位置，重写 `DomTableView.getToolbarPosition()`。
可选地，在 `DomCollectionControl.createAdditionActions()` 中提供自定义添加操作（建议扩展 `ControlAddAction`）。
如果只有一个添加操作，<control>Add</control> 按钮会调用它；如果有多个，则按钮会显示下拉菜单。
为了更改移除行为，重写 `DomCollectionControl.doRemove(List<T>)` 方法。

如果 `DomCollectionControl.isEditable()` 返回 `true`，工具栏也将具有 <control>Edit</control> 按钮。
为了实现其行为，重写 `DomCollectionControl.doEdit(T)`。
如果将非空 `helpId` 参数传递给 `DomTableView` 构造函数，工具栏也将具有 <control>Help</control> 按钮。

如果集合为空，`DomTableView` 可以显示由 `DomTableView.getEmptyPaneText()` 返回的文本，而不是空表格。

为了在控件中添加自定义弹出菜单，请在构造之后调用 `DomTableView.installPopup()`，并传入一个包含弹出操作的 [`DefaultActionGroup`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/DefaultActionGroup.java)。

表格支持单行或多重（默认）行选择。
为了更改此行为，重写 `DomTableView.allowMultipleRowsSelection()`。

![CollectionControl](collectioncontrol.gif)

## UI 组织 {id="ui-organization"}

为了创建基于 DOM 的 UI 表单，扩展
[`BasicDomElementComponent`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/BasicDomElementComponent.java),
并将其构造函数传递一个 DOM 元素。
然后将一个 IntelliJ IDEA GUI 设计器表单绑定到子类，并在该处设计表单。
确保绑定到 DOM 控件的组件具有正确的类型。
最后，在类构造函数中创建 DOM 控件，并将其绑定到组件上。

另一种方式是，DOM 可以为 `GenericDomValue` 子元素的 `DomElement` 自动创建控件并进行绑定。
将组件字段命名为元素子元素的 getter 名称，可选地加上 `my` 前缀，并在构造函数中调用 `bindProperties()`。
考虑以下 DOM 接口：

```java
public interface Converter extends DomElement {
  GenericDomValue<String> getConverterId();
  GenericDomValue<PsiClass> getConverterClass();
}
```

在这种情况下，UI 表单类可以如下所示：

```java
public class ConverterComponent extends BasicDomElementComponent<Converter> {
  private JPanel myRootPane;
  private TextPanel myConverterId;
  private PsiClassPanel myConverterClass;

  public ConverterComponent(Converter domElement) {
    super(domElement);
    bindProperties();
  }
}
```

该类中的所有字段都与 GUI 表单中的控件绑定。

为了提供一个支持绑定和撤销的自定义文件编辑器，
实现 [`FileEditorProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorProvider.java)
需要扩展 [`PerspectiveFileEditorProvider`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/PerspectiveFileEditorProvider.java)。
在提供者中创建一个 [`DomFileEditor`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ui/DomFileEditor.java) 实例，并将其传入一个 `BasicDomElementComponent`。
要创建一个带有顶部标题的编辑器（如 EJB 和 JSF 编辑器），请使用静态 `DomFileEditor.createDomFileEditor()` 方法。
`DomFileEditor` 会监听对应给定 DOM 元素的文档所有变更，并在撤销操作时刷新组件。
要监听其他文档的变更，请使用 `addWatchedDocument()`、`removeWatchedDocument()`、`addWatchedElement()` 和 `removeWatchedElement()` 方法（属于 `DomFileEditor`）。
