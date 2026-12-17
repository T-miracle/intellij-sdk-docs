<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 组标题

<link-summary>使用组标题的 UI 规范。</link-summary>

<tldr>

**实现**：[`TitledSeparator`](%gh-ic%/platform/platform-api/src/com/intellij/ui/TitledSeparator.java)

</tldr>

一个组标题明确标识一组 UI 控件。

![](01_group_header.png){width=455}

## 何时使用 {id="when-to-use"}

遵循规则 [控件组](groups_of_controls.md)。

当每个组包含 3 个控件及以下时，请**不要**使用组标题。
此时请使用 [垂直内边距](layout.md#organize-with-insets) 进行分隔。

<format color="Red" style="bold">错误</format>

![](6_03_group_incorrect.png){width=569 style=block}
*每个组的控件少于 3 个。*。
此情况下组标题只会增加噪音，因为控件标签已足够说明其用途。

<format color="Green" style="bold">正确</format>

![](6_03_group_correct.png){width=569}

## 使用方法 {id="how-to-use"}

标签使用标题大小写格式。

标签应简洁，最好不超过 4 个词。
避免使用通用词汇，如“通用”或“选项”。
请参阅 [编写简短且清晰的](writing_short.md)。

如果组中包含很少使用或高级设置，请使用**可折叠的组标题**，并默认折叠。

![](02_collapsed_header.png){width=455}




