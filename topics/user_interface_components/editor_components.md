<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 编辑器组件

<link-summary>在不同上下文中创建、自定义和使用编辑器组件。</link-summary>

## `EditorTextField`

与 [Swing `JTextArea`](https://docs.oracle.com/en/java/javase/24/docs/api/java.desktop/javax/swing/JTextArea.html) 相比，IntelliJ 平台的编辑器组件具有诸多优势：语法高亮、代码补全、代码折叠等。
[编辑器](editors.md) 通常显示在编辑器标签页中，但也可以嵌入到对话框或工具窗口中。
这是通过 [`EditorTextField`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/EditorTextField.java) 组件实现的。

以下属性可以指定：

* 根据文本字段中的文本进行解析的文件类型；
* 文本字段是只读还是可编辑；
* 文本字段是单行还是多行。

通过子类化并重写 `createEditor()` 以及应用 [`EditorCustomization`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/EditorCustomization.java) 可实现进一步自定义。
已存在若干常用自定义实现，包括：
- [`SpellCheckingEditorCustomization`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/ui/SpellCheckingEditorCustomization.java) 禁用拼写检查
- [`HorizontalScrollBarEditorCustomization`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/HorizontalScrollBarEditorCustomization.java) 用于开启/关闭水平滚动条
- [`ErrorStripeEditorCustomization`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/ErrorStripeEditorCustomization.java) 用于开启/关闭右侧的错误条带

`EditorTextField` 有多个子类，可根据需要用于实现额外功能。

若要在对话框中将编辑器用作输入字段，请考虑使用
[`LanguageTextField`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/LanguageTextField.java)
因其提供了更易访问的 API。

### 提供补全功能 {id="providing-completion"}

为了在编辑器中添加自动补全，使用
[`TextFieldWithCompletion`](%gh-ic%/platform/platform-impl/src/com/intellij/util/textCompletion/TextFieldWithCompletion.java).
构造函数接受一个实现
[`TextCompletionProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/util/textCompletion/TextCompletionProvider.java)
以提供补全变体。
使用
[`TextFieldCompletionProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/util/TextFieldCompletionProvider.java)
以创建自定义提供者。
为此，重写 `addCompletionVariants()` 并使用 `CompletionResultSet.addElement()` 添加补全变体。

另请参阅
[`TextFieldCompletionProviderDumbAware`](%gh-ic%/platform/lang-impl/src/com/intellij/util/TextFieldCompletionProviderDumbAware.java)
即使在索引阶段也能实现补全。

参阅 [](code_completion.md) 以了解更多关于补全的信息。

### Java

> 如果插件依赖 Java 功能，请参阅 [](plugin_compatibility.md#java)。
>
{style="note"}

`EditorTextField` 的常见用例是输入 Java 类或包的名称。
可通过以下步骤实现：

* 使用 [`JavaCodeFragmentFactory.createReferenceCodeFragment()`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaCodeFragmentFactory.java) 创建表示类或包名称的代码片段；
* 调用 [`PsiDocumentManager.getDocument()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDocumentManager.java) 获取对应代码片段的文档；
* 将返回的文档传递给 [`EditorTextField`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/EditorTextField.java) 构造函数或其 `setDocument()` 方法。

```java
PsiFile psiFile = PsiDocumentManager.getInstance(project)
        .getPsiFile(editor.getDocument());
PsiElement element =
        psiFile.findElementAt(editor.getCaretModel().getOffset());

PsiExpressionCodeFragment code =
        JavaCodeFragmentFactory.getInstance(project)
        .createExpressionCodeFragment("", element, null, true);

Document document =
        PsiDocumentManager.getInstance(project).getDocument(code);

EditorTextField editorTextField =
        new EditorTextField(document, project, JavaFileType.INSTANCE);
```

#### 提示 {id="tips"}

* 当创建多个字段时，需要两个独立的文档。
  这是通过使用 `PsiExpressionCodeFragment` 的独立实例来实现的。
* `setText()` 在输入字段中不再生效。
  然而，`createExpressionCodeFragment()` 将字段的文本作为参数接收。
  空字符串可以被替换，并创建一个新的文档以替代 `setText()`。
* 在 GUI 构建器中，`JTextField` 的实例可以通过在 IDE 中右键点击替换为自定义替换组件。
  请确保使用“自定义创建”，以便初始化代码正常工作。
