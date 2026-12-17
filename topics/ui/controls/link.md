<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 链接

<link-summary>使用链接的UI指南。</link-summary>

<tldr>

**实现**：[`ActionLink`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/ActionLink.kt)，[`DropDownLink`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/DropDownLink.kt)

</tldr>

![链接类型的预览：默认、下拉和外部。](link.png){width=706}

## 何时使用 {id="when-to-use"}

### 窗口内的导航 {id="navigation-inside-a-window"}

使用常规链接在同一个窗口的页面之间进行导航。
在以下示例中，<control>Manage scopes…</control> 会打开设置中的另一页面以编辑值。

<table style="none" border="false">
  <tr>
    <td>
        <format color="369650" style="bold">正确</format>
        <img src="link_when_to_1_correct.png" width="378" alt="一个垂直列表，包含三个选项：“非项目文件”、“问题”和“生产”，下方跟随一个“管理作用域…”链接。"/>
    </td>
    <td>
        <format color="E55765" style="bold">错误</format>
        <img src="link_when_to_1_incorrect.png" width="378" alt="一个垂直列表，包含三个选项：“非项目文件”、“问题”和“生产”，下方跟随一个“管理作用域”按钮。"/>
    </td>
  </tr>
</table>

### 网页资源 {id="web-resources"}

