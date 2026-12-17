<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 3. 处理编辑器事件

<link-summary>介绍编辑器操作系统如何处理由键盘事件触发的操作。</link-summary>

上一个教程 [编辑器坐标系统](coordinates_system.md) 描述了在编辑器窗口中处理光标坐标系统。
光标位置以逻辑位置、视觉位置和偏移量的形式进行了讨论。
本教程介绍了编辑器操作系统，该系统处理由编辑器中键盘事件触发的操作。
使用 [editor_basics](%gh-sdk-samples-master%/editor_basics) 代码示例中的两个类来说明：
* 使用 IntelliJ 平台 [`EditorActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionHandler.java) 来操作光标。
* 创建并注册一个自定义 [`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java) 以拦截键盘输入并修改文档。

## 使用 IntelliJ 平台 `EditorActionHandler` {id="using-an-intellij-platform-editoractionhandler"}

在本教程的这部分内容中，使用 [editor_basics](%gh-sdk-samples-master%/editor_basics) 代码示例来演示克隆现有光标。
自定义操作类将使用 `EditorActionManager` 来访问特定的 `EditorActionHandler` 以实现光标克隆。
`editor_basics` 代码示例在编辑器上下文菜单中添加了一个“编辑器添加光标”菜单项：

![编辑器基础菜单](basics.png){width="600"}

### 创建菜单操作类 {id="creating-the-menu-action-class"}

Java 操作类的源代码是 [EditorHandlerIllustration](%gh-sdk-samples-master%/editor_basics/src/main/java/org/intellij/sdk/editor/EditorHandlerIllustration.java)，它是 `AnAction` 的子类。
关于创建操作类的更多信息，请参阅 [](action_system.md)，其中深入介绍了该主题。

`EditorHandlerIllustration` 操作在 _editor_basic_ [`plugin.xml`](%gh-sdk-samples-master%/editor_basics/src/main/resources/META-INF/plugin.xml) 文件中注册。
请注意，该操作类注册以出现在编辑器上下文菜单中。

```xml
<actions>
  <action
      id="EditorBasics.EditorHandlerIllustration"
      class="org.intellij.sdk.editor.EditorHandlerIllustration"
      text="Editor Add Caret"
      description="Adds a second caret below the existing one."
      icon="SdkIcons.Sdk_default_icon">
    <add-to-group group-id="EditorPopupMenu" anchor="first"/>
  </action>
</action>
```

### 设置操作菜单项的可见性 {id="setting-visibility-for-the-action-menu-entry"}

在什么条件下，`EditorHandlerIllustration` 操作应能够克隆光标？
仅当 `EditorHandlerIllustration.update()` 方法满足以下条件时：
* 项目已打开，
* 编辑器可用，
* 编辑器中至少有一个光标处于活动状态。

在确保 `Project` 和 `Editor` 对象可用后，使用 `Editor` 对象来验证是否存在至少一个光标：

```java
public class EditorHandlerIllustration extends AnAction {
  @Override
  public void update(@NotNull AnActionEvent event) {
    Project project = event.getProject();
    Editor editor = event.getData(CommonDataKeys.EDITOR);

    // Make sure at least one caret is available
    boolean menuAllowed = false;
    if (editor != null && project != null) {
      // Ensure the list of carets in the editor is not empty
      menuAllowed = !editor.getCaretModel().getAllCarets().isEmpty();
    }
    event.getPresentation().setEnabledAndVisible(menuAllowed);
  }
}
```

### 获取正确的 `EditorActionHandler` {id="acquiring-the-correct-editoractionhandler"}

