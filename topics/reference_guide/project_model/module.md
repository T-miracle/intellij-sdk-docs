<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 模块

<tldr>

**产品帮助**：[模块](https://www.jetbrains.com/help/idea/modules.html)

</tldr>

<link-summary>模块代表项目的一个单元。</link-summary>

模块是功能的独立单元，可以独立运行、测试和调试。
模块包含源代码、构建脚本、单元测试、部署描述符等。

## 模块组件 {id="module-components"}

### 内容根目录 {id="content-roots"}

一个内容根目录（[`ContentEntry`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentEntry.java)）是其文件属于模块的目录（源代码、资源等）。
一个内容根目录定义了模块的文件系统边界——只有内容根目录下的文件才被视为属于该模块。
每个目录只能属于一个模块；不可能在多个模块之间共享一个内容根目录。
一个模块可以拥有多个内容根目录。

在每个内容根目录内，可以指定特定的子目录为 [源根](#source-roots) 或 [排除根](#exclude-roots)。
两者都表示为 [`ContentFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentFolder.java) 的子接口。

### 源根目录 {id="source-roots"}

一个源根目录（[`SourceFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/SourceFolder.java)）标记了内容根目录内的一个目录，该目录包含源文件或资源文件。
一个内容根目录可以包含多个源根目录。
源根目录可以有不同的类型：常规源根目录、测试源根目录、资源根目录、测试资源根目录等。
所有根类型共享一个 `SourceFolder` 接口——它们通过其 [`JpsModuleSourceRootType`](%gh-ic%/jps/model-api/src/org/jetbrains/jps/model/module/JpsModuleSourceRootType.java) 进行区分，而不是通过不同的类。

在 IntelliJ IDEA 中，源根目录被用作包层次结构的根。
位于源根目录下的 Java 类将属于根包。
源根目录也可以用于实现更精细的依赖检查。
常规源根目录下的代码不能依赖于测试源根目录下的代码。

> 并非所有基于 IntelliJ 平台的 IDE 都使用源根目录。

### 排除根目录 {id="exclude-roots"}

一个排除根（[`ExcludeFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ExcludeFolder.java)）标记了一个内容根目录内的目录，其内容将被排除在索引、代码补全、搜索、导航和编译之外。
典型用途包括构建输出目录、生成文件或不应被 IDE 处理的大型数据目录。

### 顺序条目 {id="order-entries"}

模块的依赖项，存储在一个有序列表中。
一个依赖项可以是针对一个 [SDK](sdk.md)、一个 [库](library.md) 或另一个模块的引用。

### 面向特性（Facets） {id="facets"}

以专用 [面板](facet.md) 表示的框架特定配置条目列表。

### 其他 {id="other"}

除此之外，模块还可以存储其他设置，例如模块特定的 [SDK](sdk.md)、编译输出路径设置等。
插件可以通过创建面元（facets）或模块级组件来存储与模块相关的额外数据。

## 模块的使用 {id="working-with-modules"}

<include from="project.md" element-id="useWorkspaceModelAPI"/>

IntelliJ 平台提供了多个类和接口，用于处理模块：

* [`Module`](%gh-ic%/platform/core-api/src/com/intellij/openapi/module/Module.java)
* [`ModuleUtil`](%gh-ic%/platform/lang-api/src/com/intellij/openapi/module/ModuleUtil.java) 和 [`ModuleUtilCore`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/module/ModuleUtilCore.java)
* [`ModuleManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/module/ModuleManager.kt)
* [`ModuleRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootManager.java)
* [`ModuleRootModel`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootModel.java)
* [`ModifiableModuleModel`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/module/ModifiableModuleModel.java)
* [`ModifiableRootModel`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModifiableRootModel.java)
* [`ContentEntry`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentEntry.java)
* [`ContentFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ContentFolder.java)
* [`SourceFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/SourceFolder.java)
* [`ExcludeFolder`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ExcludeFolder.java)

本节讨论如何完成与模块管理相关的常见任务。

请参阅 [修改项目结构](project.md#changing-the-project-structure) 以获取有关修改项目/模块结构的信息。

### 如何获取项目包含的模块列表？ {id="how-do-i-get-a-list-of-modules-the-project-includes"}

使用 `ModuleManager.getModules()` 方法。

### 如何获取模块的依赖项和类路径？ {id="how-do-i-get-dependencies-and-classpath-of-a-module"}

_顺序条目_ 包括模块使用的 SDK、库和其他模块。
在 IntelliJ IDEA UI 中，模块的顺序条目显示在 <control>Dependencies</control> 选项卡的 <control>Project Structure</control> 对话框中。

要探索模块依赖关系，请使用 [`OrderEnumerator`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/OrderEnumerator.java)。

以下代码片段展示了如何获取模块的类路径（所有依赖项的类根路径）：

```java
VirtualFile[] roots = ModuleRootManager.getInstance(module).orderEntries().classes().getRoots();
```

### 如何获取模块使用的 SDK？ {id="how-do-i-get-the-sdk-the-module-uses"}

使用 `ModuleRootManager.getSdk()` 方法。
此方法返回 [`Sdk`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/projectRoots/Sdk.java) 类型的值。

以下代码片段说明了如何获取指定模块所使用的 SDK 的详细信息：

```java
ModuleRootManager moduleRootManager = ModuleRootManager.getInstance(module);
Sdk sdk = moduleRootManager.getSdk();
String jdkInfo = "Module: " + module.getName() +
    " SDK: " + sdk.getName() +
    " SDK version: " + sdk.getVersionString() +
    " SDK home directory: " + sdk.getHomePath();
```

### 我该如何获取当前模块直接依赖的模块列表？ {id="how-do-i-get-a-list-of-modules-on-which-this-module-directly-depends"}

使用 `ModuleRootManager.getDependencies()` 方法获取 `Module` 类型值的数组，或使用 `ModuleRootManager.getDependencyModuleNames()` 获取模块名称的数组。
为了更清楚，考虑以下代码片段：

```java
ModuleRootManager moduleRootManager = ModuleRootManager.getInstance(module);
Module[] dependentModules = moduleRootManager.getDependencies();
String[] dependentModulesNames = moduleRootManager.getDependencyModuleNames();
```

### 我该如何获取依赖于当前模块的模块列表？ {id="how-do-i-get-a-list-of-modules-that-depend-on-this-module"}

使用 `ModuleManager.getModuleDependentModules(module)` 方法。

注意 `ModuleManager.isModuleDependent()` 也会检查某个模块（*module1*）是否依赖于另一个指定的模块（*module2*），具体如下：

```java
boolean isDependent = ModuleManager.getInstance(project).isModuleDependent(module1, module2);
```

### 我该如何获取指定文件或 PSI 元素所属的模块？ {id="how-do-i-get-a-module-to-which-the-specified-file-or-psi-element-belongs"}

* 要获取指定文件所属的项目模块，请使用 `ModuleUtil.findModuleForFile()` 静态方法。

  为了更清楚，考虑以下代码片段：

```java
String pathToFile = "/Users/john/plugins/myPlugin/src/MyAction.java";
VirtualFile virtualFile = LocalFileSystem.getInstance().findFileByPath(pathToFile);
Module module = ModuleUtil.findModuleForFile(virtualFile, myProject);
String moduleName = module == null ? "Module not found" : module.getName();
```

* 要获取指定 [PSI 元素](psi_elements.md) 所属的项目模块，请使用 `ModuleUtil.findModuleForPsiElement()` 方法。

### 存储对模块的引用 {id="storing-a-reference-to-a-module"}

使用 [`ModulePointer`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/module/ModulePointer.java) 以实例或名称存储对 `Module` 的引用。
`Module` 的删除或重命名将被自动跟踪。

### 访问模块根路径 {id="accessing-module-roots"}

模块根路径的信息可通过 [`ModuleRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootManager.java) 获取。
例如，以下代码片段展示了如何访问模块的内容根路径：

```java
VirtualFile[] contentRoots = ModuleRootManager.getInstance(module).getContentRoots();
```

### 检查文件或目录是否属于模块源根 {id="checking-belonging-to-a-module-source-root"}

为了检查虚拟文件或目录是否属于模块源根，使用 `ProjectFileIndex.getSourceRootForFile()` 方法。
如果该文件或目录不属于项目中任何模块的源根，此方法将返回 `null`。

```java
VirtualFile moduleSourceRoot = ProjectRootManager.getInstance(project).getFileIndex().getSourceRootForFile(virtualFileOrDirectory);
```

### Java：编译输出属性 {id="java-compiler-output-properties"}

通过给定的 `Module` 实例获取 [`CompilerModuleExtension`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/CompilerModuleExtension.java)，以访问与 <control>Compiler Output</control> 路径相关的属性。

## 接收模块变更通知 {id="receiving-notifications-about-module-changes"}

为了接收有关模块变更（模块被添加、删除或重命名）的通知，请使用 [消息总线](messaging_infrastructure.md) 和 `ProjectTopics.MODULES` 主题：

```java
project.getMessageBus().connect().subscribe(
    ProjectTopics.MODULES,
    new ModuleListener() {
      @Override
      public void moduleAdded(@NotNull Project project, @NotNull Module module) {
        // action
      }
    });
```

[声明式注册](plugin_listeners.md) 也可单独使用。