导航到网页资源时，请使用外部链接。
请参阅下方的 [外部链接图标](#external-link-icon)。

![文本“了解关于日志记录的内容”中，“日志记录的内容”为带有箭头图标的一个外部链接。](link_when_to_2.png){width=706}

### 在紧凑UI区域中的次要操作 {id="secondary-actions-in-packed-ui-areas"}

在紧凑或小型UI区域中，使用常规链接或 [下拉链接](#drop-down-link) 作为次要操作。


![构建和运行部分，包含一个“修改选项”下拉链接。包含一个 Java SDK 选择器、命令行参数选择器以及程序参数输入框。](link_when_to_4.png){width=706}

### 在树形结构或表格中的次要操作 {id="secondary-actions-in-a-tree-or-table"}

#### 部分项目可以被修改 {id="some-items-can-be-changed"}

使用链接作为树形结构或表格中某些项的次级操作。

![一个包含复选框和四个依赖控件的树形结构，第一个和第四个控件中分别包含“设置…”链接](link_when_to_5.png){width=706}

#### 所有项目均可被修改 {id="all-items-can-be-changed"}

<p>如果树形结构或表格行中的每个链接都有明确的格式化，保留该格式。</p>

<p>例如，<control>Push Commits</control> 窗口中的链接有助于理解它们之间的关系：<control>[remote repository] : [branch]</control>；将这些链接移至其他位置会破坏这种语义。</p>

<img src="link_when_to_6_3.png" width="706" alt="在推送提交窗口中，“origin : master”链接"/>

## 不适用的情况 {id="when-not-to-use"}

### 主操作 {id="primary-actions"}

对主操作使用 [按钮](button.topic) 或 [下拉列表](drop_down.md)。
这些控件可通过键盘选择，且尺寸更大、更易于点击。

<table style="none" border="false">
  <tr>
    <td>
        <format color="369650" style="bold">正确</format>
        <img src="link_when_not_to_1_correct.png" width="378" alt="提交信息输入框，包含主要和次要操作按钮。"/>
    </td>
    <td>
        <format color="E55765" style="bold">错误</format>
        <img src="link_when_not_to_1_incorrect.png" width="378" alt="包含主操作和次操作的提交信息输入框，以链接形式显示。"/>
    </td>
  </tr>
</table>

### 在树形结构或表格中的次要操作 {id="secondary-actions-not-to-use"}

#### 可编辑项 {id="editable-items"}

<p>当所有项目均可被修改时，在工具栏中添加一个 <a href="icon_button.md"> 图标按钮 </a>。</p>

<table style="none" border="false">
  <tr>
    <td>
        <format color="369650" style="bold">正确</format>
        <img src="link_when_to_6_correct.png" width="378" alt="带有工具栏的表格，工具栏包含图标按钮。"/>
    </td>
    <td>
        <format color="E55765" style="bold">错误</format>
        <img src="link_when_to_6_incorrect.png" width="378" alt="每行都包含一个“编辑…”链接的表格。"/>
    </td>
  </tr>
</table>

#### 选项列表 {id="list-of-choices"}

<p>对于选项列表，添加一个独立的下拉单元格表格列（参见 <a href="table.md" anchor="editing-values"> 表格 </a>）。</p>

<table style="none" border="false">
  <tr>
    <td>
        <format color="369650" style="bold">正确</format>
        <img src="link_when_not_to_3_correct.png" width="378" alt="带有工具栏的表格，工具栏包含图标按钮。"/>
    </td>
    <td>
        <format color="E55765" style="bold">错误</format>
        <img src="link_when_not_to_3_incorrect.png" width="378" alt="每行都包含一个“编辑…”链接的表格。"/>
    </td>
  </tr>
</table>

### 简单的用户界面 {id="simple-ui"}

当界面无约束时，使用 [按钮](button.topic) 或 [下拉列表](drop_down.md)。
这些控件可通过键盘选择，且尺寸更大、更易于点击。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_when_not_to_2_correct.png" width="706" alt="一组控件堆叠，其中某个控件后跟随一个“编辑”按钮。"/>
    </td>
  </tr>
  <tr>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_when_not_to_2_incorrect.png" width="706" alt="一组控件堆叠，其中某个控件后跟随一个“编辑”链接。"/>
    </td>
  </tr>
</table>

## 使用方法 {id="how-to-use"}

### 编写指南 {id="writing-guidelines"}

#### 使用句子大写 {id="use-sentence-capitalization"}

遵循 [句首大写。](capitalization.md#sentence) 指南。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_1_correct.png" width="378" alt="“修改选项”下拉菜单中包含句式首字母大写选项。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_1_incorrect.png" width="378" alt="“修改选项”下拉菜单中包含标题式大写选项。"/>
    </td>
  </tr>
</table>

#### 尾点符号（…） {id="ellipsis"}

如果链接打开另一个允许输入的 UI 区域，请添加省略号。
请参阅 [按钮](button.topic) 的示例。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_2_correct.png" width="378" alt="垂直列表包含三个选项：“非项目文件”、“问题”和“生产”，下方跟随一个“管理作用域…”链接，链接末尾带有省略号。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_2_incorrect.png" width="378" alt="垂直列表包含三个选项：“非项目文件”、“问题”和“生产”，下方跟随一个“管理作用域”链接，链接末尾不带省略号。"/>
    </td>
  </tr>
</table>

#### 用词 {id="wording"}

不要使用如 <code>navigate</code> 或 <code>click here</code> 这样的词语。链接本身已经暗示了导航或点击行为。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_3_correct.png" width="378" alt="链接 '代理设置…'。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_3_incorrect.png" width="378" alt="链接 '导航到通用代理设置'。"/>
    </td>
  </tr>
</table>

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_4_correct.png" width="378" alt="链接 '下载驱动程序…'。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_4_incorrect.png" width="378" alt="文本内容为 '点击此处下载驱动程序'，其中 '此处' 是一个链接。"/>
    </td>
  </tr>
</table>

#### 提供信息性内容 {id="make-it-informative"}

尽可能用更具体的信息替代 <code>Learn more</code> 及其他通用短语。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_5_correct.png" width="378" alt="链接 '如何使用 Closure Linter'。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_5_incorrect.png" width="378" alt="链接 '了解更多信息'。"/>
    </td>
  </tr>
</table>

### 链接作为文本的一部分 {id="link-as-a-part-of-text"}

链接可以是复选框或单选按钮标签的一部分，也可以是独立文本的一部分，例如 [空状态](empty_state.md) 或 [上下文帮助](context_help.md) 中的文本：

![复选框 '使用控制台字体而非默认字体'，其中 '默认字体' 是一个链接。](link_how_to_6.png){width=706}

链接应是最短的短语，足以在不阅读完整文本的情况下理解其行为：

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_7_correct.png" width="378" alt="文本内容为 '了解关于日志内容的更多信息'，其中 '日志内容' 是一个链接。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_7_incorrect.png" width="378" alt="链接 '了解关于日志内容的更多信息'。"/>
    </td>
  </tr>
</table>

### 外部链接图标 {id="external-link-icon"}

为外部链接添加箭头图标。
图标表明用户将切换到浏览器并失去当前上下文。

![文本 '了解关于日志内容的更多信息'，其中 '日志内容' 是一个带有外部链接图标 的外部链接。](link_how_to_8.png){width=706}

<chapter title="实现" collapsible="true">

  <tabs group="languages">
    <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  val externalLink = ActionLink("External link") {
    BrowserUtil.browse("https://www.jetbrains.com")
  }.apply {
    setExternalLinkIcon()
  }
  ```
  </tab>
  <tab title="Java" group-key="java">

  ```java
  ActionLink externalLink = new ActionLink(
      "External link",
      event -> BrowserUtil.browse("https://www.jetbrains.com")
  );
  externalLink.setExternalLinkIcon();
  ```
  </tab>
  </tabs>

</chapter>

### 帮助图标 {id="help-icon"}

在 [空状态](empty_state.md) 中的链接中使用帮助图标，以表明这是一个外部帮助资源。
此情况下箭头图标是不必要的。

<table style="none" border="false">
  <tr>
    <td>
      <format color="369650" style="bold">正确</format>
      <img src="link_how_to_9_correct.png" width="378" alt="数据库工具窗口中的空状态，包含解释文本和帮助源链接 '定义数据库'，带有帮助图标。"/>
    </td>
    <td>
      <format color="E55765" style="bold">错误</format>
      <img src="link_how_to_9_incorrect.png" width="378" alt="数据库工具窗口中的空状态，包含说明文本和一个指向“定义数据库”的外部链接，附带外部链接图标。"/>
    </td>
  </tr>
</table>

### 下拉链接 {id="drop-down-link"}

下拉链接会显示上下文菜单或弹出窗口。
实现时请使用 [`DropDownLink`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/DropDownLink.kt)。

![控制项“来自2次提交的变更”，其中“2次提交”是一个下拉链接，点击后会打开所有提交的列表](link_dropdown.png){width=706}

## 位置 {id="placement"}

* 默认链接请遵循 [按钮和链接的布局](layout.md#buttons-and-links)。
* 下拉链接请遵循 [标签控件的布局](layout.md#labeled-input-controls)。

## 内置行为 {id="built-in-behavior"}

一个聚焦的链接通过键盘的 <shortcut>Space</shortcut> 激活。
