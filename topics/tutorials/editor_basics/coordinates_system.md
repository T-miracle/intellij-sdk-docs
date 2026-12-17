<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 2. 编辑器坐标系、位置与偏移量

<link-summary>演示如何访问编辑器坐标系统的教程。</link-summary>

上一教程 [文本操作](working_with_text.md) 演示了如何通过操作访问编辑器中文档内的光标位置。
示例使用光标信息替换文档中的选中文本。

每个光标都有一个描述其在多个坐标系统中位置的属性集合。
本教程介绍如何访问编辑器中光标位置的信息。

## 编辑器基础代码示例 {id="editor-basics-code-sample"}

在本教程中，使用 [editor_basics](%gh-sdk-samples-master%/editor_basics) 代码示例来探索光标位置。
特别是，使用 `editor_basics` 添加到编辑器上下文菜单中的 **光标位置** 操作来获取当前光标位置的信息。
一个键盘快捷键也可以触发该操作。

![编辑器基础菜单](basics.png){width="600"}

菜单操作背后的 Java 类源代码是 [EditorAreaIllustration](%gh-sdk-samples-master%/editor_basics/src/main/java/org/intellij/sdk/editor/EditorAreaIllustration.java)。
讨论的重点将是 `EditorAreaIllustration.actionPerformed()` 方法。
关于创建操作类的更多信息，请参阅 [](action_system.md)，其中深入介绍了该主题。

## 从 `CaretModel` 和 `Caret` 对象获取的光标位置 {id="caret-positions-from-the-caretmodel-and-caret-objects"}

