<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 图标

<link-summary>设计和创建图标的原则。</link-summary>

遵循这些原则来创建新图标或重新设计现有图标，用于基于 IntelliJ 的产品。

> 查看所有图标，请参阅 [图标列表](https://intellij-icons.jetbrains.design)。
> 使用 [IntelliJ Icons Figma 插件](UI_kit.md)
> 以快速在 UI 原型中查找和使用图标。
>
{style="note"}

## 样式 {id="style"}

一种常见风格将多个图标统一为一组，并使其具有可识别性。

使用具有直角和直边的扁平几何图标风格。
扁平图标即使在小尺寸下也保持可读性。

使用简单的扁平形状，而不是复杂的 3D 形状：

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](style_pin_3d.png){width="190"}                  | ![](style_pin_flat.png){width="190"}                |

使用直线和直角，而不是曲线。
建议尽可能使用 45° 和 90° 角度，或 30° 和 60° 角度：

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](style_folder_round.png){width="144"}            | ![](style_folder_straigt.png){width="144"}          |

图标应尽可能简单，同时不失去其含义。
清晰简洁的图标确保可读性，并减少视觉杂乱。

<table>
<tr>
    <td> <format color="Red" style="bold">错误</format> </td>
    <td> <format color="Green" style="bold">正确</format> </td>
</tr>
<tr>
    <td> <img src="style_soft_wrap_detailed.png" width="160"/> </td>
    <td> <img src="style_soft_wrap_simple.png" width="160"/> </td>
</tr>
<tr>
    <td colspan="2"><em>将图标简化为最简形式，同时不丢失其含义。</em></td>
</tr>
</table>

## 网格与尺寸 {id="grid-and-size"}

基本上，图标会适配到一个正方形画布中。
在四周保留透明边距。
对于默认的 16px 图标，透明边框为 1px，因此图标可见部分应位于 14px × 14px 区域内。

![](grid.png){width=251 style=block}
*14px × 14px 是 16px 图标可见部分应适配的区域。*

