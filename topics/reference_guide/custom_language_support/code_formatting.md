<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 代码格式化

<link-summary>实现代码格式化器，按规则调整空白并处理需要修改其他字符的格式化操作。</link-summary>

<tldr>

**产品帮助**：[代码风格和格式化](https://www.jetbrains.com/help/idea/code-style.html)

</tldr>

IntelliJ 平台包含一个实现自定义语言格式化器的框架。
该框架的核心是通过嵌套的 _块_（[`Block`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Block.java)）表示格式化规则，这些块覆盖整个文件。
每个块对空格设定 *约束*，例如缩进、换行、间距或对齐。
这使得格式化引擎能够计算出最小数量的空格修改，以正确格式化文件。

格式化器仅修改块之间的字符。
因此，底层块必须覆盖所有非空格字符，否则格式化器可能会删除块之间的字符。
空白字符不应被块覆盖，除非明确希望保留其原始状态。

## 检查格式化块 {id="inspecting-formatting-blocks"}

为了理解格式化在实际中的工作方式，请在现有语言中打开一个小型代码示例
并使用 [内置 PSI 查看器](explore_api.md#internalMode) 来检查格式化块是如何构建的。
要调用内置的 PSI 查看器并具备检查 <control>Block Structure</control> 的能力，
可使用 <ui-path>Tools | View PSI Structure...</ui-path> 或 <ui-path>Tools | View PSI Structure of Current File...</ui-path>。

![格式化代码块结构](psi_viewer_formatting_blocks.png){width="706"}

上图显示了顶部的代码片段、左下角的 PSI 结构以及右下角的块结构。
就像这个示例所示，块的结构通常被设计为反映文件的 PSI 结构。
换句话说，存在一个覆盖整个文件的根块
其嵌套的子块则覆盖更小的部分，如类、函数等，一直细化到语句、标识符或大括号。
将上述 PSI 和块结构进行对比，可以明显看出嵌套结构上的相似性。

虽然格式化块和 PSI 的结构通常相似，但并不需要完全一一对应：
PSI 和格式化模型服务于不同的目的。

## 实现 {id="implementation"}

要格式化一个文件或文件片段，需要执行以下步骤：

* 实现 [`FormattingModelBuilder`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/FormattingModelBuilder.java)
  并将其注册为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.formatter"/></include> 在 <path>plugin.xml</path> 中。
* 格式化模型构建器的主要目的是其 `createModel()` 方法，该方法必须提供框架格式化文档所需的
  [`FormattingModel`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/FormattingModel.java) 框架格式化文档所必需的。
  作为参数，它接收一个 [`FormattingContext`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/FormattingContext.java)
  该对象提供文本范围、PSI 元素及其他格式化所需的信息。
* 格式化模型为文件构建 _块_ 的树结构（[`Block`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Block.java)），每个块都关联有缩进、换行、对齐和间距设置。
  基于提供的块树，
  格式化引擎会计算出需要在文件中适当位置调整的空白字符（空格、制表符和/或换行符）序列。

### `FormattingModelBuilder` 和 `FormattingModel` {id="formattingmodelbuilder-and-formattingmodel"}

在实现一个 `FormattingModelBuilder` 时，
常见的做法是使用 `createModel()` 方法及其 `FormattingContext` 参数来为使用 `FormattingModel` 构建格式化块做准备。
通常，以下步骤属于这一准备过程：

* 获取全局和自定义代码风格设置。
  使用 `codeStyleSettings` 属性的 `FormattingContext` 来获取设置，进而通过 `getCustomSettings()` 访问自定义设置。
  这些设置通常会被传递并用于在构建格式化块树时确定缩进、换行等位置的正确空白字符数量。
* 使用格式化设置创建一个 [`SpacingBuilder`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/SpacingBuilder.java) 实例。
* 使用设置、间距构建器和格式化上下文中的 PSI 节点构建覆盖整个文件的根 `Block`。
* 根 `Block` 需要构建其子块递归时所需的所有必要信息，并在 `createModel()` 返回的 `FormattingModel` 中被使用。

IntelliJ 平台已提供了 `FormattingModel` 的具体实现，应优先使用这些内置实现，而不是自行实现。
自定义（编程）语言的格式化器通常被构建为与文件的 PSI 结构相匹配。
尽管不是必需的，当考虑例如 Java 代码时，这种做法是合理的，因为顶层格式化块覆盖整个文件，
其子节点覆盖单个类，下一层块覆盖类内的方法，依此类推。
对于这些情况，插件应通过使用创建一个 [`PsiBasedFormattingModel`](%gh-ic%/platform/code-style-impl/src/com/intellij/psi/formatter/PsiBasedFormattingModel.java)。
[`FormattingModelProvider.createFormattingModelForPsiFile()`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/FormattingModelProvider.java).

另一种 `FormattingModel` 的实现是 [`DocumentBasedFormattingModel`](%gh-ic%/platform/code-style-impl/src/com/intellij/psi/formatter/DocumentBasedFormattingModel.java)。
然而，在大多数情况下，`PsiBasedFormattingModel` 应满足自定义语言插件的需求。

### 构建 `Block` 树 {id="building-the-block-tree"}

无需实现 `Block`，
[`AbstractBlock`](%gh-ic%/platform/code-style-impl/src/com/intellij/psi/formatter/common/AbstractBlock.java) 应作为基类使用
它提供了有用的默认实现。
尽管插件的块实现与自定义语言具体相关，但对于 `AbstractBlock` 的实现，仍可给出一些通用说明。
通常会存储一个 `SpacingBuilder` 的实例
在实现 `getSpacing()` 方法时，可直接调用 `SpacingBuilder` 的 `getSpacing()` 方法来使用该实例。

实现 `AbstractBlock` 时，大部分工作都集中在实现 `buildChildren()`，即计算当前块 AST 节点子节点的块。
使用 `getNode().getChildren()` 来获取当前块 AST 节点的子节点，
并为每个非空白的子节点构建一个子块，然后将其添加到子块列表中。
虽然构建子块的具体方法高度依赖于特定语言，
通常情况下，确定块的正确 `Alignment`、`Indent` 和 `Wrap` 的代码会检查 `IElementType`，
检查节点是否处于特定的 `TokenSet` 或断言其他属性。

需要实现的另外两种更复杂的办法是 `getChildAttributes()` 和 `isIncomplete()`。
当 `Enter` 被按下时，确定应使用何种缩进非常重要。
为了计算新行的缩进，格式化引擎会调用 `getChildAttributes()` 方法，该方法作用于光标前的块或该块的父块。
这取决于光标前块的 `isIncomplete()` 方法的返回值。
如果光标前的代码块不完整（包含用户可能输入但尚未输入的元素，
如参数列表的右括号或语句末尾的分号），`getChildAttributes()` 会在光标前的代码块上被调用；
否则，会在父代码块上被调用。

举个例子，考虑 Java 或 C 等语言中的 _上下文_（也称为 _代码块_），它们被大括号包裹。
如果当前代码块的 `ASTNode` 是这样的上下文或容器元素，
那么 `getChildAttributes()` 方法可以返回 `Indent.getNormalIndent()`，以在这样的上下文内对代码块元素进行缩进。
类似地，`isComplete()` 方法可以检查此类上下文元素的第一个和最后一个子元素是否确实是左大括号和右大括号
如果不是，则返回 `false`。

如果格式化操作不会影响整个文件（例如，当格式化器被调用以格式化粘贴的文本块时），则不会构建完整的块树。
相反，仅构建格式化操作所覆盖的文本范围及其父块的块。
同时请注意，可以通过 [特殊注释](https://youtrack.jetbrains.com/issue/IDEA-56995#comment=27-605969) 在特定区域抑制代码格式化。

对于每个块，插件会指定以下属性，其中包含若干特定的使用设置。
这些设置在相应类的 Javadoc 注释中有详细描述。

#### 缩进 {id="indent"}

[`Indent`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Indent.java) 指定了该块相对于其父块的缩进方式。
它提供了多种工厂方法，以基于特定格式化设置创建不同类型的缩进。
IntelliJ 平台定义了由工厂方法创建的不同缩进模式，其中最常用的是：

* 无缩进（`getNoneIndent()`）表示子块不进行缩进。
* 正常缩进（`getNormalIndent()`）根据 <control>Tabs and Indents | Indent</control> 代码风格设置中的空格数量对子块进行缩进。
* 继续缩进（`getContinuationIndent()`）基于 <control>Tabs and Indents | Continuation indent</control> 代码风格设置，通常用于多行语句。

如果未指定，则使用默认的“继续无首行”缩进模式，即首行块不缩进，但后续行块会缩进。
该类还允许配置缩进相对于其直接父块，或强制在新行开始时对子块应用父块缩进。
这在复杂的格式化场景中非常有用，例如对方法调用中的块进行对齐，或确保嵌套结构中的缩进一致性。
`Indent` 还包含创建具有特定空格数量的缩进以及控制其相对于父块行为的选项。

#### 空格设置 {id="spacing"}

[`Spacing`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Spacing.java) 指定了在指定块的子元素之间插入的空格或换行符。
空格对象指定了必须在子块之间放置的最小和最大空格数量。
它还指定了必须包含的最小换行符数量，以及是否应保留现有的换行符和空行。
格式化模型还可以指定格式化器不得修改指定块之间的空格。

[`SpacingBuilder`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/SpacingBuilder.java) 有助于构建基于规则的空格配置，并且是指定在特定元素前、后、之间或内部添加空格的简便方式。
规则通常反映了某种语言的所有可能缩进设置。
如何实现此类缩进构建器的示例可参阅 [自定义语言支持教程：格式化器](formatter.md#define-a-formatting-model-builder)。


#### 包裹 {id="wrap"}

_wrap_（[`Wrap`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Wrap.java)）指定了块内容是否换行到下一行。
换行是通过在块内容前插入换行符来完成的。
插件可以指定某个块永远不换行、始终换行，或仅当其超出右侧边距时才换行。


#### 对齐 {id="alignment"}

[`Alignment`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/Alignment.java) 用于指定在格式化模型中哪些块应彼此对齐。
从 `getAlignment()` 方法返回相同 `Alignment` 对象实例的块将被对齐在一起。
如果两个具有相同对齐的块位于不同行，且第二个块是其所在行的第一个非空白块，
格式化器在第二个代码块前插入空格，以使其与第一个代码块对齐。

`Alignment` 包含 `Anchor`，其中包含两个值 `LEFT` 和 `RIGHT`，用于确定代码块如何对齐。
默认对齐是使用左锚点创建的。
要创建对齐实例，该类提供了若干静态方法：

- `createAlignment()`：创建具有默认设置（不允许向后移动，使用左锚点）的对齐。
- `createAlignment(boolean allowBackwardShift)`：创建指定是否允许向后移动、使用左锚点的对齐。
- `createAlignment(boolean allowBackwardShift, Anchor anchor)`：创建具有指定向后移动设置和锚点的对齐。

向后移动允许先前对齐的元素向右移动，以与后续元素对齐。
例如，在以下代码中：

```java
int start  = 1;
int finish = 2;
```

`=` 在 `int start = 1` 中的位置可以向右移动，以与 `=` 在 `int finish = 2` 中的位置对齐，前提是允许向后移动。

此外，`createChildAlignment()` 方法允许创建一个基于基对齐的对齐，其中块根据基对齐进行对齐。
这在需要嵌套对齐的情况下非常有用，例如对三元运算符与其条件进行对齐。

### 示例 {id="examples"}

- [自定义语言支持教程：格式化器](formatter.md)
- [`JsonFormattingBuilderModel`](%gh-ic%/json/src/com/intellij/json/formatter/JsonFormattingBuilderModel.java) 演示如何使用 `PsiBasedFormattingModel`。
- [`MarkdownFormattingModelBuilder`](%gh-ic%/plugins/markdown/core/src/org/intellij/plugins/markdown/lang/formatter/MarkdownFormattingModelBuilder.kt) 演示如何使用 `DocumentBasedFormattingModel`。

### 实用建议 {id="further-tips"}

- 若要更改默认从类名获取的“块名称”，请返回一个自定义 `Block.getDebugName()`。
- IntelliJ 平台 SDK 中的格式化器仅控制相邻叶块之间的间距，包括缩进。
  因此，第一个叶块不会获得缩进。
  如果需要此功能，请使用 [`PostFormatProcessor`](%gh-ic%/platform/code-style-api/src/com/intellij/psi/impl/source/codeStyle/PostFormatProcessor.java)
  （[参阅下方内容](#post-processor)）在开头添加所需的缩进
  （[参阅论坛中的示例](https://intellij-support.jetbrains.com/hc/en-us/community/posts/7982433627666-Formatting-indents-make-me-go-nuts)).
- 如果对应的块不从新的一行开始，格式化器会忽略缩进。
  如需强制缩进，请在调用工厂方法 `Indent#getIndent(Intent.Type.NORMAL, false, true)` 时设置 `enforceIndentToChildren` 参数
  （[参阅论坛中的示例](https://intellij-support.jetbrains.com/hc/en-us/community/posts/360010627319-Formatting-Block-to-indent-relative-to-where-its-parent-would-be)）。


## 非空白字符修改 {id="non-whitespace-modifications"}

有时插件需要执行非空白字符的修改，例如重新排列方法、更改字母大小写或添加缺失的花括号。
格式化框架提供了扩展点，以实现这些目标。

### 预处理器 {id="pre-processor"}

允许在实际格式化执行前执行额外的处理。
例如，它可以用来调整格式化范围，或通过添加、删除或转换元素（如花括号、分号、引号等）来修改代码。
所有引入的变更都将由主格式化步骤处理。

要注册一个格式化预处理器，插件必须提供 [`PreFormatProcessor`](%gh-ic%/platform/code-style-api/src/com/intellij/psi/impl/source/codeStyle/PreFormatProcessor.java) 的实现
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.preFormatProcessor"/></include> 中注册它。

**示例：**
[`JsonTrailingCommaRemover`](%gh-ic%/json/src/com/intellij/json/formatter/JsonTrailingCommaRemover.java) 在 JSON 文件中移除尾随逗号

### 后处理器 {id="post-processor"}

它类似于预处理器，但在实际格式化完成后运行。
可用于添加、删除或转换元素，如大括号、分号、引号，以及更改字母大小写等。

要注册一个格式化后处理器，插件必须提供 [`PostFormatProcessor`](%gh-ic%/platform/code-style-api/src/com/intellij/psi/impl/source/codeStyle/PostFormatProcessor.java) 的实现
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.postFormatProcessor"/></include> 中注册它。

**示例：**
[`TrailingCommaPostFormatProcessor`](%gh-ic%/plugins/kotlin/code-insight/impl-base/src/org/jetbrains/kotlin/idea/formatter/TrailingCommaPostFormatProcessor.kt) 在 Kotlin 文件中插入尾随逗号

### 重排器 {id="rearranger"}

允许自定义语言为语言插件支持的元素类型提供用户可配置的排列/分组规则。
规则可通过修饰符和名称进行细化；还可以额外应用排序。
参阅 [`Rearranger`](%gh-ic%/platform/code-style-api/src/com/intellij/psi/codeStyle/arrangement/Rearranger.java) 及 Javadoc 中的相关内容。

## 代码样式设置 {id="code-style-settings"}

为插件语言设置默认缩进大小，并允许用户配置制表符和缩进大小，
需实现 [`FileTypeIndentOptionsProvider`](%gh-ic%/platform/lang-api/src/com/intellij/psi/codeStyle/FileTypeIndentOptionsProvider.java) 接口
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileTypeIndentOptionsProvider"/></include> 中注册它。
`createIndentOptions()` 的返回值设置默认缩进大小。


**示例：**
[自定义语言支持教程：代码风格设置](code_style_settings.md)

## 限制格式化 {id="restricting-formatting"}

使用 [`LanguageFormattingRestriction`](%gh-ic%/platform/code-style-api/src/com/intellij/lang/LanguageFormattingRestriction.java) 来限制（自动）代码格式化在特定上下文中的行为。

## 外部代码格式化器 {id="external-code-formatter"}
<primary-label ref="2021.3"/>

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.formattingService"/></include> 中注册 [`AsyncDocumentFormattingService`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/service/AsyncDocumentFormattingService.java) 的实现，即可使用外部格式化程序替代 IDE 内置的格式化程序。

**示例：**
_Shell Script_ 插件中的 [`ShExternalFormatter`](%gh-ic%/plugins/sh/backend/src/com/intellij/sh/backend/formatter/ShExternalFormatter.java)
