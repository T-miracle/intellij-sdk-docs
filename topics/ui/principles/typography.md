<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 字体规范

<link-summary>关于在不同场景中使用合适字体的用户界面指南。</link-summary>

<tldr>

**实现**：[`JBFont`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/JBFont.java)

</tldr>

## UI 字体 {id="ui-font"}

[Inter](https://github.com/rsms/inter) 默认用于 IDE 用户界面。
默认字体大小在所有支持的操作系统中均为 13。

<!--<table style="header-column">
  <tr>
    <td>  macOS  </td>
    <td> SF Pro Text  </td>
    <td> 13 </td>
  </tr>
  <tr>
    <td> Window </td>
    <td> Segoe UI </td>
    <td> 12 </td>
  </tr>
  <tr>
    <td> Linux </td>
    <td> Ubuntu </td>
    <td> 15 </td>
  </tr>
</table>-->

用户可以在 <control>Settings | Appearance</control> 中更改默认字体。
如果默认字体大小发生改变，UI 中其他字体大小也会相应缩放。

尽量使用下表中提供的内置文本样式。

> 字体样式的实现示例：[`LabelSizeDemoAction`](%gh-ic%/plugins/devkit/devkit-core/src/internal/ui/LabelSizeDemoAction.kt)
>
{style="note"}

<table>

  <tr>
  <td width="20%"> 字体 </td>
  <td width="27%"> 字体大小 </td>
  <td width="53%"> 使用示例 </td></tr>

  <tr>
    <td> H1 <p><code>JBFont.h1().asBold()</code></p></td>
    <td> 默认 +5 </td>
    <td>
        主页标题。
        示例：插件名称
    </td>
  </tr>

  <tr>
    <td> H2 <p><code>JBFont.h2().asBold()</code></p></td>
    <td> 默认 +3 </td>
    <td>
        小页面标题。
        示例：插件描述中的标题
    </td>
  </tr>

  <tr>
    <td> 默认 <p><code>JBFont.regular()</code></p></td>
    <td> 默认值 </td>
    <td>
        主 UI 字体。
        示例：标签、输入框、链接、树形结构、表格及其他控件
    </td>
  </tr>

  <tr>
    <td> 默认粗体 <p> <code>JBFont.regular().asBold()</code></p> </td>
    <td> 默认值 </td>
    <td>
        <p>对话框、弹出窗口、通知、工具窗口、"知道了" 提示框中的标题</p>
    </td>
  </tr>

  <tr>
    <td> 段落 </td>
    <td>
         <p>默认值</p>
         <p>行高默认值 +3</p>
    </td>
    <td>
        多行描述文本
    </td>
  </tr>

  <tr>
    <td>中等 <p><code>JBFont.medium()</code></p></td>
    <td>默认值 –1</td>
    <td>
        帮助文本
    </td>
  </tr>

  <tr>
    <td> 中等粗体 <p><code>JBFont.medium().asBold()</code></p> </td>
    <td>默认值 –1</td>
    <td>
        弹出窗口中的组标题
    </td>
  </tr>
</table>

如果内置尺寸都不适用且需要自定义尺寸，请将其定义为默认尺寸 ± 常量值。
请**不要**硬编码字体大小。

### 用户界面中的示例 {id="examples-in-ui"}

运行弹出窗口：

![](typography_example_1.png){width=706}

插件页面：

![](typography_example_2.png){width=706}

## 编辑器字体 {id="editor-font"}

[JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) 默认用于编辑器的字体。

<table>
<tr><td width="20%"> 名称 </td>
<td width="20%"> 字体大小 </td>
<td> 用法 </td>  </tr>
  <tr>
    <td> 默认值 </td>
    <td> 默认值 </td>
    <td> 编辑器中的代码、代码片段、补全弹出窗口和文档弹出窗口 </td>
  </tr>
  <tr>
    <td> 小型 </td>
    <td> 默认值 –1 </td>
    <td> 编辑器中的行号</td>
  </tr>
</table>

用户可以在 <control>Editor | Color scheme | Color Scheme Font</control> 中更改编辑器字体。
如果更改了默认字体大小，编辑器中其他字体大小也会相应缩放。

### 编辑器中的示例 {id="examples-in-editor"}

侧边栏的行号和编辑器中的代码：

![](typography_example_4.png){width=706}

文档弹出窗口中的编辑器字体和段落 UI 字体：

![](typography_example_5.png){width=706}

<!--## Colors

The IDE text colors are in the table below. The editor text colors are managed by the editor color theme.

<table>
<tr><td> Name </td>
<td> Light </td>
<td> Dark </td>
<td> Usage </td>
<td> Color key </td>
</tr>
  <tr>
    <td> Default </td>
    <td> 000 </td>
    <td> <format color="#BBBBBB">BBB</format> </td>
    <td>
        Labels, inputs, trees, etc.
    </td>
    <td>
        <code>.foreground</code> keys for various UI controls.
        <p>Examples:</p>
        <ul>
        <li><code>Label.foreground</code></li>
        <li><code>Button.foreground</code></li>
        <li><code>ComboBox.foreground</code></li>
        <li><code>MenuItem.foreground</code></li>
        </ul>
    </td>
  </tr>

  <tr>
    <td> Info panel </td>
    <td> <format color="#808080">808080</format> </td>
    <td> <format color="#8C8C8C">8C8C8C</format> </td>
    <td>
        Inline help, shortcuts
    </td>
    <td>
        <code>Label.infoForeground</code>
    </td>
  </tr>

  <tr>
    <td> Info input </td>
    <td> <format color="#999999">999999</format> </td>
    <td> <format color="#787878">787878</format> </td>
    <td>
        Additional info in lists (paths, counters), placeholder
    </td>
    <td>
        <code>Component.infoForeground</code>
    </td>
  </tr>

  <tr>
    <td> Disabled </td>
    <td> <format color="#8C8C8C">8C8C8C</format> </td>
    <td> <format color="#777777">777777</format> </td>
    <td>
        Disabled labels, disabled links
    </td>
    <td>
        <code>.disabledForeground</code> and <code>.disabledText</code> keys for various UI controls.
        <p>Examples:</p>
        <ul>
            <li><code>Label.disabledForeground</code></li>
            <li><code>ComboBox.disabledForeground</code></li>
            <li><code>MenuItem.disabledForeground</code></li>
            <li><code>CheckBox.disabledText</code></li>
            <li><code>Button.disabledText</code></li>
        </ul>
</td>
  </tr>

  <tr>
    <td> Selected </td>
    <td> FFF on <format color="#62A7DB">BACKGROUND</format> </td>
    <td> FFF on <format color="#62A7DB">BACKGROUND</format> </td>
    <td>
        Selected text
    </td>
    <td>
        <code>.selectionForeground</code> keys for various UI controls.
        <p>Examples:</p>
        <ul>
            <li><code>MenuItem.selectionForeground</code></li>
            <li><code>Table.selectionForeground</code></li>
        </ul>
    </td>
  </tr>

  <tr>
    <td> Link </td>
    <td> <format color="#2470B3">2470B3</format> </td>
    <td> <format color="#589DF6">589DF6</format> </td>
    <td>
        Links
    </td>
    <td>
        Use the component <code>LinkLabel</code>
        <p>Color keys:</p>
        <ul>
            <li><code>Link.activeForeground</code></li>
            <li><code>Link.hoverForeground</code></li>
            <li><code>Link.pressedForeground</code></li>
            <li><code>Link.visitedForeground</code></li>
        </ul>
    </td>
  </tr>

  <tr>
    <td> Error </td>
    <td> <format color="#C7222D">C7222D</format> </td>
    <td> <format color="#FF5261">FF5261</format> </td>
    <td>
        Inline errors text
    </td>
    <td>
        <code>Label.errorForeground</code>
    </td>
  </tr>
</table>-->
