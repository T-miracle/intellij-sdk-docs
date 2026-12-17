<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 滚动条

<link-summary>使用滚动条的用户界面指南。</link-summary>

<tldr>

**实现**：[`JBScrollBar`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBScrollBar.java)

</tldr>

滚动条允许用户浏览超出可见区域的内容，例如文本或图像，通过水平或垂直滚动实现。

![](scrollbar-small.png){width=370}

## 滚动条的组成部分 {id="parts-of-a-scrollbar"}

滚动条由轨道、滑块和状态图标组成，如果显示内容有已知状态，则会显示状态图标。

![](scrollbar-detailed.png){width=157}

### 轨道 {id="track"}

轨道表示文档的整体长度或宽度。

轨道可以包含可选的标记，以实现快速导航至文档的重要部分，例如：

* 搜索字符串的出现位置。

* 断点和当前执行行。

* 检查失败的位置。

* 包含错误的文件以树形结构排列。

* 文件中已更改的部分。

标记可以占据轨道的宽度，也可以放置在轨道左侧。
当标记区域预期为高时，请使用后者。

将鼠标悬停在轨道上时，也可以显示一个镜头，预览文档对应位置的内容。
在大型文档中，当不希望改变视图时，这可能非常有用：

![](lens-temp.png){width=622}

### 滑块 {id="thumb"}

滑块表示内容的可见部分。
例如，一个小滑块表示有大量内容可供滚动。

### 状态图标（可选） {id="status-icon-optional"}

状态图标显示对内容执行检查的整体状态，并允许用户避免滚动浏览整个视图。
如果至少有一个检查失败，整体状态应为该检查的状态。

![](commit.png){width=492}

## 使用方法 {id="how-to-use"}

在显示滚动条时，请尊重操作系统的设置。
例如，在 macOS 处，滚动条可以在用户滚动内容之前隐藏。
当需要明确了解当前显示内容的哪一部分时，始终显示滚动条。
例如，编辑器中的滚动条可以帮助用户了解当前代码片段的位置以及当前打开文件的整体大小。

在悬停时显示轨道，以使可点击区域更清晰。
如果悬停时轨道可能包含超过 5–10 条条纹，则考虑不显示轨道。

在悬停和滚动时增加滑块与背景之间的对比度，使其更加突出。

在滑块上方或下方点击轨道，会将视图向上或向下滚动一页。
这样可以隐藏滚动条上的上下图标，减少视觉干扰，并通过鼠标点击实现滚动。
标记器充当文档的迷你地图。
如果存在，点击这些标记会直接跳转到该标记指向的位置，无需向下滚动页面。
当悬停在这样的滚动条上时，将光标更改为“手形”。

在显示文本时，尽可能进行换行，而不是显示水平滚动条。
当同时存在两个滚动条时，操作内容会变得更加困难。

<format color="Red" style="bold">错误</format>

![](soft-wrap-incorrect.png){width=500}

<format color="Green" style="bold">正确</format>

![](soft-wrap-correct.png){width=500}

可为代码片段或格式化输入添加水平滚动条。
通过上下文菜单启用软换行。

<format color="Green" style="bold">正确</format>

![](soft-wrap-context.png){width=370}

每个表格仅显示一个滚动条，该滚动条滚动整个表格：

<format color="Red" style="bold">错误</format>

![](table-scrollbar-incorrect.png){width=562}

<format color="Green" style="bold">正确</format>

![](table-scrollbar-correct.png){width=562}

## 位置 {id="placement"}

如果右侧有列，则保留垂直滚动条的空间，否则滚动条始终会覆盖内容。

<format color="Red" style="bold">错误</format>

![](vertical-scrollbar-incorrect.png){width=350}

<format color="Green" style="bold">正确</format>

![](vertical-scrollbar-correct.png){width=350}

## 样式 {id="style"}

<table>
    <tr>
        <td width="50%">Windows/Linux</td>
        <td width="50%">macOS</td></tr>
    <tr>
        <td><img src="win-light.png" alt="" width="96" /></td>
        <td><img src="mac-light.png" alt="" width="96" /></td>
    </tr>
</table>
