<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license found in the LICENSE file. -->

# Kotlin Notebook 集成

<link-summary>使用 Kotlin Notebook 进行交互式 IntelliJ 平台开发。</link-summary>
<primary-label ref="2025.2"/>

<tldr id="tldr">

**GitHub**: [Kotlin Notebook IntelliJ 平台](https://github.com/Kotlin/kotlin-notebook-intellij-platform)

**示例**：[Kotlin Notebook IntelliJ 平台示例](https://github.com/Kotlin/kotlin-notebook-intellij-platform/tree/master/examples)

**JetBrains 平台论坛**：[Kotlin Notebook](https://platform.jetbrains.com/c/intellij-platform/kotlin-notebook/25) 分类

</tldr>

<snippet id="kotlinNotebookSunset">

> Kotlin Notebook 从 IntelliJ IDEA 2026.2 版本开始将被逐步淘汰。
> 详情请参阅 [博客文章](https://blog.jetbrains.com/idea/2026/06/kotlin-notebook-sunset/)。
>
{style="warning"}

</snippet>

Kotlin Notebook 对 IntelliJ 平台的集成使得开发者可以在笔记本环境中直接进行 IntelliJ 平台 API 的交互式开发和实验。
该集成允许开发者在当前 IDE 运行时中执行 IntelliJ 平台代码，消除了传统插件项目设置、编译和部署相关的障碍。

与 Jupyter Notebooks 类似，Kotlin Notebook 提供了一个可执行代码单元的交互式平台，用于原型设计、测试和探索 IntelliJ 平台功能。

## 入门 {id="getting-started"}

开始使用 IntelliJ 平台集成的方法如下：

<procedure>

1. 在项目中创建一个新的 Kotlin 笔记本文件（`.ipynb`），或使用 <shortcut>⌘⇧N</shortcut> 在 macOS 上，或在 Windows/Linux 上使用 <shortcut>Ctrl+Shift+N</shortcut>。
2. **重要**：在笔记本工具栏中切换到 **在 IDE 进程中运行** 模式。
3. 在第一个代码单元格中声明：
    ```kotlin
    %use intellij-platform
    ```
</procedure>

执行后，必要的 IntelliJ 平台库会被加载到 Kotlin 笔记本的类路径中，从而可在后续单元格中导入使用。

## 核心功能 {id="core-features"}

### UI 渲染 {id="ui-rendering"}

该集成允许在笔记本单元格中直接渲染 UI 组件。
在使用 [Kotlin UI DSL](kotlin_ui_dsl.md) 或标准 Swing 组件时，将其作为响应返回将立即触发渲染，并具备完整交互性。

```kotlin
import com.intellij.ui.dsl.builder.panel
import java.awt.Dimension

panel {
  row {
    checkBox("Check me!")
  }
}.apply {
  size = Dimension(500, 200)
}
```

使用 `runInEdt` 辅助函数确保代码在 [事件分派线程（EDT）](threading_model.md) 上执行，并优雅地处理异常：

```kotlin
runInEdt {
    // UI code that must run on EDT
}
```

### 资源管理 {id="resource-management"}

集成通过 IntelliJ 平台的 [Disposer](disposers.md) 机制提供自动资源管理。
一个专用的 `notebookDisposable` 变量允许注册需要清理的元素：

```kotlin
Disposer.register(notebookDisposable, myDisposable)

Disposer.register(notebookDisposable) {
  // ...
}
```

### 插件加载 {id="plugin-loading"}

默认情况下，仅将 IntelliJ 平台核心部分加载到类路径中。
要使用其他插件（内置或已安装），需显式加载它们使用：

```kotlin
loadPlugins("Git4Idea", "com.intellij.java")
```

### 扩展注册 {id="extension-registration"}

与传统插件开发中的 <path>plugin.xml</path> 不同，该集成提供了程序化扩展注册：

```kotlin
registerExtension(extensionPointName, instance)
```

## 全局变量
{id="variables"}

当 IntelliJ 平台集成加载时，以下变量会自动在 Kotlin Notebook 环境中可用。
这些变量提供了访问关键 IDE 组件、配置信息和管理接口的途径。

| 变量                   | 类型                                                                                                                                                 | 说明                                                                                                                          |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| `idePath`                  | `Path`                                                                                                                                               | 表示解析后的文件系统路径，指向 IntelliJ 平台安装目录。                                            |
| `ide`                      | [`ProductInfoBasedIde`](%gh-pv%/intellij-plugin-structure/structure-ide/src/main/java/com/jetbrains/plugin/structure/ide/ProductInfoBasedIde.kt)     | 表示一个 IDE 实例，允许与插件交互，并基于 IDE 配置解析其依赖关系。 |
| `notebookDisposable`       | [`Disposable`](%gh-ic%/platform/util/src/com/intellij/openapi/Disposable.java)                                                                       | 表示用于管理当前笔记本 IntelliJ 平台生命周期的可释放对象。                                    |
| `notebookPluginDescriptor` | [`PluginMainDescriptor`](%gh-ic%/platform/core-impl/src/com/intellij/ide/plugins/IdeaPluginDescriptorImpl.kt)                                        | 表示使用 Kotlin Notebook IntelliJ 平台集成创建的插件描述文件。                            |
| `pluginManager`            | [`PluginManager`](%gh-ic%/platform/core-impl/src/com/intellij/ide/plugins/PluginManager.java)                                                        | `PluginManager` 的实例，允许访问当前 IDE 环境中插件及其状态的信息。   |
| `pluginRepository`         | [`PluginRepository`](%gh-pv%/intellij-plugin-verifier/verifier-repository/src/main/java/com/jetbrains/pluginverifier/repository/PluginRepository.kt) | `PluginRepository` 的实例，负责通过 JetBrains Marketplace 插件仓库管理插件。                    |
| `productInfo`              | [`ProductInfo`](%gh-pv%/intellij-plugin-structure/structure-intellij/src/main/java/com/jetbrains/plugin/structure/intellij/platform/ProductInfo.kt)  | 延迟初始化的属性，包含当前 IntelliJ 平台产品信息。                                                |

## 笔记本辅助工具
{id="notebook-helpers"}

| 函数                                | 说明                                                                                                                                                                  |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `error(message: String)`                | 使用指定消息抛出异常，该消息将作为单元格的输出显示。                                                                                  |
| `loadPlugins(vararg pluginIds: String)` | 根据插件 ID 加载当前 IDE 中安装的插件到脚本上下文中。该方法还支持可选地加载插件类和类加载器。 |
| `runInEdt(block: () -> Unit)`           | 在 [事件分派线程（EDT）](threading_model.md) 中运行给定的代码块。如果抛出异常，该异常将显示在单元格的输出中。                              |

## IntelliJ 平台辅助工具
{id="intellij-platform-helpers"}

| 函数                                                                    | 说明                                                                                                                                                   |
|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `currentProject()`                                                          | 返回当前打开的 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java) 实例。                                       |
| `currentEditor()`                                                           | 返回当前的 [`FileEditor`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/fileEditor/FileEditor.java) 实例，如果未打开编辑器则返回 null。 |
| `registerExtension(extensionPointName: ExtensionPointName<T>, instance: T)` | 为给定的扩展点程序化注册扩展。                                                                                        |
| `registerExtension(extensionPointName: String, instance: T)`                | 为给定的扩展点程序化注册扩展。                                                                                        |

## 示例 {id="examples"}

> 请参阅 [Kotlin Notebook IntelliJ 平台](https://github.com/Kotlin/kotlin-notebook-intellij-platform/tree/master/examples) 项目仓库获取更多示例。
>
{style="note"}

### 访问 IDE 信息 {id="accessing-ide-information"}

```kotlin
println("IDE: ${productInfo.name}")
println("Version: ${productInfo.version}")
println("Build: ${productInfo.buildNumber}")
```

### 加载和使用插件 {id="loading-and-using-plugins"}

```kotlin
loadPlugins("com.intellij.gradle")
```

```kotlin
import com.intellij.gradle.toolingExtension.util.GradleVersionUtil

GradleVersionUtil.isCurrentGradleAtLeast("8.13.0")
```

### 注册扩展 {id="registering-extension"}

```kotlin
import com.intellij.codeInsight.editorActions.CopyPastePreProcessor
import com.intellij.openapi.editor.Editor
import com.intellij.openapi.editor.RawText
import com.intellij.openapi.project.Project
import com.intellij.psi.PsiFile

class MyCopyPastePreProcessor : CopyPastePreProcessor {
  override fun preprocessOnCopy(
    file: PsiFile?,
    startOffsets: IntArray?,
    endOffsets: IntArray?,
    text: String?,
  ) = null

  override fun preprocessOnPaste(
    project: Project?,
    file: PsiFile?,
    editor: Editor?,
    text: String?,
    rawText: RawText?,
  ) = "Hello, World!"
}

registerExtension(CopyPastePreProcessor.EP_NAME, MyCopyPastePreProcessor())
```

### 渲染 Kotlin UI DSL 组件 {id="rendering-kotlin-ui-dsl-components"}

```kotlin
import com.intellij.ui.dsl.builder.panel
import java.awt.Dimension

panel {
  row {
    checkBox("Check me!")
      .comment("A comment for this checkbox")
  }
}.apply {
  size = Dimension(500, 200)
}
```

### 渲染对话框 {id="rendering-dialog"}

```kotlin
import com.intellij.openapi.ui.Messages

runInEdt {
  Messages.showMessageDialog(
    null,
    "This is a modal dialog message",
    "Dialog Title",
    Messages.getInformationIcon()
  )
}
```

### 创建可释放的工具窗口 {id="creating-disposable-tool-window"}

```kotlin
import com.intellij.icons.AllIcons
import com.intellij.openapi.application.runInEdt
import com.intellij.openapi.util.Disposer
import com.intellij.openapi.wm.ToolWindowManager

val project = currentProject()
val toolWindowManager = ToolWindowManager.getInstance(project)

runInEdt {
  val toolWindow = toolWindowManager.getToolWindow("My Tool Window")
    ?: toolWindowManager.registerToolWindow("My Tool Window") {
      icon = AllIcons.General.Error
    }

  Disposer.register(notebookDisposable) {
    toolWindow.remove()
  }
}
```
