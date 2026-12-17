<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 单选按钮

<link-summary>使用单选按钮的 UI 设计指南。</link-summary>

<tldr>

**实现**：[`JBRadioButton`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBRadioButton.java)

</tldr>

![](01_Radio Button.png){width=706}

## 何时使用 {id="when-to-use"}

使用单选按钮组从 2 到 4 个互斥选项中选择一个选项。

## 不适用的情况 {id="when-not-to-use"}

### 可以选择多个选项 {id="several-options-can-be-selected"}
当多个选项可以被选择时，请使用一组 [复选框](checkbox.topic)。

### 是或否选项 {id="yes-or-no-options"}
对于仅有两个对立的“是/否”选项，应使用复选框。

<table style="none" border="false">
  <tr>
    <td>
      <format color="Green" style="bold">修正 </format><img src="02_When_to_use_correct.png" width="378" alt="使用复选框替代单选按钮的正确示例"/>
    </td>
    <td>
      <format color="Red" style="bold">错误 </format><img src="02_When_to_use_incorrect.png" width="378" alt="使用单选按钮替代复选框的错误示例"/>
    </td>
  </tr>
</table>

### 2-5 个带有简短标签的选项 {id="2-5-options-with-short-labels"}
如果选项标签较短，请使用分段按钮。

![](03_When_to_use_Segmented_button.png){width=706}


### 何时使用下拉菜单代替 {id="when-to-use-a-drop-down-instead"}
考虑使用 [下拉列表](drop_down.md) 的情况是：
* 选项数量超过 5 个：
<table style="none" border="false">
  <tr>
    <td>
      <format color="Green" style="bold">修正 </format><img src="04_When_to_use_correct.png" width="378" alt="使用下拉列表替代单选按钮的正确示例"/>
    </td>
    <td>
      <format color="Red" style="bold">错误 </format><img src="04_When_to_use_incorrect.png" width="378" alt="使用单选按钮处理5个或以上选项的错误示例"/>
    </td>
  </tr>
  </table>

* 选项标签较长。
* 屏幕空间有限。
* 某些选项的使用频率低于屏幕上的其他选项。
* 同一组 UI 组件中存在其他下拉列表。
  单选按钮组比下拉列表更醒目，因此看起来像是一个更重要的设置。
* 该设置将多个 UI 组件合并为一个控件：

![](05_When_to_use_Segmented_button.png){width=706}

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

<table style="none" border="false" column-width="fixed">
    <tr>
      <td><img src="06_How_to_use.png" alt="标签示例" width="378"/></td>
      <td><p>每个单选按钮旁边都配有标签。</p></td>
    </tr>
    <tr>
      <td><img src="07_How_to_use.png" alt="跨两行的标签示例。" width="378"/></td>
      <td><p>如果标签较长，将其拆分为两行。避免标签超过两行。请参阅下方关于编写简洁标签的建议。</p></td>
    </tr>
</table>

<chapter title="实现" collapsible="true">
  <tabs group="languages">
  <tab title="Kotlin UI DSL" group-key="kotlin">

  ```kotlin
  radioButton(
      "<html>Show options before adding<br>to version control</html>")
  ```

  </tab>
  <tab title="Java" group-key="java">

  ```java
  new JRadioButton(
      "<html>Show options before adding<br>to version control</html>");
  ```

  </tab>
  </tabs>
</chapter>

### 编写指南 {id="writing-guidelines"}

* 使用句子式大写格式。
* 不使用句末标点。
* 使用动词的祈使形式。
* 标签中不要使用否定词，因为这会增加理解难度。
* 标签应简洁且易于理解 —— 请参阅 [编写简短且清晰的文本](writing_short.md)。


<table style="none" border="false">
  <tr>
    <td>
      <format color="Green" style="bold">修正 </format><img src="08_How_to_use_correct.png" width="378" alt="使用下拉列表替代单选按钮的正确示例"/>
    </td>
    <td>
      <format color="Red" style="bold">错误 </format><img src="08_How_to_use_incorrect.png" width="378" alt="使用单选按钮处理5个或以上选项的错误示例"/>
    </td>
  </tr>
  </table>


### 标签组 {id="group-label"}

<table style="none" border="false" column-width="fixed">
    <tr>
      <td><img src="10_How_to_use.png" alt="标签示例" width="378"/></td>
      <td><p>始终在单选按钮组前使用一个组标签来说明选项的含义。组标签末尾使用冒号。</p></td>
    </tr>
    <tr>
      <td><img src="09_How_to_use.png" alt="跨两行的标签示例。" width="378"/></td>
      <td><p>如果单选按钮组需要开启或关闭，可使用复选框或其他单选按钮作为组标签。</p></td>
    </tr>
</table>



## 尺寸和位置 {id="sizes-and-placement"}

遵循 [复选框和单选按钮](layout.md#checkboxes-and-radio-buttons) 的布局规范

