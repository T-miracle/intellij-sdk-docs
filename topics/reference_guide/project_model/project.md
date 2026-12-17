<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 项目

<link-summary>项目及其结构的简介。获取和修改项目设置。</link-summary>

<tldr>

**产品帮助**：[配置项目](https://www.jetbrains.com/help/idea/working-with-projects.html)

</tldr>

> IntelliJ 平台 SDK 中的每一个功能都是在项目的上下文中完成的。

IntelliJ 平台将项目配置数据存储在 XML 文件中。
这些文件的列表取决于所选择的 [项目格式](https://www.jetbrains.com/help/idea/creating-and-managing-projects.html#project-formats)：

<tabs>
<tab title="基于目录的">

项目和工作区设置存储在 <path>\$project_home_directory\$/.idea</path> 目录下的多个 XML 文件中。
每个 XML 文件负责一组特定的设置，其名称可识别为：<path>projectCodeStyle.xml</path>、<path>encodings.xml</path>、<path>vcs.xml</path> 等。
对于基于文件的格式项目，<path>.iml</path> 文件描述模块。

</tab>

<tab title="基于文件的（传统）">

对于基于文件的格式项目（旧版），项目本身的核心信息（例如组件模块的位置，编译设置等）存储在 <path>\$project_name\$.ipr</path> 文件中。
项目包含的模块信息存储在 <path>\$module_name\$.iml</path> 文件中。
每个模块都会创建对应的模块文件。

</tab>
</tabs>

注意，直接访问项目文件并非加载或保存设置所必需。
请参阅 [组件状态的持久化](persisting_state_of_components.md) 以获取更多信息。

## 项目操作 {id="working-with-projects"}

<snippet id="useWorkspaceModelAPI">

> [](workspace_model.md) API 自 2024.2 版本起可供第三方插件使用，建议优先使用 [项目模型](project_model.md) API。
>
> 参阅 [](workspace_model.md#interoperability) 和 [](workspace_model_usages.md)。
>
{title="工作区模型 API（2024.2 及更高版本）" style="note"}

</snippet>

为了操作项目和项目文件，可使用以下类和接口：

* [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java)
* [`ProjectRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectRootManager.java)
* [`ProjectManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManager.java)
* [`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java)

其他用于操作项目模型的类位于 [`projectModel-api.openapi`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi) 包中。
关于 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java)、[`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java) 和 [`Application`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java) 概念的基本 API 类和接口位于 [`core-api.openapi`](%gh-ic%/platform/core-api/src/com/intellij/openapi) 包中。

### 如何获取一个 `Project` 实例？ {id="how-to-get-a-project-instance"}

一个 Project 实例可以在多个上下文中获取：

| 上下文                    | API                                                                                                                                                                                                                                                      |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [操作](action_system.md) | <p>[`AnActionEvent.getProject()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java)</p><p>[`DataContext.getData(CommonDataKeys.PROJECT)`](%gh-ic%/platform/core-ui/src/openapi/actionSystem/DataContext.java)</p> |
| [编辑器](editor_basics.md) | [`Editor.getProject()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Editor.java)                                                                                                                                                      |
| [模块](module.md)        | [`Module.getProject()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)                                                                                                                                                           |
| [PSI](psi.md)              | [`PsiElement.getProject()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java)                                                                                                                                                              |
| [测试](testing_plugins.md) | [`IdeaProjectTestFixture.getProject()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/IdeaProjectTestFixture.java)                                                                                                              |

也可以在通用上下文中获取项目：
* 从 [`VirtualFile`](virtual_file.md) 获取项目：
  * [`ProjectLocator.guessProjectForFile(VirtualFile)`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/ProjectLocator.kt) - 返回包含给定文件的任意项目。
  * [`ProjectLocator.getProjectsForFile(VirtualFile)`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/ProjectLocator.kt) - 返回给定文件所属的项目列表。
* 当前打开项目列表：[`ProjectManager.getOpenProjects()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManager.java)

### 获取项目中所有模块的源根列表 {id="getting-a-list-of-source-roots-for-all-modules-in-a-project"}

使用 `ProjectRootManager.getContentSourceRoots()` 方法。
为了说明这一点，考虑以下代码片段：

```java
String projectName = project.getName();
VirtualFile[] vFiles = ProjectRootManager.getInstance(project)
    .getContentSourceRoots();
String sourceRootsList = Arrays.stream(vFiles)
    .map(VirtualFile::getUrl)
    .collect(Collectors.joining("\n"));
Messages.showInfoMessage("Source roots for the " + projectName +
    " plugin:\n" + sourceRootsList, "Project Properties");
```

### 检查文件是否属于某个项目 {id="checking-if-a-file-belongs-to-a-project"}

使用 [`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java) 获取此信息：

```java
ProjectFileIndex projectFileIndex =
    ProjectRootManager.getInstance(project).getFileIndex();
```

### 获取文件或目录所属的内容或源根 {id="getting-the-content-or-source-root-to-which-a-file-or-directory-belongs"}

使用 `ProjectFileIndex.getContentRootForFile()` 和 `ProjectFileIndex.getSourceRootForFile()` 方法。
例如：

```java
VirtualFile moduleContentRoot = ProjectRootManager.getInstance(project)
    .getFileIndex().getContentRootForFile(virtualFileOrDirectory);
VirtualFile moduleSourceRoot = ProjectRootManager.getInstance(project)
    .getFileIndex().getSourceRootForFile(virtualFileOrDirectory);
```

注意，如果文件或目录不属于项目中任何模块的源根，该方法将返回 `null`。

### 检查文件或目录是否与项目库相关 {id="checking-whether-a-file-or-directory-is-related-to-the-project-libraries"}

[`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java) 提供了一系列方法，用于检查指定文件是否属于项目库类或库源：
* `isLibraryClassFile()`：如果指定的 `virtualFile` 是编译后的类文件，则返回 `true`。
* `isInLibraryClasses()`：如果指定的 `virtualFileOrDirectory` 属于库类，则返回 `true`。
* `isInLibrarySource()`：如果指定的 `virtualFileOrDirectory` 属于库源，则返回 `true`。

### 获取项目 SDK {id="getting-the-project-sdk"}

默认情况下，项目模块使用项目 SDK。
可选地，你可以为每个模块配置单独的 SDK。
请参阅 [SDK](sdk.md) 以获取更多详情。

## 修改项目结构 {id="changing-the-project-structure"}

用于修改项目结构的工具类位于包 [`projectModel-impl.openapi`](%gh-ic%/platform/projectModel-impl/src/com/intellij/openapi) 中。
其 [`roots`](%gh-ic%/platform/projectModel-impl/src/com/intellij/openapi/roots) 子包包含用于项目和模块源根操作的实例和工具，包括 [`ModuleRootModificationUtil`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootModificationUtil.java) 和 [`ProjectRootUtil`](%gh-ic%/platform/projectModel-impl/src/com/intellij/openapi/projectRoots/impl/ProjectRootUtil.java)。
项目结构的变更需要在 [写操作](threading_model.md#write-actions) 中进行。

请参阅 [项目模型](%gh-sdk-samples-master%/project_model/src/main/java/org/intellij/sdk/project/model/ModificationAction.java) 代码示例，了解如何实现项目结构的修改。

## 接收有关项目结构变更的通知 {id="receiving-notifications-about-project-structure-changes"}

为了接收有关项目结构变更（如模块或库的添加或移除、模块依赖关系的更改等）的通知，请使用 [消息总线](messaging_infrastructure.md) 和 `ProjectTopics.PROJECT_ROOTS` 主题：

```java
project.getMessageBus().connect().subscribe(
    ProjectTopics.PROJECT_ROOTS,
    new ModuleRootListener() {
      @Override
      public void rootsChanged(@NotNull ModuleRootEvent event) {
        // action
      }
    });
```

[声明式注册](plugin_listeners.md) 也可单独使用。

该事件仅通知有变更发生；若需要了解变更的具体内容，应保留项目结构模型相关状态的副本，并将其与变更后的状态进行比较。

## 接收有关项目关闭/打开事件的通知 {id="receiving-notification-about-project-closeopen-events"}

使用 [`ProjectManagerListener`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/project/ProjectManagerListener.java) [监听器](plugin_listeners.md) 或 [项目打开活动](plugin_components.md#project-open)。
