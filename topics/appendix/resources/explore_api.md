<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 探索 IntelliJ 平台 API

<web-summary>
探索 IntelliJ 平台 API、导航扩展点、搜索代码以及查找示例的策略与工具。
</web-summary>

<link-summary>探索 API 的策略与工具。</link-summary>

有时在为 IntelliJ 平台实现插件功能时会遇到挑战。
这通常发生在两种情况下：

- 实现一个与 IDE 中已存在功能相似的特性，需要找到合适的扩展点或类以接入相关机制。
- 某个功能已经处于开发阶段，但尚不清楚 IntelliJ 平台的不同部分是如何相互交互的。
  在这种情况下，能够自信地导航 IntelliJ 平台代码，并在其他插件中找到相关示例是非常有帮助的。

本指南提供了一系列经过验证的策略，可帮助克服这些挑战，并收集足够的信息以继续工作。
以下建议将有助于在探索 IntelliJ 平台时建立信心。

<include from="intellij_platform.md" element-id="pluginAlternatives"/>

> 参阅 [](plugin_required_experience.md) 关于所需技术知识的内容。

## 扩展点（EPs） {id="extension-points-eps"}

### 浏览扩展点列表 {id="browse-lists-of-eps"}

发现新扩展点最重要的资源是平台直接提供的详尽列表
[IntelliJ 平台 SDK 文档](intellij_platform_extension_point_list.md).
该页面列出了所有扩展点，每个条目都包含指向在线源代码的链接以及指向
[IntelliJ 平台资源管理器](https://jb.gg/ipe),
的链接，其中展示了该扩展点在其他插件中的实际示例。
此外，针对不同 IDE 的专用扩展点列表可在 _产品特定_ 下找到。

### 使用补全信息 {id="use-autocompletion-information"}

另一种发现扩展点（EP）的方法是通过补全功能或浏览 EP XML 文件。
当在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中的 [`<extensions>`](plugin_configuration_file.md#idea-plugin__extensions) 块内的 `defaultExtensionNs="com.intellij"` 处打开新标签时，
IDE 将自动建议可能的扩展点。

<img src="plugin_xml_completion_suggestion.gif" alt="使用补全建议" width="706" border-effect="rounded"/>

这是发现未在 IntelliJ 平台文档中明确提及的新功能的第一步。
请注意，调用
[快速文档](https://www.jetbrains.com/help/idea/viewing-reference-information.html#inline-quick-documentation)
在补全弹出窗口中会显示扩展点的属性、实现类，以及直接链接到从
[IntelliJ 平台资源管理器](https://jb.gg/ipe).

### 搜索 IntelliJ 平台代码 {id="search-the-intellij-platform-code"}

使用
[跳转到声明](https://www.jetbrains.com/help/idea/navigating-through-the-source-code.html#go_to_declaration)
对在 <path>plugin.xml</path> 中实现的扩展点，可跳转到其 XML 文件中的定义。
它包含更多的扩展点，浏览该列表有助于发现相关功能。
[全局搜索](https://www.jetbrains.com/help/idea/searching-everywhere.html)
或
[跳转到文件](https://www.jetbrains.com/help/idea/discover-intellij-idea.html#navigation-and-search)
查找包含扩展点的所有文件。
使用 <path>*ExtensionPoints.xml</path> 作为搜索模式，并选择 <control>All Places</control> 作用域。

然而，如果一个内置或第三方插件为其他插件提供扩展点以供实现，
这些扩展点定义在插件的 <path>plugin.xml</path> 文件中，而不是在 IntelliJ 平台的 <path>*ExtensionPoints.xml</path> 文件中。
一个典型例子是 Markdown 插件暴露的扩展点，该扩展点为 Markdown 文件中的代码块内自定义语言提供了支持。

### 使用高级搜索 {id="use-advanced-search"}

探索内置或第三方插件的 <path>plugin.xml</path> 文件。
如果 IntelliJ 平台源码在插件项目中或在独立实例中可用，
使用
[结构化搜索](https://www.jetbrains.com/help/idea/structural-search-and-replace.html)
来查找满足以下条件的所有文件：

- 文件类型为 XML
- 它包含标签 [`<idea-plugin>`](plugin_configuration_file.md#idea-plugin)
- 文件处于作用域 <control>Project and Libraries</control>

![对 plugin.xml 进行结构化搜索](search_structurally_for_plugin_xml.png)

搜索结果将包含许多插件 XML 文件。
要查找第三方插件中特定扩展点的实现，请使用 IntelliJ 平台探索器（[](explore_api.md#search-the-intellij-platform-explorer)）。
检查其他插件的 <path>plugin.xml</path> 文件不仅有助于发现新功能，还能展示菜单项或通知组如何在 XML 文件中定义。

## 导航 IntelliJ 平台源代码 {id="navigating-the-intellij-platform-source-code"}

以下提示在大致了解搜索目标时，有助于在 IntelliJ 平台源代码中进行导航。
熟悉以下内容非常重要
[导航](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html#navigate_from_symbols) 和
[搜索](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html#find_everything)
源代码，以及其他基本功能 IntelliJ IDEA。

许多开发者在开发插件时会将
[IntelliJ 平台源代码](%gh-ic%/README.md)
保持在单独的 IDE 项目中打开。
其他用户在使用基于 [Gradle](creating_plugin_project.md) 的项目时，会默认访问 IntelliJ 平台的源代码。
虽然两种方法都能工作，但需要注意的是，不检查 IntelliJ 平台代码就开发插件几乎是不可能的。
以下所有建议都假设已经获取到了源代码。

### 查找示例实现 {id="find-example-implementations"}

在处理 EP 的接口或抽象类时，使用 IntelliJ IDEA 的
[跳转到实现](https://www.jetbrains.com/help/idea/navigating-through-the-source-code.html#go_to_implementation) 或
[查找用法](https://www.jetbrains.com/help/idea/find-usages-dialog.html)
功能来发现它们在 IntelliJ 平台中是如何被使用的示例。

### 查找特定的类名 {id="look-for-particular-class-names"}

许多功能的访问是通过 `Manager` 和 `Service` 类提供的，例如：

- `com.intellij.openapi.application.ApplicationManager`
- `com.intellij.psi.PsiManager`

因此，搜索匹配模式 `com.intellij.*Manager` 的类并查看结果列表会很有帮助。
注意，并非所有这些类都以 `com.intellij` 为前缀，同时也要注意
[自定义作用域](https://www.jetbrains.com/help/idea/configuring-scopes-and-file-colors.html)
可以限制搜索范围，例如仅限于 <path>idea-xxx.jar</path> 个文件。

### 检查包的内容 {id="inspect-the-contents-of-packages"}

当打开一个扩展点的接口或抽象类时，检查其包内容总是很有帮助。
例如，接口 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.sdkType"/></include> 位于 `com.intellij.openapi.projectRoots` 包中。
检查该包的内容会显示许多相关的类，在实现该功能时会非常有用。

### 按符号名称搜索 {id="search-for-symbol-names"}

有时直接搜索方法、类及其成员是有帮助的，如果可以猜测到其部分名称。
使用以下任一方式
[全局搜索或跳转到符号](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html#find_everything).
为了查找符号的所有出现位置，可在搜索窗口中将搜索范围更改为 <control>All Places</control>。

### 通过 UI 文本搜索 {id="search-by-ui-text"}

为了在不了解其扩展点或实现类名称的情况下找到现有 IDE 功能的实现，可搜索 UI 中显示的文本。

* 使用显示的文本或其部分作为 IntelliJ 平台项目中的 [搜索的目标](https://www.jetbrains.com/help/idea/finding-and-replacing-text-in-project.html)。
  * 如果该文本是本地化的，这将定位到包含该文本定义的 bundle 文件。
    从搜索确定的 bundle 文件中复制键值。
  * 将键值作为目标，在 IntelliJ 平台项目中进行搜索。
    此搜索将定位到实现或相关类，或在 [扩展](plugin_extensions.md) 声明中使用该键值的 [插件配置文件](plugin_configuration_file.md)。
  * 如果该键值在 <path>plugin.xml</path> 文件的扩展声明中被找到，则查找实现类属性值（在大多数情况下为 `implementationClass`），并
    [跳转到声明](https://www.jetbrains.com/help/rider/Navigation_and_Search__Go_to_Declaration.html#74fa64b7),
    或将属性值作为的
    [类搜索的目标](https://www.jetbrains.com/help/idea/searching-everywhere.html#Searching_Everywhere.xml)
    在 IntelliJ 平台代码库中查找实现。
* 如果文本未本地化，搜索很可能会找到所需的实现或相关类。
  此时搜索找到的方法/类的使用情况，并重复此步骤，直到找到实际的实现类。

### 避免使用内部类 {id="refrain-from-using-internal-classes"}

一般说明，使用实现类是强烈不推荐的（即 类名以 `Impl` 结尾，
位于 `impl` 包下，或包含在 <path>*-impl.jar</path> 中）。

被注解为
[`@ApiStatus.Internal`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/ApiStatus.java)
的 API 严禁使用，详情请参阅 [](api_internal.md) 及替代方案。

## 工具与参考 {id="tools-and-references"}

### 使用内部模式和 PsiViewer
{id="internalMode"}

在开发插件时，始终在 IntelliJ IDEA 中启用 [内部模式](enabling_internal.md)。
这将提供一系列工具，帮助开发、调试和测试 IntelliJ 平台插件。

其中最实用的功能之一是 [UI 检查器](internal_ui_inspector.md)，
在点击UI任何部分后，它会显示该部分的详细信息。
与之同样重要的是 <ui-path>Tools | Internal Actions | UI Debugger</ui-path> 工具。
它会显示IDE在与UI元素交互（例如点击按钮）时执行的所有操作。

最后，内部模式提供了 <ui-path>Tools | View PSI Structure…</ui-path> 和 <ui-path>Tools | View PSI Structure of Current File…</ui-path> 操作，
用于可视化 [PSI 树](psi.md)，请参阅 [文档](https://www.jetbrains.com/help/idea/psi-viewer.html)。
[PsiViewer 插件](https://plugins.jetbrains.com/plugin/227-psiviewer) 是一个独立插件，具备类似功能以检查PSI树，
并附带一个专用的工具窗口，可实时显示相关信息。
然而，它不显示关于 [占位符](stub_indexes.md) 或 [格式化模型](code_formatting.md) 的信息。

### 在IntelliJ平台探索器中搜索 {id="search-the-intellij-platform-explorer"}

[IntelliJ 平台资源管理器](https://jb.gg/ipe)
是一个用于浏览 [扩展点](plugin_extensions.md)（扩展点）和 [监听器](plugin_listeners.md)（API）的搜索工具，适用于所有在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上发布的开源 IntelliJ 平台插件的现有实现。
搜索结果直接链接到源文件，为在基于 IntelliJ 的 IDE 中实现自定义扩展和监听器提供灵感。

### 浏览可用引用 {id="browse-available-references"}

IntelliJ 平台 SDK 文档始终应作为获取信息的首要资源。
以下是进一步参考的简明列表：

- [](useful_links.md)
- [](learning_resources.md)
- [](intellij_platform_extension_point_list.md)
- 关于 [探索模块和插件 API](plugin_compatibility.md#exploring-module-and-plugin-apis) 的章节。
- [显著](api_notable.md) 和 [不兼容](api_changes_list.md)API 变更的列表。

## 调试入口点 {id="debugger-entry-points"}

以下技术可通过在常见 IDE 功能的入口点处设置断点，来查找负责特定功能的代码。

> 请确保沙箱 IDE 以调试模式运行。

### 查找一个意图操作、快速修复或其他修改文档的代码 {id="finding-an-intention-action-quick-fix-or-other-code-modifying-documents"}

<procedure>

1. 在 [`DocumentMutatorImpl.changeText()`](%gh-ic%/platform/core-impl/src/com/intellij/openapi/editor/impl/DocumentMutatorImpl.kt) 处添加断点（或在 2026.2 及更早版本中添加到 [`DocumentImpl.changedUpdate()`](%gh-ic%/platform/core-impl/src/com/intellij/openapi/editor/impl/DocumentImpl.java)）。
2. 在沙箱 IDE 实例中调用意图操作、快速修复或其他修改代码的功能。
3. 执行在断点处暂停。
4. 在堆栈跟踪中找到负责的类。

> 此断点将在任何功能修改文件文本时生效（不仅限于文档的直接修改，还包括通过 PSI、操作等间接修改）。

</procedure>

### 查找负责在编辑器中高亮显示某内容的代码 {id="finding-code-responsible-for-highlighting-something-in-the-editor"}

<procedure>

1. 在 [`HighlightInfoHolder.add()`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/daemon/impl/analysis/HighlightInfoHolder.java) 处添加断点。
2. 在沙箱 IDE 实例中修改编辑器中的文档，例如在高亮元素旁边添加一个空格。
3. 执行在断点处暂停。
   > 根据添加信息的数量，为断点添加条件可能会减少调试器的暂停次数。
   > 例如，为描述、严重性或其他属性添加条件。
4. 在堆栈跟踪中找到负责的类，如检查、注解器、高亮处理过程或其他（通常其名称自明）。

</procedure>

### 从编辑器、控制台及其他位置导航到文件 {id="navigating-to-files-in-the-editor-from-another-editor-console-and-other-places"}

<procedure>

1. 在 `init` 块的 [`OpenFileDescriptor`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/OpenFileDescriptor.java) 处添加断点。
2. 在沙箱 IDE 实例中调用导航功能。
3. 执行在断点处暂停。
4. 在堆栈跟踪中找到触发导航的调用。

</procedure>

### 捕获从 IDE 执行的进程 {id="catching-processes-executed-from-the-ide"}

<procedure>

1. 在 [`GeneralCommandLine(List<String>)`](%gh-ic%/platform/platform-util-io/src/com/intellij/execution/configurations/GeneralCommandLine.java) 的开头（接收 `command` 列表的构造函数）添加断点。
2. 在沙箱 IDE 实例中运行一个进程。
3. 执行在断点处暂停。
   > 根据执行的进程，可能涉及多个进程，例如执行主 Java 方法时，可能需要先运行代码编译过程再执行该方法。
   > 所需进程可通过检查 `command` 列表确定。
4. 根据需要，在堆栈跟踪中查找负责构建进程、设置进程参数或其他操作的代码。

</procedure>

### 查找负责打开对话框的代码 {id="finding-code-responsible-for-opening-a-dialog"}

<procedure>

1. 在沙箱 IDE 实例中打开一个对话框。
2. 返回主 IDE 并暂停程序执行。
3. 在 <control>Debugger</control> 工具窗口中，切换到 <control>Threads & Variables</control> 选项卡。
4. 在堆栈跟踪上方的线程下拉框中，选择 **AWT EventQueue** 线程（通过“EvenQueue”进行过滤）。
5. 在堆栈跟踪中查找触发对话框的代码。

</procedure>

### 查找负责显示弹出窗口的代码 {id="finding-code-responsible-for-showing-a-popup"}

<procedure>

1. 在 [`LightweightHint`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/LightweightHint.java) 和 [`ActionPopupMenuImpl`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/actionSystem/impl/ActionPopupMenuImpl.java) 构造函数的开头添加断点。
2. 在沙箱 IDE 实例中调用弹出菜单。
3. 执行在断点处暂停。
4. 在堆栈跟踪中找到负责的类。

</procedure>
