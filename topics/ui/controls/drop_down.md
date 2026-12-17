<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 下拉列表

<link-summary>使用下拉列表的界面设计指南。</link-summary>

<tldr>

**实现**：[`ComboBox`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/ComboBox.java)

</tldr>

下拉列表是一个控件，点击时显示一组选择项，并允许选择一个选项。

![主题组合框示例，选项包括：浅色（在浅色模式下选中）、深色（在深色模式下选中）、浅色带浅色标题、高对比度、Darcula，以及获取更多主题的选项](dropdown.png){width=706}

## 何时使用 {id="when-to-use"}

### 单选选项 {id="single-option"}

当需要选择单个选项时使用。

![接口语言组合框，选项包括：英语（已选中）、德语、荷兰语、简体中文，以及获取更多语言的选项](dropdown_when_to_1.png){width="706"}

当允许多选时，请使用 [复选框](checkbox.topic)。

### 选项是对象或状态 {id="options-are-objects-or-states"}

可选项可能是对象或状态。

![输出级别组合框，选项包括：调试（Debug）、信息（Info，已选中）、警告（Warn）、错误（Error）和警告（Warning）](dropdown_when_to_2.png){width=706}

当选项是操作时，使用菜单或一个 [拆分按钮](split_button.md)。

### 超过四个选项 {id="more-than-four-options"}

选项数量超过四个。

![区域组合框，选项包括：非洲、美洲、亚洲（不含中国大陆）、欧洲（已选中）、中东、大洋洲](dropdown_when_to_3.png){width="706"}

当选项数量为四个或更少时，使用 [单选按钮](radio_button.md)。

### 空间有限 {id="space-is-limited"}

屏幕空间有限，因此没有足够的空间容纳 [单选按钮](radio_button.md)。

![布局复杂的 Settings | Appearance 对话框，其中包含 Theme、Zoom 和 Custom font 等多个下拉列表](dropdown_when_to_4.png){width="706"}

### 默认值是最常用的 {id="default-value-is-the-most-used"}

默认值对大多数用户是推荐的。
下拉菜单是隐藏不受欢迎替代项的好方法。

在下面的例子中，使用下拉菜单是因为 <control>Subpixels</control> 是最受欢迎的选择。
使用 [单选按钮](radio_button.md) 会使所有选项处于同等重要性或受欢迎程度。

![抗锯齿下拉菜单，选项：子像素（已选中）、灰度、不抗锯齿](dropdown_when_to_5.png){width=706}

### 组合控件 {id="combined-controls"}

如果一个控件将多种 UI 元素合并为一个设置，即使选项数量为四个或更少，也应使用下拉菜单：

![组合控件，包含复选框“自动检查更新”，以及下拉菜单“早期访问计划”（已选中），后接按钮“现在检查”](dropdown_when_to_6.png){width=706}

## 不适用的情况 {id="when-not-to-use"}

### 四个或更少选项 {id="four-or-less-options"}

如果选项数量不超过四个，使用 [单选按钮](radio_button.md)。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_when_not_to_3_correct.png" alt="“在哪个窗口中打开项目”单选组，选项：“新窗口”、“当前窗口”、“询问”" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_when_not_to_3_incorrect.png" alt="“在哪个窗口中打开项目”下拉菜单，选项：“新窗口”（已选中）、“当前窗口”、“询问”" width="378"/>
    </td>
  </tr>
</table>

### 多选功能 {id="multiple-selection"}

如果支持多选，使用 [复选框](checkbox.topic)。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_when_not_to_1_correct.png" alt="“UI 选项”复选框组，选项：“平滑滚动”（已勾选）、“在菜单项中显示图标”（已勾选）、“在菜单中启用快捷键”" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_when_not_to_1_incorrect.png" alt="“UI 选项”下拉菜单，选项：“平滑滚动”（已勾选）、“在菜单项中显示图标”（已勾选）、“在菜单中启用快捷键”" width="378"/>
    </td>
  </tr>
</table>

