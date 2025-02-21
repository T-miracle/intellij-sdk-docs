<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具窗口

<link-summary>工具窗口的指南</link-summary>

工具窗口是在IDE主窗口内的一个面板。有关工具窗口的信息，请参考[IntelliJ IDEA Web Help](https://www.jetbrains.com/help/idea/tool-windows.html)。有关实现工具窗口的信息，请参考[](tool_windows.md)。

![](tool_window_example.png){width=960}

## 什么时候使用
您可以在编辑器或其它工具窗口旁边使用工具窗口，这样可以展示用户需要的大量信息。比如查看文件结构、运行及调试应用、查看git提交日志等。

如果这些信息足够少，您应该将它显示在编辑器内、主工具栏、状态栏或者弹出窗口中。比如在编辑器侧边栏显示文件的变化，在主工具栏中显示面包屑导航，在状态栏中显示当前分支和文件详细信息，在弹出窗口中显示快捷文档等。

如果用户不需要这些主窗口中的信息来完成操作，您应该把它们现实在弹出窗口或者对话框中。比如随处搜索弹窗和设置对话框。

## 工具窗口结构

![](tool_window_structure.png){width=483}

## 如何使用

为工具窗口命名：

* 名称应该[言简意赅](writing_short.md)，最好不超过两个词（这里指英文的两个词，中文请酌情考虑）。
* 使用标题大小写。

请在工具窗口按钮（Tool window button）和页眉（Header）处显示窗口名称。如果窗口内分了标签页，请在窗口名称后面添加一个冒号，反之则不用。

![](pull_requests.png){width=308}

请为工具窗口添加一个灰色纯色图标，大小为13px × 13px。创建图标请参考[](icons_style.md)。

**例外：**<control>Problems</control>和<control>Event Log</control>会改变颜色来展现当前状态。

请根据具体内容选择工具窗口的布局方向。垂直布局的窗口更适合树，例如项目、结构或Maven工具窗口。水平布局的窗口更适合表格、宽内容或详细信息，例如Git日志、终端以及问题。

请**不要**展示与当前项目无关的工具窗口。比如，不要在没有Maven配置文件的项目中展示Maven工具窗口。

如果一个工具窗口没有内容，则仅当其包含几乎对所有项目都有用的基础功能时，才应该显示它的按钮，比如版本控制和问题窗口；否则应该默认不显示。

为[经常使用的功能和筛选程序](toolbar.md#what-items-to-add-on-toolbar)添加一个工具栏。Use a horizontal toolbar for vertical tool windows and a vertical toolbar for horizontal tool windows. 另请参考[](toolbar.md)。

请将工具窗口的设置放在页眉的齿轮图标中。如果没有工具栏，则应将其它选项也放进齿轮图标中。比如项目窗口中的齿轮图标。

当所有信息并不适合放在一个标签页中，或者不指代类似的东西时，请添加标签页，比如运行、文件历史、查找结果。这些标签页应该是可以关闭的。

![](git.png){width=308 style=block}
*为每个文件的历史添加单独的标签页*

![](find.png){width=448 style=block}
*为每个搜索添加各自的标签页*

