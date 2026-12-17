<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 索引与 PSI 存根（Stub）

<link-summary>索引框架允许在不将文件加载到内存并解析的情况下访问文件内容信息。</link-summary>

## 索引 {id="indexes"}

索引框架提供了一种快速查找特定元素、例如、包含特定单词的文件或具有特定名称的方法的途径，在大型代码库中。
插件开发者可以使用 IDE 自身构建的现有索引，并构建和使用自己的索引。

它支持两种主要类型的索引：

* [](file_based_indexes.md)
* [](stub_indexes.md)

基于文件的索引是直接建立在文件内容之上的。
假设索引是建立在序列化的 *存根树* 上。
源文件的存根树是其 [PSI](psi.md) 树的一个子集，仅包含对外可见的声明，并以紧凑的二进制格式序列化。

查询基于文件的索引会返回匹配特定条件的文件集合。
查询 stub 索引会返回匹配的 PSI 元素集合。
因此，自定义语言插件开发者通常在其插件实现中使用 [存根索引](stub_indexes.md)。

> [索引查看器](https://plugins.jetbrains.com/plugin/13029-index-viewer/) 插件可用于检查索引内容和属性。

## 索引模式（Dumb Mode） {id="dumb-mode"}

索引是一个可能耗时较长的过程。
它在后台执行，期间所有 IDE 功能仅限于不需要索引的功能：基本文本编辑、版本控制等。
此限制由 [`DumbService`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbService.kt) 管理。
违规情况通过 [`IndexNotReadyException`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/IndexNotReadyException.java) 报告，参阅其文档以了解如何调整调用方。

`DumbService` 提供了查询 IDE 当前是否处于“索引模式”（索引访问被禁止）或“智能模式”（所有索引已构建并可使用）的 API。
它还提供了延迟代码执行，直到索引准备就绪的方法。

<video src="https://www.youtube.com/watch?v=ApdNfPuGJRU"/>

学习如何通过索引模式访问、按需索引和轻量级启发式技术提升插件性能，并简化你的开发流程，
同时保持强大的编码辅助功能。

### `DumbAware` API

{id="DumbAwareAPI"}

> 使用检查 <control>Plugin DevKit | Code | Can be DumbAware</control>（2025.1+）来查找实现。
> 那可能被标记为 `DumbAware`。
>
{style="tip" title="查找候选项"}

#### 扩展点 {id="extension-points"}

某些 [扩展点](plugin_extension_points.md) 的实现可以在索引模式下通过实现标记为可用。
[`DumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbAware.java).
这些扩展点标记为
![DumbAware](https://img.shields.io/badge/-DumbAware-darkgreen?style=flat-square)
标签在 [](intellij_platform_extension_point_list.md)。

常用的扩展点包括 [`CompletionContributor`](code_completion.md)、[`(External)Annotator`](syntax_highlighting_and_error_highlighting.md#annotator) 以及各种
[运行配置](run_configurations.md) 扩展点。
自 2024.2 版本起，还包括 [意图操作](code_intentions.md) 和 [快速修复](quick_fix.md)。

#### 操作 {id="actions"}

对于在索引模式下可用的 [操作](action_system.md)，请扩展 [`DumbAwareAction`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/project/DumbAwareAction.java)（不要覆盖 `AnAction.isDumbAware()`，而是）。

#### 其他 API {id="other-api"}

其他 API 可能通过扩展 [`PossiblyDumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/PossiblyDumbAware.java) 来表明其在索引模式下的兼容性。

### 测试 {id="testing"}

为测试目的切换索引模式，请在 IDE 运行在 <ui-path>Tools | Internal Actions | Enter/Exit Dumb Mode</ui-path> 时调用
当 IDE 运行在 [内部模式](enabling_internal.md) 时。

## Gists

有时，以下条件成立：

* 文件索引的聚合功能是不需要的。
  只需要基于特定文件内容计算一些数据，并将其缓存到磁盘上。
* 在索引期间不需要立即为整个项目计算数据（例如这会减慢索引速度，且/或该数据可能仅在项目文件的少数子集上才被需要）。
* 数据可以在请求时懒惰地重新计算，且不会带来显著的性能开销。

在这种情况下可以使用 [基于文件的索引](file_based_indexes.md)，但文件 gist 提供了一种懒惰计算数据、磁盘缓存以及更轻量级 API 的方式。
请参阅 [`VirtualFileGist`](%gh-ic%/platform/indexing-api/src/com/intellij/util/gist/VirtualFileGist.java) 和 [`PsiFileGist`](%gh-ic%/platform/indexing-api/src/com/intellij/util/gist/PsiFileGist.java) 文档。

> 请注意在 [`VirtualFileGist`](%gh-ic%/platform/indexing-api/src/com/intellij/util/gist/VirtualFileGist.java)Javadoc中提到的性能影响。

**示例：**

- `VirtualFileGist`: [`ImageInfoIndex`](%gh-ic%/images/src/org/intellij/images/index/ImageInfoIndex.java) 计算在UI特定部分需要显示的图像尺寸/位深度。
- `PsiFileGist`: [`JavaSimplePropertyGist`](%gh-ic%/java/java-indexing-impl/src/com/intellij/psi/impl/JavaSimplePropertyGist.kt) 在Java中提供简单的属性。

## 提高索引性能 {id="improving-indexing-performance"}

### 性能指标 {id="performance-metrics"}

<primary-label ref="2020.2"/>

以JSON格式生成的索引性能指标保存在 [日志目录](https://intellij-support.jetbrains.com/hc/en-us/articles/206544519-Directories-used-by-the-IDE-to-store-settings-caches-plugins-and-logs)（参阅 [安全沙箱目录](ide_development_instance.md#the-development-instance-sandbox-directory) 获取开发实例）。
从2021.1版本开始，这些指标也以HTML格式提供。

### 避免使用AST {id="avoid-using-ast"}

尽可能使用 [词法分析器](implementing_lexer.md) 信息，而非解析树。

如果无法避免，使用轻量级AST，它不会在内部创建内存消耗大的AST节点，因此遍历可能更快。
通过将 `FileContent` 输入参数转换为 [`PsiDependentFileContent`](%gh-ic%/platform/core-api/src/com/intellij/util/indexing/PsiDependentFileContent.java) 并调用 `getLighterAST()` 来获取 [`LighterAST`](%gh-ic%/platform/core-api/src/com/intellij/lang/LighterAST.java)。
请确保仅遍历所需的节点。
参阅 [`RecursiveLighterASTNodeWalkingVisitor`](%gh-ic%/platform/core-impl/src/com/intellij/psi/impl/source/tree/RecursiveLighterASTNodeWalkingVisitor.java) 和 [`LightTreeUtil`](%gh-ic%/platform/core-impl/src/com/intellij/psi/impl/source/tree/LightTreeUtil.java) 以获取有用的工具方法。

对于 [存根索引](stub_indexes.md)，实现 [`LightStubBuilder`](%gh-ic%/platform/core-impl/src/com/intellij/psi/stubs/LightStubBuilder.java)。

如果自定义语言包含懒解析元素，且这些元素从未或极少包含任何存根，请考虑实现 [`StubBuilder.skipChildProcessingWhenBuildingStubs()`](%gh-ic%/platform/core-api/src/com/intellij/psi/StubBuilder.java)（最好使用词法分析器/节点文本）。

对于 XML 的索引，也请考虑使用 [`NanoXmlUtil`](%gh-ic%/platform/indexing-impl/src/com/intellij/util/xml/NanoXmlUtil.java)。

### 共享项目索引 {id="shared-project-indexes"}

对于大型项目，构建并提供预构建的共享项目索引是有益的，参阅 [共享项目索引](https://www.jetbrains.com/help/idea/shared-indexes.html#project-shared-indexes)。
参阅 [IntelliJ 共享索引工具示例](https://github.com/JetBrains/intellij-shared-indexes-tool-example)。
