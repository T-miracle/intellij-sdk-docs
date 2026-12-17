<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具栏下拉列表

<link-summary>使用工具栏下拉列表的用户界面指南。</link-summary>

<tldr>

**实现**：[`ComboBoxButton`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/ex/ComboBoxAction.java)

</tldr>

工具栏下拉列表是一种出现在水平工具栏上的按钮，点击时会显示一系列选项。

![](toolbar_dropdown_example.png){width=205}

## 何时使用 {id="when-to-use"}

如果需要选择单个选项时，请使用工具栏下拉列表。

如果选项是对象或状态时。

用于选择由右侧工具栏按钮控制的值。

![](toolbar_main.png){width=209}

用于在控制下方过滤值或更改其外观时：

![](toolbar_filter.png){width=244}

在以下情况下，请使用 [工具栏下拉按钮](icon_button.md) 而不是下拉列表：

* 如果存在一系列操作时：

![](toolbar_dropdown_menu_button.png){width=136}

* 选项是次要的，用户在大多数情况下不会更改它们。

* 需要多选，例如按多个属性分组时。

请不要在对话框中使用工具栏下拉菜单，应使用 [下拉列表](drop_down.md) 代替。

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](settings_incorrect.png){width="302"}            | ![](settings_correct.png){width="302"}              |

## 使用方法 {id="how-to-use"}

请不要为工具栏下拉菜单添加标签。

对于默认值，应遵循 [下拉列表](drop_down.md#default-value) 的规则。

在工具栏下拉菜单和图标之间添加分隔线：

![](diff.png){width=313}

如果下拉菜单由按钮控制，请添加边框，因为分隔线会破坏控制图标与下拉菜单之间的连接：

![](toolbar_main.png){width=209}

工具栏下拉菜单不会获得焦点。
当鼠标悬停时，以与工具栏图标相同的方式高亮显示它。

![](toolbar_dropdown_hover.png){width=209}

### 菜单 {id="menu"}

#### 控制 {id="control"}

当在下拉列表的任意位置点击时，打开下拉菜单。
默认情况下，菜单向下打开。
如果空间不足，菜单向上打开。

菜单打开时，选择第一个选项。

通过按上箭头和下箭头或将光标悬停在项目上，可在菜单中移动选择。

在列表中输入时过滤项目：

![](search.png){width=209}

如果用户选择了一个项目、点击菜单外部、按下 Esc 键或切换到其他应用程序，则关闭菜单。

允许使用鼠标单击激活：点击下拉菜单，下拉菜单打开，通过悬停选择项目，
通过释放鼠标按钮来关闭下拉菜单并选择新项目。

#### 菜单项 {id="menu-items"}

遵循 [下拉列表](drop_down.md#menu-items) 的规则。

如果需要在工具栏下拉列表中配置选项，请在列表顶部或底部添加自定义操作
并用一条分隔线将其分开。
操作项使用标题大小写格式。

![](toolbar_dropdown_customize.png){width=201}

工具栏下拉列表可以包含子菜单。

### 子菜单 {id="submenu"}

子菜单是一个菜单项，显示一组嵌套项目。
子菜单包含一个三角形指示器，以区别于其他菜单项。

使用项目子菜单来分组相关选项，并展示层级结构：

![](submenu_example.png){width=272}

当鼠标悬停在项目上时，显示子菜单列表。

如果通过上下箭头键移动选择项，按下右箭头键或 Enter 键时显示子菜单列表。

避免在子菜单中嵌套子菜单。
子菜单使选项层级过深，且难以导航。

## 尺寸和位置 {id="sizes-and-placement"}

工具栏下拉菜单在所有主题下的尺寸相同。

![](toolbar_dropdown_sizes.png){width=181}

根据所选值的长度动态调整宽度，以节省空间（当值较短时）。

![](toolbar_dropdown_width.png){width=169}

关于菜单尺寸，请参阅 [下拉菜单](drop_down.md#menu-items)。
