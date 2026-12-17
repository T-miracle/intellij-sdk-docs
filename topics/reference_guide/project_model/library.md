<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 库

<link-summary>访问和管理库。</link-summary>

<tldr>

**产品帮助**：[库](https://www.jetbrains.com/help/idea/library.html)

</tldr>

库是模块依赖的编译代码归档（例如 JAR 文件）。

一种特定类型的程序化定义库是 [预定义库](#predefined-libraries)。

## 库类型 {id="library-types"}

IntelliJ 平台支持三种类型的库：

### 模块库 {id="module-library"}

库类仅在该模块中可见，库信息记录在模块的 <path>.iml</path> 文件中。

### 项目库 {id="project-library"}

库类在项目范围内可见，库信息记录在 <path>.idea/libraries</path> 目录下或项目 <path>.ipr</path> 文件中。

### 全局库 {id="global-library"}

库信息记录在 <path>applicationLibraries.xml</path> 文件中，位于 <path>\$USER_HOME\$/.IntelliJIdea/config/options</path> 目录下。
全局库与项目库类似，但对不同项目可见。

## 使用库的相关操作 {id="working-with-libraries"}

<include from="project.md" element-id="useWorkspaceModelAPI"/>

包 [`com.intellij.openapi.roots.libraries`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries) 提供了处理项目库和 JAR 文件的功能。

### 获取模块依赖库 {id="getting-module-dependency-libraries"}

要获取模块依赖的库列表，请使用 `OrderEnumerator.forEachLibrary` 如下。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val libraryNames = mutableListOf<String>()
ModuleRootManager.getInstance(module).orderEntries()
  .forEachLibrary {
    libraryNames.addIfNotNull(it.name)
    true
  }
Messages.showInfoMessage(
  libraryNames.joinToString("\n"),
  "Libraries in Module"
)
```

</tab>
<tab title="Java" group-key="java">

```java
List<String> libraryNames = new ArrayList<>();
ModuleRootManager.getInstance(module).orderEntries()
  .forEachLibrary(library -> {
    String libraryName = library.getName();
    if (libraryName != null) {
      libraryNames.add(libraryName);
    }
    return true;
  });
Messages.showInfoMessage(
  StringUtil.join(libraryNames, "\n"),
  "Libraries in Module"
);
```

</tab>
</tabs>

该示例代码会输出指定模块所依赖的库列表。

### 获取所有库的列表 {id="getting-a-list-of-all-libraries"}

为了管理应用和项目库的列表，请使用 [`LibraryTable`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/LibraryTable.java)。
应用级库表列表通过调用 [`LibraryTablesRegistrar.getLibraryTable()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/LibraryTablesRegistrar.java) 访问，而项目级库表列表则通过 `LibraryTablesRegistrar.getLibraryTable(Project)` 访问。
通过 `LibraryTable.getLibraries()` 获取其中的库列表。

要获取给定模块中定义的所有模块库列表，请使用 [`OrderEntryUtil`](%gh-ic%/platform/projectModel-impl/src/com/intellij/openapi/roots/impl/OrderEntryUtil.java) 中的 API：

```kotlin
OrderEntryUtil.getModuleLibraries(ModuleRootManager.getInstance(module))
```

### 获取库内容 {id="getting-the-library-content"}

[`Library`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/libraries/Library.java) 提供了 `getUrls()` 方法，用于获取库包含的源根和类列表。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val roots = StringBuilder()
roots.appendLine("The ${lib.name} library includes:")
roots.appendLine("Sources:")
for (sourcesUrl in lib.getUrls(OrderRootType.SOURCES)) {
  roots.appendLine(sourcesUrl)
}
roots.appendLine("Classes:")
for (classesUrl in lib.getUrls(OrderRootType.CLASSES)) {
  roots.appendLine(classesUrl)
}
Messages.showInfoMessage(roots.toString(), "Library Info")
```

</tab>
<tab title="Java" group-key="java">

```java
StringBuilder roots = new StringBuilder();
roots.append("The " + lib.getName() + " library includes:\n");
 roots.append("Sources:\n");
for (String sourcesUrl : lib.getUrls(OrderRootType.SOURCES)) {
  roots.append(sourcesUrl).append("\n");
}
roots.append("Classes:\n");
for (String classesUrl : lib.getUrls(OrderRootType.CLASSES)) {
  roots.append(classesUrl).append("\n");
}
Messages.showInfoMessage(roots.toString(), "Library Info");
```

</tab>
</tabs>

### 创建一个库 {id="creating-a-library"}

对于模块级库，使用 [`ModuleRootModificationUtil`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ModuleRootModificationUtil.java) 中的简化 API 通过单个 API 调用添加一个库。
这些 API 的使用示例可以在 [项目模型](%gh-sdk-samples-master%/project_model/src/main/java/org/intellij/sdk/project/model/ModificationAction.java) 代码示例中找到。

<procedure title="创建库的步骤">

1. 获取一个 [写操作](threading_model.md#write-actions)。
2. 获取库表并将其添加到该表中。
   根据库的层级选择以下之一：
    * `LibraryTablesRegistrar.getInstance().getLibraryTable()`
    * `LibraryTablesRegistrar.getInstance().getLibraryTable(Project)`
    * `ModuleRootManager.getInstance(module).getModifiableModel().getModuleLibraryTable()`
3. 通过调用 `LibraryTable.createLibrary()` 创建库。
4. 向库中添加内容（见下文）。
5. 对于模块级库，提交由 `ModuleRootManager.getInstance(module).getModifiableModel()` 返回的可修改模型。

</procedure>

### 添加内容或修改库 {id="adding-contents-or-modifying-a-library"}

<procedure title="添加/修改库根路径">

1. 获取一个 [写操作](threading_model.md#write-actions)。
2. 使用 `Library.getModifiableModel()` 获取库的 **可修改模型**。
3. 使用如 `Library.ModifiableModel.addRoot()` 等方法执行必要的变更。
4. 使用 `Library.ModifiableModel.commit()` 提交模型。

</procedure>

### 向模块添加库依赖 {id="adding-a-library-dependency-to-a-module"}

从一个 [写操作](threading_model.md#write-actions) 下使用 `ModuleRootModificationUtil.addDependency(Module, Library)`。

### 检查属于库的归属 {id="checking-belonging-to-a-library"}

[`ProjectFileIndex`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectFileIndex.java) 提供了若干方法，可用于检查指定文件是否属于项目库类或库源。

* 用于检查指定虚拟文件是否为编译后的类文件
  ```kotlin
    ProjectFileIndex.isLibraryClassFile(virtualFile)
  ```
* 用于检查指定虚拟文件或目录是否属于库类
  ```kotlin
    ProjectFileIndex.isInLibraryClasses(virtualFileorDirectory)
  ```
* 用于检查指定虚拟文件或目录是否属于库源
  ```kotlin
    ProjectFileIndex.isInLibrarySource(virtualFileorDirectory)
  ```

参阅 [项目模型](%gh-sdk-samples-master%/project_model/src/main/java/org/intellij/sdk/project/model/ProjectFileIndexSampleAction.java) 示例插件，了解上述方法如何应用。

关于库的更多详情请参阅 [插件模型](%gh-sdk-samples-master%/project_model/src/main/java/org/intellij/sdk/project/model/LibrariesAction.java) 代码示例。

## 预定义库 {id="predefined-libraries"}

[`AdditionalLibraryRootsProvider`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/AdditionalLibraryRootsProvider.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.additionalLibraryRootsProvider"/></include> 中注册允许提供合成/预定义的库
在项目中使用（[`SyntheticLibrary`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/SyntheticLibrary.java)）而无需将其暴露在模型中。
默认情况下，它们也会从 UI 中隐藏。
