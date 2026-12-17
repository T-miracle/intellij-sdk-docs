<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 插件与 IntelliJ 平台产品的兼容性

<link-summary>声明并验证为多个基于 IntelliJ 平台的 IDE 开发的插件的兼容性。</link-summary>

所有基于 IntelliJ 平台的产品均建立在相同的底层 API 之上。
部分产品共享平台构建的特性，例如 IntelliJ IDEA 和 Android Studio 中的 Java 支持。
这些共享特性背后是共享的组件。
在为 IntelliJ 平台编写插件时，重要的是要理解并声明对这些组件的依赖关系。
否则，插件可能无法在某个产品中加载或运行，因为其依赖的组件不可用。

## 声明插件依赖关系 {id="declaring-plugin-dependencies"}

从依赖关系的角度来看，一个 _模块_ 可以被视为一个内置插件，作为产品不可移除的一部分进行分发。
依赖的定义是：一个插件项目在基于 IntelliJ 平台的产品中运行时，必须依赖某个模块的存在。
声明对模块的依赖也表达了插件与产品的兼容性，即 IntelliJ 平台在加载插件之前，会判断产品中是否包含支持该插件的正确模块。

[](plugin_dependencies.md) 描述了声明插件依赖和可选插件依赖的语法。
本文档描述了 IntelliJ 平台模块的功能，以帮助确定插件的依赖关系。

IntelliJ 平台处理依赖声明的方式由 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件的内容决定：
* 如果插件未在其 <path>plugin.xml</path> 文件中声明任何依赖项，或者仅声明了对其他插件的依赖而没有对模块的依赖，则该插件被视为一个遗留插件，仅在 IntelliJ IDEA 中加载。
  此依赖声明配置已弃用；不要在新的插件项目中使用它。
* 如果插件在其 <path>plugin.xml</path> 文件中声明了至少一个模块依赖，则当基于 IntelliJ 平台的产品包含插件所声明的所有模块和插件时，该插件将被加载。

