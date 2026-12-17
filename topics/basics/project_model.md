<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 项目模型

<link-summary>项目结构和组件的简介。</link-summary>

[//]: # (TODO: split into parts accordingly to the table of contents)

本主题基于 IntelliJ 平台讨论项目概念及相关主题，例如模块、库、特性和 SDK。

> [](workspace_model.md)API 自 2024.2 版本起可供第三方插件使用，建议优先使用该 API 而非项目模型 API。
> 参阅 [](workspace_model.md#interoperability) 和 [](workspace_model_usages.md)。
>
> 自 2020.3 版本起，已包含相关内部变更；
> 详情请参阅此 [博客文章](https://blog.jetbrains.com/platform/2020/10/new-implementation-of-project-model-interfaces-in-2020-3/)。
> 这不会影响任何正确使用项目模型 API 且不访问内部类的插件。
>
{style="note" title="工作区模型 API（2024.2 及更高版本）"}

## 项目模型层级结构 {id="project-model-hierarchy"}

项目模型将文件组织成一个四层层级结构：

1. **[项目](#project)** — 所有项目内容的顶层容器。
2. **[模块](#module)** — 项目中功能的独立单元。
   每个模块的根配置可通过 [`ModuleRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootManager.java) 获取。
3. **内容根目录**（[`ContentEntry`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentEntry.java)）—— 模块所拥有的磁盘目录，定义该模块文件系统的边界。
   一个模块可以拥有多个内容根目录。
4. **源根目录** 和 **排除根目录** —— 内容根目录内的指定子目录。
   由 [`SourceFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/SourceFolder.java) 和 [`ExcludeFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ExcludeFolder.java) 表示，
   两者均扩展 [`ContentFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentFolder.java)。
   详情请参阅 [](module.md)。

查询项目模型的关键入口点：

* [`ProjectRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectRootManager.java) — 项目范围内的根信息及变更通知。
* [`ModuleRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootManager.java) — 按模块访问内容条目、源根和顺序条目。
* [`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java) — 从 [`VirtualFile`](virtual_file.md) 快速查询其所属模块、内容根目录和源根目录类型。

## 项目 {id="project"}

<tldr>

**引用**: [](project.md)

**产品帮助**：[项目](https://www.jetbrains.com/help/idea/creating-and-managing-projects.html)

</tldr>

一个项目将项目的源代码、库和构建指令封装到一个单一的组织单元中。

> IntelliJ 平台 SDK 中的每一个功能都是在项目的上下文中完成的。

项目定义了被称为 [模块](#module) 和 [库](#library) 的集合。
根据项目的逻辑和功能需求，可以创建 _单模块_ 或 _多模块_ 项目。

## 模块 {id="module"}

<tldr>

**引用**: [](module.md)

**产品帮助**：[模块](https://www.jetbrains.com/help/idea/creating-and-managing-modules.html)

</tldr>

模块是功能的独立单元，可以独立运行、测试和调试。
模块包含源代码、构建脚本、单元测试、部署描述符等。

在项目中，每个模块可以使用特定的 [软件开发工具包（SDK）](#sdk) 或继承项目级别的 SDK 定义。
模块可以依赖项目中的其他模块。

## 库 {id="library"}

<tldr>

**引用**: [](library.md)

**产品帮助**：[库](https://www.jetbrains.com/help/idea/library.html)

</tldr>

一个库是编译代码的存档（例如 JAR 文件），模块依赖于这些库。
IntelliJ 平台支持三种类型的库：模块库、项目库和全局库。

## SDK

<tldr>

**引用**: [](sdk.md)

**产品帮助**：[SDK](https://www.jetbrains.com/help/idea/sdk.html)

</tldr>

每个项目都使用一个软件开发工具包（SDK）。
对于 Java 项目，SDK 称为 JDK（Java 开发工具包）。

SDK 决定项目使用哪个 API 库进行构建。
对于多模块项目，项目 SDK 默认为项目内所有 [模块](#module) 共享。
可选地，项目可以为每个模块配置单独的 SDK。

## 模块配置（Facet） {id="facet"}

<tldr>

**引用**: [](facet.md)

**产品帮助**：[面向特性（Facets）](https://www.jetbrains.com/help/idea/facet-page.html)

</tldr>

一个 facet 代表与特定框架或技术相关的特定配置，属于 [模块](#module)。
一个模块可以包含多个 Facet。

## 配置 {id="configuration"}

<tldr>

**产品帮助**：[项目结构](https://www.jetbrains.com/help/idea/project-settings-and-structure.html)

</tldr>

用户可以在 <control>Project Structure</control> 对话框中配置上述所有实体。

使用 [`ProjectSettingsService`](%gh-ic%/platform/lang-api/src/com/intellij/openapi/roots/ui/configuration/ProjectSettingsService.java) 程序化地打开相关条目。
