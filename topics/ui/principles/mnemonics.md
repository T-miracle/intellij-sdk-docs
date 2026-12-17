<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 助记键（Mnemonic）

<link-summary>使用助记键的指南。</link-summary>

助记键是用来激活命令或将焦点移至控件的字母键或数字键。

助记键分为 *常规助记键* 和 *数字助记键*。

* 常规助记键用于文本内部。
  用下划线标出充当助记键的字符。

  在控件中：

  ![](inside.png){width=264}

  在菜单中：

  ![](menu.png){width=288}

  同时按下助记键和以下修饰键即可激活控件：

    * Windows 和 Linux：Alt

    * macOS：Ctrl+Alt

* 数字助记键显示在弹出菜单的操作名称之前：

  ![](first.png){width=373 style=block}
  *通过按下对应数字键来调用该操作。*

## 何时使用 {id="when-to-use"}

在菜单和控件中尽可能指定助记键。
习惯使用键盘的用户可以借助助记键快速执行操作。
助记键还有助于改善无障碍体验。

如果操作或控件过多，无法为每一项分配助记键，请按以下方式处理：

* 为最常用的操作/控件提供助记键。

* 为 [组标题](group_header.md) 提供助记键，以便快速导航到组的第一个元素。

注意：关于弹出菜单中使用数字助记键的规则仍在讨论中。
如有疑问，请 [联系我们](https://youtrack.jetbrains.com/issues/IJSDK)。

## 使用方法 {id="how-to-use"}

![](letters.png){width=555}

为便于用户识别标签中的助记键，请遵循以下规则：

* 使用标签中第一个或第二个单词的首字母。

* 使用宽字符，例如 w、m 和大写字母。

* 避免选择添加下划线后难以辨认的字母。
  这些字母包括：

    * 有下垂笔画的字母，如 g、j、p、q 或 y。

    * 与有下垂笔画字母相邻的字母。

    * 宽度仅为一像素的字母，如 i 或 l。

为常用操作选择易记的助记键：

* 如果可行，请使用标准 Windows 助记键。
  例如：Properties、Rename、Delete、Cut、Copy、Paste、Exit 等。
  注意，Windows 用户更可能形成助记键习惯，因为这些助记键在 macOS 或 Linux 上并不常见。

* 不要选择不发音的字母作为助记键。
  例如，Design 中的 g 和 Column 中的 n。

请勿为默认按钮或取消按钮分配助记键。
默认按钮通常分配给 ENTER 键，取消按钮分配给 ESC 键。

请勿在同一个窗口中使用相同的助记键字母；重复的助记键会迷惑用户。
在现有上下文中分配新助记键前，请检查该助记键是否已被占用。
如果已被占用，请优先为使用频率更高的操作分配该助记键。

