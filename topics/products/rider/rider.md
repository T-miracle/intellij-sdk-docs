<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Rider 插件开发

<link-summary>了解如何为 Rider 开发插件。</link-summary>

<var name="productID" value="rider"/>
<var name="marketplaceProductID" value="rider"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

Rider 插件通常用于暴露 [ReSharper](https://www.jetbrains.com/resharper/) 插件的功能。
[Rider](https://www.jetbrains.com/rider/) 在 IntelliJ 平台上的使用方式比其他基于平台的 IDE 更为 [不同地](intellij_platform.md#rider)。
Rider 基于 IntelliJ 平台构建 C# 和 .NET IDE 的用户界面，语言专属功能由 ReSharper 提供。

> Rider 免费用于非商业用途

## IntelliJ IDEA 配置用于 Rider 插件开发 {id="intellij-idea-configuration-for-rider-plugin-development"}

尽管没有专用的 Rider SDK，但 [ReSharper 开发指南](https://www.jetbrains.com/help/resharper/sdk/getting_started.html) 涵盖了 Rider 插件的相关主题。
文档描述了 [配置](https://www.jetbrains.com/help/resharper/sdk/creating_plugin.html) 中 Gradle 构建脚本和 <path>settings.gradle</path> 文件，用于使用 [Gradle 构建系统](creating_plugin_project.md) 在 IntelliJ IDEA 中构建 Rider 插件。

> 请参阅 [](rider_extension_point_list.md) 以获取完整列表。
>
{style="note"}

## 使用 IDEA 和 ReSharper SDK 开发 Rider 插件 {id="developing-rider-plugins-with-the-idea-and-resharper-sdks"}

在开始新的 Rider 插件项目之前，请查阅文章 [为 ReSharper 和 Rider 编写插件](https://blog.jetbrains.com/dotnet/2019/02/14/writing-plugins-resharper-rider/)。
尤其是本文讨论了 _One Template to Rule Them All_，一种快速开始为 Rider 和 ReSharper 编写插件的方法。

更多背景信息请参阅 [使用 JetBrains Rider 构建 .NET IDE](https://www.codemag.com/Article/1811091/Building-a-.NET-IDE-with-JetBrains-Rider) 文章，其中包含 Rider 与 ReSharper 之间 _Rider Protocol_ 通信过程的高层次描述。
该文章是 ReSharper DevGuide 内容的良好补充，后者从代码层面讨论了该协议。

## 将自定义设置纳入插件 {id="including-custom-settings-into-a-plugin"}

Rider 插件可以引入自己的 <path>.DotSettings</path> 文件，并包含定制化的 [ReSharper 设置](https://www.jetbrains.com/help/resharper/Sharing_Configuration_Options.html)。
这在 例如 中非常有用，当插件自带文件模板时。

为了让 ReSharper 部分能够识别这些设置，设置文件应位于插件 JAR 文件的路径 <path>dotnet/Extensions/\$backend-plugin-id\$/settings</path> 下，其中 `backend-plugin-id` 根据以下规则计算：

- 如果 IntelliJ 插件 ID（即 <path>[plugin.xml](plugin_configuration_file.md)</path> 中的 [`<id>`](plugin_configuration_file.md#idea-plugin__id) 元素）包含点号，则 `backend-plugin-id` 与 IntelliJ 插件 ID 相同；
- 否则，`backend-plugin-id` 是 IntelliJ 插件供应商名称（[`<vendor>`](plugin_configuration_file.md#idea-plugin__vendor) 元素的 <path>plugin.xml</path>）和 IntelliJ 插件 ID 的拼接。

例如，对于一个具有以下 <path>plugin.xml</path> 内容的插件，会选取文件 <path>dotnet/Extensions/com.example.awesomeplugin/settings/templates.DotSettings</path>：

```xml
<idea-plugin>
  <id>com.example.awesomeplugin</id>
  <!-- ... -->
</idea-plugin>
```

而以下 <path>plugin.xml</path> 则需要将文件放置在 <path>dotnet/Extensions/Jean-Luc Picard.Enterprise/settings/templates.DotSettings</path> 路径下：

```xml
<idea-plugin>
  <id>Enterprise</id>
  <vendor>Jean-Luc Picard</vendor>
  <!-- ... -->
</idea-plugin>
```

## 从 Dotnet Rider 插件部分使用自定义图标 {id="using-custom-icons-from-the-dotnet-rider-plugin-part"}

一些功能集成，比如添加新的 gutter 标记或新的行标记，需要将 Dotnet 插件部分的 Icon 传递给 IntelliJ 插件部分。

可以通过如下方式注册此类情况的图标：

```c#
public static class MyIconIds
{
	// Note that the path string can _not_ start with a "/" here!
    public static readonly IconId RiderIconId =
            new FrontendIconId("icons/rider.svg");
}
```

然后应将图标转换为模型图标，通过类似以下调用传递给协议：

```c#
var modelIcon = Shell.Instance.GetComponent<IIconHost>()
        .Transform(frontendIconId);
```

IntelliJ 插件部分针对由 `IIconHost` 生成的模型的完整提升流程可以按如下方式实现：

```kotlin
// Get the first classloader from the list
// [RiderIconsCache::class.java.classLoader, ...pluginClassLoaders]
// that has the `path` in its resources
fun tryGetClassLoaderForPath(path: String): ClassLoader? {
	/* ... */
}

fun liftIcon(model: FrontendIconModel): Icon {
	return RiderIconCache.getInstance().getOrPut(model.path) {
		val iconLoader = tryGetClassLoaderForPath(model.path)
		if (iconLoader == null) {
			return@getOrPut ReSharperIcons.Special.InvalidIcon
		}

		val foundIcon = IconLoader.findIcon(model.path, iconLoader)
		if (foundIcon == null) {
			return@getOrPut ReSharperIcons.Special.InvalidIcon
		}
	}
}
```

如果需要为自定义功能的实现提供支持，可以调用此转换的入口点：

```kotlin
val icon = service<ProtocolIconRegistryService>().createIcon(iconModel)
```

这种图标传递的示例可以在 [JetBrains Rider 插件模板](https://github.com/ForNeVeR/rider-plugin-template) 中找到。

请注意，这种方式设置插件后端图标 ID 只在 Rider 中有效。
如果插件设计用于同时与 ReSharper 和 Rider 共同工作，请将图标作为 _自定义编译图标_ 添加。
具体步骤见 [ReSharper 开发指南](https://www.jetbrains.com/help/resharper/sdk/Platform__Icons.html#custom-compiled-icons)。

为了在 IntelliJ 平台中加载，此类图标应存在于 _某些_ 插件资源目录下的 <path>/resharper/$category/$iconName.svg</path> 中，其中：
- `$category` 是生成的 `ThemedIcons` C# 类的名称，需去掉 `ThemedIcons` 后缀
- 类加载器查找流程在此情况下与 `$iconName` 相同。
类加载器的查找过程在此情况下与 `FrontendIconModel` 相同。

## 开源 Rider 插件 {id="open-source-rider-plugins"}

参考现有项目有助于理解如何为 Rider 开发插件。
以下列出的插件均为开源项目，可展示如何实现不同的功能。
请注意，该列表包含 ReSharper 插件以及 Rider 插件。
由于 Rider 的许多语言特性与 ReSharper 引擎共享，且 Rider SDK 包含 ReSharper SDK，因此查看 ReSharper 插件也可能很有帮助。
同时请注意，这些插件可能与当前 SDK 的版本不一致。

* [ReSharper 和 Rider 对 Unity 的支持](https://github.com/JetBrains/resharper-unity)
* [JetBrains Rider 对 F# 的支持](https://github.com/JetBrains/fsharp-support)
* [AgentMulder](https://github.com/ERNICommunity/AgentMulder/)
* [CognitiveComplexity](https://github.com/matkoch/resharper-cognitivecomplexity/)
* [CyclomaticComplexity](https://github.com/JetBrains/resharper-cyclomatic-complexity/)
* [Exceptional](https://github.com/CSharpAnalyzers/ExceptionalReSharper/)
* [HeapAllocationsViewer](https://github.com/citizenmatt/resharper-heapview/)
* [InternalsVisibleTo](https://github.com/hmemcpy/ReSharper.InternalsVisibleTo/)
* [PresentationAssistant](https://github.com/JetBrains/resharper-presentation-assistant/)
* [StyleCop](https://github.com/StyleCop/StyleCop.ReSharper/)
* [Xao](https://github.com/hmemcpy/ReSharper.Xao/)
* [Rider 中的 Azure 工具包](https://github.com/JetBrains/azure-tools-for-intellij)
* [ReSharper 和 Rider 对 T4 语言的支持](https://github.com/JetBrains/ForTea)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