内容仅在添加了 [修饰符](#modifier) 或需要额外视觉重量时，才可超出边框。

其他图标尺寸可参见下表：

<table>

<tr>
<td width="50%"> 图标类型 </td>
<td width="25%"> 图标尺寸 </td>
<td width="25%"> 透明边框 </td></tr>
<tr>
    <td> 间隙、状态栏 </td>
    <td> 12px × 12px </td>
    <td> — </td>
</tr>
<tr>
    <td> 工具窗口 </td>
    <td> 13px × 13px </td>
    <td> — </td>
</tr>
<tr>
    <td> <b>默认：</b> 工具栏图标、项目树等。 </td>
    <td> 16px x 16px </td>
    <td> 1px，除修饰符外 </td>
</tr>
<tr>
    <td> 对话框 </td>
    <td> 32px x 32px </td>
    <td> 2px </td>
</tr>
<tr>
    <td> 应用图标 </td>
    <td>
         <p>32px x 32px</p>
         <p>64px x 64px</p>
         <p>128px x 128px</p>
         <p>256px x 256px</p>
         <p>512px x 512px</p>
    </td>
    <td> — </td>
</tr>
</table>

## 基本形状 {id="basic-shapes"}

使用基本形状构建图标，例如正方形、圆形和矩形。
使用网格和基本形状可确保视觉比例和布局的一致性。

<table style="none">
    <tr>
        <td width="50%"><img src="shape_square.png" alt="" width="192" /> <emphasis>正方形 12px x 12px</emphasis></td>
        <td width="50%"><img src="shape_circle.png" alt="" width="195" /> <emphasis>圆形 14px</emphasis></td>
    </tr>
    <tr>
        <td><img src="shape_rect_horizontal.png" alt="" width="192" /> <emphasis>水平矩形 10px x 14px</emphasis></td>
        <td><img src="shape_rect_vertical.png" alt="" width="192" /> <emphasis>垂直矩形 14px × 10px</emphasis></td>
    </tr>
</table>

确保图标具有相同的视觉重量。
图标填充越多，所需空间越少。
遵循此规则，圆形、菱形、三角形及其他非方形形状应具有更大的高度和宽度，以与方形图形在视觉上保持平衡。

![](shapes_weight_1.png){width=542 style=block}
*将圆形直径比方形图标高度大 2px，以补偿视觉重量。*

详细程度更高的图标应占据更多空间。

![](shapes_weight_2.png){width=542 style=block}
*眼睛图标细节较少，所占空间也比更复杂的剪刀图标小。*

图标的视觉重量通常比基本形状的尺寸优先。
关于视觉重量补偿的更多示例，请参阅 [用户界面中的光学效果](https://medium.muz.li/optical-effects-9fca82b4cd9a)。

## 线条 {id="stroke"}

使用 2px 的线条作为主要绘制线。
一致的线宽使图标整体协调。

<table style="none">
<tr>
    <td width="50%"> <img src="stroke_download.png" width="215"/></td>
    <td width="50%"> <img src="stroke_calc.png" width="233"/></td>
</tr>
<tr>
    <td><em>使用一致的笔画宽度。</em></td>
    <td><em>更细的笔画可用于微调图标可读性，并进行光学校正。</em></td>
</tr>
</table>

沿 X 和 Y 轴对齐像素，并四舍五入到最接近的整数像素，若无法对齐整数像素，则四舍五入到最接近的 0.5px。
图标偏离像素网格对齐时，在栅格化后会变得模糊。

> 为检查图标栅格化后的效果，请在 Sketch 中使用 <ui-path>View | Canvas | Show Pixels on Zoom</ui-path> 选项 <shortcut>Ctrl+P</shortcut>，
> 在 Illustrator 中使用 <ui-path>View | Pixel Preview</ui-path> <shortcut>Alt+Ctrl+Y</shortcut>。
>
{style="note"}

<table>
<tr>
    <td width="50%"><format color="Red" style="bold">错误</format></td>
    <td width="50%"><format color="Green" style="bold">正确</format></td>
</tr>
<tr>
    <td><img src="stroke_pixels_incorrect.png" width="192"/>
         <em> 如果图标位置偏离像素网格，<br /> 在栅格化时会变得模糊。</em> </td>
    <td><img src="stroke_pixels_correct.png" width="192"/>
         <em> 尽可能将笔画对齐到整数像素位置。</em> </td>
</tr>
</table>

对于斜线，使用 30°、45° 和 60° 角度，因为这些角度的斜线看起来比其他角度更锐利。

圆形、小细节和某些字母无法对齐到像素网格。
请确保显著像素具有足够的饱和度。

减少锚点数量，因为锚点会增加图像大小并延长处理时间。

<table>
<tr>
    <td width="50%"><format color="Red" style="bold">错误</format></td>
    <td width="50%"><format color="Green" style="bold">正确</format></td>
</tr>
<tr>
    <td><img src="stroke_anchors_incorrect.png" width="192"/>
         <em> 无用的锚点被添加。</em> </td>
    <td><img src="stroke_anchors_correct.png" width="192"/>
         <em> 使用最少数量的锚点。</em> </td>
</tr>
</table>

## 修饰符 {id="modifier"}

修饰符是叠加在基础图标上的一个小形状。

修饰符的默认位置是右下角。
如果基础图形在右下角放置修饰符时识别效果不佳，或需要多个修饰符，则可将修饰符放置在其他角落。

  <table style="none">
  <tr>
      <td width="50%"> <img src="modifier_search.png" width="192"/>
           <em> 如果基础图形在右角放置修饰符时识别效果不佳 <br/>，请将修饰符放置在左角 <br/>。</em> </td>
      <td width="50%"> <img src="modifier_parameter.png" width="192"/>
           <em> 如果需要多个修饰符，请将修饰符放置在左角 <br/>。</em> </td>
  </tr>
  </table>

修饰符的大小为 6px 到 9px，具体取决于图形的权重。
在修饰符与主形状之间留出 1-2px 的间距，以使修饰符清晰可见。

![](modifier_size.png){width=577 style=block}
*修饰符尺寸*

## 箭头 {id="arrows"}

箭头的通用规则：箭头头为一个填充的三角形，指向角度为 90°，箭体宽度为 2px，末端为方形笔画。
箭头的方向为水平、垂直、45° 或圆形。

![](arrows_basic.png){width=515 style=block}
*基础箭头图标*

如果图标上只有一个箭头，可使用空心箭头头以减少视觉重量，例如用于导航箭头，如返回和前进、上和下。

<table style="none">
<tr>
    <td width="50%"> <img src="arrow_filled.png" width="144"/></td>
    <td width="50%"> <img src="arrow_unfilled.png" width="192"/></td>
</tr>
<tr>
    <td><em> 90° 空心箭头头和 2px 方形笔画箭体。</em></td>
    <td><em> 使用空心箭头头的返回箭头，以平衡视觉重量。</em></td>
</tr>
</table>

请勿使用其他箭头样式，例如空心箭头或尾部变细的箭头。

<format color="Red" style="bold">错误</format>

![](arrows_incorrect.png){width=510}

## 颜色 {id="color"}

不要仅使用颜色来区分图标（除 [名词图标](#noun-icons) 外），因为有些人无法分辨颜色。
确保图标通过其形状易于区分。

不要使用渐变或阴影。

### 操作图标 {id="action-icons"}

操作图标是触发操作的图标。
它通常出现在工具栏和对话框中。
操作图标配色有5种颜色。
深色版本适用于 Darcula 主题。

[//]: # (<note>Download a <a href="../../../images/ui/icons/Icons template.sketch" download>Sketch file</a> with the color palette.</note>)

<table style="none">
    <tr>
        <td width="50%">
            <img src="action_red.png" width="64" />
            <br/>
            <p><b>红色 </b></p><p>#DB5860</p>
        </td>
        <td width="50%">
            <img src="action_red_d.png" width="64" />
            <br/>
            <p><b>红色（深色）</b></p><p>#C75450</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="action_yellow.png" width="64" />
            <br/>
            <p><b>黄色 </b></p><p>#EDA200</p>
        </td>
        <td>
            <img src="action_yellow_d.png" width="64" />
            <br/>
            <p><b>黄色（深色）</b></p><p>#F0A732</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="action_green.png" width="64" />
            <br/>
            <p><b>绿色 </b></p><p>#59A869</p>
        </td>
        <td>
            <img src="action_green_d.png" width="64" />
            <br/>
            <p><b>绿色（深色）</b></p><p>#499C54</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="action_blue.png" width="64" />
            <br/>
            <p><b>蓝色 </b></p><p>#389FD6</p>
        </td>
        <td>
            <img src="action_blue_d.png" width="64" />
            <br/>
            <p><b>蓝色（深色）</b></p><p>#3592C4</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="action_grey.png" width="64" />
            <br/>
            <p><b>灰色 </b></p><p>#6E6E6E</p>
        </td>
        <td>
            <img src="action_grey_d.png" width="64" />
            <br/>
            <p><b>灰色（深色）</b></p><p>#AFB1B3</p>
        </td>
    </tr>

</table>

根据以下规则使用这些颜色：

1. 默认情况下，操作图标为灰色且单色：

   ![](colors_actions_grey.png){width=319}

2. 如果一个图标属于以下类别之一，则使用相应的颜色：

    <table style="none">
        <tr>
            <td width="50%"> <b>绿色 </b> <p> 正向操作：运行、创建 </p><br /><img src="colors_actions_green.png" /> </td>
            <td width="50%"> <b>红色 </b> <p> 破坏性操作：停止、删除、强制 </p><br /><img src="colors_actions_red.png" /> </td>
        </tr>
        <tr>
            <td> <b>蓝色 </b> <p> 强调色，用于根据使用统计突出显示热门图标，突出复杂图标中的小元素 </p> <br /><img src="colors_actions_blue.png" /> </td>
            <td> <b>黄色 </b> <p> 警告操作：吸引注意于可优化或改进的位置（例如 代码）</p> <br /><img src="colors_actions_yellow.png" /> </td>
        </tr>
    </table>

3. 保持图标组合中的颜色一致性。
   如果图标在完整尺寸下着色，缩小后也应保持相同颜色。

   ![](colors_actions_modifier.png){width=248}

4. 对于成对图标，使用绿色和红色颜色。
   颜色有助于更快地区分相似的图标。

   ![](colors_actions_pair.png){width=233}

5. 工具窗口图标请使用灰色。
   图标位于 IDE 的边缘区域，因此不应引起过多注意，以免分散用户注意力。

   ![](colors_toolbuttons.png){width=750}

### 状态图标 {id="status-icons"}

颜色是提供状态信息的绝佳方式。
请使用 IDE 仓库中已存在的状态图标：

![](colors_status.png){width=308}

若需要新图标，请根据其语义进行上色。
请确保状态图标在形态上易于区分，因为许多色盲用户难以分辨红色和绿色。

### 名词图标 {id="noun-icons"}

名词图标是出现在树视图中以标识不同文件类型的图标。
它能帮助用户更快地定位列表中的项目，且不会触发任何操作。

名词图标集的配色范围更广，因为一个集合中包含大量图标：

<table style="none">
    <tr>
        <td width="33%">
            <img src="noun_grey.png" width="64" />
            <br/>
            <p><b>Grey</b></p><p>#9AA7B0</p>
        </td>
        <td width="33%">
            <img src="noun_grey_80.png" width="64" />
            <br/>
            <p><b>Grey 80%</b></p><p>#9AA7B0 op. 80%</p>
        </td>
        <td width="33%">
            <img src="noun_grey_60.png" width="64" />
            <br/>
            <p><b>Grey 60%</b></p><p>#9AA7B0 op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_blue.png" width="64" />
            <br/>
            <p><b>Blue</b></p><p>#40B6E0</p>
        </td>
        <td>
            <img src="noun_blue_70.png" width="64" />
            <br/>
            <p><b>Blue 70%</b></p><p>#40B6E0 op. 70%</p>
        </td>
        <td>
            <img src="noun_blue_60.png" width="64" />
            <br/>
            <p><b>Blue 60%</b></p><p>#40B6E0 op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_green.png" width="64" />
            <br/>
            <p><b>Green</b></p><p>#62B543</p>
        </td>
        <td>
            <img src="noun_green_70.png" width="64" />
            <br/>
            <p><b>Green 70%</b></p><p>#62B543 op. 70%</p>
        </td>
        <td>
            <img src="noun_green_60.png" width="64" />
            <br/>
            <p><b>Green 60%</b></p><p>#62B543 op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_yellow.png" width="64" />
            <br/>
            <p><b>Yellow</b></p><p>#F4AF3D</p>
        </td>
        <td>
            <img src="noun_yellow_70.png" width="64" />
            <br/>
            <p><b>Yellow 70%</b></p><p>#F4AF3D op. 70%</p>
        </td>
        <td>
            <img src="noun_yellow_60.png" width="64" />
            <br/>
            <p><b>Yellow 60%</b></p><p>#F4AF3D op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_purple.png" width="64" />
            <br/>
            <p><b>Purple</b></p><p>#B99BF8</p>
        </td>
        <td>
            <img src="noun_purple_70.png" width="64" />
            <br/>
            <p><b>Purple 70%</b></p><p>#B99BF8 op. 70%</p>
        </td>
        <td>
            <img src="noun_purple_60.png" width="64" />
            <br/>
            <p><b>Purple 60%</b></p><p>#B99BF8 op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_pink.png" width="64" />
            <br/>
            <p><b>Pink</b></p><p>#F98B9E</p>
        </td>
        <td>
            <img src="noun_pink_70.png" width="64" />
            <br/>
            <p><b>Pink 70%</b></p><p>#F98B9E op. 70%</p>
        </td>
        <td>
            <img src="noun_pink_60.png" width="64" />
            <br/>
            <p><b>Pink 60%</b></p><p>#F98B9E op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_red.png" width="64" />
            <br/>
            <p><b>Red</b></p><p>#F26522</p>
        </td>
        <td>
            <img src="noun_red_70.png" width="64" />
            <br/>
            <p><b>Red 70%</b></p><p>#F26522 op. 70%</p>
        </td>
        <td>
            <img src="noun_red_60.png" width="64" />
            <br/>
            <p><b>Red 60%</b></p><p>#F26522 op. 60%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_red_status.png" width="64" />
            <br/>
            <p><b>Red status</b></p><p>#E05555</p>
        </td>
        <td>
            <img src="noun_red_status_70.png" width="64" />
            <br/>
            <p><b>Red status 70%</b></p><p>#E05555 op. 70%</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_yellow_d.png" width="64" />
            <br/>
            <p><b>Yellow dark</b></p><p>#D9A343</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_green_android.png" width="64" />
            <br/>
            <p><b>Green Android</b></p><p>#A4C639</p>
        </td>
    </tr>
    <tr>
        <td>
            <img src="noun_black.png" width="64" />
            <br/>
            <p><b>Black text</b></p><p>#231F20 op. 70%</p>
        </td>
    </tr>
</table>

为新图标选择颜色时，应基于现有颜色和用户的使用习惯。

对于较大的部分（如文件夹图标），使用 60% 透明度的颜色和 80% 透明度的灰色：

![](colors_nouns_folder.png){width=86}

透明图标在浅色和深色主题中均使用，因此大多数情况下只需一个版本。

对于占据图标约一半面积的中等尺寸元素（如文件类型图标），使用 70% 透明度的颜色：

![](colors_nouns_file.png){width=111}

对于小型元素（如修饰符），使用无透明度的颜色。

![](colors_nouns_modifier.png){width=87}

## 字体 {id="font"}

要创建包含字母的图标，请复用现有图标中的字母。
如果现有图标中没有合适的字母，请使用常见的无衬线字体，如 Arial 或 Open Sans。

## 导出图标 {id="export-icons"}

> 在 Sketch 中安装 [Svgo-compressor 插件](https://www.sketchapp.com/extensions/plugins/svgo-compressor/) 以在保存前优化图标。
>
{style="note"}

图标文件请使用 SVG 格式。
图标名称请使用 camelCase 大小写格式：

<path>iconName.svg</path>

如果图标在深色主题下不一致，则还需创建：

<path>iconName_dark.svg</path>
