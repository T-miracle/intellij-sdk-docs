<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 文件和类选择器

<link-summary>提供创建文件和类选择器的 API 概览。</link-summary>

## 文件选择器 {id="file-choosers"}

### 通过对话框 {id="via-dialog"}
要让用户选择文件、目录或多个文件，请使用 [`FileChooser.chooseFiles()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/fileChooser/FileChooser.java) 方法。
该方法有多个重载版本。
最佳使用的方法是返回 void 且接受一个回调参数（接收所选文件列表）的方法。
这是唯一一个会在 macOS 上显示原生文件打开对话框的重载版本。

[`FileChooserDescriptor`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/fileChooser/FileChooserDescriptor.java) 控制可以选取的文件类型。
构造函数参数指定了是否可以选择文件和/或目录，以及是否允许多选（参见 [`FileChooserDescriptorFactory`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/fileChooser/FileChooserDescriptorFactory.java) 中的常见变体）。

为了更精细地控制允许的选择范围，可重载 `isFileSelectable()` 方法。
为了自定义文件的显示方式，需重写 `getIcon()`、`getName()` 和 `getComment()` 方法。
注意，原生 macOS 文件选择器不支持大多数自定义选项，因此如果插件依赖这些功能，请使用显示标准 IntelliJ 平台对话框的 `chooseFiles()` 方法重载版本。

### 通过文本字段 {id="via-text-field"}

使用文件选择器的非常常见方式是通过文本字段输入路径，并使用省略号按钮（<control>...</control>）来显示文件选择器。
要创建这样的控件，请使用 [`TextFieldWithBrowseButton`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/TextFieldWithBrowseButton.java) 组件，并在其上调用 `addBrowseFolderListener()` 方法来设置文件选择器。
作为额外好处，这将启用在文本框中输入路径时的文件名补全功能。

### 通过 Tree {id="via-tree"}

一种用于选择文件的替代 UI，当最常见的文件选择方式是通过输入文件名时效果最佳，可通过
[`TreeFileChooserFactory`](%gh-ic%/platform/lang-api/src/com/intellij/ide/util/TreeFileChooserFactory.java).

该 API 显示的对话框有两个选项卡：

*  一个显示项目结构
*  另一个显示类似 <ui-path>Navigate | File</ui-path> 下拉框中使用的文件列表。

要显示该对话框，请在从 `createFileChooser()` 返回的 chooser 上调用 `showDialog()`，然后调用 `getSelectedFile()` 来获取用户的选中结果。

## 类和包选择器 {id="class-and-package-choosers"}

要为用户提供选择 Java 类的可能性，请使用 [`TreeClassChooserFactory`](%gh-ic%/java/openapi/src/com/intellij/ide/util/TreeClassChooserFactory.java)。
其不同的方法提供了指定类来源范围、限制选择为特定类的子类或接口实现，以及包含或排除内部类的选项。

选择 Java 包时，请使用 [`PackageChooserDialog`](%gh-ic%/java/java-impl/src/com/intellij/ide/util/PackageChooserDialog.java)。

> 要使用 Java 特定组件，必须显式依赖 Java 插件。
> 详情请参阅 [](plugin_compatibility.md#java)。
>
{style="note"}
