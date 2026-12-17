<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 导航栏

<link-summary>实现自定义导航栏。</link-summary>

<tldr>

**产品帮助**：[导航栏](https://www.jetbrains.com/help/idea/guided-tour-around-the-user-interface.html#navigation-bar)

</tldr>

导航栏实现用于自定义和扩展
[导航栏](https://www.jetbrains.com/help/idea/guided-tour-around-the-user-interface.html#navigation-bar)
结构。

导航栏扩展的起点是
[`NavBarModelExtension`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/navigationToolbar/NavBarModelExtension.java)
接口，该接口在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.navbar"/></include> 中注册。

为了复用 IntelliJ 平台的实现，可扩展以下两个类之一：

- [`DefaultNavBarExtension`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/navigationToolbar/DefaultNavBarExtension.java)
- [`StructureAwareNavBarModelExtension`](%gh-ic%/platform/structure-view-impl/src/com/intellij/ide/navigationToolbar/StructureAwareNavBarModelExtension.kt)

## 默认导航栏 {id="default-navigation-bar"}

`DefaultNavBarExtension` 是任何文件导航栏的基本实现。
继承该类可创建一个简单的导航栏，用于针对语言改变文件夹或文件的显示方式。

在这种情况下，通常重写以下两个方法就足够了：

- `getPresentableText()`– 返回传递给它的导航栏部分元素的字符串表示。
- `getIcon()`– 返回传递给它的导航栏部分的图标。

## 基于结构的导航栏 {id="structure-aware-navigation-bar"}

`StructureAwareNavBarModelExtension` 是一种高级实现，它提供了在导航栏 例如 中显示特定文件元素（例如如类名、函数名等）的能力，
当前光标位置处类的名称。
继承它以在支持特定文件元素的语言中添加导航栏支持。

> 别忘了实现 [](structure_view.md)，这是构建文件结构模型所必需的，该模型用于导航栏显示特定元素。
{style="note"}

在这种情况下，除了前面描述的两个方法外，还需要重写 `getLanguage()`，该方法返回此扩展所支持的语言实例。

`adjustElement()` 方法会修改导航栏元素。
例如，可以用于当光标位于与类关联的注释中时，在导航栏中显示该类。

通常不需要重写其他方法，除非插件提供了整个 `NavBarModelExtension` 的自定义实现。

注意，实现 `com.intellij.ide.structureView.TextEditorBasedStructureViewModel` 的结构视图模型类上的 `getSuitableClasses()` 方法（参阅 [](structure_view.md)）必须返回所有需要在导航栏中显示的元素类型。

**示例：** [自定义语言支持教程：结构感知导航栏](structure_aware_navbar.md)
