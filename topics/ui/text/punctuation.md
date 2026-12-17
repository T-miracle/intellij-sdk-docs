<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 标点符号

<link-summary>标签和描述文本中的标点规则。</link-summary>

在 IntelliJ 用户界面中标签和描述文本应遵循以下规则。
关于数字和时间的标点规则，请参阅 [数据格式](data_formats.md)。

## 尾点符号（…） {id="ellipsis"}

如果某个操作会打开需要输入或可能需要输入的对话框，则操作名称应以省略号结尾。
省略号有助于用户判断该操作是否立即生效，或是否需要后续交互。

<p>此规则适用于以下控件中的操作：<a href="button.topic"> 按钮 </a>，<a href="link.md"> 链接 </a>，菜单项。</p>

<p>示例：</p>
<table style="none">
<tr>
    <td>
        <p><i>保存全部</i></p>
        <p><i>构建项目</i></p>
    </td>
    <td>
        立即生效，无需省略号
    </td>
</tr>
<tr>
    <td>
        <p><i>导入设置…</i></p>
        <p><i>导出为 HTML…</i></p>
    </td>
    <td>
        打开需要输入的对话框
    </td>
</tr>
<tr>
    <td>
        <i>项目结构…</i>
    </td>
    <td>
        打开一个复杂的对话框，其中不需要输入，但可能提供输入
    </td>
</tr>
<tr>
    <td>
        <p><i>每日提示</i></p>
        <p><i>关于 IntelliJ IDEA</i></p>
    </td>
    <td>
        打开仅显示信息的对话框，既不需要输入，也不允许输入
    </td>
</tr>
</table>

如果没有滚动条且不是表格列，则在截断文本末尾使用省略号，参阅 [表格列中的截断处理](table.md#sizes-and-placement)。
提供查看完整文本的方式，例如扩展控件或在悬停时显示工具提示。

![](2_01_truncated_text.png){width=399 style=block}
*通知可以展开以显示完整文本。*

使用描述正在进行过程的动词与省略号结合，例如，正在搜索… 参阅 [进度文本](progress_text.md) 中的更多示例。

使用省略号字符 …（Unicode 中的 `U+2026`）。
不要使用三个独立的“点”字符。

## 周期 {id="period"}

不要在单句末尾添加句号，即使该句是完整句子。

![](1_01_no_period_1.png){width=385}

![](1_01_no_period_2.png){width=396}

如果一段文本包含多个句子，每个句子后都应添加句号。
![](1_02_periods_several_sentences.png){width=488}

不要在 IDE 操作的末尾添加句号。

![](1_03_periods_action.png){width=385 style=block}
空文本包含两个句子，但第二个是 IDE 操作，因此不应有句号。

<p>注意，非 IDE 操作的链接末尾可以添加句号。</p>

![](1_04_period_navigation_link.png){width=376}

## 逗号 {id="comma"}

使用逗号：

在三个或更多项目列表中的并列连词前（即牛津逗号或序列逗号）。

*文本字段、组合框或微调框的边框*

在一系列符号之间。

*使用以下字符：&、$、. 和 \**

## 冒号 {id="colon"}

在输入标签和单选按钮/复选框组标签后使用冒号。

<!-- Replace the images below later -->

![](input_focus.png){width=706}

![](checkbox_when_to_use.png){width=706}

如果输入元素内的标签和文本构成一个短语，请**不要**使用冒号。

![](input_placeholder_default.png){width=706}

## 英文缩约形式 {id="contractions"}

通常情况下，请不要使用缩约形式。

*Path <format color="#C3481B">can’t</format> be found → Path cannot be found*

仅当操作名称包含 4 个或更多单词，且缩写词不会显著影响含义时，才使用缩约形式。

*What’s New in IntelliJ IDEA*

*Don’t* 和 *Do not* 的用法如下。

* 在短语 *Don’t [动词] again* 中，应始终使用缩约形式。
  该短语常见，含义易于识别。
  ![](3_01_dont_ask_again.png){width=399}
* 在其他情况下，请不要使用缩约形式。
  完整形式能降低相关含义被遗漏的风险。

*<format color="#C3481B">Don’t</format> send → Do not send*

*不要保存，重启后忘记密码*

## 引号 {id="quotation-marks"}

默认使用单引号。

> 使用直引号 '（`U+0027`）'。
> 不要使用开闭引号 ‘ ’（`U+2018`/`U+2019`）。
>
{style="note"}


<i>索引库 'KotlinJavaRuntime'<br/>
解析 '.mvn/maven.config'<br/> 时出错
在文件 <br/> 开头添加 'root=true'
在项目视图中显示 'Scratches and Consoles'</i>

键盘键名不要使用引号。

*Type an expression and press <format color="#cc4700" style="bold">'</format>Enter<format color="#cc4700" style="bold">'</format> → press Enter*

不要使用双引号。

## 问号 {id="question-marks"}

仅在请求确认时用于提示框。

*文件已存在，是否覆盖？*

其他情况下避免使用。

*Forgot password? → Remind password*

## 不使用感叹号 {id="exclamation-points"}

不要使用。
感叹号可能导致句子语气被解读为攻击性、居高临下或过于随意。
