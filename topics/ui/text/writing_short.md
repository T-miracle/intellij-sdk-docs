<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 如何精简界面文案

<link-summary>编写简洁明了 UI 文本的建议。</link-summary>

<p>
用户界面中的文本应简洁明了。
简短的文本节省阅读时间。
明确的文本可减少错误。
下面介绍的编辑方法可帮助实现这一点。
</p>

## 使用简单结构 {id="use-simple-constructions"}

使用简单动词形式。
优先使用现在时。

使用简单句子：每句一个意思。

避免被动语态。

这样可以在更少的词数中表达相同含义。
对比：

<i>本地可用的资源 </i> → <i> 本地资源</i>

<i>Maven 必须使用 </i> → <i>Maven 使用</i>

<i>需要使用安全连接 </i> → <i> 使用安全连接</i>

## 删除或扩展通用词汇 {id="remove-or-elaborate-generic-words"}

如 *general*、*advanced* 和 *options* 这样的词语并不增加有用信息，可以安全移除而不会影响原意：

![](generic-general.png){width=540}

![](generic-options.png){width=540 style=block}
移除“General”和“Options”组标题后，不会丢失任何含义。

一些通用词汇无法被移除。
它们可能出现在按钮、复选框或链接等可操作元素中。
或者移除组标题可能会破坏对话框的布局。
在这种情况下，应使用更具信息量的标签代替：

![](generic-renamed-link.png){width=576 style=block}
“Learn more”链接未能说明用户点击后能获得哪些有用信息。

## 移除明显无意义的对象和操作 {id="remove-obvious-objects-and-actions"}

移除解释 UI 控件功能的动词：

![](obvious-specify.png){width=403 style=block}
文本框用于输入——明确指令“specify”重复了文本字段本身已表达的含义。
字段中可提供额外信息——参阅 [上下文帮助](context_help.md)*。

<table style="none">
  <tr>
     <td width="50%"> <img src="obvious-prefer.png" width="357"/><em> 选中的单选按钮表示其选项是“首选”。 </em> </td>
      <td width="50%"> <img src="obvious-allow.png" width="266"/><em> 被勾选的复选框表示其功能是“允许”。 </em> </td>
  </tr>
</table>

删除那些已被标签表达含义的词语：
<table style="none">
    <tr>
       <td width="50%"> <img src="obvious-contents.png" width="357"/>
            <em> 剪贴板的作用是保存信息，因此“to keep”（保持）的含义显而易见，可被删除。</em> </td>
       <td width="50%"> <img src="obvious-functionality.png" width="266"/>
            <em> “functionality”（功能）在“Drag’n’Drop”（拖放）中已隐含，可被删除。 </em> </td>
    </tr>
</table>

## 不应直接面向用户 {id="do-not-address-the-user"}

用户界面是为使用者设计的。
针对使用者的表述是不必要的，因为他们默认会将看到的文本视为针对自己：

![](addressing1.png){width=674}

![](addressing2.png){width=674 style=block}
*逗号后的整个短语无需保留，因为其含义已被动词“configure”（配置）表达。*

## 删除重复项 {id="remove-duplicates"}

如果重复的词出现在元素标签中，请将其移到开头。
用户在查找设置时，仅需扫描有意义的词，查找速度会更快：

![](writing_short_duplicates.png){width=438}

去除语义重复项：

![](help-improve-notification.png){width=498}

<table>
<tr>
<td width="30%"> 之前 </td>
<td width="30%"> 之后 </td>
<td width="40%"> 解释</td>
</tr>
<tr>
    <td> 帮助改进 IntelliJ IDEA <format color="#cc4700">，通过向 JetBrains s.r.o 发送匿名使用统计信息。</format> </td>
    <td> 帮助改进 IntelliJ IDEA </td>
    <td> <format color="#999999"> 头部的作用是吸引注意力，越短且清晰的头部越能实现这一点。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700"> 如果你希望帮助改进 IntelliJ IDEA </format> </td>
    <td> 允许向 JetBrains s.r.o 发送匿名使用统计信息。 </td>
    <td> <format color="#999999"> “帮助改进 IntelliJ IDEA” 已在消息标题中表达，正文部分现在说明用户如何实现这一点。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700"> 更多... </format> </td>
    <td> 服务条款 </td>
    <td> <format color="#999999">“更多...” 链接没有说明其背后的内容——用户不清楚点击它的原因。</format></td>
</tr>
</table>

<table>
<tr>
<td width="30%"> 已移除 </td>
<td width="70%"> 解释 </td>

</tr>
<tr>
    <td> <format color="#cc4700"> 点击“我同意”</format> </td>
    <td> <format color="#999999"> 动词“点击”从上下文来看是显而易见的：链接本身除了点击之外没有其他操作。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700"> 点击……我不同意，否则 </format> </td>
    <td> <format color="#999999"> “我不同意”的链接与悬停时显示的“关闭”按钮重复，存在功能冗余。 </format> </td>
</tr>
<tr>
    <td> <img src="notificationInfo.png"/> </td>
    <td> <format color="#999999"> 图标没有必要，因为消息完全是信息性的，而非错误或警告。文本默认是信息性的，无需显式说明其含义。 </format> </td>
</tr>
</table>

## 从技术术语翻译为通俗语言 {id="translate-from-tech-to-human"}

功能作者从内部了解其工作原理，往往从实现角度进行描述：

![](indent-options-before.png){width=560}

