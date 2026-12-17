<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 控件组

<link-summary>对内容进行分组，以帮助用户更快地找到所需控件。</link-summary>

将控件分组以组织屏幕内容，并帮助用户更快地找到所需控件。

使用以下控件或布局：

* [分组标题](group_header.md)
* [选项卡](tabs.md)
* 主-详情布局

## 如何选择分组方式 {id="what-grouping-to-choose"}

如果所有规则都适用，请使用 **分组标题**：

> 如果所有组中的控件均少于 3 个，请考虑使用 [垂直内边距](group_header.md#how-to-use) 进行分隔。
>
{style="note"}

* 每个组包含 **不超过** 10 个控件

* 所有组在默认大小下占用不超过对话框高度的 2 倍

![](6_01_group_headers.png){width=396}

如果所有规则都适用，请使用 **选项卡**：

* 其中一个组包含超过 10 个控件，或组占用对话框高度超过 2 倍
* 组的数量 **不超过** 8 个

![](01_use_tabs.png){width=565}

如果任一规则适用，请使用 **主-详情布局**：

* 组的数量超过 8 个
* 组的数量可以变化

![](02_use_master_detail.png){width=565}

