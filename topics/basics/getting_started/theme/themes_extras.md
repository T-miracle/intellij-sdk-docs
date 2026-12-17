<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 主题中的编辑器配色方案与背景图像

<link-summary>在主题插件中自定义编辑器方案以及编辑器或应用程序的背景图像。</link-summary>

主题还可以提供自定义颜色和字体设置，以及用于在 IDE 应用程序窗口中显示的自定义图像。

<include from="developing_themes.md" element-id="themeSamplePlugin"/>

## 添加自定义编辑器方案 {id="adding-a-custom-editor-scheme"}

使用基于 IntelliJ 平台的 IDE（如 IntelliJ IDEA）的用户可以设置偏好项以配置编辑器中使用的颜色和字体。
这些自定义的颜色和字体设置被称为 _编辑器颜色方案_。

### 使用设置创建自定义编辑器方案 {id="creating-a-custom-editor-scheme-using-settings"}

可以通过 IDE <ui-path>Settings</ui-path> 对话框指定和导出自定义编辑器颜色方案。
注意，编辑器 [颜色和字体](https://www.jetbrains.com/help/idea/configuring-colors-and-fonts.html) 和 [版本控制文件状态的颜色](https://www.jetbrains.com/help/idea/file-status-highlights.html) 在 <ui-path>Settings</ui-path> 的不同部分中进行自定义。

请按照以下步骤为某个主题自定义编辑器颜色方案：
* 使用 IDE 偏好设置创建所需的自定义编辑器颜色方案。
* 将自定义编辑器颜色方案导出到目标文件名。
  在本例中，文件导出到 <path>Lightning.icls</path>。
* 导出后，将文件扩展名从 <path>\*.icls</path> 更改为 <path>\*.xml</path>。
  在本例中，结果为 <path>Lightning.xml</path>。
* 请参阅 [自定义编辑器滚动条颜色](#customizing-editor-scroll-bar-colors) 以更改编辑器滚动条的颜色。

### 在自定义主题中集成编辑器颜色方案 {id="incorporating-the-editor-color-scheme-in-the-custom-theme"}

接下来需要将颜色方案添加到主题插件项目中：
* 将项目中的 <path>resources</path> 文件夹内的默认生成的自定义编辑器颜色方案 XML 文件（以本例中的 <path>theme_basics.xml</path> 为例）替换为导出的自定义编辑器颜色方案。
  在这种情况下，操作是将 <path>theme_basics.xml</path> 替换为 <path>Lightning.xml</path>。
* 在主题文件（以本例中的 <path>theme_basics.theme.json</path> 为例）中，将生成的编辑器方案文件名称（<path>theme_basics.xml</path>）替换为新的文件名（<path>Lightning.xml</path>）。
  `key` 始终是 “editorScheme”。
  `value` 是编辑器颜色方案文件的名称。

下面的例子将一个名为 “Lightning” 的编辑器方案添加到 _Theme Basics_ 自定义主题中：

```json
{
  "name": "Theme Basics",
  "dark": false,
  "author": "IntelliJ Platform SDK",
  "editorScheme": "/Lightning.xml",
  "ui": {
  }
}
```

### 编辑器颜色方案 XML 文件 {id="editor-color-scheme-xml-files"}

当编辑器颜色方案被导出为文件时，颜色选项会作为 `name`-`value` 属性出现在 `option` 元素中。
`name` 是需要更改的编辑器方面，`value` 是新的颜色，以六位RGB或八位RGBA十六进制表示法给出。
例如，下面的代码片段设置了编辑器中行号显示的颜色：

```xml
<colors>
  <option name="LINE_NUMBERS_COLOR" value="999999"/>
</colors>
```

有关 `name` 和 `value` 属性的更多示例，请参阅 [高对比度编辑器方案](%gh-ic%/platform/platform-resources/src/themes/highContrastScheme.xml) 的编辑器颜色方案XML文件。

### 自定义版本控制文件状态颜色 {id="customizing-version-control-file-status-colors"}

作为 [如上所述](#creating-a-custom-editor-scheme-using-settings)，可以自定义并导出与文件VCS状态对应的颜色，通过 [设置](https://www.jetbrains.com/help/idea/file-status-highlights.html) 实现。
自定义这些颜色无需执行其他步骤。
在导出的颜色方案文件中，`name` 表示VCS文件状态，`value` 是对应该状态的新颜色。
例如，针对文件状态子集的自定义 VCS 颜色将在编辑器方案文件中显示为：

```xml
<colors>
  <option name="FILESTATUS_ADDED" value="62cc47"/>
  <option name="FILESTATUS_COPIED" value="62cc47"/>
  <option name="FILESTATUS_DELETED" value="ed864a"/>
</colors>

```

有关 `FILESTATUS` 颜色 `name` 属性的更多示例，请参阅 [高对比度编辑器方案](%gh-ic%/platform/platform-resources/src/themes/highContrastScheme.xml) 的编辑器颜色方案 XML 文件。

### 自定义编辑器滚动条颜色 {id="customizing-editor-scroll-bar-colors"}

编辑器滚动条颜色应与编辑器颜色方案协调，并在方案切换时同步变化。
请注意，自定义主题（<path>*.theme.json</path>）文件也包含 `ScrollBar.*` 名称属性，但这些属性适用于编辑器之外的滚动条。

> 编辑器滚动条颜色是唯一无法通过 IDE 预设进行自定义和导出的编辑器方案设置。
>
{style="note"}

自定义编辑器滚动条颜色需要手动修改编辑器颜色方案 XML 文件。
目前尚无代码补全功能用于修改自定义颜色编辑器方案 XML 文件，因此以下描述了 `name` 属性。

#### 编辑器滚动条属性名称格式 {id="editor-scroll-bar-attribute-name-format"}

滚动条 `name` 属性的典型格式为 `ScrollBar.usage`，其中 `usage` 描述颜色应用的位置。
在某些情况下，`usage` 本身可以是复合形式，例如 `ScrollBar.Mac.Transparent.thumbColor`。
在这些复合情况下，复合 `usage` 的最后部分仍然描述颜色应用的位置。

注意，以下示例片段使用八位十六进制颜色 `value` 为 `ScrollBar.Mac.thumbColor` 设置透明度：

```xml
<color>
  <option name="ScrollBar.Mac.trackColor" value="000000"/>
  <option name="ScrollBar.Mac.thumbColor" value="FFFFFFBE"/>
</color>
```

#### 编辑器滚动条属性名称 {id="editor-scroll-bar-attribute-names"}

滚动条 `name` 属性的列表在 [高对比度编辑器方案](%gh-ic%/platform/platform-resources/src/themes/highContrastScheme.xml) 文件中。
这些名称属性目前无法在 IDE UI 任何位置访问，因此必须手动添加到编辑器颜色方案 XML 文件中。

以下列表解释了 `usage` 格式中的 `name` 属性 即其中应用了自定义滚动条颜色：
* `*.trackColor`- 滚动条滑块在此区域移动。
  此时无法自定义垂直滚动条轨道的颜色和透明度。
* `*.thumbColor`- 与可见内容大小相对应的可移动矩形。
* `*.thumbBorderColor`- 滑块的边框。
* `*.hoverTrackColor`- 与上述 `usage` 相同，但适用于悬停状态。
  此时无法自定义垂直滚动条悬停状态的轨道颜色和透明度。
* `*.hoverThumbColor`- 与上述 `usage` 相同，但适用于悬停状态。
* `*.hoverThumbBorderColor`- 与上述 `usage` 相同，但适用于悬停状态。

下面列出了 `name` 属性模式。

**平台无关名称属性**

水平滚动条的背景颜色由 `ScrollBar.background` 设置。
此背景颜色仅在水平滚动条的 `*.trackColor` 具有透明度时可见。

此时无法自定义垂直滚动条的背景颜色。

**Windows/Linux 名称属性**

Windows 和 Linux 滚动条的 `name` 属性具有模式 `ScrollBar.Transparent.*`，其中通配符部分对应上述的 `usage` 定义。

**macOS 名称属性**

垂直滚动条的 `name` 属性模式是 `ScrollBar.Mac.*`。

水平滚动条的 `name` 属性模式取决于 macOS 首选项“显示滚动条”的设置：
* `ScrollBar.Mac.*` 当选择“始终”设置时。
* `ScrollBar.Mac.Transparent.*` 当选择“滚动时显示”设置时。

这些模式中的通配符部分对应上述的 `usage` 定义。

## 添加自定义背景图像 {id="adding-a-custom-background-image"}

IDE 支持在应用窗口中设置图像作为背景。
用户可以在 [设置](https://www.jetbrains.com/help/idea/setting-background-image.html) 中手动完成此操作。

主题支持在主题描述文件的 `"background": {}`（用于编辑器和工具）和 `"emptyFrameBackground": {}`（用于空框架）部分中以键值对的形式指定背景图像：
* `image` 键使用图像文件名作为值。
背景图像放置在主题插件项目中的 <path>resources</path> 文件夹内。
* `transparency` 键使用 1–100 之间的 `value` 值。
`value` 值为 100 时为不透明。
* `fill` 键使用 `scale` 值，表示当窗口大小改变时将图像扩展以填满空间。
* `anchor` 键使用 `center` 值，表示将图像的中心定位在窗口中心。

以下示例将奥地利乡村的图像添加到 _Theme Basics_ 主题描述文件中：

```json
{
  "name": "Theme Basics",
  "dark": false,
  "author": "IntelliJ Platform SDK",
  "ui": {
  },
  "background": {
    "image": "/austria.png",
    "transparency": 10,
    "fill": "scale",
    "anchor": "center"
  },
  "emptyFrameBackground": {
    "image": "/austria.png",
    "transparency": 20,
    "fill": "scale",
    "anchor": "center"
  }
}
```

