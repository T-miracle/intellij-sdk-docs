<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 修改项目视图结构

<link-summary>修改项目视图教程。</link-summary>

本教程旨在说明如何通过编程方式修改项目树结构视图的外观。

本主题描述了 [treeStructureProvider](%gh-sdk-samples-master%/tree_structure_provider) 示例插件。

下面的步骤展示了如何过滤并仅保留项目视图面板中的文本文件和目录。

其他使用场景包括：
- 对相关条目进行分组/嵌套，例如 [GUI 设计器](https://www.jetbrains.com/help/idea/gui-designer-basics.html) <path>.form</path> 文件及其相关的绑定类（[`FormMergerTreeStructureProvider`](%gh-ic%/plugins/ui-designer/src/com/intellij/uiDesigner/projectView/FormMergerTreeStructureProvider.java)）。
- 提供额外的“嵌套”节点，例如 自定义归档文件的内容

## 实现自定义 `TreeStructureProvider` {id="implement-custom-treestructureprovider"}

为了提供自定义结构视图行为，需实现 [`TreeStructureProvider`](%gh-ic%/platform/editor-ui-api/src/com/intellij/ide/projectView/TreeStructureProvider.java) 并在 `modify()` 方法中加入节点过滤逻辑。
如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

下面的例子展示了如何过滤掉项目视图中除对应文本文件和目录外的所有节点。

```java
```
{src="tree_structure_provider/src/main/java/org/intellij/sdk/treeStructureProvider/TextOnlyTreeStructureProvider.java" include-symbol="TextOnlyTreeStructureProvider"}

## 注册自定义 `TreeStructureProvider` {id="register-custom-treestructureprovider"}

将 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.treeStructureProvider"/></include> 的实现注册到 [plugin.xml](%gh-sdk-samples-master%/tree_structure_provider/src/main/resources/META-INF/plugin.xml) 中

```xml
<extensions defaultExtensionNs="com.intellij">
  <treeStructureProvider implementation="org.intellij.sdk.treeStructureProvider.TextOnlyTreeStructureProvider"/>
</extensions>
```

## 编译并运行插件 {id="compile-and-run-the-plugin"}

请参阅 [代码示例](code_samples.md) 了解如何设置和运行插件。

完成上述步骤后，项目视图中仅显示项目所属的文本文件和目录。

![文本文件](text_only.png)
