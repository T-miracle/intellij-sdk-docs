<!-- Copyright 2000-2022 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 内部操作 — 外观与风格（LaF）默认值

<link-summary>使用 LaF 默认值窗口在运行中的 IDE 中查看和原型设计 UI 控件的颜色。</link-summary>

<control>LaF Defaults</control> 窗口为 UI 控件提供键值对查找功能。
它还支持交互式原型设计 UI 控件颜色变化。

_LaF_ 指 _Look and Feel_，详情参阅 [Swing 入门教程](https://docs.oracle.com/javase/tutorial/uiswing/lookandfeel/index.html)。

<include from="internal_actions_intro.md" element-id="enable_internal_mode_tip"></include>

## 打开 LaF 默认值 {id="opening-laf-defaults"}

<control>LaF Defaults</control> 窗口通过选择菜单项 <ui-path>Tools | Internal Actions | UI | LaF Defaults</ui-path> 来打开。

它有两个列，用于表示 UI 控件的键值对：

* <control>Name</control> 列包含每个在运行时可用的 IntelliJ 平台 UI 元素的 UI 控件 `key`。
* <control>Value</control> 列包含每个 IntelliJ 平台 UI 元素的 UI 控件颜色 `value`。

## 使用 LaF 面板 {id="using-the-laf-panel"}

### 查找 UI 控件 {id="finding-ui-controls"}

<control>LaF Defaults</control> 窗口通过在顶部的 <control>Filter</control> 文本框中输入 UI 元素类型 - 例如`Panel` - 来进行交互式操作。
<control>LaF Defaults</control> 显示匹配过滤条件的 UI 控件名称列表。

启用 <control>Colors only</control> 以仅显示具有颜色值的条目。

点击其中一个名称会将信息缩小，仅显示该 UI 元素的键值对：

![LaF 查找](internal_lafd_win.png)

### 原型化 UI 控件的颜色 {id="prototyping-the-color-of-ui-controls"}

通过在感兴趣的 <control>Name</control>（`key`）旁边的 <control>Value</control> 列中点击，可以实时更改 UI 控件的颜色。
<control>Choose Color</control> 窗口被显示。
颜色可以指定为 RGB、HSB、十六进制，或使用图形化颜色选择器。
按下 <control>Choose</control> 按钮会立即更改 UI 控件的颜色。

可通过 <control>Choose Color</control> 窗口或重置 [主题](https://www.jetbrains.com/help/idea/settings-appearance.html) 来重置 UI 控件颜色。
