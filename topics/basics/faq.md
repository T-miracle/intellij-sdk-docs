<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 插件开发常见问题解答

<link-summary>插件开发中有关 XML、重构和编辑器的常见问题。</link-summary>

本页汇总了插件开发中的常见问题。
如需提出新问题，请参阅 [](getting_help.topic#problems-with-code-support-issues)。

> 其他常见问题：
> - [](ide_infrastructure.md)
> - [](ui_faq.md)
> - [](testing_faq.md)
> - [](tools_intellij_platform_gradle_plugin_faq.md)
>
> 有关更多信息和策略，请参阅 [](explore_api.md)。
>

## 使用 XML 和 XML DOM {id="working-with-xml-and-xml-dom"}

> 另请参阅 [](xml_models_dom.md)。

### 如何注册 DTD 或 XSD？ {id="how-do-i-register-a-dtd-or-xsd"}

要注册随插件捆绑的 DTD/XSD 文件，请使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.standardResource"/></include> 静态注册，或使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.standardResourceProvider"/></include> 通过代码注册。

## 重构 {id="refactoring"}

### 如何接收重构事件通知？ {id="how-can-i-receive-notifications-about-refactoring-events"}

[`RefactoringEventListener`](%gh-ic%/platform/refactoring/src/com/intellij/refactoring/listeners/RefactoringEventListener.java)

### 如何通过代码显示重构对话框？ {id="how-do-i-show-a-refactoring-dialog-programmatically"}

[`RefactoringActionHandlerFactory`](%gh-ic%/platform/lang-api/src/com/intellij/refactoring/RefactoringActionHandlerFactory.java)

## 编辑器、文档和文件 {id="editors-documents-and-files"}

* [如何在多个标签页中为同一个文件显示多个编辑器？](https://intellij-support.jetbrains.com/hc/en-us/community/posts/206795495-Alternative-Editors-ala-HTML-Preview)
