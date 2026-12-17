<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 14. 结构视图工厂

<link-summary>一个结构视图工厂的示例实现，为结构工具窗口添加了一个简单的语言文件结构。</link-summary>

<tldr>

**引用**: [](structure_view.md)

**代码**：[`SimpleStructureViewFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewFactory.java)，
[`SimpleStructureViewModel`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewModel.java),
[`SimpleStructureViewElement`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewElement.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

结构视图可以针对特定文件类型进行定制。
创建一个结构视图工厂，可使任意文件在 <control>Structure</control> 工具窗口中显示结构，或通过调用 <ui-path>Navigate | File Structure</ui-path> 实现当前编辑器中各项之间的便捷导航。

## 定义一个结构视图工厂 {id="define-a-structure-view-factory"}

[`SimpleStructureViewFactory`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewFactory.java)
实现 [`PsiStructureViewFactory`](%gh-ic%/platform/editor-ui-api/src/com/intellij/lang/PsiStructureViewFactory.java)。
`getStructureViewBuilder()` 的实现复用了 IntelliJ 平台类 [`TreeBasedStructureViewBuilder`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/TreeBasedStructureViewBuilder.java)。
此时项目尚无法编译，直到 `SimpleStructureViewModel` 被 [下面实现](#define-a-structure-view-model)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewFactory.java" include-symbol="SimpleStructureViewFactory"}

## 定义一个结构视图模型 {id="define-a-structure-view-model"}

[`SimpleStructureViewModel`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewModel.java) 由实现 [`StructureViewModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureViewModel.java) 创建，它定义了标准结构视图中显示的数据模型。
它还扩展了 [`StructureViewModelBase`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureViewModelBase.java)，这是一个将模型与文本编辑器关联的实现。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewModel.java" include-symbol="SimpleStructureViewModel"}

## 定义一个结构视图元素 {id="define-a-structure-view-element"}

[`SimpleStructureViewElement`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewElement.java)
实现 [`StructureViewTreeElement`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/structureView/StructureViewTreeElement.java) 和 [`SortableTreeElement`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/util/treeView/smartTree/SortableTreeElement.java)。
`StructureViewTreeElement` 代表结构视图树模型中的一个元素。
`SortableTreeElement` 代表智能树中的一个项目，允许使用除可显示文本外的文本作为字母排序的键。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureViewElement.java" include-symbol="SimpleStructureViewElement"}

## 注册结构视图工厂 {id="register-the-structure-view-factory"}

`SimpleStructureViewFactory` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.structureViewExtension"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.psiStructureViewFactory
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleStructureViewFactory"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

打开 <path>test.simple</path> 文件并打开 <ui-path>View | Tool Windows | Structure</ui-path>。
IDE 现在支持 Simple 语言的结构视图：

![结构视图](structure_view.png)
