<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 测试项目和测试数据目录

<link-summary>在测试执行期间将测试数据添加到测试项目中。</link-summary>

<include from="testing_plugins.md" element-id="testSamples"/>

<include from="tests_and_fixtures.md" element-id="testFrameworkDependencies"/>

测试夹具 创建一个 *测试项目* 环境。
除非项目创建被自定义，否则测试项目将包含一个模块和一个源根，称为 <path>src</path>。
测试项目文件存在于临时目录或内存文件系统中，具体取决于所使用的 [`TempDirTestFixture`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/TempDirTestFixture.java) 实现方式。

[`BasePlatformTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/BasePlatformTestCase.java) 使用内存实现；在使用 `IdeaTestFixtureFactory.createCodeInsightFixture()` 设置测试环境时，该实现是可配置的。

> 如果测试使用内存实现且测试执行被中止，持久化的文件系统缓存可能与内存结构不同步，从而导致测试中出现虚假错误。
> 如果在一系列成功运行后出现意外错误，请**尝试重新运行测试**，如果这没有帮助，请**删除 [安全沙箱目录](ide_development_instance.md#the-development-instance-sandbox-directory) 中的“system”子目录**。
>
{style="warning"}

## 测试数据文件 {id="testdata-files"}

插件通常将其测试数据（例如插件功能将执行的文件和预期输出文件）存储在 <path>testdata</path> 目录中。
这只是一个位于插件内容根目录下的目录，而不是源码根目录下的目录。
<path>testdata</path> 中的文件通常不是有效的源代码，且不应被编译。

为了指定 <path>testdata</path> 的位置，需要重写 `getTestDataPath()` 方法。
默认实现假定插件作为 IntelliJ 平台源码树的一部分运行，对于第三方插件来说并不适用。

> IntelliJ 平台测试中一个广泛采用的模式是，使用正在执行的测试方法名称作为构建 <path>testdata</path> 文件路径的基础。
> 这样可以使得不同测试方法之间大部分代码得以复用，这些方法测试同一功能的不同方面，该方法也推荐用于第三方插件测试。
> 可通过 `UsefulTestCase.getTestName()` 获取测试方法的名称。
>
{style="note"}

> 如果插件基于 Java 支持构建，请参阅 [](testing_faq.md#how-to-test-a-jvm-language) 以设置测试环境，从而自动获取所需的 _Mock JDK_。
>
{style="note"}

要将文件或目录从 <path>testdata</path> 目录复制到测试项目目录，可使用 `copyFileToProject()` 和 `copyDirectoryToProject()` 方法，这些方法来自 [`CodeInsightTestFixture`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestFixture.java)。

大多数插件测试中的操作都需要在内存编辑器中打开一个文件，其中将执行高亮、补全等操作。
内存编辑器实例由 `CodeInsightTestFixture.getEditor()` 返回。
从 <path>testdata</path> 目录复制文件到测试项目目录，并立即在编辑器中打开该文件，可使用 `CodeInsightTestFixture.configureByFile()` 或 `configureByFiles()` 方法。
后者会将多个文件复制到测试项目目录，并在内存编辑器中打开其中的第一个文件。

或者，使用其他方法，这些方法的参数均标注了 [`@TestDataFile`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/TestDataFile.java)。
这些方法会将指定文件从 <path>testdata</path> 目录复制到测试项目目录，打开指定文件中的第一个文件在内存编辑器中，并执行请求的操作，例如高亮显示或代码补全。

> IDE 支持在测试代码与相关测试数据文件之间进行智能导航；更多详情请参阅此 [博客文章](https://blog.jetbrains.com/platform/2017/10/improvements-in-testing-intellij-platform-plugins/)。
>

### 特殊标记 {id="special-markup"}

当文件在内存编辑器中打开时，文件内容中的特殊标记可以指定光标位置或选择范围。

使用以下任一标记：
* `<caret>` 指定光标应放置的位置。
* `<selection>` 和 `</selection>` 指定选中文本范围的起始和结束位置。
* `<block>` 和 `</block>` 指定列选择的起始和结束点。
