<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# SDK 文档风格指南

<link-summary>SDK 文档的写作和标注风格指南。</link-summary>

本文档描述了编写开源 IntelliJ 平台 SDK 文档时所使用的写作风格。
在开始之前，请彻底阅读此页面，以及[行为准则](intellij-sdk-docs-original_CODE_OF_CONDUCT.md)和[许可证](https://github.com/JetBrains/intellij-sdk-docs/blob/main/LICENSE.txt)文档。
另请参阅 [](intellij-sdk-docs-original_CONTRIBUTING.md) 以了解一些一般性说明。

有关为 IntelliJ 平台本身做贡献的信息，请访问[为 IntelliJ 平台做贡献](platform_contributions.md)。

写作时，请考虑读者的需求。
_阅读技术内容的人通常是为了解答特定问题。
无论问题涉及面广还是十分具体，都应直接给出答案，避免无关内容分散读者的注意力。_

强烈推荐使用 [Grazie Professional](https://plugins.jetbrains.com/plugin/16136-grazie-professional) 插件来验证语法和拼写正确性，该插件可以在 IDE 中实时突出显示任何问题。

> 当前页面与本指南不完全一致，因为部分页面早于当前规则制定。
> 当页面与本指南冲突时，应遵循本指南，不得复制过时的模式。
> 修复编辑行中出现的问题是受欢迎的，但不要在同一变更中大规模重写无关页面。
>
{style="note" title="现有页面"}

## 文档标记 {id=documentation-markup}

该文档项目使用[Writerside](https://plugins.jetbrains.com/plugin/20158-writerside)，因此应安装该插件以在 IDE 中获得全面支持。
主题文件本身是[Markdown](https://github.github.com/gfm/)文件（<path>*.md</path>），使用一些特定于Writerside的自定义标签（见下文）。

### 页面格式 {id=page-format}

每个 Markdown 文件**必须**以版权声明开头，使用 HTML 注释格式：

```html
<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->
```

在新文件中，年份末尾应使用当前年份。
编辑现有文件时，需将末尾年份更新为当前年份。

随后使用一级标题定义页面标题：

```md
# 贡献到IntelliJ平台SDK
```

页面标题应尽可能简洁，以便可以直接在[](#table-of-contents)中重复使用。

#### 摘录 {id=excerpt}

每个页面**应该**在主要页面内容之前使用专用的`<link-summary>`标签提供一个简短的摘录（通常是一句话）：

```html
<link-summary>定义相关设置的组。</link-summary>
```

新页面也应提供一个 `<web-summary>` 在 `<link-summary>` 之前。
它被用作搜索引擎结果中的页面描述，以及在 <path>llms.txt</path> 文件中阅读时，不带文档上下文的描述。
该页面介绍了 IntelliJ 平台插件如何扩展功能，涵盖插件开发的核心概念和最佳实践：

```html
<web-summary>
Configure and persist preferences of IntelliJ Platform plugins with the settings mechanism.
</web-summary>
```

#### 版本标签 {id="version-label"}

如果整个页面描述自特定版本起可用的功能，请在标题下方添加 `<primary-label>`，引用 <path>labels.list</path> 中定义的标签：

```html
<primary-label ref="2026.1"/>
```

如果仅某一部分为版本特定内容，请将标签置于该部分标题下方。

#### 突出链接 {id=highlighted-links}

页面可以在实际内容之前使用`<tldr>`标签突出显示相关主题和其他重要链接。
大多数页面无需此内容。
将其放置在 `<link-summary>` 之后，用于与整个页面相关的链接。
描述多个元素的参考页面（如 [](plugin_configuration_file.md)）也可在各个小节开头使用此标签。
链接必须使用“**粗体类别名称**：link1, link2, [...]”进行分组（[示例](language_and_filetype.md)）。

使用以下类别：
- _产品帮助_ 用于链接到 [IntelliJ IDEA 帮助](https://www.jetbrains.com/help/idea)，从用户角度描述该功能。
  这是功能页面中最常见的类别，例如 [](code_completion.md)。
- _UI 规范_ 用于链接到 [用户界面指南](ui_guidelines_welcome.topic)。
- _参考_ 用于链接相关 SDK 主题，_代码_ 用于链接源代码或示例插件。
  教程步骤同时使用两者，并结合 _测试_ 用于对应测试教程，例如，[](annotator.md)。

一些页面组使用其自身的分类，例如，UI 指南页面中的 _实现_ 或 [](writing_tests_for_plugins.md) 教程中的 _测试功能_。
遵循该组现有页面的结构。

#### 介绍性文本 {id="introductory-text"}

在任何介绍性文本中**不要**使用像 _Introduction_, _Overview_ 等标题。
将引言文字直接置于标题下方，描述该功能的作用以及插件何时需要它。

#### 标题 {id="headings"}

所有标题均使用标题格式（Title Case）。

主节使用 `##`，出现在页面导航中；子节使用 `###`。
尽量少用 `####`，仅在参考类页面中使用 `#####`。
更深层次的标题不会显示在页面导航中；如果页面需要这些标题，请考虑将其拆分为子页面。

## 内容风格 {id=content-style}

### 术语 {id="terminology"}

一致的术语有助于读者更快地理解新概念：

* GitHub仓库`intellij-community`中的开源代码称为 IntelliJ 平台。在 SDK 文档中使用完整短语。
* 基于 IntelliJ 平台的 IDE 被描述为 _IntelliJ 平台基础的IDE_。一旦在页面上使用了该术语，作者可以使用 _IDE_。
* 当提及JetBrains产品时，始终使用完整名称，如 _IntelliJ IDEA Ultimate Edition_。然而，仅在对某个产品的可扩展性或功能特别时使用产品名称。

> 在`intellij-sdk-docs`的主分支中，不鼓励使用TODO/todo注释。
> 总会有例外，但最佳实践是在最终审查前解决所有TODO。
> 如果无法立即解决，请在YouTrack [SDK 问题](https://youtrack.jetbrains.com/issues/IJSDK)中记录TODO，并从文档中删除该注释。
>
{title="不要使用TODO"}

### 文本格式约定 {id=text-format-conventions}

每个句子都应从新的一行开始。
对于非常长的句子，在从句边界处添加额外的换行符。
（在 `,` 或 `:` 之后，或在 `and`/`which` 之前），绝不在固定宽度处断行。
非常长的[链接](#links)也应放在单独的一行上。
在列表项中，缩进续行内容，并在强调部分以 `>` 开头。
不要在表格单元格或标题中换行。

一致的文本样式用于标准化引用和关键词：

* 菜单路径使用 `<ui-path>` 包裹，各级之间用管道字符分隔：`<ui-path>Settings | Editor</ui-path>`: <ui-path>Settings | Editor</ui-path>
  在表格中使用 `&#124;` 代替 `|` 以避免转义问题。
* 用户界面元素名称（如标签、按钮、复选框等）使用 `<control>`: `Press <control>Continue</control>`: 按下 <control>Continue</control> 进行包裹。
* 非代码关键词和引号，或非代码文件的名称使用斜体样式：_Theme_ (_Theme_), _README.md_ (_README.md_)。
  此类文件的示例包括 _LICENSE.txt_ 和 _README.md_。
* 代码关键词和类名使用代码样式：`interface`: `interface`, `AnAction`: `AnAction`, `name` 属性: `name` 属性。
* 文件名使用 `<path>` 包裹：`<path>build.gradle.kts</path>` <path>build.gradle.kts</path>。
* 文件格式使用全大写字母表示：PNG 和 XML。
* 文件名扩展名在作为完整文件名、路径或 URL 的一部分时不大写：<path>plugin.xml</path>。
* 在非代码部分使用 `$PLACEHOLDER$` 时，必须进行转义：`<path>\$PLACEHOLDER\$/somePath</path>`。
* 键盘快捷键使用 `<shortcut>` 包裹：`press <shortcut>Alt+Insert</shortcut>` 变为 "press <shortcut>Alt+Insert</shortcut>"。

* 请参阅 [突出显示语法指南](#guidelines-for-highlighting-syntax) 了解表示代码片段的最佳实践。
* 有关在链接中表示源文件名称的更多详细信息，请参阅 [IntelliJ 平台源代码链接](#links-to-intellij-platform-source)。

### 链接 {id=links}

链接作为标准的 Markdown 链接处理，可以链接到外部站点、站点内的页面或页面中的标题。

当 Markdown 标题转换为 HTML 标题时，会分配一个ID，以便可以进行链接。
例如，`## 基础` 被分配ID为 `basics`，可以在同一页或跨页链接，如下所述。

在某些情况下（例如，同一页上出现相同的标题文本多次），需要手动指定一个唯一的ID：

```md
## 任务1
### 属性
{#task1-properties}
[...]

## 任务2
### 属性
{#task2-properties}
[...]
```

#### 通用链接 {id=general-links}

通用的 Markdown 链接采用默认的 Markdown 链接样式：

* `[Gradle](https://gradle.org)`{disable-links} ([Gradle](https://gradle.org)) 链接到外部站点，例如公司、文章等。
  如果URL包含 `%` 字符，请附加 `{ignore-vars="true"}`。
* 链接到 SDK 文档中的页面和页面部分：
  * `[页面标题](page.md)`{disable-links} 或 `[](page.md)`（使用页面标题作为链接文本）链接到 SDK 文档页面（所有位于 <path>/topics</path> 下）。
    注意扩展名为 <path>.md</path>，_不是_ <path>.html</path>。
  * SDK 文档页面上的具体 _部分_ 可以通过使用部分锚点进行链接。
    锚点名称将全部小写，并且空格会被替换为 `-`，例如 `## 页面设置` 变为 `#page-setup`。
    输入链接的锚点（`#`）字符后，IDE 代码补全功能会显示可用的部分。
    * `[链接到当前页面上的一个部分](#another-section)`{disable-links} 链接到当前页面上的一个标题。
    * `[链接到另一页上的一个部分](other_page.md#another-section)`{disable-links} 链接到另一页上的一个标题。

  如果期望的链接标签与 SDK 文档页面或部分标题相同，请将标签部分留空，例如 `[](test-page.md)`{disable-links} 或 `[](test-page.md#section-1)`{disable-links}。
  空的链接标签将自动填充为实际的页面或部分标题。
  当链接标记运行文本中的概念时，不要使用空标签，因为渲染后的标题常常不符合句子的语法结构。
  例如，可以写成 `See [](plugin_services.md) for details.`{disable-links}。要显示“introduce methods in Services”，请写成 `introduce methods in [services](plugin_services.md)`{disable-links}，不要写成 `introduce methods in [](plugin_services.md)`{disable-links}。

#### 链接到 IntelliJ 平台源代码 {id=links-to-intellij-platform-source}

IntelliJ 平台（[`intellij-community`](%gh-ic%/README.md)）仓库中的文件链接使用 `%\gh-ic%` 前缀，而不是完整的仓库 URL。
请勿硬编码 `https://github.com/JetBrains/intellij-community/` 的 URL。
链接到其他 GitHub 仓库中的源代码包中的文件遵循相同的规则，不同的是这些链接使用在 <path>v.list</path> 中定义的不同自定义 `gh-...` 前缀。

`%\gh-ic%` 前缀指向由 `%\ijPlatformReleaseTag%` 在 <path>v.list</path> 中定义的发布标签，因此被链接的文件必须存在于该标签下。
如果某个 API 仅存在于 `master` 分支且尚未发布，应使用 `%\gh-ic-master%` 前缀。

* `[README.md](%\gh-ic%/README.md)`{disable-links} 链接到任何一般的、非代码信息文件。([README.md](%gh-ic%/README.md))
  此类文件的示例包括 _LICENSE.txt_ 和 _README.md_。
* `[IdeaPlugin.xml](%\gh-ic%/community-resources/resources/META-INF/IdeaPlugin.xml)`{disable-links} 链接到声明性源代码文件，使用 `code` 样式。([`IdeaPlugin.xml`](%gh-ic%/community-resources/resources/META-INF/IdeaPlugin.xml))
  此类文件的示例包括：`settings.gradle`、`plugin.xml` 或 `theme_basics.theme.json`。
* [`\`AnAction\``](%\gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java)`{disable-links} 链接到接口和类等代码对象的源文件，使用 `code` 样式但不带文件扩展名。([`AnAction`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java))
  此类文件的示例包括 Java 和 Kotlin 源文件。
  * 注意链接中类名周围使用的 \`\` 字符。
  * 以这种方式链接到 API 时，链接中不需要 FQN（完全限定名）。
  * 按惯例，不使用文件扩展名（*.java、*.kt、*.py 等）。
    * 在每个部分中，首次提及类时应链接该类（在 `##` 或 `###` 标题下），以便读者跳转到该部分时能立即找到链接。
      不要链接同一部分中的后续提及。
      类列表表格将每个类相互关联。
    * 首次提及时如果是方法调用，请为整个调用添加链接： `[`\`Foo.bar()\``](%\gh-ic%/...)`{disable-links}。

### 高亮语法指南 {id=guidelines-for-highlighting-syntax}

段落内的代码片段和 IntelliJ 平台 API 按照以下规则进行格式化。

#### 代码 {id=code}

* 默认省略如“`Foo` 接口”或“`Foo` 类”这样的限定词，直接引用 `Foo`。
  仅在类型对读者至关重要时保留限定词（例如，必须被扩展的抽象类，或其值有特定规则的枚举）。
  或当裸名会读作普通词汇时（例如，“the `Test` class”）。
* 首次引用页面上的接口、类或包时使用完全限定名（FQN）。
  例如，引入 `AnAction` 时应写作 `com.intellij.openapi.actionSystem.AnAction`。
  页面上后续的引用可以简写为 `AnAction`。
  例外情况：在 GitHub [链接](#links) 中不使用完全限定名。
* 方法名总是使用空括号表示："调用 `bar()` 来应用。"
  当需要明确时，方法名前加上类或接口名：`Foo.bar()`。

#### 扩展点 {id=extension-points}

使用 `<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include>` 片段引入扩展点（EP）：

- <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include>

使用 `<include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.annotator"/></include>` 表示不带“extension point”后缀的变体：

- <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.annotator"/></include>

绝不以 `ep` 或 `epLink` 片段开头，否则会破坏渲染段落的布局。
保持 `<include>` 标签与前文文本在同一行，即使该行变长。

#### XML {id=xml}

* 对于 XML 元素，请使用标签表示法进行语法高亮：`<idea-version>`。
  属性使用语法高亮显示，属性值用引号括起来：`since-build="191"`。

### 源代码 {id=source-code}

源代码使用三个反引号表示代码块。

通过在第一组反引号后指定语言来应用语法高亮：

```md
    ```xml
    <tagName attribute="value">XML 文本</tagName>
    ```
```

支持的语言包括 `xml`, `java`, `kotlin`, `groovy`, `bash`, `md`, `php`，和 `text` 用于纯文本。

> 源代码块前后必须有一个空行，并且必须指定语言以进行语法高亮（可以使用 `text` 作为后备）。
>
{style="note"}

可以使用代码块后的 `src` 属性导入整个文件，指定相对于 <path>code_samples</path> 根目录的完整路径。

`{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFoldingBuilder.java"}`

优势在于代码可以来自 `code_samples` 目录，因此它将是活动的代码而不是静态的。

缺点是文件可能包含一个较大的类，对于文档页面来说可能过于庞大。
如果可能，可以使用 `include-symbol="ClassName"` 来仅显示类体而不包括任何头部和导入语句。
要仅包含特定方法，请额外指定 `include-symbol="methodName"`。

无论如何，保持代码示例简洁，避免任何不必要的 "周围" 代码或导入语句。

### 表格 {id=tables}

表格的语法是使用竖线 (`|`) 和减号 (`-`) 符号：

```md
    | Column 1 | Column 2 | Column 3 |
    |----------|----------|----------|
    | Blah     | Blah     | Blah     |
```

使用 `&#124;` 而非 `|`，以避免在单元格内 `<ui-path>` 元素出现的转义问题。

在单元格中使用 `<p>Line 1</p><p>Line 2</p>` 处理多行内容。

### 列表 {id="lists"}

使用项目符号列表来枚举组成部分、步骤、选项或执行某事的方式，并以一个以冒号结尾的句子引入。
仅在行内使用简短的示例列表，例如：“如代码补全、检查或意图操作”。

仅在描述属性、属性或元素的参考页面上使用定义列表（一个术语后跟一条以 `: ` 开头的行），
例如，[](plugin_configuration_file.md)。
介绍类时，为每个类编写一段描述，并以项目符号列表说明其方法。

### 注释和标注 {id=notes-and-callouts}

注释和标注可以使用块引用语法指定。
转换器会查看文本块后指定的 `type` 属性。
如果有，它会应用标注样式。
下面的示例将显示为一个标注，样式为“note”：

```md
> 这是一个简单的注释。
>
{style="note"}
```

> 这是一个简单的注释。
>
{style="note"}

可用于标注的样式包括：

* `tip` — 使读者更加高效的信息（默认）。
* `note` — 读者理解的重要信息。
  此标注保留用于重要的要点和概念。
* `warning` — 用户理解以避免失败或错误的关键信息。
  例如，一种已弃用或效率低下的 API 使用方式，读者很可能尝试。

复杂的标注也可以指定 `title` 属性：

```md
> 这是一个注释。
> 我们有很多文字。
> 通过添加一个好的标题，不要让每个人完全阅读它。
>
{title="一个有用的标题"}
```

> 这是一个注释。
> 我们有很多文字。
> 通过添加一个好的标题，不要让每个人完全阅读它。
>
{title="一个有用的标题"}

### 图片 {id=images}

每个页面通常在根目录下有一个专用的子目录 <path>/images</path>。

图片仅通过文件名引用，因此文件名必须在整个 <path>/images</path> 目录中唯一。

本文档中的图像通常为截图。
截图的全宽建议为 706 像素（在 144 DPI 下为 1412 像素），这与代码块的宽度一致。
首选的图像格式为分辨率为 144 DPI 的 PNG。
72 DPI 的分辨率是可以接受的，但在高分辨率显示器上可能看起来模糊。

使用 [Window Resizer](https://plugins.jetbrains.com/plugin/18045-window-resizer) 插件确保精确调整 IDE 应用窗口大小。

为了防止仓库膨胀和影响文档站点的性能，重要的是要减小图片文件的大小。
可以使用 [PNG 优化器](https://plugins.jetbrains.com/plugin/7942-png-optimizer) 插件等工具对图片文件进行优化。

通过以下方式将图片嵌入文档中，将 Markdown 链接添加到图片：

```md
    ![Alt text](image.png)
```

如果需要调整图片的宽度，可以指定如下：

```md
    ![Alt text](image.png){width="42"}
```

#### 缩放弹出框 {id=zoom-popup}

过大的图像可以使用 `<control>+</control>` 叠加控件，在点击后弹出包含“放大”变体的弹出窗口。

<tabs>
<tab title="PNG">

对于 **PNG** 图片，提供一个额外的带有放大效果的变体 `<path>image.zoomed.png</path>`，使用以下标记：

```md
    ![Alt text](image.png){thumbnail="true"}
```

</tab>

<tab title="SVG">

对于 **SVG** 图片，使用以下标记：

```md
    ![Alt text](image.svg){thumbnail-same-file="true"}
```

</tab>

</tabs>

### 图表 {id="diagrams"}

使用 [代码块](#source-code) 和 `plantuml` 语言编写图表，以便可以在仓库中进行编辑：

* 一个 API 关键类及其关系的类图，例如在 [](execution.md) 中。
* 一个描述运行时对象交互的序列图。

设置 `skinparam DefaultFontName JetBrains Sans` 和 `skinparam DefaultFontSize 14`。
在类图中添加 `hide empty members` 和 `hide circle`。

### 语音 {id="voice"}

描述主题时应使用简洁中立的语气，避免使用“强大”、“出色”或“简单”等营销语言：
   - **避免：** “为支持替换语言的文件添加自定义图标将是一个出色的补充。实现 `xyz` 扩展点非常简单。”
   - **推荐：** “为具有替换语言的文件添加自定义图标时，请实现 `xyz` 扩展点。”

尽量少地直接面向读者，但绝不以牺牲清晰性为代价。

指令部分请使用祈使句，而非“你应该”、“你可以”或“你需要”。
   - **避免：** “你应该重写 `generatePreview()`。”
   - **推荐：** “重写 `generatePreview()`。”

在陈述句中，请明确指出实际的主体：插件、IDE、用户、IntelliJ 平台或某个类。
   - **避免：** “模型被缓存了。”
   - **推荐：** “DOM 缓存了模型。”

请勿使用“你的”，因为读者可能并不拥有该插件或项目。
   - **避免：** “在插件描述文件中添加依赖。”
   - **推荐：** “在插件描述文件中添加依赖。”

当唯一可选的表达方式是被动语态或“它可能做到…”、“允许做…”这类结构时，使用“你”。
例如，描述一个可选功能时可写为：“在对话框中，你可以限制搜索范围。”

仅在表示 JetBrains 作为一个组织时，才使用“我们”、“我们的”或“我们”。例如在建议、计划或支持信息中。
绝对不要用于 IntelliJ 平台代码、作者，或作者与读者共同的情况。
   - **避免：** “我们缓存模型。” 或 “让我们创建一个类。”
   - **推荐：** “IntelliJ 平台缓存模型。” 或 “创建一个类。”
   - **可接受：** “我们建议迁移到新 API。” 或 “请通过问题跟踪器告知我们。”

## 目录 {id=table-of-contents}

站点的目录以树形视图显示在站点左侧，并且是从 <path>ijs.tree</path> 文件生成的。
目录列表可以有嵌套项目，这些项目在目录中显示为子项目。

每个页面**必须**在 <path>ijs.tree</path> 中使用 `<toc-element topic="file_name.md"/>` 注册，且嵌套在最相关的父页面下。

如果绝对需要，可以通过 `toc-title` 属性覆盖页面标题文本以显示在目录中。

### 占位符 {id=placeholders}

如果节点没有指定其 `id` 属性，它仍会出现在目录中，但会变灰且不可点击。
它作为文档项目的占位符。
占位符有助于跟踪应记录但尚未记录的内容，并向读者显示该主题存在但尚未记录（欢迎提交 Pull Requests！）。

### 重定向 {id=redirects}

在重命名页面时，**必须** 配置重定向，以确保现有的书签继续有效。
所有其他主题中的现有链接必须更新。

在 `accepts-web-file-names` 属性中指定包括 <path>.html</path> 扩展名的先前路径：

```xml
<toc-element
    id="themes_getting_started.md"
    accepts-web-file-names="themes.html, themes-intro.html"/>
```