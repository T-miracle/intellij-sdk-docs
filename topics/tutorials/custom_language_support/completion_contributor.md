<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 9. 代码补全贡献者

<link-summary>Simple 语言文件中代码补全的示例实现。</link-summary>

<tldr>

**引用**: [](code_completion.md)

**代码**：[`SimpleCompletionContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCompletionContributor.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

自定义语言通过两种方式提供代码补全：贡献者方式和基于引用的方式（参阅 [](reference_contributor.md)）。

## 定义一个补全贡献者 {id="define-a-completion-contributor"}

本教程中，`simple_language_plugin` 为 Simple Language 属性文件中的值提供自定义补全。
创建 [`SimpleCompletionContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCompletionContributor.java)
通过继承 [`CompletionContributor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/completion/CompletionContributor.java) 实现。
此基础补全贡献者无论上下文如何，始终将 "Hello" 添加到补全候选结果集中：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleCompletionContributor.java" include-symbol="SimpleCompletionContributor"}

## 注册补全贡献者 {id="register-the-completion-contributor"}

`SimpleCompletionContributor` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.completion.contributor"/></include> 进行注册，并指定 `language="Simple"`。

```xml
<extensions defaultExtensionNs="com.intellij">
  <completion.contributor
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleCompletionContributor"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

打开 [`test.simple`](lexer_and_parser_definition.md#run-the-project) 文件。
删除属性 "English" 并触发 [基本代码补全](https://www.jetbrains.com/help/idea/auto-completing-code.html#invoke-basic-completion)。
显示选项 "Hello"：

![补全](completion.png)
