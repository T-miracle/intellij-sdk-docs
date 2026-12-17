<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 图标使用

<link-summary>添加、组织和使用 IntelliJ 平台及自定义图标。</link-summary>

<tldr>

**代码**：[`AllIcons`](%gh-ic%/platform/util/ui/src/com/intellij/icons/AllIcons.java)

**UI 规范**：[图标列表](https://intellij-icons.jetbrains.design)，[](icons_style.md)

**另请参阅**：[用户界面常见问题 - 图标](ui_faq.md#icons)

</tldr>

图标被 IntelliJ 平台插件广泛使用。
插件主要需要图标用于 [操作](action_system.md)，自定义组件渲染器，[工具窗口](tool_windows.md) 等。

> 一个 [插件图标](plugin_icon_file.md)，代表插件本身，其要求与插件内部使用的图标不同。

## 平台图标与自定义图标 {id="platform-vs-custom-icons"}

插件应尽可能复用平台图标。

使用 [图标列表](https://intellij-icons.jetbrains.design) 浏览现有图标。
平台图标位于 [`AllIcons`](%gh-ic%/platform/util/ui/src/com/intellij/icons/AllIcons.java)。
插件中的图标位于相应的 `<PLUGIN_NAME>Icons` 类（例如[`GithubIcons`](%gh-ic%/plugins/github/github-core/gen/org/jetbrains/plugins/github/GithubIcons.java)）。

若需要自定义图标，请参阅详细 [设计指南](icons_style.md)。

## 图标组织 {id="organizing-icons"}

> 参阅 [操作基础](%gh-sdk-samples-master%/action_basics) 示例插件作为参考。

在基于 Gradle 的项目中，图标应放置在 <path>resources</path> 目录中。
如果项目是 DevKit-基于的，推荐将图标放入一个专用的 [源码根目录](https://www.jetbrains.com/help/idea/content-roots.html)，并标记为 <control>Resources Root</control>，e.g.，<path>icons</path> 或 <path>resources</path>。

如果图标仅在 <path>[plugin.xml](plugin_configuration_file.md)</path> 或通过 [`@Presentation`](%gh-ic%/platform/analysis-api/src/com/intellij/ide/presentation/Presentation.java) `icon` 属性中被引用，则可以 [通过路径引用](#by-path)。
如果图标在代码和/或 XML 中被多次引用，将其组织在 [图标持有类](#icons-class) 中会更方便。

### 图标类 {id="icons-class"}

> 从 2021.2 版本开始，`*Icons` 类不再需要位于 `icons` 包中，可以使用插件的包路径：
>
> `icons.MyIcons` &rarr; `com.example.plugin.MyIcons`.
>
{style="note"}

在顶层包中定义一个名为 `icons` 的类/接口，包含图标常量作为静态字段：

<tabs>
<tab title="Java">

```java
package icons;

public interface MyIcons {
  Icon Action = IconLoader.getIcon("/icons/action.svg", MyIcons.class);
  Icon ToolWindow = IconLoader.getIcon("/icons/toolWindow.svg", MyIcons.class);
}
```

</tab>

<tab title="Kotlin">

使用 Kotlin 时，字段必须使用 `@JvmField` 注解：

```kotlin
package icons

object MyIcons {
  @JvmField
  val Action = IconLoader.getIcon("/icons/action.svg", javaClass)
  @JvmField
  val ToolWindow = IconLoader.getIcon("/icons/toolWindow.svg", javaClass)
}
```

</tab>
</tabs>

可以通过 [`IconLoader`](%gh-ic%/platform/util/ui/src/com/intellij/openapi/util/IconLoader.kt) 类的 `getIcon()` 方法访问图标：
传给 `IconLoader.getIcon()` 的图标路径 **必须** 以 `/` 开头。

## 使用图标 {id="using-icons"}

在 <path>plugin.xml</path> 内部定义的图标，带有 `icon` 属性用于 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 或 [扩展点](plugin_extension_points.md)，
以及在 [`@Presentation`](%gh-ic%/platform/analysis-api/src/com/intellij/ide/presentation/Presentation.java) 中带有 `icon` 属性的图标，可以通过两种方式引用：

### 通过路径 {id="by-path"}

要通过路径引用图标，请提供相对于资源目录的路径，例如用于位于 <path>my-plugin/src/main/resources/icons</path> 目录中的图标：

```xml
<actions>
  <action icon="/icons/myAction.svg" ... />
</actions>

<extensions defaultExtensionNs="com.intellij">
  <toolWindow icon="/icons/myToolWindow.svg" ... />
</extensions>
```

### 通过图标类 {id="by-icons-class"}

在 [图标持有类](#icons-class) 情况下，引用图标常量。
注意，如果类位于顶层 `icons` 包中，`icons` 包名将自动前缀，无需手动指定。
如果将类放置在自定义包中，必须提供完整包名，例如：

```xml
<actions>
  <!-- referencing icons from 'MyIcons' class
       in top-level 'icons' package -->
  <action icon="MyIcons.MyAction" ... />
</actions>

<extensions defaultExtensionNs="com.intellij">
  <!-- referencing icons from 'MyIcons' in custom package -->
  <toolWindow icon="com.example.plugin.MyIcons.MyToolWindow" ... />
</extensions>
```

## 图标文件 {id="icon-files"}

IntelliJ 平台支持 HiDPI 显示，并内置了 [深色主题](https://www.jetbrains.com/help/idea/user-interface-themes.html)。
因此，每个图标都应有专用于深色主题的变体，可选地还应有 [HiDPI](#hidpi-version) 变体。
如果原始图标在深色主题中表现良好，则无需提供深色变体。

平台将根据当前环境加载最匹配的图标变体（如果可用）。

### 图标尺寸 {id="icon-sizes"}

所需图标尺寸取决于使用场景，具体如下表所示：

| 用法                                                                       | 图标尺寸                                                       |
|-----------------------------------------------------------------------------|-----------------------------------------------------------------|
| 节点、操作、文件类型                                                      | 16&times;16                                                     |
| 工具窗口                                                                 | 13&times;13                                                     |
| 用于 [新 UI](https://www.jetbrains.com/help/idea/new-ui.html) 的工具窗口   | 20&times;20 和 16&times;16（参阅 [](#new-ui-tool-window-icons)） |
| 编辑器边距                                                               | 12&times;12                                                     |
| 编辑器边距用于 [新 UI](https://www.jetbrains.com/help/idea/new-ui.html) | 14&times;14                                                     |

由于 SVG 图标可以任意缩放，
因此在 HiDPI 环境或与较大屏幕字体结合使用时（例如在 [展示模式](https://www.jetbrains.com/help/idea/ide-viewing-modes.html) 中）效果良好。

应提供一个基础尺寸，表示在用户空间中 1x 缩放下渲染图像的大小。
尺寸通过 `width` 和 `height` 属性设置，不包含尺寸单位。
若未指定，则默认为 16&times;16 像素。

一个最小的 SVG 图标文件：

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16">
  <rect width="100%" height="100%" fill="green"/>
</svg>
```

#### HiDPI 版本 {id="hidpi-version"}

该图标图形可通过双精度表达得更详细。
如果图标图形足够简单，能够在所有缩放级别下完美渲染，则可以省略 HiDPI 版本。
HiDPI 版本仍应提供相同的基尺寸。

### 文件名 {id="filenames"}

所有图标文件必须放置在同一个目录中，遵循以下命名模式：

| 主题/分辨率                | 文件名                          | 图标尺寸                   |
|---------------------------------|-----------------------------------|-----------------------------|
| Light                           | <path>iconName.svg</path>         | W&times;H                   |
| Dark                            | <path>iconName_dark.svg</path>    | W&times;H                   |
| Light + [HiDPI](#hidpi-version) | <path>iconName@2x.svg</path>      | 2&times;W &times; 2&times;H |
| Dark + [HiDPI](#hidpi-version)  | <path>iconName@2x_dark.svg</path> | 2&times;W &times; 2&times;H |

## 新 UI 图标 {id="new-ui-icons"}
<primary-label ref="2022.3"/>

> 请参阅 [](UI_kit.md) 获取指南和概览。

为了完全支持 [新 UI](https://www.jetbrains.com/help/idea/new-ui.html)，插件必须提供额外的专用图标和映射信息。
这使得能够同时支持两种 UI 变体，具体取决于用户的选择。

<procedure title="配置">

1. 在图标根目录（[参阅](#organizing-icons)）中创建一个新的 <path>expui</path> 目录。
2. 将所有新 UI 的图标复制到该目录中。
3. 在 resources 目录中创建一个空的 <path>\$PluginName\$IconMappings.json</path> 映射文件。
4. 在 <path>plugin.xml</path> 中通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.iconMapper"/></include> 注册 <path>\$PluginName\$IconMappings.json</path>。

</procedure>

> Python 插件的示例设置：
>
> - 图标资源根目录：[`icons`](%gh-ic%/python/pluginResources/icons)
> - 映射文件：[`PythonIconMappings.json`](%gh-ic%/python/pluginResources/PythonIconMappings.json)
> - 扩展点注册（`<iconMapper mappingFile="MavenIconMappings.json"/>`）：[`intellij.python.community.impl.xml`](%gh-ic%/python/pluginResources/intellij.python.community.impl.xml)

### 映射条目 {id="mapping-entries"}

所有新 UI 图标必须在 <path>\$PluginName\$IconMappings.json</path> 映射文件中进行映射。

对于每个新 UI 图标，需在 `expui` 块内添加一条映射条目。
每个目录启动一个新块，包含其所有条目（参阅上方链接的 `MavenIconMappings.json` 示例）。

在此示例中，图标根目录名为 <path>icons</path>：

```json
{
  "icons": {
    "expui": {
      "dirName": {
        "icon1.svg": "icons/icon1.svg",
        "icon2.svg": "icons/icon2.svg"
      },
      "anotherDir": {
        "anotherIcon.svg": "images/anotherIcon.svg"
      }
    }
  }
}
```

如果一个新图标替代了多个旧图标，应使用 JSON 列表。
来自 [`PlatformIconMappings.json`](%gh-ic%/platform/icons/src/PlatformIconMappings.json) 的示例：

```json
"vcs.svg": [
  "toolwindows/toolWindowChanges.svg",
  "vcs/branch.svg"
]
```

### 新 UI 工具窗口图标 {id="new-ui-tool-window-icons"}

新 UI 为尺寸为 20&times;20 像素和 16&times;16 像素的工具窗口使用_轮廓_图标
[紧凑模式](https://www.jetbrains.com/help/idea/new-ui.html#compact-mode).
为提供工具窗口图标的全部必要变体，使用以下文件名方案：

| 主题/模式           | 文件名                                   | 图标尺寸   |
|----------------------|--------------------------------------------|-------------|
| Light                | <path>toolWindowIcon@20x20.svg</path>      | 20&times;20 |
| Dark                 | <path>toolWindowIcon@20x20_dark.svg</path> | 20&times;20 |
| 浅色 + 紧凑模式 | <path>toolWindowIcon.svg</path>            | 16&times;16 |
| 深色 + 紧凑模式  | <path>toolWindowIcon_dark.svg</path>       | 16&times;16 |

### 新 UI 图标颜色 {id="new-ui-icon-colors"}

为了正常工作，新 UI 需要特定的图标内容颜色。
这在工具窗口按钮处于激活状态时是必要的，此时背景会被高亮显示。
为了增强对比度，IntelliJ 平台会动态地将图标内容颜色更改为白色。

因此，为了创建亮色和暗色模式变体，插件作者必须在其图标中使用以下规定的颜色：

| 主题 | 颜色代码                                  |
|-------|---------------------------------------------|
| Light | `#6C707E` <format color="6C707E">▆</format> |
| Dark  | `#CED0D6` <format color="CED0D6">▆</format> |

> 各种在线资源，如 UI 设计指南
> [此处](tool_window.md) 和
> [此处](icons_style.md#grid-and-size),
> 将很快更新，目前尚未包含关于新 UI 的信息。
>
{style="note"}

## 动画图标 {id="animated-icons"}

<tldr>

**UI 规范**：[](loader.md)

</tldr>

动画图标是一种方式，用于表示插件正在执行长时间操作，例如当插件加载数据时。

任何动画图标都是一组循环播放并带有延迟的帧。

要创建一个新的动画图标，请使用
[`AnimatedIcon`](%gh-ic%/platform/ide-core/src/com/intellij/ui/AnimatedIcon.java).
要创建一个帧之间具有相同延迟的图标，请使用接受延迟和图标参数的构造函数：

```java
AnimatedIcon icon = new AnimatedIcon(
    500,
    AllIcons.Ide.Macro.Recording_1,
    AllIcons.Ide.Macro.Recording_2);
```

要创建具有不同延迟帧的图标，请使用 `AnimatedIcon.Frame`。
每个帧代表一个图标，以及到下一个帧的延迟。

> 将 [`AnimatedIcon.ANIMATION_IN_RENDERER_ALLOWED`](%gh-ic%/platform/ide-core/src/com/intellij/ui/AnimatedIcon.java) 客户端属性设置为 `true`，以便在列表、表格 和 树组件中自动重新绘制动画图标。
> 并使树组件自动重新绘制动画图标。
> 请参阅其 Javadoc 以获取详细信息。

#### 进度图标 {id="progress-icon"}

使用预定义的 `AnimatedIcon.Default` 加载图标来表示一个长时间的处理过程。
这个图标有一个更大的 `AnimatedIcon.Big` 版本。

或者，使用 [`AsyncProcessIcon`](%gh-ic%/platform/platform-api/src/com/intellij/util/ui/AsyncProcessIcon.java)。

## 图标提示 {id="icon-tooltips"}

通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.iconDescriptionBundle"/></include> 注册资源包，以自动为所有 [`SimpleColoredComponent`](%gh-ic%/platform/platform-api/src/com/intellij/ui/SimpleColoredComponent.java) 渲染器提供提示信息。

在资源包中创建 `icon.<icon-path>.tooltip` 键，其中 `<icon-path>` 是带有前导斜杠的图标路径，且 `.svg` 被移除，斜杠被替换为点：

<path>/nodes/class.svg</path> &rarr; `icon.nodes.class.tooltip`
