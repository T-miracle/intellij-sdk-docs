<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 大小写规范

<link-summary>在不同上下文中使用标题式大小写和句首式大小写的用户界面指南。</link-summary>

## 标题式大小写 {id="title"}

> 当前 Windows 指南在操作项中使用句首式大小写。
> 部分微软产品仍根据旧指南对操作项进行标题式大小写。
> macOS 也对操作项进行标题式大小写。
> 由于 IntelliJ IDE 是跨平台的，它们也采用标题式大小写。
>
{style="note"}

用途：

* 按钮、菜单和工具提示中的操作项
* 表格、弹出窗口、消息框和对话框中的标题
* UI 控件组的标题

不要用于：

* 链接中的操作
* 弹出窗口中的操作 <shortcut>Alt+Enter</shortcut>：快速修复、意图操作及其他
* 通知中的标题

### 规则 {id="rules_1"}

首词和末词必须大写。

中间单词大写，但以下情况除外：

* 限定词：*a, an, the*，
* 并列连词：*and, or, but*，
* 四个字母及以下的介词，且不属于动词短语的一部分：*in, with*。

在连字符短语中，所有名词、形容词和副词均需大写：*Auto-Indent, Command-Line Launcher*。
不要大写限定词、介词和连词：*Side-by-Side, Drag-and-Drop*。

### 示例 {id="examples_1"}

- _Compare With…_ — 短介词 *with* 作为最后一个词时大写。
- _Compare with Latest Repository Version_ — 当 *with* 位于中间时，不进行大写。
- _Check Out from Version Control_ — “out” 是 “check out” 这个动词短语的一部分，并且大写。

## 句首式大小写 {id="sentence"}

用途：

* UI 控件的标签：文本框、复选框、单选按钮、组合框等。
* 组合框、列表、树形结构和表格中的项目
* 链接
* Alt+Enter 弹出菜单中的操作
* 通知中的标题和正文文本
* 错误消息、工具提示、状态说明以及各类提示的正文文本

### 规则 {id="rules"}

句首单词、专有名词和专有形容词的首字母大写，缩写词按惯例大写。

### 示例 {id="examples"}

- _Control+Shift+F_ — 键盘按钮名称被视为专有名词。
- _Accept the terms of the License Agreement_ — “许可协议”是专有名词。
- _Side-by-side layout_ — 用连字符连接的短语中，仅第一个词的首字母大写。
