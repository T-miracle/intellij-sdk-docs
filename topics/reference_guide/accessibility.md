<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 可访问性

<link-summary>让更多人能够使用 UI。</link-summary>

可访问性意味着构建所有人都能使用的用户界面，无论其能力如何。
它使具有不同需求的人群，例如依赖辅助技术或需要仅使用键盘导航的人，能够完全与产品交互。
遵循基于 [行业标准](https://www.w3.org/TR/WCAG22/) 的指南，以确保 UI 对所有人都是可访问的。

## 键盘可访问性 {id="keyboard-accessibility"}

所有功能必须仅通过键盘操作即可使用。
对于有鼠标使用困难的人群，包括盲人、视力障碍者或肢体残疾者，依赖键盘导航来有效使用界面。

### 聚焦基础概念 {id="focus-basics"}

使用键盘与 UI 交互的基本方式是通过 <shortcut>Tab</shortcut> 和 <shortcut>Shift+Tab</shortcut> 在组件之间切换焦点。
对于某些组件，如列表、下拉菜单或表格，还可以使用方向键在项目之间导航。
当一个组件获得焦点后，可以通过按 <shortcut>Space</shortcut> 来激活它。

使所有交互元素可聚焦，以实现 [完全键盘可操作性](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)。
这包括按钮、复选框、文本字段、列表、表格、下拉菜单以及其他用户可交互的控件。

非交互组件，如标签和面板，不应可聚焦。
然而，在某些情况下，它们可以可聚焦，以便屏幕阅读器用户访问重要信息。
使用 [`ScreenReader.isActive()`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/accessibility/ScreenReader.java) 来仅针对屏幕阅读器用户调整行为。

### 键盘陷阱 {id="keyboard-traps"}

使 UI 在循环遍历中不会锁定键盘焦点。
当用户无法通过标准键盘导航离开某个组件时，就会发生 [键盘焦点锁定](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html)。
这会阻止他们访问界面的其他部分。

确保用户始终可以通过使用 <shortcut>Tab</shortcut>、<shortcut>Shift+Tab</shortcut> 或 <shortcut>Escape</shortcut> 离开任何可获取焦点的组件。
例如，持续按压 <shortcut>Tab</shortcut> 或 <shortcut>Shift+Tab</shortcut> 在对话框中应导致在所有组件间循环，并返回到起始点。
要跳出此类焦点循环，请使用 <shortcut>Escape</shortcut> 关闭对话框和弹出窗口，或将焦点从工具窗口移回编辑器。

### 焦点管理 {id="managing-focus"}

当新内容出现，例如弹出窗口、模态对话框或动态内容时，请确保：

* 焦点被移动到新内容，或仅通过键盘即可到达新内容。
* 当用户与列表或下拉框等组件交互时，不会意外地切换焦点，以避免出现 [上下文变更](https://www.w3.org/WAI/WCAG22/Understanding/on-focus.html#dfn-changes-of-context)。

## 辅助技术支持 {id="assistive-technology-support"}

辅助技术，如屏幕阅读器和语音控制，依赖于 UI 组件提供的可访问性元数据。
例如，屏幕阅读器可能会将复选框宣布为“不要再次询问，复选框，未选中，Alt+D”。
语音控制用户可以说“按下不要再次询问”来激活该复选框。
这种集成依赖于正确定义的可访问性元数据。

遵循这些指南，以确保使用辅助技术的用户能够完全与界面交互。

### 可访问性属性 {id="accessible-properties"}

每个 UI 组件都有一个关联的 [`javax.accessibility.AccessibleContext`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/AccessibleContext.html) 对象，用于定义辅助技术的属性。
可访问上下文也可以实现 [`Accessible*`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/package-summary.html#class-summary) 接口，以提供额外的元数据或使辅助技术能够与组件交互的方式。

> 对于 [常用 UI 组件](Components.topic)，基本的可访问性支持通常已经实现。
> 但在创建自定义组件或扩展现有组件时，可能需要扩展可访问上下文或修改其属性。
>
{style="note"}

自定义可访问上下文及其属性的示例：
<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
class ActionLink : JButton() {
  override fun getAccessibleContext(): AccessibleContext {
    if (accessibleContext == null) {
      accessibleContext = object : AccessibleAbstractButton() {
        override fun getAccessibleRole() = AccessibleRole.HYPERLINK
        override fun getAccessibleValue() = null
      }
    }
    return accessibleContext
  }
}

val link = ActionLink()
link.accessibleContext.accessibleName = "Open in browser"
```

</tab>
<tab title="Java" group-key="java">

```java
class ActionLink extends JButton {
  @Override
  public AccessibleContext getAccessibleContext() {
    if (accessibleContext == null) {
      accessibleContext = new AccessibleAbstractButton() {
        @Override
        public AccessibleRole getAccessibleRole() {
          return AccessibleRole.HYPERLINK;
        }

        @Override
        public AccessibleValue getAccessibleValue() {
          return null;
        }
      };
    }
    return accessibleContext;
  }
}

ActionLink link = new ActionLink();
link.getAccessibleContext().setAccessibleName("Open in browser");
```

</tab>
</tabs>

#### 可访问名称和描述 {id="accessible-name-and-description"}

[可访问性名称](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/AccessibleContext.html#getAccessibleName()) 是定义组件对辅助技术用户用途的标签。
为所有可聚焦组件设置清晰且具有描述性的可访问名称。

例如，带有文本的简单按钮，其可访问名称应为该文本。
对于带有前置标签的文本字段，可访问名称应为标签的文本。
一个没有可见标题的列表仍应具有一个可访问的名称，以描述其内容。

在许多情况下，可访问名称已经隐式地来自以下来源：

* 标签或按钮等组件的文本属性。
* 提示文本。
* 由 `JLabel.setLabelFor()` 设置的组件标签。

如果名称未隐式应用，则通过调用 `AccessibleContext.setAccessibleName()` 或重写 `AccessibleContext.getAccessibleName()` 来设置它：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
class AccessibleCheckBox : AccessibleJLabel() {
  override fun getAccessibleName() = myLabel.text
}

checkBox.accessibleContext.accessibleName = "Don't ask again"
```

</tab>
<tab title="Java" group-key="java">

```java
class AccessibleCheckBox extends AccessibleJLabel {
  @Override
  public String getAccessibleName() {
    return myLabel.getText();
  }
}

checkBox.getAccessibleContext().setAccessibleName("Don't ask again");
```

</tab>
</tabs>

选择可访问名称的建议：

* 不要在可访问名称中包含组件的角色。
  例如，对于密码文本框，应将名称设置为“Password”，而不是“Password text field”。
* 对于复杂组件，应在可访问名称中包含所有可见信息。
  例如，对于包含标题、副标题和图标的一个面板，应将这些部分全部组合在可访问名称中。

可访问描述提供额外上下文，例如说明、键盘快捷键、占位符或解释性文本。
用于补充信息，帮助用户理解如何与组件交互。

可访问描述的设置方式与可访问名称类似，可通过调用 `AccessibleContext.setAccessibleDescription()` 或重写 `AccessibleContext.getAccessibleDescription()` 来设置。

#### 可访问角色 {id="accessible-role"}

可访问角色告知辅助技术工具当前交互的是何种组件类型。
使用 [`AccessibleRole`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/AccessibleRole.html) 值来准确表示组件的功能。

可访问角色可通过重写 `AccessibleContext.getAccessibleRole()` 进行更改：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
class AccessibleCheckBox : AccessibleJLabel() {
  override fun getAccessibleRole() = AccessibleRole.CHECK_BOX
}
```

</tab>
<tab title="Java" group-key="java">

```java
class AccessibleCheckBox extends AccessibleJLabel {
  @Override
  public AccessibleRole getAccessibleRole() {
    return AccessibleRole.CHECK_BOX;
  }
}
```

</tab>
</tabs>

自定义角色的提示：

* 对于纯文本内容使用 `AccessibleRole.LABEL`，对于可编辑或支持选择的文本字段和文本区域使用 `AccessibleRole.TEXT`。
* 设置合适的按钮角色：`AccessibleRole.PUSH_BUTTON`、`AccessibleRole.RADIO_BUTTON`、`AccessibleRole.TOGGLE_BUTTON` 或 `AccessibleRole.HYPERLINK`。

#### 可访问状态 {id="accessible-state"}

[可访问性状态](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/AccessibleState.html) 向辅助技术传达组件的当前状态。
例如，它可以告知屏幕阅读器用户该组件已被选中、已展开或可编辑。

通过重写 `AccessibleContext.getAccessibleStateSet()` 来调整组件的状态集：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
class AccessibleCheckBox : AccessibleJLabel() {
  override fun getAccessibleStateSet(): AccessibleStateSet {
    val set = super.getAccessibleStateSet()
    if (myChecked) {
      set.add(AccessibleState.CHECKED)
    }
    return set
  }
}
```

</tab>
<tab title="Java" group-key="java">

```java
class AccessibleCheckBox extends AccessibleJLabel {
  @Override
  public AccessibleStateSet getAccessibleStateSet() {
    AccessibleStateSet set = super.getAccessibleStateSet();
    if (myChecked) {
      set.add(AccessibleState.CHECKED);
    }
    return set;
  }
}
```

</tab>
</tabs>


在状态发生变化时通知辅助技术：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
accessibleContext.firePropertyChange(
  AccessibleContext.ACCESSIBLE_STATE_PROPERTY,
  null,
  AccessibleState.CHECKED
)
```

</tab>
<tab title="Java" group-key="java">

```java
getAccessibleContext().firePropertyChange(
  AccessibleContext.ACCESSIBLE_STATE_PROPERTY,
  null,
  AccessibleState.CHECKED
);
```

</tab>
</tabs>

#### 可访问接口 {id="accessible-interfaces"}

通过专用接口提供了高级可访问性功能，例如 `AccessibleAction`、`AccessibleText`、`AccessibleSelection` 和 `AccessibleValue`。
在从头开始实现自定义组件时通常需要这些接口。
参阅可用接口的 [列表](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/accessibility/package-summary.html) 以确定是否需要实现某些接口。

> 查看类似 Swing 组件以了解它们实现了哪些接口。
> 例如，在开发新的滑块类组件时，检查 [`JSlider.AccessibleJSlider`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/swing/JSlider.AccessibleJSlider.html) 实现的接口。
>
{style="note"}

### 宣告实时变更 {id="announcing-live-changes"}

屏幕阅读器会自动宣布当前聚焦组件的可访问属性变更。
例如，当用户勾选一个复选框时，屏幕阅读器会宣布其新的状态。
这是通过组件触发的属性变更事件实现的。

然而，在某些情况下，用户需要被通知到聚焦组件之外的变更。
或者，需要通知的事件无法被现有的属性变更支持所涵盖。

对于这些场景，请使用 [`AccessibleAnnouncerUtil.announce()`](%gh-ic%/platform/util/ui/src/com/intellij/util/ui/accessibility/AccessibleAnnouncerUtil.java) 让屏幕阅读器宣布一段特定的文本。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
if (AccessibleAnnouncerUtil.isAnnouncingAvailable()) {
  AccessibleAnnouncerUtil.announce(mySearchPanel, "No results found", true)
}
```

</tab>
<tab title="Java" group-key="java">

```java
if (AccessibleAnnouncerUtil.isAnnouncingAvailable()) {
  AccessibleAnnouncerUtil.announce(mySearchPanel, "No results found", true);
}
```

</tab>
</tabs>

使用公告的常见场景：

* 错误消息或验证结果。
* 显示但不接收键盘焦点的提示或弹窗。
* 背景任务完成情况。
* 搜索或过滤结果。

## 工具 {id="tools"}

### 屏幕阅读器 {id="screen-readers"}

IntelliJ 平台支持在 Windows 上的 NVDA 和 JAWS 屏幕阅读器，以及在 VoiceOver 上的 macOS。
使用屏幕阅读器测试 UI，以验证所有功能均可使用，且读出的信息正确且完整。

> 了解更多关于屏幕阅读器功能和命令的信息，请参阅其官方用户指南：
> [NVDA](https://download.nvaccess.org/releases/2025.1.2/documentation/userGuide.html),
> [JAWS](https://support.freedomscientific.com/products/blindness/jawsdocumentation),
> 以及 [VoiceOver](https://support.apple.com/guide/voiceover/welcome/mac)。

### UI 检查器 {id="ui-inspector"}

使用 [UI 检查器](internal_ui_inspector.md) 来检查 UI 组件的可访问属性。
你还可以执行一次 [可访问性审计](internal_ui_inspector.md#accessibility-checks) 以检查常见问题，并获取解决这些问题的信息。
