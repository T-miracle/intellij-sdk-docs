<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

<tldr>

**相关**: [](ui_faq.md#text)

</tldr>

# 数据格式

<link-summary>选择合适的日期格式以向用户展示数据。</link-summary>

## 数字 {id="numbers"}

> 如果数字与单位之间有空格，请使用非断行空格。
>
{style="note"}

<table>
<tr>
    <td width="20%"></td>
    <td width="25%"> 示例 </td>
    <td width="55%"> 何时以及如何使用 </td>
</tr>
<tr>
    <td>数字</td>
    <td>4,255,165.00</td>
    <td><p>空间不受限制，例如<control>Settings</control> 对话框：</p>
        <p><img src="numbers.png" width="277" /></p>
    </td>
</tr>
<tr>
    <td>数字简短</td>
    <td>
        <p>10.5k</p>
        <p>3.3M</p>
    </td>
    <td>空间受限，例如在表格或列表中。</td>
</tr>
<tr>
    <td>百分比</td>
    <td>13%</td>
    <td></td>
</tr>
<tr>
    <td>比例</td>
    <td>3 之 10</td>
    <td></td>
</tr>
<tr>
    <td>比例简短</td>
    <td>3/10</td>
    <td>空间受限，例如在表格或列表中。</td>
</tr>
<tr>
    <td>货币</td>
    <td>$10</td>
    <td></td>
  </tr>
</table>

## 日期和时间 {id="date-and-time"}

默认情况下，日期和时间格式来自系统设置。
可在 <ui-path>Settings | Appearance & Behavior | System Settings | Date Formats</ui-path> 页面中更改格式。

参阅下表，了解在哪些情况下显示日期和时间。

<table>
<tr>
<td width="20%"></td>
<td width="25%"> 示例 </td>
<td width="55%"> 何时以及如何使用 </td></tr>
<tr>
    <td>日期</td>
    <td>
        <p>今天</p>
        <p>05 月 1 日</p>
        <p>2017年1月5日</p>
    </td>
    <td>
        <p>如果时间不重要，请省略时间，例如 注解面板。</p>
        <p>使用 <i> 今天 </i> 和 <i> 昨天 </i> 表示最近两天，其他日期使用具体日期。</p>
        <p>如果事件发生在当前日历年内，请 <b> 不 </b> 显示年份。</p>
    </td>
</tr>
<tr>
    <td>日期和时间</td>
    <td>
        <p>今天 14:04</p>
        <p>05 Jan, 14:04</p>
        <p>05 Jan 2019, 14:04</p>
    </td>
    <td>当需要了解操作的精确顺序时，例如 版本控制日志。</td>
</tr>
<tr>
    <td>时间</td>
    <td>22:49</td>
    <td>如果事件发生在今天且上下文明确，请省略日期。</td>
</tr>
<tr>
    <td>日期和星期几</td>
    <td>周二，8月30日</td>
    <td>
        <p>用作时间线的标题，例如 事件日志。
        星期几有助于快速判断事件发生多久之前。</p>
        <p>使用 <i> 今天 </i> 和 <i> 昨天 </i> 表示最近两天，其他日期使用具体日期。</p>
    </td>
</tr>
<tr>
    <td>近似时间</td>
   <td>
       <p>刚才</p>
       <p>10分钟前</p>
       <p>2小时前</p>
    </td>
    <td><p>用于在状态栏中显示最近发生的单个事件，例如：</p>
        <p><img src="approximate.png" width="215" /></p>
        <p>不要在表格中使用 <b></b>，因为比较起来更困难。</p>
        <p>如果自事件发生以来已超过12小时，则使用日期格式。</p>
    </td>
</tr>
</table>

![](vcs_log.png){width=1053 style=block}
*版本控制日志（目前在 IntelliJ IDEA 中使用了错误的格式）*

![](event_log.png){width=1053 style=block}
*事件日志*

## 持续时间 {id="duration"}

<table>
<tr>
<td width="20%"></td>
<td width="25%"> 示例 </td>
<td width="55%"> 何时以及如何使用 </td>
</tr>
<tr>
    <td>周期</td>
    <td>
        <p>10毫秒</p>
        <p>10 秒</p>
        <p>10分钟</p>
        <p>1小时</p>
    </td>
    <td>空间不受限制，例如<control>Settings</control> 对话框：
        <p><img src="period.png" width="242" /></p>
    </td>
</tr>
<tr>
    <td>时间流逝</td>
    <td>
        <p>1 h 30 m 30 s</p>
        <p>1 h 30 m 30.035 s</p>
        <p>1 h</p>
        <p>1 h 0 m 30 s</p>
        <p>1 m 30 s</p>
        <p>05 Jan 2019, 14:04</p>
    </td>
    <td><p>用于表示持续时间的变更。
        根据进程类型选择合适的单位。
        E.g，单元测试通常持续不到一分钟，因此仅显示秒和毫秒。
        构建任务通常运行超过一分钟，因此显示分钟和秒。</p>
        <p>省略小时和秒，若其不提供额外信息。</p>
</td>
</tr>
<tr>
    <td>时间快照按 <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 标准压缩</a></td>
    <td>1:30:01.350</td>
    <td>当空间受限或需描述时间范围时使用，例如1:30:01.350 – 1:30:02.350 </td>
</tr>
</table>


![](run.png){width=518}

## 数据量 {id="quantities-of-data"}

使用十进制数制。

<table style="none">
<tr>
    <td width="50%">位</td>
    <td width="50%">10 位</td>
</tr>
<tr>
    <td>字节</td>
    <td>10 B</td>
</tr>
<tr>
    <td>千字节</td>
    <td>10 KB</td>
</tr>
<tr>
    <td>兆字节</td>
    <td>10 MB</td>
</tr>
<tr>
    <td>吉字节</td>
    <td>10 GB</td>
</tr>
<tr>
    <td>太字节</td>
    <td>10 TB</td>
</tr>
</table>

![](data_formats_tree.png){width=511}

## 单位 {id="units"}

所有数值都应附带单位，或在没有合适单位时明确标注，例如计数器。

![](period.png){width=242}

![](no_units.png){width=264}

选择最方便的单位。

<table>
    <tr>
        <td width="50%"><format color="Red" style="bold">错误</format></td>
        <td width="50%"><format color="Green" style="bold">正确</format></td>
    </tr>
    <tr>
        <td><img src="connection_incorrect.png" alt="" width="284" /></td>
        <td><img src="connection_correct.png" alt="" width="259" /></td>
    </tr>
</table>

将单位放置在输入字段之后。

<table>
    <tr>
        <td width="50%"><format color="Red" style="bold">错误</format></td>
        <td width="50%"><format color="Green" style="bold">正确</format></td>
    </tr>
    <tr>
        <td><img src="caret_incorrect.png" alt="" width="196" /></td>
        <td><img src="caret_correct.png" alt="" width="242" /></td>
    </tr>
</table>

## 表格 {id="tables"}

<p>请遵循以下规则，以便更方便地比较同一列中的数值。</p>

数值对齐至右侧。

![](data_formats_table.png){width=299}

如果所有值使用相同的单位，请在列标题中包含该单位。
将每个数值转换为使用相同的单位。
如果不可行，例如数值分散过大，请为每个值附带单位。

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](table_units_incorrect.png){width="110"}         | ![](table_units_correct.png){width="110"}           |

保持有效数字的精度一致。

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](precision_incorrect.png){width="110"}           | ![](precision_correct.png){width="110"}             |
