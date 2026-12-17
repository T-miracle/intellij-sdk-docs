<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 18. 注释器

<link-summary>Simple 语言注释器的示例实现。</link-summary>

<tldr>

**引用**: [](additional_minor_features.md#comment-code)

**代码**：[`SimpleCommenter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCommenter.java)

**测试**：[](commenter_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

注释器用于注释光标所在行或选中的代码。
[`Commenter`](%gh-ic%/platform/core-api/src/com/intellij/lang/Commenter.java) 定义了对 <ui-path>Code | Comment with Line Comment</ui-path> 和 <ui-path>Code | Comment with Block Comment</ui-path> 操作的支持。

## 定义一个 Commenter {id="define-a-commenter"}

Simple 语言的 [`SimpleCommenter`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCommenter.java) 定义了行注释前缀为 `#`。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCommenter.java" include-symbol="SimpleCommenter"}

## 注册 Commenter {id="register-the-commenter"}

`SimpleCommenter` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.commenter"/></include> 进行注册。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.commenter
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleCommenter"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

在 IDE 开发实例中打开示例 Simple 语言 [属性文件](lexer_and_parser_definition.md#run-the-project)。
将光标置于 `website` 行。
选择 <ui-path>Code | Comment with Line Comment</ui-path>。
该行被转换为注释。
再次选择 <ui-path>Code | Comment with Line Comment</ui-path>，注释被还原为有效代码。

![评论者](commenter.png)
