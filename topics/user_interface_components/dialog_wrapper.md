<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

<link-summary>创建、显示和获取用户在对话框中提供的输入。</link-summary>

# 对话框

<tldr>

**UI 规范**：[](layout.md)，[](validation_errors.md)

</tldr>

## `DialogWrapper`

[`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java) 是 IntelliJ 平台中用于显示所有模态对话框（以及部分非模态对话框）的基类。

它提供以下功能：

* 按钮布局（平台特定顺序的 <control>OK</control>/<control>Cancel</control> 按钮，macOS 特有的 <control>Help</control> 按钮）
* 上下文帮助
* 记住对话框的大小
* 非模态验证（当输入的数据无效时显示错误消息文本）
* 快捷键：
  * <shortcut>Esc</shortcut> 关闭对话框
  * <shortcut>Left/Right</shortcut> 切换按钮
  * <shortcut>Y</shortcut>/<shortcut>N</shortcut> 对应 <control>Yes</control>/<control>No</control> 操作（如果对话框中存在）
* 可选的 <control>不再询问</control> 复选框

> 还有一种类似DSL的API，通过 [`DialogBuilder`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogBuilder.java) 实现。

### 用法 {id=usage}

当使用 [`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java) 类创建对话框时，请按照以下必需步骤进行操作：

* 在对话框将要显示的项目的框架中，调用基类构造函数并提供一个 `Project`，或者提供对话框的父组件。
* 调用 `setTitle()` 方法设置对话框的标题。
* 在对话框类的构造函数中调用 `init()` 方法。
* 实现 `createCenterPanel()` 方法返回对话框主要内容的组件。

可选步骤：

* 重写 `getPreferredFocusedComponent()` 方法并返回对话框首次显示时应聚焦的组件。
* 重写 `getDimensionServiceKey()` 方法返回用于持久化对话框大小的标识符。
* 重写 `getHelpId()` 方法返回与对话框关联的上下文帮助主题（参见 [上下文帮助](ide_infrastructure.md#context-help)）。

#### 对话框内容 {id="dialog-content"}

使用 [Kotlin UI DSL](kotlin_ui_dsl.md) 来提供对话框的内容（参阅 [示例](#kotlin)）。
另外，或者在使用 Java 时，`DialogWrapper` 可以与 [GUI 设计器表单](https://www.jetbrains.com/help/idea/gui-designer-basics.html) 一起使用。
在这种情况下，将 GUI 设计器的表单绑定到扩展 `DialogWrapper` 的类上，将表单的顶层面板绑定到一个字段上，并从 `createCenterPanel()` 方法中返回该字段。

> 请查看 [用户界面指南](layout.md) 主题，获取关于如何在对话框中布置 UI 控件的建议。
>
> 可以在运行时使用 [UI 检查器](internal_ui_inspector.md) 检查现有对话框，例如，以定位 UI 组件的底层实现。
>

#### 显示对话框 {id="displaying-the-dialog"}

要显示对话框，请调用 `show()` 方法。

要获取模态对话框的退出代码，请使用 `getExitCode()` 方法检查对话框是如何关闭的（参见 `DialogWrapper#OK_EXIT_CODE, CANCEL_EXIT_CODE, CLOSE_EXIT_CODE`）。
`showAndGet()` 方法可以用来合并这两个调用。

要在非模态对话框关闭后执行某些代码，请重写 `doOKAction()`、`doCancelAction()`，或注册一个 [Disposable](disposers.md)，例如：

```java
Disposer.register(dialog.getDisposable(), () -> action());
```

#### 自定义按钮 {id="customizing-buttons"}

要自定义对话框中显示的按钮（替换标准的 <control>OK</control>/<control>Cancel</control>/<control>Help</control> 按钮集），请重写 `createActions()` 或 `createLeftActions()` 方法。
这两个方法都返回一个 Swing Action 对象数组。
如果按钮用于关闭对话框，请以 [`DialogWrapperExitAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java) 作为操作的基类。

使用 `action.putValue(DialogWrapper.DEFAULT_ACTION, true)` 设置默认按钮，
使用 `action.putValue(DialogWrapper.FOCUSED_ACTION, true)` 设置焦点按钮。

### 输入验证 {id=input-validation}

参阅 UI Guidelines 中的 [](validation_errors.md) 主题。

为了验证对话框中输入的数据，在对话框的构造函数中调用 `initValidation()`
并重写 `doValidate()` 方法以执行实际的验证。
该方法将由定时器自动调用。

如果当前输入的数据有效，请返回 `null`。
否则，返回一个 [`ValidationInfo`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/ui/ValidationInfo.java) 对象，其中封装了错误消息和与无效数据关联的可选组件。
在指定组件时，将在其旁边显示错误图标，并在用户尝试调用 <control>OK</control> 操作时将其聚焦。

## 示例 {id=examples}

最简单的 [`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java) 示例：

```java
public class SampleDialogWrapper extends DialogWrapper {

  public SampleDialogWrapper() {
    super(true); // 使用当前窗口作为父窗口
    setTitle("Test DialogWrapper");
    init();
  }

  @Nullable
  @Override
  protected JComponent createCenterPanel() {
    JPanel dialogPanel = new JPanel(new BorderLayout());

    JLabel label = new JLabel("Testing");
    label.setPreferredSize(new Dimension(100, 100));
    dialogPanel.add(label, BorderLayout.CENTER);

    return dialogPanel;
  }
}
```

当用户点击按钮时显示 `SampleDialogWrapper` 对话框：

```java
JButton testButton = new JButton();
testButton.addActionListener(actionEvent -> {
  if (new SampleDialogWrapper().showAndGet()) {
    // 用户按下了 OK
  }
});
```

### Kotlin

使用 [Kotlin UI DSL](kotlin_ui_dsl.md) 创建对话框：

- [`AddActionDialog`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/ui/customization/AddActionDialog.kt)
- [`InvalidateCachesDialog`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/actions/InvalidateCachesDialog.kt)