对于一个 [单选](drop_down.md#single-option)，使用下拉菜单。

### 操作列表 {id="list-of-actions"}

如果是操作列表，使用菜单或一个 [拆分按钮](split_button.md)。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_when_not_to_2_correct.png" alt="带下拉按钮的“提交”按钮及其选项：“提交并推送”、“提交并静默推送”（聚焦）和“创建补丁”" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_when_not_to_2_incorrect.png" alt="下拉式“提交”按钮，包含选项：“提交”（聚焦）、“提交并推送”、“提交并静默推送”和“创建补丁”" width="378"/>
    </td>
  </tr>
</table>

对于一个 [对象或状态](drop_down.md#options-are-objects-or-states) 的列表，使用下拉菜单。

### 添加值功能 {id="adding-values"}

如果用户可能需要输入当前列表中不存在的值，使用一个 [组合框](combo_box.md)。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_when_not_to_4_correct.png" alt="一个用于选择字体大小并输入自定义值的下拉组合框已打开，显示从 20 到 72 的选项，当前选择为 20" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_when_not_to_4_incorrect.png" alt="一个用于选择字体大小的下拉菜单已打开，显示从 20 到 72 的选项，当前选择为 20" width="378"/>
    </td>
  </tr>
</table>

### 在工具栏上 {id="on-a-toolbar"}

如果工具栏上出现下拉菜单，使用 [工具栏下拉菜单](toolbar_drop_down.md) 代替。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_when_not_to_5_correct.png" alt="主工具栏中的运行/调试组件包含多个图标按钮，以及一个选中了“独立运行”选项的工具栏下拉菜单" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_when_not_to_5_incorrect.png" alt="主工具栏中的运行/调试组件包含多个图标按钮，以及一个选中了“独立运行”选项的下拉菜单" width="378"/>
    </td>
  </tr>
</table>

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

遵循 [输入字段](input_field.md#label) 的规则。

![标签为 'Placement' 的下拉菜单，当前选中项为 'Left'。](dropdown_how_to_1.png){width=706}

### 默认值 {id="default-value"}

默认选择最可能或最安全的值。
在以下示例中，最安全的值是 <control>Ask</control>，用户行为不会产生意外：

![标签为 'Insert imports on paste' 的下拉菜单，选项为 'All'、'Ask' 和 'None'，当前选中项为 'Ask'。](dropdown_how_to_2.png){width=706}

不要将空值作为默认值。
如果下拉菜单中尚未添加任何值，将其替换为一个用于添加值的按钮。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_how_to_3_correct.png" alt="次级按钮 'Add Settings Repository'，点击后打开一个对话框" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_how_to_3_incorrect.png" alt="标签为 'Repository' 的下拉菜单，未选中任何选项" width="378"/>
    </td>
  </tr>
</table>

### 菜单项 {id="menu-items"}

#### 大小写规范 {id="capitalization"}

为每个菜单项使用 [句式大写风格](capitalization.md#sentence)。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_how_to_4_correct.png" alt="标签为 'Default browser' 的下拉菜单，选项为 'System default'、'First listed' 和 'Custom path'，当前选中项为 'System default'" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_how_to_4_incorrect.png" alt="标签为 'Default browser' 的下拉菜单，选项为 'System Default'、'First Listed' 和 'Custom Path'，当前选中项为 'System Default'" width="378"/>
    </td>
  </tr>
</table>

#### 菜单项中不出现重复词汇 {id="no-repeated-words-in-items"}

避免下拉列表项中重复使用词汇。
将重复词汇移至标签或下拉项之后。

<table style="none" border="false">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="dropdown_how_to_5_correct.png" alt="刷新间隔下拉列表提供 10、15 和 30 分钟三个选项，当前选中 10 分钟" width="378"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="dropdown_how_to_5_incorrect.png" alt="标签为 '每刷新' 的下拉菜单，选项为 '10 分钟'、'15 分钟' 和 '30 分钟'。当前选中的选项为 '10 分钟'" width="378"/>
    </td>
  </tr>
</table>

#### 项目排序 {id="sorting-items"}

按以下顺序排序项目：

<table style="none" border="false">
  <tr>
    <td width="378">
      <img src="dropdown_how_to_6_1.png" alt="标签为 '位置' 的下拉菜单，选项为 '左'、'上'、'右' 和 '下'。当前选中的选项为 '上'"/>
    </td>
    <td>
      <p>逻辑顺序，例如空间关系中的顺序。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="dropdown_how_to_6_2.png" alt="全局 SQL 方言下拉列表包含通用 SQL、ClickHouse、DB2、Derby 和 Exasol 等选项，向下滚动可查看更多选项，当前未选择方言"/>
    </td>
    <td>
      <p>若选项等价，按字母或数字顺序排列，以便更易查找项目。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="dropdown_how_to_6_3.png" alt="标签为 '全局编码' 的下拉菜单，选项分为两个组并分组显示：常用选项和其余选项"/>
    </td>
    <td>
      <p>将最常用选项置于最前面。
      若选项超过10个，用一条线分隔最受欢迎的选项。</p>
      <p>剩余项目按字母或数字顺序排序。</p>
    </td>
  </tr>
</table>

#### 分组 {id="grouping"}

使用分隔符将相关项目分组。
如可行，添加分组标题。

<table style="none" border="false">
    <tr>
        <td width="50%">
            <format style="bold">使用分隔线</format>
            <img src="dropdown_how_to_7_1.png" alt="标签为 '版本' 的下拉菜单，选项范围从 1.5 到 1.9，且包含一个元选项 '与语言版本相同'" width="372"/>
        </td>
        <td width="50%">
            <format style="bold">使用分隔线和分组标题</format>
            <img src="dropdown_how_to_7_2.png" alt="标签为 '方案' 的下拉菜单，选项分为两个组，各组有组标题，并由分隔线分隔" width="372"/>
        </td>
    </tr>
</table>

#### 与下拉菜单相关的操作 {id="actions-related-to-a-drop-down"}

如果存在与下拉菜单相关的操作，请将其放置在右侧齿轮图标下：

![标签为 '颜色方案' 的下拉菜单，后跟一个与下拉菜单相关的设置图标按钮](dropdown_how_to_8.png){width=706}


#### 元选项 {id="meta-options"}

<note>元选项是一种特殊选择，用于控制选择行为，而非指定具体值。</note>

使用尖括号包裹元选项，并在重要或流行选项时将其置于列表开头。
在其他情况下，将其置于列表末尾。

![Run tests with 下拉列表包含平台测试运行器、Gradle 测试运行器和每次测试时选择三个选项，当前选中最后一项](dropdown_how_to_9.png){width=706}

不要为数值或字符串值赋予特殊含义，请改用元选项。
不清楚是使用 0 还是空字符串来禁用某个选项。

<table style="none" border="false">
    <tr>
        <td width="50%">
            <format color="Green" style="bold">正确</format>
            <img src="dropdown_how_to_10_correct.png" alt="标签为 '版本' 的下拉菜单，选项范围从 1.5 到 1.9，且包含一个元选项 '与语言版本相同'" width="372"/>
        </td>
        <td width="50%">
            <format color="Red" style="bold">错误</format>
            <img src="dropdown_how_to_10_incorrect.png" alt="标签为 '版本' 的下拉菜单，选项范围从 1.5 到 1.9，且包含一个选项 '0'" width="372"/>
        </td>
    </tr>
</table>

#### 在简单布局中使用“None” {id="none-in-simple-layouts"}

如果不会使布局更复杂，可将 <control>&lt;None&gt;</control> 选项替换为复选框。

<table style="none" border="false">
    <tr>
        <td width="50%">
            <format color="Green" style="bold">正确</format>
            <img src="dropdown_how_to_11_correct.png" alt="Show close button at 复选框后有 Right 和 Left 两个单选按钮" width="372"/>
        </td>
        <td width="50%">
            <format color="Red" style="bold">错误</format>
            <img src="dropdown_how_to_11_incorrect.png" alt="关闭按钮位置下拉列表提供左侧、右侧和不显示三个选项，当前选中不显示" width="372"/>
        </td>
    </tr>
</table>

#### 使用图标和字体格式化 {id="use-icons-and-font-formatting"}

<table style="none" border="false">
  <tr>
    <td width="378">
      <img src="dropdown_how_to_12_1.png" alt="Run on 下拉列表中各选项的图标与选项含义相符"/>
    </td>
    <td>
      <p>如果值是广为人知的，为其添加图标。</p>
    </td>
  </tr>
  <tr>
    <td width="378">
      <img src="dropdown_how_to_12_2.png" alt="下拉菜单“字体”，包含以不同字体显示的多个选项"/>
    </td>
    <td>
      <p>为字体列表使用字体格式化。
      这将帮助用户做出选择。</p>
    </td>
  </tr>
</table>

#### 默认值和更改后的值 {id="default-and-changed-values"}

<table style="none" border="false">
  <tr>
    <td width="378">
      <img src="dropdown_how_to_13_2.png" alt="下拉菜单“编辑器颜色方案”，包含多个选项。选项“浅色（主题默认）”中，“浅色”为蓝色，“主题默认”为灰色"/>
    </td>
    <td>
        <ul>
            <li>使用 <format color="#3574F0"> 蓝色 </format> 字体显示从默认值更改后的值。</li>
            <li>使用 <format color="#787878"> 次级文本 </format> 标记选项为默认值。</li>
        </ul>
    </td>
  </tr>
</table>

#### 不支持子菜单 {id="submenus-are-not-supported"}

下拉列表不支持子菜单。
请使用树形视图代替。

![下拉菜单“键盘映射”，以树形视图显示多个选项，其中显示选项间的依赖关系](dropdown_how_to_14.png){width=706}

## 内置行为 {id="built-in-behaviour"}

#### 打开菜单 {id="opening-the-menu"}

点击下拉按钮任意位置或在下拉菜单聚焦时按 <shortcut>Down</shortcut> 键，将打开下拉菜单。

菜单默认向下打开。
如果空间不足，菜单将向上打开。

#### 选中值 {id="selected-value"}

菜单打开时，默认选项（菜单关闭时显示的选项）将被选中。

#### 移动选择项 {id="moving-the-selection"}

当项目被悬停时，通过按 <shortcut>Up</shortcut> 和 <shortcut>Down</shortcut> 键可移动菜单中的选择。
悬停在项目上时，选择也会移动，但不会更新值。

#### 关闭菜单 {id="closing-the-menu"}

菜单在用户选择一项、点击菜单外部、按下 <shortcut>Esc</shortcut> 键或切换到其他应用程序之前将持续保持打开状态。

#### 单击激活 {id="single-click-activation"}

下拉菜单应通过单次鼠标点击即可触发：
1. 点击以打开下拉菜单。
2. 鼠标悬停在项目上以选择它。
3. 松开鼠标按钮以确认选择并关闭下拉菜单。

## 布局方式 {id="how-to-layout"}

遵循 [标记输入控件](layout.md#labeled-input-controls) 指南。
