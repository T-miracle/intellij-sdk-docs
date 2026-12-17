<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 编辑器

<link-summary>编辑器功能概览和常见问题解答。</link-summary>

<tldr>

**产品帮助**：[编辑器基础功能](https://www.jetbrains.com/help/idea/using-code-editor.html)

</tldr>

本部分介绍在 IntelliJ 平台编辑器中处理文本内容的方法：

* 演示教程：[](editor_basics.md)
    * [](working_with_text.md)
    * [](coordinates_system.md)
    * [](editor_events.md)
* [](text_selection.md)
* [](multiple_carets.md)

## 编辑器常见问题解答 {id="editors-faq"}

### 如何获取当前编辑器实例？ {id="how-do-i-get-the-active-editor-instance"}

| 上下文                    | API                                                                                                                 |
|----------------------------|---------------------------------------------------------------------------------------------------------------------|
| 通用                    | [`FileEditorManager`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManager.kt)     |
| [操作](action_system.md) | [`CommonDataKeys.EDITOR`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/CommonDataKeys.java) |
| [](psi_elements.md)        | [`PsiEditorUtil.findEditor()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/psi/util/PsiEditorUtil.java)         |

### 如何被通知关于编辑器事件？ {id="how-can-i-be-notified-about-editor-events"}

使用项目级监听器 [`FileEditorManagerListener`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManagerListener.java)
或 [`FileEditorManagerListener$Before`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManagerListener.java)
以接收所有文件打开/关闭/选择变更事件的通知。

### 如何设置自定义编辑器标签名称和工具提示？ {id="how-can-i-set-a-custom-editor-tab-name-and-tooltip"}

[`EditorTabTitleProvider`](%gh-ic%/platform/ide-core-impl/src/com/intellij/openapi/fileEditor/impl/EditorTabTitleProvider.kt)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorTabTitleProvider"/></include> 中注册允许指定在编辑器标签标题中显示的自定义名称和工具提示。
如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

### 如何设置自定义编辑器标签背景颜色？ {id="how-can-i-set-a-custom-editor-tab-background-color"}

[`EditorTabColorProvider`](%gh-ic%/platform/ide-core-impl/src/com/intellij/openapi/fileEditor/impl/EditorTabColorProvider.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorTabColorProvider"/></include> 中注册允许为特定文件修改背景颜色。
如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

### 如何为“虚拟”文件打开一个文本编辑器？ {id="how-do-i-open-a-text-editor-for-a-fake-file"}

创建一个 [`LightVirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/testFramework/LightVirtualFile.java) 并设置其内容
然后通过 [`FileEditorManager.openFile()`](%gh-ic%/platform/analysis-api/src/com/intellij/openapi/fileEditor/FileEditorManager.kt) 打开它。
