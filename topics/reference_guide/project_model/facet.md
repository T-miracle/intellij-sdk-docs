<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 模块配置（Facet）

<link-summary>了解如何使用 Facet 表示模块中框架或技术的配置。</link-summary>

<tldr>

**产品帮助**：[面向特性（Facets）](https://www.jetbrains.com/help/idea/facet-page.html)，[添加框架（facet）](https://www.jetbrains.com/help/idea/adding-support-for-frameworks-and-technologies.html)

</tldr>

Facet 表示模块中某个框架或技术的配置。
一个模块可以包含多个 Facet。
例如，Spring 框架特定的配置存储在专用的 [Spring facet](https://www.jetbrains.com/help/idea/spring-projects.html) 中。

## 工作与 facet {id="working-with-facets"}

<include from="project.md" element-id="useWorkspaceModelAPI"/>

### 管理 facet {id="managing-facets"}

要创建、搜索并访问模块的 facet 列表，请使用 [`FacetManager`](%gh-ic%/platform/lang-core/src/com/intellij/facet/FacetManager.java)。

### 基于 facet 的工具窗口 {id="facet-based-tool-window"}

依赖于给定面（facet）存在的 [工具窗口](tool_windows.md) 可通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.facet.toolWindow"/></include> 注册。

## facet 基础知识示例 {id="facet-basics-sample"}

参阅 [扩展基础](%gh-sdk-samples-master%/facet_basics) 示例插件项目。
