<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# SDK 文档风格指南

<link-summary>SDK 文档的写作和标注风格指南。</link-summary>

本文档描述了编写开源 IntelliJ 平台 SDK 文档时所使用的写作风格。
在开始之前，请彻底阅读此页面，以及[行为准则](intellij-sdk-docs-original_CODE_OF_CONDUCT.md)和[许可证](https://github.com/JetBrains/intellij-sdk-docs/blob/main/LICENSE.txt)文档。
另请参见 [](intellij-sdk-docs-original_CONTRIBUTING.md) 以了解一些一般性说明。

有关为 IntelliJ 平台本身做贡献的信息，请访问[为 IntelliJ 平台做贡献](platform_contributions.md)。

首先，我们应该牢记我们的受众及其目标：
_阅读技术内容的人通常是为了解答特定问题。
这个问题可能是广泛的或者是具体的，但无论如何，我们的目标是在不分散注意力的情况下提供答案。_

强烈推荐使用 [Grazie Professional](https://plugins.jetbrains.com/plugin/16136-grazie-professional) 插件来验证语法和拼写正确性，该插件可以在 IDE 中实时突出显示任何问题。

> Existing pages are not fully consistent with this guide, as some of them predate the current rules.
> When a page and this guide disagree, follow the guide and do not copy the outdated patterns.
> Fixing such issues in the lines being edited is welcome, but do not mass-rewrite unrelated pages in the same change.
>
{style="note" title="Existing pages"}

## 文档标记 {id=documentation-markup}

该文档项目使用[Writerside](https://plugins.jetbrains.com/plugin/20158-writerside)，因此应安装该插件以在IDE中获得全面支持。
主题文件本身是[Markdown](https://github.github.com/gfm/)文件（<path>*.md</path>），使用一些特定于Writerside的自定义标签（见下文）。

### 页面格式 {id=page-format}

每个Markdown文件**必须**以版权声明开头，使用HTML注释格式化：

```html
<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->
```

Use the current year as the end year in new files.
When editing an existing file, update the end year to the current year.

It **must** be followed by a header defining its title using a level 1 heading:

```md
# 贡献到IntelliJ平台SDK
```

页面标题应尽可能简洁，以便可以直接在[](#table-of-contents)中重复使用。

#### 摘录 {id=excerpt}

每个页面**应该**在主要页面内容之前使用专用的`<link-summary>`标签提供一个简短的摘录（通常是一句话）：

```html
<link-summary>定义相关设置的组。</link-summary>
```

New pages **should** also provide a `<web-summary>` before the `<link-summary>`.
It is used as the page description in search engine results and in the <path>llms.txt</path> file, where it is read without the context of the documentation.
Use one or two sentences that describe what the page covers and mention IntelliJ Platform plugins:

```html
<web-summary>
Configure and persist preferences of IntelliJ Platform plugins with the settings mechanism.
</web-summary>
```

#### Version Label

If the entire page describes a feature available since a specific version, add a `<primary-label>` below the title, referencing a label defined in <path>labels.list</path>:

```html
<primary-label ref="2026.1"/>
```

If only a section is version-specific, put the label right below the section heading instead.

#### 突出链接 {id=highlighted-links}

页面可以在实际内容之前使用`<tldr>`标签突出显示相关主题和其他重要链接。
Most pages do not have it.
Place it below the `<link-summary>` for links relevant to the whole page.
Reference pages describing many elements, such as [](plugin_configuration_file.md), can also use it at the start of individual sections.
链接必须使用“**粗体类别名称**：link1, link2, [...]”进行分组（[示例](language_and_filetype.md)）。

Use the following categories:
- _Product Help_ for links to [IntelliJ IDEA Help](https://www.jetbrains.com/help/idea) describing the feature from the user's perspective.
  This is the most common category on feature pages, for example, [](code_completion.md).
- _UI Guidelines_ for links to [UI Guidelines](ui_guidelines_welcome.topic).
- _Reference_ for links to related SDK topics, and _Code_ for links to source code or sample plugins.
  Tutorial steps use both, together with _Testing_ for the corresponding test tutorial, for example, [](annotator.md).

Some page groups use their own categories, for example, _Implementation_ in UI Guidelines controls pages or _Tested Functionality_ in the [](writing_tests_for_plugins.md) tutorial.
Follow the existing pages of the group.

#### 介绍性文本 {id="introductory-text"}

在任何介绍性文本中**不要**使用像 _Introduction_, _Overview_ 等标题。
Put the introductory text directly below the title, describing what the feature is and when a plugin needs it.

#### Headings

Use Title Case for all headings.

Use `##` for main sections, which appear in the on-page navigation, and `###` for subsections.
Use `####` sparingly, and `#####` only on reference-style pages.
Deeper headings are not shown in the on-page navigation; if a page needs them, consider splitting it into child pages.

## 内容风格 {id=content-style}

### 术语 {id="terminology"}

一致的术语有助于读者更快地理解新概念：

* GitHub仓库`intellij-community`中的开源代码称为IntelliJ平台。在SDK文档中使用完整短语。
* 基于IntelliJ平台的IDE被描述为 _IntelliJ平台基础的IDE_。一旦在页面上使用了该术语，作者可以使用 _IDE_。
* 当提及JetBrains产品时，始终使用完整名称，如 _IntelliJ IDEA Ultimate Edition_。然而，仅在对某个产品的可扩展性或功能特别时使用产品名称。

> 在`intellij-sdk-docs`的主分支中，不鼓励使用TODO/todo注释。
> 总会有例外，但最佳实践是在最终审查前解决所有TODO。
> 如果无法立即解决，请在YouTrack [SDK Issue](https://youtrack.jetbrains.com/issues/IJSDK)中记录TODO，并从文档中删除该注释。
>
{title="不要使用TODO"}

### 文本格式约定 {id=text-format-conventions}

每个句子都应从新的一行开始。
For very long sentences, add additional line breaks at clause boundaries
(after `,` or `:`, or before `and`/`which`), never at a fixed width.
非常长的[链接](#links)也应放在单独的一行上。
Indent continuation lines in list items, and start them with `>` in callouts.
Do not break lines in table cells or headings.

一致的文本样式用于标准化引用和关键词：

* 菜单路径使用 `<ui-path>` 包裹，各级之间用管道字符分隔：`<ui-path>Settings | Editor</ui-path>`: <ui-path>Settings | Editor</ui-path>
  在表格中使用 `&#124;` 代替 `|` 以避免转义问题。
* User interface element names like labels, buttons, checkboxes, etc. are wrapped using `<control>`: `Press <control>Continue</control>`: Press <control>Continue</control>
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

链接作为标准的Markdown链接处理，可以链接到外部站点、站点内的页面或页面中的标题。

当Markdown标题转换为HTML标题时，会分配一个ID，以便可以进行链接。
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

通用的Markdown链接采用默认的Markdown链接样式：

* `[Gradle](https://gradle.org)`{disable-links} ([Gradle](https://gradle.org)) 链接到外部站点，例如公司、文章等。
  如果URL包含 `%` 字符，请附加 `{ignore-vars="true"}`。
* 链接到SDK文档中的页面和页面部分：
  * `[页面标题](page.md)`{disable-links} 或 `[](page.md)`（使用页面标题作为链接文本）链接到SDK文档页面（所有位于 <path>/topics</path> 下）。
    注意扩展名为 <path>.md</path>，_不是_ <path>.html</path>。
  * SDK文档页面上的具体 _部分_ 可以通过使用部分锚点进行链接。
    锚点名称将全部小写，并且空格会被替换为 `-`，例如 `## 页面设置` 变为 `#page-setup`。
    输入链接的锚点（`#`）字符后，IDE 代码补全功能会显示可用的部分。
    * `[链接到当前页面上的一个部分](#another-section)`{disable-links} 链接到当前页面上的一个标题。
    * `[链接到另一页上的一个部分](other_page.md#another-section)`{disable-links} 链接到另一页上的一个标题。

  如果期望的链接标签与SDK文档页面或部分标题相同，请将标签部分留空，例如 `[](test-page.md)`{disable-links} 或 `[](test-page.md#section-1)`{disable-links}。
  空的链接标签将自动填充为实际的页面或部分标题。
  Do not use an empty label when the link marks a concept in running text, as the rendered title often does not fit the sentence grammatically.
  For example, write `See [](plugin_services.md) for details.`{disable-links}, but `introduce methods in [services](plugin_services.md)`{disable-links} instead of `introduce methods in [](plugin_services.md)`{disable-links}, which renders "introduce methods in Services".

#### 链接到IntelliJ平台源代码 {id=links-to-intellij-platform-source}

Links to files in the IntelliJ Platform ([`intellij-community`](%gh-ic%/README.md)) repository use the `%\gh-ic%` prefix instead of the full URL to the repository.
Never hard-code the `https://github.com/JetBrains/intellij-community/` URL.
链接到其他 GitHub 存储库中的源代码包中的文件遵循相同的规则，不同的是这些链接使用在 <path>v.list</path> 中定义的不同自定义 `gh-...` 前缀。

The `%\gh-ic%` prefix points to the release tag defined by `%\ijPlatformReleaseTag%` in <path>v.list</path>, so the linked file must exist at this tag.
If an API exists only on the `master` branch and is not released yet, use the `%\gh-ic-master%` prefix instead.

* `[README.md](%\gh-ic%/README.md)`{disable-links} 链接到任何一般的、非代码信息文件。([README.md](%gh-ic%/README.md))
  此类文件的示例包括 _LICENSE.txt_ 和 _README.md_。
* `[IdeaPlugin.xml](%\gh-ic%/community-resources/resources/META-INF/IdeaPlugin.xml)`{disable-links} 链接到声明性源代码文件，使用 `code` 样式。([`IdeaPlugin.xml`](%gh-ic%/community-resources/resources/META-INF/IdeaPlugin.xml))
  此类文件的示例包括：`settings.gradle`、`plugin.xml` 或 `theme_basics.theme.json`。
* [`\`AnAction\``](%\gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java)`{disable-links} 链接到接口和类等代码对象的源文件，使用 `code` 样式但不带文件扩展名。([`AnAction`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java))
  此类文件的示例包括 Java 和 Kotlin 源文件。
  * 注意链接中类名周围使用的 \`\` 字符。
  * 以这种方式链接到 API 时，链接中不需要 FQN（完全限定名）。
  * 按惯例，不使用文件扩展名（*.java、*.kt、*.py 等）。
    * Link a class on its first mention in each section (a `##` or `###` heading), so that readers who jump to the section find the link.
      Do not link later mentions in the same section.
      Tables listing classes link every class.
    * When the first mention is a method call, link the whole call: `[`\`Foo.bar()\``](%\gh-ic%/...)`{disable-links}.

### 高亮语法指南 {id=guidelines-for-highlighting-syntax}

段落内的代码片段和IntelliJ平台API按照以下规则进行格式化。

#### 代码 {id=code}

* Omit qualifiers like "`Foo` interface" or "`Foo` class" by default and refer to `Foo`.
  Keep a qualifier only when the kind matters to the reader (for example, an abstract class that must be extended, or an enum whose values follow)
  or when the bare name would read as an ordinary word (for example, "the `Test` class").
* 首次引用页面上的接口、类或包时使用完全限定名（FQN）。
  例如，引入 `AnAction` 时应写作 `com.intellij.openapi.actionSystem.AnAction`。
  页面上后续的引用可以简写为 `AnAction`。
  例外情况：在 GitHub [链接](#links) 中不使用完全限定名。
* 方法名总是使用空括号表示："调用 `bar()` 来应用。"
  当需要明确时，方法名前加上类或接口名：`Foo.bar()`。

#### 扩展点 {id=extension-points}

Use `<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include>` snippet to introduce EP:

- <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include>

Use `<include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.annotator"/></include>` for variant without "extension point" suffix:

- <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.annotator"/></include>

Never start a line with the `ep` or `epLink` snippet, as it breaks the layout of the rendered paragraph.
Keep the `<include>` tag on the same line as the text before it, even if the line gets long.

#### XML {id=xml}

* 对于XML元素，请使用标签表示法进行语法高亮：`<idea-version>`。
  属性使用语法高亮显示，属性值用引号括起来：`since-build="191"`。

### 源代码 {id=source-code}

源代码使用三个反引号表示代码块。

通过在第一组反引号后指定语言来应用语法高亮：

```md
    ```xml
    <tagName attribute="value">XML Text</tagName>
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

Use `&#124;` instead of `|` to prevent escaping problems for `<ui-path>` elements inside cells.

Use `<p>Line 1</p><p>Line 2</p>` for multi-line content in a cell.

### Lists

Use a bullet list for enumerations of parts, steps, options, or ways of doing something, and introduce it with a sentence ending with a colon.
Keep only short lists of examples inline, for example, "such as code completion, inspections, or intentions".

Use definition lists (a term followed by a line starting with `: `) only on reference pages describing attributes, properties, or elements,
for example, [](plugin_configuration_file.md).
To introduce classes, write a paragraph for each class, and describe their methods in a bullet list.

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
  For example, a deprecated or inefficient way of using an API that readers are likely to try.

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

Images are referenced by their file name only, so the file name must be unique across the whole <path>/images</path> directory.

本文档中的图像通常为截图。
Full-width screenshots should preferably be 706 pixels wide (1412 pixels at 144 DPI), which matches the width of code blocks.
首选的图像格式为分辨率为 144 DPI 的 PNG。
72 DPI 的分辨率是可以接受的，但在高分辨率显示器上可能看起来模糊。

使用 [Window Resizer](https://plugins.jetbrains.com/plugin/18045-window-resizer) 插件确保精确调整 IDE 应用窗口大小。

为了防止仓库膨胀和影响文档站点的性能，重要的是要减小图片文件的大小。
可以使用 [PNG optimizer](https://plugins.jetbrains.com/plugin/7942-png-optimizer) 插件等工具对图片文件进行优化。

通过以下方式将图片嵌入文档中，将Markdown链接添加到图片：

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

### Diagrams

Use [code blocks](#source-code) with the `plantuml` language for diagrams, so that they can be edited in the repository:

* A class diagram for the key classes of an API and their relations, for example, in [](execution.md).
* A sequence diagram for the interaction of objects at runtime.

Set `skinparam DefaultFontName JetBrains Sans` and `skinparam DefaultFontSize 14`.
In class diagrams, add `hide empty members` and `hide circle`.

### Voice

Use a concise and neutral voice when describing topics, without marketing language like "powerful", "great", or "easy":
   - **Avoid:** "A custom icon for files with a substituted language would be a great addition to the plugin. It is easy as implementing the `xyz` extension point."
   - **Prefer:** "To add a custom icon for files with a substituted language, implement the `xyz` extension point."

Address the reader sparingly, but never at the cost of clarity.

For instructions, use the imperative instead of "you should", "you can", or "you need to".
   - **Avoid:** "You should override `generatePreview()`."
   - **Prefer:** "Override `generatePreview()`."

For statements, name the actual actor: the plugin, the IDE, the user, the IntelliJ Platform, or a class.
   - **Avoid:** "The model is cached."
   - **Prefer:** "DOM caches the model."

Never use "your", as the reader may not own the plugin or project.
   - **Avoid:** "Add a dependency in your plugin descriptor."
   - **Prefer:** "Add a dependency in the plugin descriptor."

Use "you" when the only alternative is passive voice or constructs like "it is possible to…" or "allows doing…".
For example, describe an optional capability as "In the dialog, you can restrict the search scope."

Use "we", "our", or "us" only when it means JetBrains as an organization, for example, in recommendations, plans, or support information.
Never use it for the IntelliJ Platform code, the author, or the author and reader together.
   - **Avoid:** "We cache the model." or "Let's create a class."
   - **Prefer:** "The IntelliJ Platform caches the model." or "Create a class."
   - **Acceptable:** "We recommend migrating to the new API." or "Let us know via the issue tracker."

## 目录 {id=table-of-contents}

站点的目录以树形视图显示在站点左侧，并且是从 <path>ijs.tree</path> 文件生成的。
目录列表可以有嵌套项目，这些项目在目录中显示为子项目。

Every page **must** be registered in <path>ijs.tree</path> using `<toc-element topic="file_name.md"/>`, nested under the most relevant parent page.

If absolutely required, overriding the page title text to show in the table of contents is possible via the `toc-title` attribute.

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