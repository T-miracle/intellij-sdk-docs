<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 进度文本

<link-summary>编写进度文本的 UI 指南。</link-summary>

![](desc.png){width=632}

## 何时使用 {id="when-to-use"}

遵循 [进度指示器](progress_indicators.md) 的规则。

## 使用方法 {id="how-to-use"}

### 进程名称 {id="process-name"}

使用描述过程的动词进行时形式，例如：

![](progressive_form.png){width=288}

在末尾添加省略号，以表明操作正在进行。

过程名称使用句子大小写。

过程名称在操作运行期间保持不变。

不要动画化省略号，因为它会吸引过多注意力。
动词进行时形式、文本位置和样式足以表明这是一个正在进行的操作。

### 详情 {id="details"}

详情部分使用句子大小写。

不提供对用户无意义的详情，例如："请等待"：

<format color="Red" style="bold">错误</format>

![](meaningless.png){width=288}

如果可以预测剩余时间，则添加时间单位。

将第一个时间单位向上舍入到以下数值锚点之一：1、2、3、5、10、15、20 和 30。
例如，如果剩余 7 分钟 50 秒，则进度文本应显示为 "约 10 分钟剩余"。
如果剩余时间少于 5 秒，则应显示为 "约 5 秒剩余"。

![](time.png){width=288}

如果无法预测剩余时间，请使用工作单位，因为它们有助于用户理解为何该过程耗时较长。

工作单位：当前步骤、当前处理的文件、已处理文件的数量/信息量、已完成工作的百分比等：

![](work.png){width=288}

用户控制进程时所经过的时间，例如需要在特定时间后停止进程：

![](passed.png){width=288}

<p>每秒更新一次计时器。</p>

### 取消操作 {id="cancellation-action"}

如果该过程可以被取消，请为空状态添加一个 [链接](link.md) 用于取消操作：

![](cancellation.png){width=475}

取消操作的文本使用首字母大写格式（Title Case）。

当过程完成时，将进度文本替换为已加载的数据或一个 [空状态](empty_state.md)。
如果在显示部分数据后加载仍持续进行，请显示另一个进度指示器，例如例如一个加载图标，如下所示。

![](empty_state_text.png){width=708}

### 树形结构 {id="trees"}

在树和列表中，不要显示详细信息或取消操作的链接。
由于空间有限，仅显示进程名称。

## 尺寸和位置 {id="sizes-and-placement"}

### 空状态 {id="empty-state"}

如果进度文本的第一行长度不超过 200px，请将其居中对齐。
如果超过 200px，请将前 200px 的字符居中对齐，其余字符向右对齐。

从第二行开始，将后续行与第一行左对齐。

文本的最小宽度为 40 个字符。
如果区域宽度不足以容纳最小文本宽度，则使用整个宽度（包括边距）显示文本。
如果没有剩余空间，则隐藏区域边框下的文本。

当区域宽度变化时，自动换行文本。

字段和垂直间距：

![](fields.png){width=757}

### 树形结构 {id="tree"}

![](progress_text_tree.png){width=261}

## 样式 {id="style"}

字体颜色与 [空状态](empty_state.md) 文本的字体颜色相同。
