<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 1. 文本操作

<link-summary>演示如何在编辑器中检索和替换文本。</link-summary>

本教程展示如何使用操作来访问文档中编辑器内放置的光标。
利用光标信息，将文档中选中的文本替换为字符串。

本教程的方法高度依赖于创建和注册操作。
为了解决创建和注册操作的基本原理，请参阅 [](action_system.md) 教程。

本教程中使用了来自 IntelliJ 平台 SDK 的 [editor_basics](%gh-sdk-samples-master%/editor_basics) 插件代码示例。
可能有助于在基于 IntelliJ 平台的 IDE 中打开该项目，构建项目，运行项目，选择编辑器中的文本，并在编辑器上下文菜单中调用 **Editor Replace Text** 菜单项。

![编辑器基础菜单](basics.png){width="600"}

## 创建一个新的菜单操作 {id="creating-a-new-menu-action"}

该示例从一个操作中访问了 `Editor`。
本示例中 Java 类的源代码是 [EditorIllustrationAction](%gh-sdk-samples-master%/editor_basics/src/main/java/org/intellij/sdk/editor/EditorIllustrationAction.java)。

为了注册该操作，需要将相应的元素添加到插件配置文件 [plugin.xml](%gh-sdk-samples-master%/editor_basics/src/main/resources/META-INF/plugin.xml) 的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分。
有关更多信息，请参阅 [](creating_actions_tutorial.md#registering-a-custom-action) 部分。
`EditorIllustrationAction` 操作被注册在组 `EditorPopupMenu` 中，因此当焦点在编辑器上时，它将出现在上下文菜单中：

```xml
<action
    id="EditorBasics.EditorIllustrationAction"
    class="org.intellij.sdk.editor.EditorIllustrationAction"
    text="Editor Replace Text"
    description="Replaces selected text with 'Replacement'."
    icon="SdkIcons.Sdk_default_icon">
  <add-to-group group-id="EditorPopupMenu" anchor="first"/>
</action>
```

## 定义菜单操作的可见性 {id="defining-the-menu-action-s-visibility"}

为了确定操作在何种条件下可见且可用，需要 `EditorIllustrationAction` 来覆盖 `AnAction.update()` 方法。
有关更多信息，请参阅 [](action_system.md#overriding-the-anactionupdate-method)。

为了处理文本的选定部分，使菜单操作仅在满足以下条件时才可用是合理的：
* 存在一个 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java) 对象，
* 存在一个 [`Editor`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Editor.java) 实例，
* 在 `Editor` 中存在文本选择。

进一步的步骤将说明如何通过获取 `Project` 和 `Editor` 对象的实例，来检查这些条件，以及如何根据这些条件显示或隐藏操作的菜单项。

### 从操作事件中获取活动编辑器的实例 {id="getting-an-instance-of-the-active-editor-from-an-action-event"}

使用传递给 `update` 方法的 [`AnActionEvent`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java) 事件，通过调用 `getData(CommonDataKeys.EDITOR)` 可以获取一个 `Editor` 实例的引用。
类似地，要获取项目引用，使用 `getProject()` 方法。

```java
public class EditorIllustrationAction extends AnAction {
  @Override
  public void update(@NotNull AnActionEvent event) {
    // Get required data keys
    Project project = event.getProject();
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    // ...
  }
}
```

**注意：**
还有其他方式可以访问 `Editor` 实例：
* 如果有 [`DataContext`](%gh-ic%/platform/core-ui/src/openapi/actionSystem/DataContext.java) 对象可用：`CommonDataKeys.EDITOR.getData(context);`
* 如果仅有一个 `Project` 对象可用，则使用 `FileEditorManager.getInstance(project).getSelectedTextEditor()`

### 获取光标模型和选择 {id="getting-a-caret-model-and-selection"}

在确保项目已打开，并获取到 `Editor` 实例之后，检查是否存在任何选择。
[`SelectionModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/SelectionModel.java) 从 `Editor` 对象中获取。
判断某些文本是否被选中，是通过调用 `SelectionModel.hasSelection()` 方法实现的。
`EditorIllustrationAction.update(AnActionEvent event)` 方法应如下所示：

```java
public class EditorIllustrationAction extends AnAction {
  @Override
  public void update(@NotNull AnActionEvent event) {
    // Get required data keys
    Project project = event.getProject();
    Editor editor = event.getData(CommonDataKeys.EDITOR);

    // Set visibility only in the case of
    // existing project editor, and selection
    event.getPresentation().setEnabledAndVisible(
        project != null && editor != null &&
            editor.getSelectionModel().hasSelection()
    );
  }
}
```

**注意：**
`Editor` 还允许访问不同文本表示模型。
模型类位于 [编辑器](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor) 中，包括：
* [`CaretModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/CaretModel.java),
* [`FoldingModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/FoldingModel.java),
* [`IndentsModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/IndentsModel.java),
* [`ScrollingModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/ScrollingModel.java),
* [`SoftWrapModel`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/SoftWrapModel.java)

## 安全替换文档中的选中文本 {id="safely-replacing-selected-text-in-the-document"}

基于 `EditorIllustrationAction.update()` 对条件的评估，`EditorIllustrationAction` 操作菜单项可见。
为了让菜单项执行操作，`EditorIllustrationAction` 必须重写 `AnAction.actionPerformed()` 方法。
如下所述，这需要 `EditorIllustrationAction.actionPerformed()` 方法完成以下操作：
* 获取对文档的访问权限。
* 获取定义选区的字符位置。
* 安全地替换选区的内容。

修改选中文本需要一个 [`Document`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/Document.java) 实例，该实例从 `Editor` 对象中获取。
[Document](documents.md) 表示加载到内存中并在基于 IntelliJ 平台的 IDE 编辑器中打开的文本文件内容。
当执行文本替换时，将使用 `Document` 的实例。

文本替换还需要关于文档中选择位置的信息，该信息由来自 `CaretModel` 的主 `Caret` 对象提供。
选择信息以 [偏移量](coordinates_system.md#caret-offset) 为单位进行测量，即从文档开头到光标位置的字符数量。

可通过调用 `Document` 对象的 `replaceString()` 方法来执行文本替换。
然而，安全地替换文本需要将 `Document` 锁定，并且所有更改必须在写操作中完成。
请参阅 [线程问题](threading_model.md) 部分以了解 IntelliJ 平台中的同步问题和变更安全性的详细信息。
本示例在 [`WriteCommandAction`](%gh-ic%/platform/core-api/src/com/intellij/openapi/command/WriteCommandAction.java) 中修改文档。

完整的 `EditorIllustrationAction.actionPerformed()` 方法如下所示：
* 注意，文档中的选择被一个字符串替换，使用了 `Document` 对象上的方法，但该方法调用被包裹在写操作中。
* 文档修改后，通过调用主光标将新文本取消选择。

```java
public class EditorIllustrationAction extends AnAction {
  @Override
  public void actionPerformed(@NotNull AnActionEvent event) {
    // Get all the required data from data keys
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    if (editor == null) return;
    Project project = event.getData(CommonDataKeys.PROJECT);
    if (project == null) return;
    Document document = editor.getDocument();

    // Work off of the primary caret to get the selection info
    Caret primaryCaret = editor.getCaretModel().getPrimaryCaret();
    int start = primaryCaret.getSelectionStart();
    int end = primaryCaret.getSelectionEnd();

    // Replace the selection with a fixed string.
    // Must do this document change in a write action context.
    WriteCommandAction.runWriteCommandAction(project, () ->
        document.replaceString(start, end, "editor_basics")
    );

    // De-select the text range that was just replaced
    primaryCaret.removeSelection();
  }
}
```
