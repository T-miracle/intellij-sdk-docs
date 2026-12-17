<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 项目视图

<link-summary>修改项目视图节点的表示方式。</link-summary>

<tldr>

**产品帮助**：[项目工具窗口](https://www.jetbrains.com/help/idea/project-tool-window.html)

</tldr>

* [](tree_structure_view.md)

## 装饰项目视图节点 {id="decorating-project-view-nodes"}

插件开发者可以修改项目视图中节点的表示方式。
例如，可以根据模块类型更改模块节点的图标，也可以在 Python Jupyter 目录旁显示 URL 和服务器路径作为位置信息。

为了修改项目视图节点的表示，需实现
[`ProjectViewNodeDecorator`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/projectView/ProjectViewNodeDecorator.kt)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectViewNodeDecorator"/></include> 中注册它。
从接口来看，仅需实现 `decorate()` 方法以修改 `ProjectViewNode`。

为了在特定事件中更新节点表示，使用
[`ProjectView.refresh()`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/projectView/ProjectView.java).
