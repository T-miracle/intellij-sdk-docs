<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 公开主题元数据

<link-summary>暴露插件 UI 组件的自定义键，使主题开发者能够修改组件的外观。</link-summary>

所有可在 [自定义主题](themes_customize.md) 中使用的可用 UI 自定义键必须定义在专用的 <path>*.themeMetadata.json</path> 文件中，并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.themeMetadataProvider"/></include> 进行注册。

以下最小示例展示了在暴露插件 UI 自定义键时所需的所有细节。

<path>/resources/META-INF/plugin.xml</path>:

```xml
<idea-plugin>
  <extensions defaultExtensionNs="com.intellij">
    <themeMetadataProvider path="/META-INF/MyPlugin.themeMetadata.json"/>
  </extensions>
</idea-plugin>
```

<path>/resources/META-INF/MyPlugin.themeMetadata.json</path>:

```json
{
  "name": "My Plugin",
  "fixed": false,
  "ui": [
    {
      "key": "MyComponent.border",
      "description": "The border for my component. Not used anymore.",
      "deprecated": true,
      "source": "com.example.MyComponent"
    },
    {
      [more keys...]
    }
  ]
}
```

### 属性 {id="attributes"}

* `name`- 可读名称，例如 插件名称
* `fixed`- 指定元数据是否描述外部元素，例如 一个 UI 库。
  默认值：&nbsp;`false`。