对实现细节不熟悉的用户不会理解“自动缩进选项检测器”是什么，文件缩进选项为何被覆盖，以及缩进大小=2的含义。
用“人话”翻译后，该消息变为：

![](indent-options-after.png){width=560}

始终从用户的角度来编写界面文本。
避免使用技术术语、行话以及用户可能不了解的内部逻辑描述。

## 针对首次使用用户进行编写 {id="write-for-first-time-users"}

编写界面文本后，想象自己第一次看到它，尝试判断哪些部分可能不清晰或令人困惑。
必要时进行修正。

![](first-time-file-colors-before.png){width=474 style=block}
*对于首次用户，启用文件颜色会启用或禁用另外两个选项（但实际上并不会）。*

![](first-time-file-colors-after.png){width=474 style=block}
*重写后：所有选项处于平等地位。*

更多示例：

![](first-time-auto-insert.png){width=318 style=block}
*之前：标题可被理解为“仅当一个复选框被选中时自动插入”，这会引发疑问：当两个复选框都被选中时又如何工作？*。
之后：将“选择”替换为“补全”选项，使标题变得明确无歧义。

![](first-time-smart-keys.png){width=318 style=block}
*之前：智能 Home 和 End 键是做什么的？*
如果它们不是智能的，又会怎样？
之后：新增的文本解释了各个选项的作用，以便读者能够做出明智的选择。

## 示例 {id="examples"}

![](project-structure.png){width=642}

<table>

<tr>
<td width="30%"> 之前 </td>
<td width="30%"> 之后 </td>
<td width="40%"> 解释 </td>
</tr>

<tr>
    <td> <format color="#cc4700">项目 </format> 名称 <format color="#cc4700"> 项目 </format>SDK <format color="#cc4700"> 项目 </format> 语言级别 </td>
    <td> 项目名称 SDK 语言级别 </td>
    <td> <format color="#999999"> “项目”仅适用于第一个字段。其余字段将被视为项目设置，因为它们出现在相同的 UI 元素组中。 </format> </td>
</tr>
<tr>
    <td> 此路径 <format color="#cc4700"> 用于 </format> 存储 </td>
    <td> 此路径用于存储 </td>
    <td> <format color="#999999"> 简单的动词形式 </format> </td>
</tr>
<tr>
    <td> 存储 <format color="#cc4700"> 所有 </format> 项目编译 <format color="#cc4700"> 结果</format> </td>
    <td> 存储项目编译输出 </td>
    <td> <format color="#999999"> “所有”是多余的，因为默认情况下已隐含。“结果”是“输出”的另一种说法——对同一含义使用不同词汇会增加理解难度。 </format> </td>
</tr>
<tr>
    <td> 每个模块 <format color="#cc4700"> 在此路径下创建 </format> 一个对应目录。该目录包含 <format color="#cc4700"> 两个 </format> 子目录…… </td>
    <td> 每个模块都有一个独立的目录，包含 Production 和 Test 子目录。 </td>
    <td> <format color="#999999"> “被创建”与该短语的含义无关。“两个”从上下文可以明显看出：因为只有两个子目录被命名。 </format> </td>
</tr>
</table>

<table>
<tr>
<td width="50%"> 已移动 </td>
<td width="50%"> 已移动 </td></tr>
<tr>
    <td> <format color="#cc4700">此 </format>[字段名] <format color="#cc4700"> 对所有项目模块默认有效。每个模块可配置特定的 </format>[字段名] <format color="#cc4700">。</format> </td>
    <td> <format color="#999999"> 此短语对所有字段重复出现。可在对话框底部仅显示一次。</format> </td>
</tr>
</table>

![](offline-mode.png){width=566}
<table>
<tr>
<td width="30%"> 之前 </td>
<td width="30%"> 之后 </td>
<td width="40%"> 解释 </td>
</tr>
<tr>
    <td> <format color="#cc4700">访问 </format> 远程仓库 <format color="#cc4700"> 并 </format> 检查更新 </td>
    <td> 检查远程仓库的更新 </td>
    <td> <format color="#999999"> “检查”已包含“访问”的含义。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700">当你切换到 </format> 离线模式时 </td>
    <td> 在离线模式下 </td>
    <td> <format color="#999999"> 操作“switched”与该短语的含义无关。此外，对用户（“you”）的无必要提及。 </format> </td>
</tr>
<tr>
    <td> Maven <format color="#cc4700"> 必须 </format> 使用 </td>
    <td> Maven 使用 </td>
    <td> <format color="#999999"> 一种技术必须做某事并不相关，只需说明它以这种方式运行即可。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700">那些 </format> 资源 <format color="#cc4700"> 本地可用 </format> </td>
    <td> 本地资源 </td>
    <td>  </td>
</tr>
<tr>
    <td> 报告 <format color="#cc4700"> 关于缺失问题 </format>  </td>
    <td> 报告若缺少某些内容 </td>
    <td>  </td>
</tr>
</table>

<table>
<tr>
<td width="30%"> 已移除 </td>
<td width="70%"> 解释 </td>
</tr>
<tr>
    <td> <format color="#cc4700">离线模式在需要离线工作时很有帮助</format> </td>
    <td> <format color="#999999"> 该短语未说明离线模式在何时有帮助，应予以详细说明或删除。 </format> </td>
</tr>
<tr>
    <td> <format color="#cc4700"> 或当你的网络连接较慢时 </format> </td>
    <td> <format color="#999999"> 仅列出离线模式的一个可能用途，且是显而易见的，可删除以使文本更简洁。 </format> </td>
</tr>
</table>