当 `EditorHandlerIllustration.actionPerformed()` 方法克隆光标时，应使用适当的 IntelliJ 平台 [`EditorActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionHandler.java)。
需要一个 [`EditorActionManager`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionManager.java) 实例来获取正确的 `EditorActionHandler`。
`EditorActionManager` 提供了一个静态方法来完成此操作。

为了从 `EditorActionManager` 中请求正确的 `EditorActionHandler`，请参阅 [`IdeActions`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/IdeActions.java) 以获取应传递给 `EditorActionManager.getActionHandler()` 方法的正确常量。
用于克隆主光标下方光标的常量是 `ACTION_EDITOR_CLONE_CARET_BELOW`。
基于该常量，`EditorActionManager` 返回一个 [`CloneCaretActionHandler`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/editor/actions/CloneCaretActionHandler.java) 实例，它是 `EditorActionHandler` 的子类。

```java
// Snippet from EditorHandlerIllustration.actionPerformed()
EditorActionManager actionManager = EditorActionManager.getInstance();
EditorActionHandler actionHandler = actionManager.getActionHandler(
    IdeActions.ACTION_EDITOR_CLONE_CARET_BELOW);
```

### 使用 `EditorActionHandler` 来克隆光标 {id="using-an-editoractionhandler-to-clone-the-caret"}

克隆光标只需调用 `EditorActionHandler.execute()` 方法并传入适当的上下文。

```java
public class EditorHandlerIllustration extends AnAction {
  @Override
  public void actionPerformed(@NotNull AnActionEvent event) {
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    if (editor == null) return;
    EditorActionManager actionManager = EditorActionManager.getInstance();
    EditorActionHandler actionHandler = actionManager.getActionHandler(
        IdeActions.ACTION_EDITOR_CLONE_CARET_BELOW);
    actionHandler.execute(editor,
        editor.getCaretModel().getPrimaryCaret(),
        event.getDataContext());
  }
}
```

## 创建自定义 `TypedActionHandler` {id="creating-a-custom-typedactionhandler"}

[`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java) 是处理编辑器来自键盘事件的类的基础。
自定义类的实现被注册以处理编辑器键盘事件，并为每个键盘输入接收回调。
下面的步骤说明了如何使用 `TypedActionHandler` 来定制编辑器在接收到键盘事件时的行为。

### 实现一个自定义 `TypedActionHandler` 类 {id="implementing-a-custom-typedactionhandler-class"}

首先基于 [`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java) 创建一个子类，例如 `MyTypedHandler`。
该类会覆盖 `TypedActionHandler.execute()` 方法，这是编辑器键盘事件的回调方法。

### 实现键盘事件处理逻辑 {id="implementing-the-keystroke-event-handling-logic"}

在 `MyTypedHandler` 中重写 `TypedActionHandler.execute()` 方法，以实现处理键盘事件的逻辑。
每当编辑器工具窗口获得焦点时，该方法会在每次按键时被调用。

在以下示例中，当发生键盘事件时，`MyTypedHandler.execute()` 方法会在零 [光标偏移量](coordinates_system.md#caret-offset) 位置插入 "editor_basics\n"。
如 [文本操作](working_with_text.md#safely-replacing-selected-text-in-the-document) 所述，对文档的安全修改必须在写操作的上下文中进行。
尽管 `Document` 方法执行了 `String` 插入操作，但写操作确保了上下文的稳定性。

```java
final class MyTypedHandler implements TypedActionHandler {
  @Override
  public void execute(@NotNull Editor editor, char c,
                      @NotNull DataContext dataContext) {
    Document document = editor.getDocument();
    Project project = editor.getProject();
    WriteCommandAction.runWriteCommandAction(project,
        () -> document.insertString(0, "editor_basics\n"));
  }
}
```

### 注册一个自定义 `TypedActionHandler` {id="registering-a-custom-typedactionhandler"}

必须注册一个自定义 `TypedActionHandler` 实现，以替代现有的输入处理器，从而接收编辑器按键事件。
注册过程通过 [`TypedAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedAction.java) 完成。

如下面代码片段所示，`EditorActionManager` 用于获取对 `TypedAction` 的访问权限。
方法 `TypedAction.setupHandler()` 用于注册自定义 `MyTypedHandler` 实现：

```java
public class EditorHandlerIllustration extends AnAction {
  static {
    EditorActionManager actionManager = EditorActionManager.getInstance();
    TypedAction typedAction = actionManager.getTypedAction();
    typedAction.setupHandler(new MyTypedHandler());
  }
}
```

将注册代码放置在 `EditorHandlerIllustration` 中在某种程度上是任意的，因为 `MyTypedHandler` 的注册与 `EditorHandlerIllustration` 本身并无关联。
然而，`EditorHandlerIllustration` 很方便，因为它作为操作在应用启动时被实例化。
在实例化时，`static` 代码块中的 `EditorHandlerIllustration` 代码会被执行。
在 `editor_basics` 代码示例中，任何 `AnAction` 的派生类都可以用于注册 `MyTypedHandler`。