* `ui`- 根元素，列出所有自定义键：
  * `key`- 自定义键名称（参阅 [键命名方案](#key-naming-scheme)）
  * `description`- 在主题开发者编辑 <path>*.theme.json</path> 文件时显示的描述
  * `deprecated` - `true` 当键被弃用时。
    如果可用，强烈建议在 `description` 中提供解释和/或替代方案。
  * `source` - 底层 UI 组件实现的完全限定名称，例如&nbsp;`javax.swing.JPasswordField`
  * `since` - 此 UI 自定义键在哪个版本中被暴露，例如&nbsp;`2021.1`

> 强烈建议始终提供 `description` 条目，以便主题作者理解其用法。
>

> 不要移除现有键，而是将其弃用，以帮助主题作者升级其现有主题。
>

颜色键可通过 [`JBColor.namedColor()`](%gh-ic%/platform/util/ui/src/com/intellij/ui/JBColor.java) 使用，并为浅色和深色主题提供默认值：

```java
private static final JBColor SECTION_HEADER_FOREGROUND =
    JBColor.namedColor(
      "Plugins.SectionHeader.foreground",
      new JBColor(0x787878,0x999999)
    );
```

其他键可通过 `javax.swing.UIManager#getXXX()` 方法获取。

## 键命名方案 {id="key-naming-scheme"}

所有键必须遵循此命名模式：

**`Object[.SubObject].[state][Part]Property`**

![键命名模式](keys-naming.png){width="735"}

#### 属性 {id="property"}

| 单词              | 用途                                                                                                                                                                                                                                                                        | 示例                                                 |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| **`foreground`**  | 文本颜色。                                                                                                                                                                                                                                                                    | `Label.foreground`                                      |
| **`background`**  | 包含文本对象的背景颜色。                                                                                                                                                                                                                                        | `Label.background`                                      |
| **`<part>Color`** | <p>单色对象（没有前景/背景）。不要单独使用“Color”一词，始终与“part”一词搭配使用。</p><p>_“Color”一词表明这是一个颜色属性。否则可能会与其它类型的属性混淆。_</p> | <p>`Popup.borderColor`</p><p>`Group.separatorColor`</p> |

#### 状态 {id="state"}

| 单词                                                       | 用途                                                                                                                                                                | 示例                                                                                 |
|------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| ~~**`Active`**~~                                           | 启用组件，默认状态。可省略此词。默认状态无需明确命名。                                                                    | `Notification.background`                                                               |
| **`Inactive`**                                             | 可能被误认为可交互但实际不可交互的启用组件。例如：可见选中但未获得焦点的树形控件。置于其他状态词之后。 | <p>`Tree.inactiveBackground`</p><p>`ToolWindow.HeaderTab.hoverInactiveBackground`</p>   |
| **`Focused`**                                              | 当前获得焦点的组件。                                                                                                                                         | `Button.focusedBorderColor`                                                             |
| **`Selected`**                                             | 一个选中的标签页或任何具有同等意义的选中与非活动状态的控件。                                                                          | `ToolWindow.HeaderTab.selectedBackground`                                               |
| <p>**`Hover`**</p><p>**`Pressed`**</p>                     | 如状态所示的操作。                                                                                                                                      | <p>`Link.hoverForeground`</p><p>`Link.pressedForeground`</p>                            |
| <p>**`Error`**</p><p>**`Warning`**</p><p>**`Success`**</p> | 验证状态。[参阅示例](validation_errors.md) 参阅 UI 设计指南。                                                                                               | <p>`ValidationTooltip.errorBackground`</p><p>`ValidationTooltip.warningBorderColor`</p> |
| **`Disabled`**                                             | 不可用的组件。                                                                                                                                                | `Label.disabledForeground`                                                              |

#### 部分 {id="part"}

一个部分是组件的内部元素，例如组合框中的箭头按钮。
如果部分的属性与父对象不同，请为该部分创建独立的快捷键。

如果某个部分在多个组件中都是共用的，请为它使用相同名称。
共用部分的典型示例：

| 共用部分                                  | 用途                                                                                                                                                                | 示例                                                                                                                            |
|-----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| <p>**`Accelerator`**</p><p>**`Shortcut`**</p> | 快捷键前景色。                                                                                                                                                   | <p>`Menu.acceleratorForeground`</p><p>`Editor.shortcutForeground`</p>                                                              |
| **`Border`**                                  | 组件周围的线条。                                                                                                                                             | `NavBar.borderColor`                                                                                                               |
| **`Caret`**                                   | 表示输入位置的垂直线。                                                                                                                           | `TextField.caretForeground`                                                                                                        |
| **`ModifiedItem`**                            | <p>已被修改但尚未保存的对象。</p><p>_示例：在设置对话框中更改任何内容，树形视图中的设置组名称会变为蓝色。_</p>   | `Tree.modifiedItemForeground`                                                                                                      |
| **`Focus`**                                   | 组件周围的宽焦点边框。                                                                                                                                  | <p>`Component.focusColor`</p><p>_"组件" 是一个特殊键，用于为多个基本输入组件设置通用属性。_</p> |
| **`Info`**                                    | 附加的标签，包含更有用的信息。通常以灰色显示，位于常规标签的右侧或下方。                                               | `CompletionPopup.infoForeground`                                                                                                   |
| **`Icon`**                                    | 由源代码创建的图标（而非图像文件）。                                                                                                        | `Table.sortIconColor`                                                                                                              |
| **`Selection`**                               | <p>组件中可选文本的焦点位置。可以是输入文本、列表或树中的位置。</p><p> 在其他状态词之前出现（出于历史原因）。</p> | <p>`TextField.selectionForeground`</p><p>`Tree.selectionInactiveBackground`</p>                                                    |
| **`Separator`**                               | 组件内部的水平或垂直线。可以带有标签。                                                                                                 | `Menu.separatorColor`                                                                                                              |
| **`Shadow`**                                  | 组件下方的阴影。                                                                                                                                            | `Button.shadowColor`                                                                                                               |

#### SubObject

在为以下项目创建键时，使用子对象：
* 实现的变体。
  通常具有与父对象相似的 UI 属性键集合。
  示例：
  * 默认按钮：`Button.Default.background`
  * 工具窗口通知：`Notification.ToolWindow.errorBackground`
* 复杂组件中的一个内部较小组件，具有自己的 UI 和行为。
  示例：
  * 工具窗口标签页：`ToolWindow.HeaderTab.inactiveBackground`
  * 弹出窗口底部的提示文本：`Popup.Advertiser.background`

#### 渐变颜色 {id="gradient-color"}

如果组件具有渐变颜色，请在渐变开始和结束处分别添加“start”和“end”字样。
示例：
* `Button.startBorderColor` / `Button.endBorderColor`
* `SearchMatch.startBackground` / `SearchMatch.endBackground`

#### 大小写规范 {id="capitalization"}

“Object”和 SubObject 应大写。
使用 lowerCamelCase 作为属性名。

#### 不要使用 {id="do-not-use"}

| 不要使用                                | 请使用替代方案   |
|-------------------------------------------|---------------|
| `Color`_作为独立单词_              | `<Part>Color` |
| `Outline`                                 | `borderColor` |
| `Text`                                    | `Foreground`  |
| `darcula`_及其他外观与感受的名称_ | _省略_        |

#### Swing 旧版 {id="swing-legacy"}

一些颜色键的命名不符合上述规则。
这些键源自 Java Swing，出于兼容性原因无法重命名。
不要使用旧版键的命名模式。

Swing 键的示例：
* `activeCaption` 正确：`WindowsDialogHeader.background`
* `Button.disabledText` 正确：`Button.disabledForeground`
* `TableHeader.background` 正确：`Table.Header.background`

## IntelliJ 平台元数据 {id="intellij-platform-metadata"}

> 本节仅对 IntelliJ 平台开发者相关。
>
{style="note"}

元数据分为如下部分：
* [`IntelliJPlatform.themeMetadata.json`](%gh-ic%/platform/platform-resources/src/themes/metadata/IntelliJPlatform.themeMetadata.json) - 来自 IntelliJ 平台和自定义 UI 组件的所有键
* [`JDK.themeMetadata.json`](%gh-ic%/platform/platform-resources/src/themes/metadata/JDK.themeMetadata.json) - 来自 Swing 组件的所有键

新键应仅添加到 <path>IntelliJPlatform.themeMetadata.json</path> 中（或适用情况下插件对应的“本地”<path>*.themeMetadata.json</path> 文件）。

请确保添加 `description` 并使用 `since` 和 `deprecated` 属性，详见 [属性](#attributes)。
尊重 [键命名方案](#key-naming-scheme) 并保持键的字母顺序。