> 始终验证声明的依赖项是否按预期工作，请参阅 [](#verifying-dependency)。
>
{style="warning"}

## 模块 {id="modules"}

一个“模块”表示一个内置插件，是产品不可移除的一部分。
一些模块在所有产品中都可用，而一些模块仅在某些产品中，甚至仅在一个产品中可用。
本节识别并讨论了两种类型的模块。

### 与模块声明不兼容 {id="declaring-incompatibility-with-module"}
<primary-label ref="2020.2"/>

插件可以通过在其 <path>plugin.xml</path> 中指定包含模块 ID 的 [`<incompatible-with>`](plugin_configuration_file.md#idea-plugin__incompatible-with) 来声明与任意模块的不兼容性。

### 所有产品中可用的模块 {id="modules-available-in-all-products"}

基于 IntelliJ 平台的所有独立 IDE 产品中均包含一组核心模块。
这些模块提供了一组共享功能。
以下表格列出了当前在所有产品中可用的模块。

> 所有插件都应声明对 **`com.intellij.modules.platform`** 的依赖，以表明对共享功能的依赖。
>
{style="note"}

| [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 元素的模块 | 功能                                                                                                 |
|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **`com.intellij.modules.platform`**                                                 | 消息传递、主题、UI 组件、文件、文档、操作、组件、服务、扩展、编辑器        |
| `com.intellij.modules.lang`                                                         | 文件类型，词法分析器，解析器，高亮显示，引用，代码补全，查找，重命名，格式化，代码导航 |
| `com.intellij.modules.xml`                                                          | XML，XML DOM，XSD/DTD，DOM 模型                                                                              |
| `com.intellij.modules.vcs`                                                          | VCS 版本号，文件状态，变更列表，文件历史记录，注释                                    |
| `com.intellij.modules.xdebugger`                                                    | 调试会话，栈帧，断点，源代码位置，内存视图，跟踪实例                  |

当插件仅依赖上述表格中的一个或多个模块，并在 <path>plugin.xml</path> 中声明了这些模块的依赖关系时，基于 IntelliJ 平台开发的 JetBrains 产品将加载该插件。

### 功能专用模块 {id="modules-specific-to-functionality"}

更专业的功能也通过 IntelliJ 平台产品中的模块和插件提供。
例如，`com.intellij.modules.python` 模块支持 Python 语言特有的功能。
如果插件使用了本模块的功能，例如 Python 特有的检查和重构功能，则必须声明对该模块的依赖关系。

注意，并非所有产品都定义并声明模块。
例如，PhpStorm 没有自己的模块，但该产品本身依赖于（并随产品一同提供）PHP 语言插件。
如果插件项目声明了对本 PHP 语言插件的依赖，则该插件项目与 PHP 功能兼容。

> 为 JetBrainsIDE 提供的高级功能对比工具可用 [此处](https://www.jetbrains.com/products/compare/)。
>

下表列出了常用模块或内置插件，它们提供特定功能，以及当前随产品一同提供的产品列表。
该表并非详尽，要查看所有可用模块的完整列表，请在 <path>plugin.xml</path> 文件中的 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 元素内触发代码补全。

| 模块或插件用于 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 元素 | 功能                                                                                                                                       | 产品兼容性                                                                                                                                                      |
|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `com.intellij.modules.java` 或 `com.intellij.java`<p> 请参阅下文 [](#java)。</p>                 | **Java** 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                       | IntelliJ IDEA，Android Studio                                                                                                                                              |
| `com.intellij.modules.androidstudio`                                                          | Android SDK 平台，构建工具，平台工具，SDK 工具                                                                                        | Android Studio                                                                                                                                                             |
| `com.intellij.modules.cidr.lang`                                                              | **C、C++、Objective-C/C++** 语言 PSI 模型，Swift/Objective-C 交互，检查，意图操作，补全，重构，测试框架     | AppCode，CLion                                                                                                                                                             |
| `com.intellij.modules.cidr.debugger`                                                          | 调试器监视变量，表达式求值，断点，内联调试                                                                                        | AppCode，CLion，RubyMine                                                                                                                                                   |
| `com.intellij.modules.appcode` 或 `com.intellij.appcode`<p> 请参阅下文 [](#appcodeclion)。</p>   | Xcode 项目模型，CocoaPods，Core Data 对象，设备与模拟器支持                                                                       | AppCode                                                                                                                                                                    |
| `com.intellij.modules.clion` 或 `com.intellij.clion`<p> 请参阅下文 [](#appcodeclion)。</p>       | CMake，性能分析器，嵌入式开发，远程开发，远程调试，反汇编                                                                | CLion                                                                                                                                                                      |
| `com.intellij.cidr.base`                                                                      | 原生调试器集成，工具类，C/C++ 项目模型/工作区支持（OCWorkspace，CidrWorkspace 等），C/C++ 构建与运行支持 | AppCode，CLion                                                                                                                                                             |
| `com.intellij.database`                                                                       | **数据库工具和 SQL** 语言 PSI 模型，检查，补全，重构，查询                                                        | DataGrip, IntelliJ IDEA 企业版，AppCode, PhpStorm, PyCharm 专业版，RubyMine, CLion，GoLand, Rider，以及 WebStorm 如果安装了数据库工具和 SQL 插件。 |
| `org.jetbrains.plugins.go`                                                                    | **Go** 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                         | GoLand                                                                                                                                                                     |
| `com.intellij.modules.python`                                                                 | **Python** 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                     | PyCharm，以及安装了 Python 插件的其他产品。                                                                                                             |
| `com.intellij.modules.rider`                                                                  | 背景连接到 **ReSharper** 进程                                                                                                   | Rider                                                                                                                                                                      |
| `com.intellij.modules.ruby`                                                                   | **Ruby** 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                       | RubyMine，以及 IntelliJ IDEA 企业版，如果安装了 Ruby 插件。                                                                                                      |
| `com.intellij.modules.ultimate`                                                               | 许可证                                                                                                                                           | 所有商业 IDE（IntelliJ IDEA 企业版，PhpStorm，DataGrip，……）                                                                                                      |
| `com.intellij.swift`                                                                          | Swift 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                      | AppCode，CLion                                                                                                                                                             |
| `com.jetbrains.php`                                                                           | PHP 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                        | PhpStorm，以及如果安装了 PHP 插件，则还包括其他产品。                                                                                                               |
| `JavaScript`                                                                                  | JavaScript 语言 PSI 模型，检查，意图操作，补全，重构，测试框架                                                 | WebStorm，以及如果安装了 JavaScript 插件，则还包括其他产品。                                                                                                        |

#### Java
[Java 语言功能](https://blog.jetbrains.com/platform/2019/06/java-functionality-extracted-as-a-plugin/) 于 2019.2 版本从 IntelliJ 平台中作为插件提取。
该重构将 Java 实现与平台中其他非语言部分分离。
必须设置对 Java 插件（插件 ID `com.intellij.java`）的依赖，具体请参阅 [](plugin_dependencies.md)。

#### AppCode/CLion
<primary-label ref="2020.3"/>

[AppCode 和 CLion 代码结构已重新组织](https://blog.jetbrains.com/clion/2020/12/migration-guide-for-plugins-2020-3/) 在 2020.3 版本中。
该重构将一些功能提取到特定模块中，以提高可维护性和在 AppCode/CLion 及其他 JetBrains IDEs 之间的复用性。
因此，[依赖项](plugin_dependencies.md) 在 [AppCode](app_code.md) 和 [CLion](clion.md) 功能的表达方式会根据目标 IDE 的版本而有所不同。

## 探索模块和插件 API {id="exploring-module-and-plugin-apis"}

一旦在 <path>plugin.xml</path> 中声明了 [对模块或插件的依赖](plugin_dependencies.md)，探索该依赖项中可用的包和类就变得很有用。
下面部分提供了一些推荐步骤，用于发现项目所依赖的模块或插件中可用的内容。
这些步骤假设项目已正确配置了 Gradle 构建脚本和 <path>plugin.xml</path> 依赖项。

### 作为消费者探索 API {id="exploring-apis-as-a-consumer"}

探索插件或模块中可用的包和类会利用 IntelliJ IDEAIDE 中的功能。

如果项目未保持最新状态，请先执行 [重新导入 Gradle 项目](https://www.jetbrains.com/help/idea/work-with-gradle-projects.html#gradle_refresh_project)。
重新导入项目将自动更新依赖项。

在 <control>Project</control> 工具窗口中，选择 <control>Project</control> 视图，并滚动到底部以查看 [外部库](https://www.jetbrains.com/help/idea/project-tool-window.html#content_pane)。
查找名为 `Gradle:unzipped.com.jetbrains.plugins:foo:` 的库，其中“foo”与 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签内容或 Gradle 构建脚本中的插件依赖声明相匹配或相似。
<path>plugin.xml</path> 中的标签或 Gradle 构建脚本中的插件依赖声明
(2.x: [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins), 1.x: [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins)).

下图展示了在 [配置 Gradle 构建脚本](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute) 和 [配置 plugin.xml](dev_alternate_products.md#configuring-pluginxml) 中解释的示例插件项目外部库配置。

![PhpStorm 项目库示例](php_prj_libs.png){width="700"}

展开外部库（如图所示）以显示库中包含的 JAR 文件。
展开 JAR 文件，查看其中的包和反编译后的类。

### 作为扩展者探索 API {id="exploring-apis-as-an-extender"}

如果项目依赖于某个插件或模块，在某些情况下，项目也可以 [扩展](plugin_extensions.md) 从插件或模块中获取的功能。

> 请参阅 [](explore_api.md) 以获取更多详细信息和策略。
> 针对不同 IDE 的专用扩展点列表位于 _Product Specific_ 下。
>

为了浏览扩展的机会，首先将光标置于项目 <path>plugin.xml</path> 文件中 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 元素的内容上。
使用 [跳转到声明](https://www.jetbrains.com/help/idea/navigating-through-the-source-code.html#go_to_declaration)IDE 功能导航到项目所依赖的插件的 <path>plugin.xml</path> 文件。

例如，对项目 <path>plugin.xml</path> 文件中的 `<depends>com.jetbrains.php</depends>` 声明执行此操作，将导航到 <path>plugin.xml</path> 文件，该文件属于 `com.jetbrains.php`（PHP）项目。
在 IntelliJ 平台中，一个常见的但并非普遍存在的模式是：插件（如 PHP）声明 [`<extensionPoints>`](plugin_configuration_file.md#idea-plugin__extensionPoints)，然后将其每个声明作为 [`<extensions>`](plugin_configuration_file.md#idea-plugin__extensions) 实现。
继续示例，搜索 PHP 插件的 <path>plugin.xml</path> 文件以查找：
* `<extensionPoints>` 以查找扩展 PHP 插件功能的机会。
* `<extensions defaultExtensionNs="com.jetbrains.php">` 以查找 PHP 插件扩展功能的位置。
  扩展命名空间（在此示例中为 `com.jetbrains.php`）将与 [`<id>`](plugin_configuration_file.md#idea-plugin__id) 文件中定义的 <path>plugin.xml</path> 匹配。

> 如果依赖插件 [内置其 API 源码](bundling_plugin_openapi_sources.md) 存在于分发文件中，则 Gradle IntelliJ Plugin（1.7.0+）会将其附加到 IDE 中的插件依赖项，使在导航到插件 API 类时能够访问源代码。
>


## 验证依赖关系 {id="verifying-dependency"}

在将插件项目标记为仅依赖于目标产品中的模块（除了 `com.intellij.modules.platform`）之前，需确认该插件没有隐式依赖于特定于 IntelliJ IDEA 的 API。

对于 [基于 Gradle](developing_plugins.md) 项目，[](verifying_plugin_compatibility.md#plugin-verifier) 可用于确保与所有指定的目标 IDE 兼容。

对于基于 DevKit 的项目，[创建一个 SDK](setting_up_theme_environment.md#add-intellij-platform-plugin-sdk) 应指向目标 IntelliJ 平台产品安装路径，例如PhpStorm，而不是 IntelliJ IDEA。
使用与目标产品相同的 IntelliJ 平台开发版本。

根据上述表格，[JetBrains Marketplace](https://plugins.jetbrains.com/) 会自动检测与插件兼容的 JetBrains 产品，并将兼容性信息提供给插件开发者。
兼容性信息决定了插件是否对特定 JetBrains 产品用户可用。
在远程开发中，兼容性逻辑分别应用于后端和前端安装，因此插件可能仅在一边可用，或在两边均可用。
请参阅 [插件管理](plugin_management_in_split_mode.md)。

## 平台 API 兼容性 {id="platform-api-version-compatibility"}

IntelliJ 平台及其内置插件的 API 可能在不同版本间发生变更。
可能导致插件失效的重大变更列于 [](api_changes_list.md) 页面。
