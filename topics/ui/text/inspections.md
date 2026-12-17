<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 编写检查提示

<link-summary>编写检查中使用的文本的用户界面指南。</link-summary>

![](main.png){width=834 style=block}
*在 <ui-path>Settings | Editor | Inspections</ui-path> 页或 <control>Configure Inspections</control> 对话框中配置检查。*

检查名称、描述和编辑器消息应简短且具有描述性。
除了下面描述的规则外，还需遵循 [简短且清晰的文本](writing_short.md) 和 [标点符号](punctuation.md) 的规则。

### 分组名称 {id="group-names"}

使用技术与框架的名称作为检查分组的标题，例如 Ant、Android、Java。

### 检查名称 {id="inspection-names"}

名称长度限制在 ~50 个符号以内，以适应设置中检查列表的一行显示。

检查名称应反映该检查所检测到的代码问题，例如：

![](correct.png){width=245}

不应仅仅描述被检查的代码类型：

![](not-a-problem.png){width=613}

在描述问题时，优先使用形容词而非复杂名词：

![](noun2.png){width=557}

![](noun.png){width=471}

检查名称中不要重复组标题：

![](inspections_group.png){width=557}

不要使用“problems”或其他描述检查功能的通用词汇（即"check"、"inspection" 或 "issue"）。
检查本意是检测代码中的问题，因此名称中提及检查本身是不必要的。

![](problem.png){width=613}

检查名称中不要使用“warning”和“error”这两个词。
如果检查的严重性级别发生变化，这样的名称将变得不正确且误导性。

![](inspections_warning.png){width=613}

检查名称中不要使用括号。
所有支持信息都可以移至检查描述中。

![](parens.png){width=513}

如果检查由第三方代码质量工具驱动，请在检查名称中使用该工具的名称。

![](third-party.png){width=245}

### 描述 {id="descriptions"}

描述应以动词开头，例如"Reports"。
使用“Run”来运行外部工具。
不要以“此检查”开头描述。

![](start.png){width=520}

提供详细信息，例如：

* 如果适用，提供一个快速修复方案：

![](quick-fix.png){width=520}

* 如果适用，提供语言或框架文档链接，说明语法或功能的正确用法。

![](inpsections_link.png){width=520}

* 提供两个代码示例：有问题的代码和绕过该问题的代码。
  通过对比良好代码和不良代码，用户可以理解问题成因及如何避免。
  例如，对于 <ui-path>Java | Probable bugs | 'equals()' called on array</ui-path>，添加此类示例有助于更快理解该检查：

![](inspections_example.png){width=520}

* 来自外部验证器的信息。
  优先将检查单独分离，以便用户可独立控制。
  如果不可行，请列出该检查可检测的所有问题：

![](multiple.png){width=520}

对检查可检测的代码问题要非常具体：

![](vague.png){width=520}

删除不必要的词语：

* 不要在描述中重复检查项的名称。

* 检查项用于突出代码问题，这是其主要功能。
  描述中不要进行解释：

  ![](purpuse.png){width=520}

关于文本格式化，请参阅 [描述文本](description_text.md)。

### 编辑器消息 {id="editor-messages"}

描述当前上下文中被高亮代码所体现的问题。

![](editor-error-message.png){width=592 style=block}
*例如，未解析引用检查项会提供确切的未解析引用名称。*

如果代码在错误消息中被引用，使用单引号表示该代码片段。

如果没有快速修复选项，应更详细地描述解决问题的方法：

![](editor-error-message-detail.png){width=478}

### 快速修复 {id="quick-fixes"}

描述能够解决问题的操作。
用词应遵循 [按钮](button.topic) 的规则。

[//]: # (TODO: and [menu actions]&#40;menu.md&#41;.)

如果引用了代码片段，使用单引号表示。

![](quick-fix-menu.png){width=354}

### 大小写规范 {id="capitalization"}

所有内容均使用 [句首大写](capitalization.md#sentence) 表示：

* 检查项的名称和描述
* 设置中检查组及子组的名称
* 编辑器工具提示和快速修复中的检查文本