可通过获取一个 [`CaretModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/CaretModel.java) 实例来访问光标属性。
如 [文本操作](working_with_text.md) 教程所示，使用 `AnActionEvent` 来获取 `Editor` 对象。
`Editor` 对象提供了对 `CaretModel` 对象的访问，如下所示：

```java
public class EditorAreaIllustration extends AnAction {
  @Override
  public void actionPerformed(@NotNull AnActionEvent event) {
    // Get access to the editor and caret model. update() validated editor's existence.
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    if (editor == null) return;
    CaretModel caretModel = editor.getCaretModel();
  }
}
```

## 编辑器坐标系统 {id="editor-coordinate-systems"}

当一个 `Document` 被打开时，`Editor` 会为 `Document` 中的行和列分配一个内部的基于零的坐标系统。
`Document` 中的第一行以及每行的第一个字符都被分配为零位置。
每个 `Document` 中的字符都被分配一个 [偏移量](#caret-offset)，它是从文件开头到该字符的零基字符计数。
这些 [LogicalPosition](#caret-logical-position) 的坐标用于描述光标位置的行和列号。
注意，逻辑位置坐标系统与编辑器 UI 不同，UI 是基于一的，而非零基。

逻辑位置坐标和其他本教程中讨论的坐标系统可用于描述 `Editor` 中的任意位置，而不仅限于光标位置。
用于代码洞察的提示是基于这些坐标的，例如 [`HintManager.getHintPosition()`](%gh-ic%/platform/platform-impl/src/com/intellij/codeInsight/hint/HintManagerImpl.java)。
在 `Editor` 中显示的自定义视觉元素，称为 [`Inlay`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Inlay.java) 对象，也以这些坐标系统来表示。

下图展示了逻辑位置坐标系统应用于一些示例内容的情况。
红框中的字符 "s" 表示将光标置于该字符上。
光标位置为第 1 行，第 9 列，偏移量为 28。
关于光标 [偏移量（复数）](#caret-offset) 的更多详情将在下文讨论。

![编辑器坐标](editor_coords.png){width="800"}

[多光标](multiple_carets.md) 的文档涵盖了多光标编辑场景的主题。
在本教程中，请注意在任意时刻一个 `Editor` 中可能有多个光标。
因此，示例中使用的是 `Editor` 中的 _主光标_。
如果一个 `Editor` 中只有一个光标，那么它就是主光标。
当一个 `Editor` 中有多个光标时，主光标是当前查询和更新模型方法所作用的那个光标。

### 光标逻辑位置 {id="caret-logical-position"}

光标 _逻辑位置_ 是光标在编辑器中的零基（行和列）位置。
逻辑位置信息是从该光标对应的 [`LogicalPosition`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/LogicalPosition.java) 对象中获取的。

光标逻辑行号会忽略改变编辑器内 `Document` 显示效果的设置。
这些设置的例子是 [代码（行）折叠](https://www.jetbrains.com/help/idea/working-with-source-code.html#code_folding) 和 [软行折断](https://www.jetbrains.com/help/idea/using-code-editor.html#f804afd8)。
这些效果意味着，无论编辑器中是否有行被折叠或软换行，光标逻辑行号都不会改变。

在下面的示例 Java 文件中，逻辑行号 1-3 被折叠到第 0 行。
光标——一个蓝色方块——被放置在 "public" 中的字母 "p" 上。
使用 `editor_basics`**光标位置**操作来检查光标，其报告位置为逻辑位置 (5,0) —— 即第 5 行，字符 0 —— 该行的第一个字符。
这意味着代码折叠不会改变光标逻辑位置：

![折叠状态下的光标逻辑位置](logical_pos_folded.png){width="800"}

然而，请注意，应用代码折叠_确实会改变光标报告的视觉位置，即使逻辑位置保持不变。
关于 [视觉位置](#caret-visual-position) 的更多细节将在下文讨论。
然而，代码折叠与软换行的组合意味着一个光标的逻辑位置可能映射到多个视觉位置。
`Editor` 提供了处理光标逻辑位置和视觉位置的方法，例如方法 `Editor.logicalToVisualPosition()`。

### 光标视觉位置 {id="caret-visual-position"}

光标的_视觉位置_与逻辑位置不同，因为它会考虑编辑器的显示设置，如代码折叠和软行换行。
在此过程中，[`VisualPosition`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/VisualPosition.java) 以零为基础计算 `Document` 中可以_在编辑器中显示_的行数。
因此，视觉位置无法唯一映射到逻辑位置或底层 `Document` 中的对应行。

例如，软换行会影响后续行的视觉位置。
在下图中，软换行已应用于逻辑行三。
当光标置于前次测试中的相同字符位置时，显然逻辑位置未发生改变。
然而，视觉位置行号增加了 1！
每行的注释说明了逻辑行三的软换行部分被评估为视觉位置行四，仿佛它是一行独立的行。

![软折断状态下的光标视觉位置](vis_pos_soft_wrap.png){width="800"}

光标位置的逻辑位置和视觉位置对象来自 [`Caret`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Caret.java) 对象，如下面代码片段所示。

```java
public class EditorAreaIllustration extends AnAction {
  @Override
  public void actionPerformed(@NotNull AnActionEvent event) {
    // Get access to the editor and caret model.
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    if (editor == null) return;
    CaretModel caretModel = editor.getCaretModel();
    Caret primaryCaret = caretModel.getPrimaryCaret();
    LogicalPosition logicalPos = primaryCaret.getLogicalPosition();
    VisualPosition visualPos = primaryCaret.getVisualPosition();
  }
}
```

### 光标列位置 {id="caret-column-position"}

_列位置_ 是从逻辑（位置）行开始到当前光标位置的字符数量。
字符使用零基编号系统进行计数，因此一行的第一个字符编号为零。
注意，列位置与编辑器 UI 不同，后者使用基于一的编号方案。

列位置包括：
* 空白字符，例如制表符。
  制表符可以占据多个列，最多达到编辑器中设置的制表符大小。
* 编辑器光标所选的字符。

#### 光标倾斜 {id="caret-lean"}

光标的列位置是两个字符之间的边界。
光标可以与前一个或后一个字符相关联。
在双向文本中，这种关联非常重要，因为从逻辑列位置到视觉列位置的映射并非连续。

如 [`LogicalPosition`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/LogicalPosition.java) 所述，如果光标位置与后一个字符相关联，则 _向前倾斜_。
否则，它与前一个字符相关联。

如 [`VisualPosition`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/VisualPosition.java) 所述，如果光标位置与后续字符相关联，则 _向右倾斜_。
否则，它与前一个字符相关联。

#### 光标倾斜示例 {id="examples-of-caret-lean"}

在下面的例子中，将一个（蓝色）块光标放置在逻辑行第三行的第一个可见字符上，会使得视觉位置和逻辑位置的列位置均为 0。
注意，在此示例中，文本是单向的。
在逻辑位置中，光标向前倾斜，意味着它与逻辑行中的下一个字符相关联。
对于视觉位置，光标向右倾斜，表示它与视觉行中的下一个字符相关联。

![光标列位置 - 块光标](caret_col_pos_block.png){width="800"}

考虑下面的 Java 代码片段，并使用 `editor_basics`**光标位置**操作在每一步报告光标信息。
请确保使用键盘快捷键来调用该操作，以免光标位置受到影响。

包含 `String` 变量声明的那行文本包含双向文本。
从行左侧开始，使用方向键将线形光标移动到 `("` 字符之间，会发现光标坐标列位置出现不连续的情况。
* 当光标首次从 `g(` 之间移动到 `("` 之间后，逻辑位置和视觉位置的列位置均为 26，且两者均不偏移。
  注意，由于行缩进，测得的光标位置值可能具有不同的起始值，但位置变化的正负号和幅度是相同的。
* 再次移动光标似乎并未在视觉上移动光标。
  然而，逻辑位置列增加到 59，尽管视觉位置列没有变化，但其位置向右偏移。
* 继续将光标向右移动通过字符串，逻辑位置列会 _减少_，视觉位置列会 _增加_。
* 当光标移动到位于 `".` 字符之间时，逻辑位置列再次变为 26，并向前倾斜。
  此时视觉位置列的位置为 59。
* 再次将光标向右移动一次，似乎在视觉上并未推进光标。
  然而，逻辑位置和视觉位置列的值均为 59，且两者均向右倾斜。
* 随着光标向右移动，逻辑位置和视觉位置列的值均增加。

```java
  public void showNow() {
//234567890123456789012345678901234567890123456789012345678901234567890
  String str = new String("تعطي يونيكود رقما فريدا لكل حرف".getBytes(), java.nio.charset.StandardCharsets.UTF_8);
  System.out.println(str);
}
```

逻辑位置中的明显断点是因为字符串的从右到左（RTL）部分按照其实际书写时的逻辑字符顺序进行处理（或计数）。
视觉位置中的明显连续性是因为字符串的 RTL 部分按照其在代码中显示的视觉顺序进行计数。

### 光标偏移量 {id="caret-offset"}

光标的位置偏移量是从 `Document` 开头到光标位置的字符计数。
光标偏移量始终以逻辑位置为基准进行计算。
光标偏移量包括：
* 文档中的第一个字符（即第 0 个字符）。
* 空白字符，包括换行符和制表符。
* 如果 IDE 设置允许，行尾之后的任何字符。
  (<ui-path>Settings | Editor | General | Virtual Space</ui-path>)
* 编辑器光标所选的字符。

下面的例子展示了当光标置于逻辑行一的第一个字符时的偏移量。
注意偏移量是 22，比第零行可见字符数量多一，且等于第一行的第一个字符。
这种看似矛盾的情况实际上是正确的，因为偏移量包含了第零行的换行符。

![第 2 行光标偏移量](caret_offset_l2.png){width="800"}

## 显示光标位置 {id="displaying-caret-positions"}

为了显示光标逻辑位置、视觉位置和偏移量的值，一个
`Messages.showInfoMessage()` 方法在执行操作时以通知的形式显示它们。

```java
public class EditorAreaIllustration extends AnAction {

  public void actionPerformed(@NotNull AnActionEvent event) {
    // Get access to the editor and caret model.
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    if (editor == null) return;
    CaretModel caretModel = editor.getCaretModel();

    // Getting the primary caret ensures we get the correct one of a possible many.
    Caret primaryCaret = caretModel.getPrimaryCaret();
    // Get the caret information
    LogicalPosition logicalPos = primaryCaret.getLogicalPosition();
    VisualPosition visualPos = primaryCaret.getVisualPosition();
    int caretOffset = primaryCaret.getOffset();

    // Build and display the caret report.
    String report = logicalPos.toString() + "\n" +
        visualPos.toString() + "\n" +
        "Offset: " + caretOffset;
    Messages.showInfoMessage(report, "Caret Parameters Inside The Editor");
  }

}
```
