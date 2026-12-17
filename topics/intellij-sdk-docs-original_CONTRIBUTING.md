<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 为 IntelliJ 平台 SDK 做出贡献

<link-summary>在 IntelliJ 平台 SDK 文档中贡献的基本规则。</link-summary>

本文档描述了我们对开源 IntelliJ 平台 SDK 文档和示例代码的贡献指南。
在开始向 SDK 贡献内容之前，请仔细阅读本页以及 [行为准则](intellij-sdk-docs-original_CODE_OF_CONDUCT.md) 和 [许可证](https://github.com/JetBrains/intellij-sdk-docs/blob/main/LICENSE.txt)文档。

有关为 IntelliJ 平台本身做出贡献的信息，请访问 [](platform_contributions.md)。

## 创建 IntelliJ 平台 SDK 内容 {id="creating-intellij-platform-sdk-content"}

欢迎为 IntelliJ 平台 SDK 文档贡献内容！

在撰写新主题或大幅扩充现有页面之前，
请在 [IJSDK YouTrack 项目](https://youtrack.jetbrains.com/newIssue?project=IJSDK&clearDraft=true&c=) 中创建一个问题，
以免重复工作，并就初稿的形式达成一致。
提前沟通有助于确认内容需求，减少稿件未被采纳的风险。

请从 [GitHub](https://github.com/JetBrains/intellij-sdk-docs) 克隆 _intellij-sdk-docs_ 项目，进行添加或更改，然后提交拉取请求。
或者，首先单击每个页面顶部的<control>编辑页面</control>链接。

在创建或更改内容之前，请参阅以下指南：

* [](sdk_style.md).
  本指南描述了内容风格和语法方面的文档约定。
* [](sdk_code_guidelines.md).
  该指南介绍代码示例的组织方式、项目设置和命名约定。

## 仓库结构 {id=repository-structure}

文档使用 [Writerside](https://www.jetbrains.com/writerside/) 构建。
本项目不提供本地命令行构建支持。请安装 [Writerside](https://plugins.jetbrains.com/plugin/20158-writerside) 插件，在 IDE 中预览页面并验证链接、锚点和包含内容。

* <path>topics/</path> 存放 Markdown 和 XML 主题页。全站文件名唯一，引用时只需指定文件名。
* <path>reference_guide/</path> 存放[不兼容的 API 变更](api_changes_list.md)列表。
* <path>ijs.tree</path> 定义[目录](sdk_style.md#table-of-contents)，所有页面都必须在此注册。
* <path>v.list</path> 定义当前平台版本、链接前缀和库版本等变量。
* <path>labels.list</path> 定义版本和状态标签，供 <code>&lt;primary-label&gt;</code> 使用。
* <path>topics/_shared/</path> 存放可复用片段，例如 <path>snippets.topic</path> 中的 <code>ep</code> 和 <code>epLink</code>。
* <path>images/</path> 存放图片，每个主题或页面有对应的子目录。
* <path>code_samples/</path> 存放可构建的 [](code_samples.md)，源码引用中的路径以此目录为基准。
* <path>.github/scripts/</path> 存放内容生成脚本。
* <path>scripts/</path> 存放本地工具，例如用于提交前检查页面的 <path>check_pages.sh</path>。

### 生成内容 {id="generated-content"}

以下文件或区域由 <path>.github/scripts</path> 中的脚本生成，并会自动覆盖，因此请勿编辑它们：

* <path>topics/_generated/</path>（Android Studio 版本），由 <path>android_studio_releases.main.kts</path> 生成。
* <path>topics/appendix/resources/ep_lists/_generated/</path>（扩展点列表）。
* 在 <path>plugin_configuration_file.md</path> 和 <path>live_templates_configuration_file.md</path> 中位于 `GENERATED CONTENT START` 与 `GENERATED CONTENT END` 之间的区域，由 <path>generate_descriptor_pages.main.kts</path> 生成。
* 在 <path>v.list</path> 中位于 `GENERATED CONTENT START` 与 `GENERATED CONTENT END` 之间的区域，由 <path>libraries_releases.main.kts</path> 生成。

若要修改生成内容，请修改脚本或其上游源文件。

生成内容不受 [](sdk_style.md) 中格式规则的约束，因为生成器或其源格式无法表达这些规则。
生成内容中的文本，如措辞、链接和术语，仍需遵循风格指南。

## 写作前进行研究 {id="research-before-writing"}

1. 首先搜索现有 API、扩展点或概念的覆盖内容。
   优先扩展现有页面或章节，而非创建新页面。
2. 每一项 API 声明都必须与 IntelliJ 平台源代码进行核对。
   类名、方法签名、扩展点名称以及版本号必须与代码一致
   在由 `%\ijPlatformReleaseTag%` 在 <path>v.list</path> 中定义的发布标签处。
   请参阅 [](sdk_style.md#links-to-intellij-platform-source) 以获取源码链接。
3. 说明影响插件代码的因素。
   对于每一个规则，解释它对插件代码的含义：应该做什么或避免什么，以及原因。
   不描述机制，除非说明其对读者的影响。
   不要将实现细节，例如断言或内部代码路径，转化为读者需要遵循的规则，除非插件能够实际触发这些细节。
   在使用类作为示例之前，需说明该类与所描述 API 之间的关系。
   不要链接到或推荐带有 `@ApiStatus.Internal` 标注的 API，也不要在示例中使用；IDE 会报告此类链接。
4. 优先使用实时代码而非粘贴的代码。
   如果 <path>code_samples/</path> 中的示例展示了主题内容，应使用 [包含它](sdk_style.md#source-code) 结合 `{src="..." include-symbol="..."}` 而非直接复制。

## 范围与粒度 {id="scope-and-granularity"}

* 一页内容只涵盖一个概念或功能，并回答插件开发者的一个具体问题，例如，“如何提供内联提示？”。
* 典型页面的正文行数为 25 到 100 行，不包含空白行、代码块、图表和表格。
  这是描述，而非限制。
  页面内容较长时，如果各部分相互关联，是完全可以接受的，例如，[](threading_model.md)。
  当页面涵盖多个独立主题时，建议将其拆分为子页面，嵌套在 <path>ijs.tree</path> 之下。
  参考页面，如 Gradle 任务列表或插件描述文件元素列表，可以非常长。
* 当内容仅在当前页面的上下文中才有意义时，可为现有页面添加一个部分。
  当内容具有独立的扩展点或 API 时，应创建新页面，以便读者可以直接搜索到它。
* 文档当前的 API。
  当前版本由 `%\ijPlatformReleaseTag%` 在 <path>v.list</path> 中定义。
  当一个 API 被新版本替代时，应首先文档化新 API，并将原有内容移至后续部分，标题为版本号，
  例如，`## Pre-2026.2: ...`，或移动到标签页：`<tab title="2026.2+">` 和 `<tab title="Pre-2026.2">`。
* 仅描述最多比当前版本早两个主要版本的旧方法。
  例如，如果当前版本是 2026.3，则描述 2026.1 及以后版本的方法，但不描述 2025.3 及更早版本的方法。
  此规则适用于新内容。
  现有页面可保留旧版本特定内容，只要这些内容仍然有用。

### 页面类型 {id="page-types"}

在以下示例基础上创建新页面模型：

| 类型                                 | 示例                                      | 特性                                                                                                                                                                                  |
|--------------------------------------|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 概念或架构              | [](disposers.md), [](threading_model.md)       | 以一个连贯的故事解释平台机制：首先介绍模型，然后说明由此推导出的规则和 API，最后说明如何诊断问题。图表用于展示难以用文字描述的行为。 |
| 功能或扩展点参考 | [](execution.md), [](inlay_hints.md)           | 引言文本和主要类的概览，然后按 API 或扩展点分节，每个节附带 IntelliJ 平台中实际实现的链接作为示例。                   |
| 教程步骤                        | [](annotator.md)                               | 带编号的标题，`<tldr>` 包含 _Reference_、_Code_ 和 _Testing_ 链接，共享教程头部，步骤由 <path>code_samples/</path> 支持。                                                  |

一个新页面遵循此结构（详情参阅 [](sdk_style.md#page-format)）：

```md
<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Concise Page Title

<web-summary>One or two sentences for search engines and llms.txt describing what the page covers in the context of IntelliJ Platform plugins.</web-summary>

<link-summary>One sentence describing what the page covers.</link-summary>

Introductory text without a heading: what the feature is and when a plugin needs it.

## Implementation

To provide X, implement [`XProvider`](%gh-ic%/platform/.../XProvider.kt)
and register it in <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.xProvider"/></include>.
```
{ignore-vars="true"}

如果页面包含此类链接，则在 `<link-summary>` 下方添加一个 `<tldr>` 块，并在其后添加 [高亮链接](sdk_style.md#highlighted-links)。

### 页面流程 {id="page-flow"}

力求将页面写成一个连贯的故事，从整体视角开始，逐步深入细节。
这是一个目标，而非严格规则：某些内容，如独立的扩展点、特殊情况或参考材料，不适合融入故事结构。
在最需要的地方添加此类章节，即使会打破流程。

以下做法有助于实现目标：

* 从功能本身及其对插件的必要性出发开始。
  然后说明模型：关键类及其交互方式。
  接下来是可用 API 和扩展点列表、使用方法说明以及特殊情形。
* 按照逻辑顺序组织各部分，使每一部分都建立在前一部分的基础上。
  不要在解释之前使用术语、类或概念；如果某部分需要该内容，应将其解释提前到更早的章节。
* 连接相邻章节，使读者理解为何下一节是必要的。
  例如，在列出可用搜索项的末尾加上：“插件以两种方式使用这些搜索”，然后链接到描述这些方式的章节。
  通过链接回前面的章节而非重复其内容来实现。
* 使用一个 [图表](sdk_style.md#diagrams) 来展示包含多个协作类的模型。

## 更新相关文件 {id="updating-related-files"}

根据变更，同时更新以下文件：

<path>ijs.tree</path>
: 注册每个新页面，并在重命名或移动页面时配置 [重定向](sdk_style.md#redirects)。

[](content_updates.md)
: 为当前年月中的每一个重要变更（新增页面、新增章节、重大重构）添加条目，如果该月已有标题则复用该标题。
  条目必须使用命令式语态（“添加”、“记录”、“描述”）。

[](api_changes_list.md)
: 在 <path>reference_guide/api_changes_list_20XX.md</path> 中记录不兼容的 API 变更。
  条目必须严格遵循文件顶部 HTML 注释中描述的格式，因为这些内容会由 CI 进行验证。
  标记为已弃用（用于移除）、实验性、内部使用或计划移除的 API 不在此处进行记录。

[](api_notable.md)
: 在 <path>api_notable_list_20XX.md</path> 中按版本分组记录显著的非破坏性 API 变更和新 API。

<path>labels.list</path>
: 当为新版本发布文档化某个功能，而尚无 [版本标签](sdk_style.md#version-label) 时，应按照现有条目格式添加一条。

## 代码示例 {id="code-samples"}

仅在绝对必要时创建新的代码示例，并保持其简洁性。
遵循 [](sdk_code_guidelines.md) 的规范。

使用 `./gradlew buildPlugin test` 从其目录构建并测试已修改的示例。
当示例发生变更时，检查每个 `{src="..."}` 和 `include-symbol` 中的引用是否仍能正确解析。

## 提交信息 {id="commit-messages"}

* 如果变更仅涉及单个页面或文件，主题前缀应为该文件名（不包含路径），例如：`sdk_style.md: Clarify usages of "we", "us"`。
  即使支持文件也发生变化（如页面的图片、其在 <path>content_updates.md</path> 中的条目或 <path>ijs.tree</path> 中的引用），此规则依然适用。
* 否则，编写简短的摘要，不加前缀，例如：`Add missing code fence languages`。
* 以句子首字母小写的形式，从一个命令式动词开始描述变更，不加句号。
* 不添加拉取请求编号，因为 GitHub 在合并时会自动追加。

## 提交前 {id="before-submitting"}

检查以下内容：

* 内容已根据当前发布标签下的 IntelliJ 平台源码进行验证。
* 页面结构、文本格式和语气需符合 [](sdk_style.md)。
* 新页面已注册在 <path>ijs.tree</path> 中，重命名页面已设置重定向并更新了所有入口链接。
* 版本特定 API 均带有版本标签或“自版本”表述。
* 重要变更已在 <path>content_updates.md</path> 中列出。
* 已更改的代码示例可正常构建，且其 `{src="..."}` 引用可正确解析。
* 生成内容不得手动编辑。
* 编辑器在变更文件中未显示任何问题，包括 Writerside 检查。
  `WrsUnresolvedReferenceInspection` 包含 `{src="..."}` 路径中的 `/` 的错误是 IDE 插件的一个已知问题，如果文件存在于 <path>code_samples</path> 中，可忽略该错误。
* `bash scripts/check_pages.sh` 对变更页面未报告任何问题。
  不带参数时，会检查工作树中已变更的页面。
  在 Windows 上，请使用 Git Bash 或 WSL 运行它。
  该脚本补充了编辑器检查，但不会替代它们。

服务器上的文档构建会执行额外检查。
也请修复其报告的问题。
