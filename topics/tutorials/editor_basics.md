<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 使用编辑器的基础知识

<link-summary>工作于编辑器的教程概览。</link-summary>

本教程将逐步介绍如何使用 IntelliJ 平台编辑器，如何访问和修改其中的文本内容，以及如何处理发送给编辑器的事件。
* [](working_with_text.md)
* [](coordinates_system.md)
* [](editor_events.md)

> 本教程中描述的 API 部分仅支持对“纯文本”的操作。
> 需要访问 PSI 的操作，请参阅 [](psi.md)。

教程中引用了以下内容：
* [editor_basics](%gh-sdk-samples-master%/editor_basics/) 插件代码示例，
* [editor-ui-api 包](%gh-ic%/platform/editor-ui-api),
* 未在 `editor-ui-api` 包中找到的内容：
  * [`EditorActionManager`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionManager.java),
  * [`EditorActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/EditorActionHandler.java),
  * [`TypedActionHandler`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedActionHandler.java),
  * [`TypedAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/editor/actionSystem/TypedAction.java).

**相关主题：**
* [](action_system.md)
* [](threading_model.md)
