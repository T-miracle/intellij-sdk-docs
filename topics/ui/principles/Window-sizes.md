<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 窗口尺寸

<link-summary>创建对话框或弹出窗口时选择正确尺寸的指导原则</link-summary>

请遵循以下指导原则，在为基于 IntelliJ 的产品创建对话框或弹出窗口时选择合适的尺寸。

对于简单情况，请使用 [默认尺寸](Window-sizes.md#default-sizes)。
当其表现不佳时，请设置 [组件的最小尺寸](Window-sizes.md#minimum-sizes-for-components)。

## 默认尺寸 {id="default-sizes"}

### 对话框 {id="dialog"}

为对话框推荐四种窗口尺寸：**small**、**medium**、**large** 和 **extra large**。
根据所需内容量选择尺寸，以确保重要信息始终可见。

![对话框推荐窗口尺寸的预览：超小、小、中等和大](dialog_popup_sizes.png){width="706"}

<note>用户不应能够将对话框缩小到默认尺寸以下。</note>

#### 小型 {id="small"}

尺寸：350×250 px。

适用于：多个组件垂直堆叠的情况。

![包含两个输入字段、两个复选框以及对话框底部操作按钮的重命名对话框。组件垂直堆叠在单列中](dialog_popup_sizes_extra_small.png){width="706"}

#### 中型 {id="medium"}

尺寸：500×350 px

最适合：
* 多个带有短标签的组件，分为两列。
* 全宽表格，包含两到三列。
* 全宽代码片段或包含长文本的输入字段。

例如，<control>Evaluate Expressions</control> 对话框包含一个长文本输入字段和一个垂直堆叠的代码树：

![包含长文本输入字段和代码树的表达式求值对话框，两者垂直堆叠](dialog_popup_sizes_small.png){width="706"}

#### 大型 {id="large"}

尺寸：750×525 px

最适合：
* 全宽表格，包含四列或更多列。
* 主-详情布局。
* 两列布局，其中任意一列包含代码片段或长文本输入字段。
* 两行中各包含一个代码片段或长文本输入字段。
* 两列布局，其中任意一列包含图像或视频。
  在这种情况下，图像或视频占据最大空间。

例如，<control>Run/Debug Configuration</control> 对话框采用主从布局，左侧为树形结构，右侧为包含长文本的控件列表：

![运行/调试配置对话框，采用两列布局。左侧为导航区域，右侧为设置列表](dialog_popup_sizes_medium.png){width="706"}

#### 超大 {id="extra-large"}

尺寸：1000×700 px

最适合：
* 采用双列布局，两列中均包含代码片段或长文本输入字段。
* 无论内容如何，均采用三列或更多列的布局。

例如，具有三个或更多列且分布在多个页面上的 <control>Settings</control> 对话框：

![设置对话框，在多个页面中包含三列或更多列](dialog_popup_sizes_large.png){width="706"}

#### 最大宽度和高度 {id="maximum-width-and-height_dialog"}

将对话框的最大尺寸设置为与屏幕大小一致，以防止其超出屏幕边界。

### 弹出窗口 {id="popup"}

<note>用户不应能够将弹出窗口缩小到默认尺寸以下。</note>

#### 操作弹出窗口 {id="action-popups"}

如果弹出窗口包含垂直排列的操作或选项列表，应将最小宽度设置为 200 px。

默认宽度和高度会根据内部内容自适应调整，如果内容超出最小宽度。

![插入弹出窗口，宽度为 200 px](dialog_popup_sizes_popup_xxs.png){width="706"}

#### 内容丰富的弹出窗口 {id="content-rich-popups"}

如果弹出窗口包含多个部分且文本较长，将默认宽度设置为 **medium**（500 px）或 **large**（750 px）。
当默认宽度不适用时，设置 [组件的最小尺寸](Window-sizes.md#minimum-sizes-for-components)。

高度会根据内容自适应调整。
如果弹出窗口内容可滚动，分别设置默认高度为 **medium**（350 px）或 **large**（525 px），并使用一个 [滚动条](scrollbar.md)。

<table style="none" border="false">
   <tr>
      <td width="100%">
         <p><control>Medium</control></p>
         <img src="dialog_popup_sizes_popup_adaptive_height.png" alt="文档弹出窗口，宽度为 500 px" width="706"/>
      </td>
   </tr>
   <tr>
      <td width="100%">
         <p><control>Large</control></p>
         <img src="dialog_popup_sizes_popup_m.png" alt="全局搜索弹出窗口，宽度为 750 px" width="706"/>
      </td>
   </tr>
</table>

#### 最大宽度和高度 {id="maximum-width-and-height"}

将最大宽度和高度设置为屏幕大小的 80%。
如果弹出窗口内容超出设定尺寸，使用一个 [滚动条](scrollbar.md)。

### 工具窗口 {id="tool-windows"}

#### 垂直工具窗口 {id="vertical-tool-window"}

* 默认宽度：应用宽度的 20%。
* 最小尺寸：200×500&nbsp;px。

#### 水平工具窗口 {id="horizontal-tool-window"}

* 默认高度：应用高度的 20%。
* 最小尺寸：500×200&nbsp;px。


例如，垂直的 <control>Project</control> 工具窗口和水平的 <control>Build</control> 工具窗口，在 <control>Window</control> 模式下的最小尺寸：

![垂直项目窗口和水平构建工具窗口，在窗口模式下使用默认尺寸](dialog_popup_sizes_tool_window.png){width="706"}


## 组件的最小尺寸 {id="minimum-sizes-for-components"}

当窗口的默认尺寸过大或过小，或者窗口具有复杂布局时，应在窗口内部内容中添加最小尺寸。
这样可以确保内容正确显示，并减少因调整窗口大小可能引发的问题。

### 如何正确设置尺寸 {id="how-to-set-the-size-correctly"}

1. 选择用于显示内容的 [控制](Window-sizes.md#how-the-content-is-displayed)。
2. 选择所使用的 [内容类型](Window-sizes.md#types-of-content)。
3. 最小尺寸是前两步中定义的两个尺寸中的最大值。

#### 内容的显示方式 {id="how-the-content-is-displayed"}

<table style="none" border="false">
   <tr>
      <td width="50%">
         <img src="dialog_popup_sizes_table_cell.png" alt="包含三个单元格的表格示例"/>
      </td>
      <td>
         <p><format style="bold">表格单元格</format></p>
         <p>宽度：min&nbsp;65&nbsp;px</p>
         <p>整个表格的高度：min&nbsp;120&nbsp;px</p>
         <p>遵循 <a href="table.md" anchor="sizes"> 表格尺寸的指南</a></p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_tree.png" alt="树形结构示例"/>
      </td>
      <td>
         <p><format style="bold">树形结构</format></p>
          <p>宽度：min 250&nbsp;px</p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_text_area.png" alt="文本区域示例"/>
      </td>
      <td>
          <p><format style="bold">文本区域</format></p>
          <p>宽度：最小 &nbsp;270&nbsp;px，最大 &nbsp;600&nbsp;px</p>
          <p>高度：最小 &nbsp;55&nbsp;px</p>
          <p>遵循 <a href="text_area.md" anchor="size-and-placement"> 文本区域尺寸指南</a></p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_diagram.png" alt="图表示例"/>
      </td>
      <td>
          <p><format style="bold">图表</format></p>
          <p>带有水平和垂直内边距的容器，内边距为 100&nbsp;px</p>
      </td>
   </tr>
</table>

<note>在其他情况下，选择组件中最常见的值作为宽度，并遵循 <control>sizes and placement</control> 指南中的 <a href="Components.topic"> 每个控件 </a> 的规范。</note>

#### 内容类型 {id="types-of-content"}

<table style="none" border="false">
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_class_test_file.png" alt="类、测试用例和文件名的示例"/>
      </td>
      <td>
          <p><format style="bold">类名/测试名/文件名</format></p>
          <p>宽度：最小 &nbsp;250&nbsp;px</p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_url_path_fqn.png" alt="URL、路径和类的全限定名（FQN）的示例"/>
      </td>
      <td>
          <p><format style="bold">类的 URL/路径/FQN</format></p>
          <p>宽度：最小 &nbsp;350&nbsp;px</p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_class_test_file_url_path_fqn.png" alt="类、测试用例或文件名与 URL、路径或类的 FQN 组合的示例"/>
      </td>
      <td>
          <p><format style="bold">类名/测试名/文件名 + 类的 URL/路径/FQN</format></p>
          <p>宽度：最小 &nbsp;400&nbsp;px</p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_code_snippet.png" alt="代码片段示例"/>
      </td>
      <td>
          <p><format style="bold">代码片段或编辑器</format></p>
          <p>宽度：最小 &nbsp;400&nbsp;px</p>
          <p>高度（多行时）：最小 &nbsp;120&nbsp;px</p>
      </td>
   </tr>
   <tr>
      <td width="50%">
          <img src="dialog_popup_sizes_standalone_text.png" alt="段落示例"/>
      </td>
      <td>
          <p><format style="bold">段落或长文本</format></p>
          <p>宽度：最小 &nbsp;300&nbsp; 像素</p>
          <p>高度（多行时）：最小 &nbsp;120&nbsp;px</p>
      </td>
   </tr>
 </table>

#### 示例 1 {id="example-1"}

<control>Rename Inheritors</control> 对话框包含一个带有全限定名称（FQNs）的表格。
为表格列设置最小宽度 350&nbsp; 像素。
这将使对话框宽度大于默认 <control>Medium</control> 大小（500&nbsp; 像素），但会显示更多 FQNs。

<table style="none" border="false">
    <tr>
         <td width="706">
            <format color="369650" style="bold">正确</format>
            <img src="dialog_popup_sizes_example_1_correct.png" alt="重命名继承者对话框为每个表格列设置了最小宽度"/>
         </td>
    </tr>
    <tr>
         <td width="706">
            <format color="DarkOrange" style="bold">可接受</format>
            <img src="dialog_popup_sizes_example_1_acceptable.png" alt="重命名继承者对话框默认大小为中等"/>
         </td>
    </tr>
</table>

#### 示例 2 {id="example-2"}

<control>Settings</control> 对话框具有默认 <control>extra large</control> 大小 1000&nbsp; 像素。
在 <control>Code Style | Java</control> 中将代码编辑器的最小宽度设置为 400&nbsp; 像素。
这将使对话框更宽，同时显示更多代码。

<table style="none" border="false">
    <tr>
         <td width="706">
            <format color="369650" style="bold">正确</format>
            <img src="dialog_popup_sizes_example_2_correct.png" alt="Java 代码风格设置中的代码片段宽度为 400 px，导致对话框更宽"/>
         </td>
    </tr>
    <tr>
         <td width="706">
            <format color="DarkOrange" style="bold">可接受</format>
            <img src="dialog_popup_sizes_example_2_acceptable.png" alt="设置对话框宽度为 1000 px"/>
         </td>
    </tr>
</table>

#### 示例 3 {id="example-3"}

不是为 <control>Diagram</control> 弹出窗口设置默认大小，而是为其内部添加 100&nbsp; 像素的水平和垂直内边距，并使其宽度和高度自适应内容。
这将使小图更明显，并让任意尺寸的图示弹出窗口更易阅读。

<table style="none" border="false">
    <tr>
        <td width="706">
            <format color="369650" style="bold">正确</format>
            <img src="dialog_popup_sizes_example_3_correct.png" alt="图表弹出窗口内容与边框之间有 100 px 的内边距"/>
        </td>
    </tr>
    <tr>
        <td width="706">
            <format color="DarkOrange" style="bold">可接受</format>
            <img src="dialog_popup_sizes_example_3_acceptable.png" alt="图表弹出窗口默认设置为小尺寸"/>
        </td>
    </tr>
</table>

## 空状态 {id="empty-state"}

一些组件，例如 <control>tables</control>，在没有内容时可能具有 [空状态](empty_state.md)。
在这种情况下，组件在空状态和填充状态下的最小尺寸由其填充状态定义。

例如，<control>Custom Plugin Repository</control> 对话框的大小由包含 URL 的表格的最小尺寸（至少宽 350&nbsp;px）定义，而不是由更小的空状态尺寸决定：

<table style="none" border="false">
    <tr>
        <td width="706">
            <format color="369650" style="bold">正确</format>
            <img src="dialog_popup_sizes_empty_state_correct.png" alt="自定义插件仓库对话框中的表格在空状态和填充状态下的尺寸相同"/>
        </td>
    </tr>
    <tr>
        <td width="706">
            <format color="E55765" style="bold">错误</format>
            <img src="dialog_popup_sizes_empty_state_incorrect.png" alt="自定义插件仓库对话框中的表格在空状态和填充状态下的尺寸不同"/>
        </td>
    </tr>
</table>
