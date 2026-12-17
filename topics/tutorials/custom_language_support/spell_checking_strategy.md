<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 21. 拼写检查

<link-summary>提供拼写检查策略的示例，可用于分析 Simple 语言元素的拼写正确性。</link-summary>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

<tldr>

**引用**: [](spell_checking.md)

**代码**：[`SimpleSpellcheckingStrategy`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSpellcheckingStrategy.java)

</tldr>

拼写检查允许用户在编辑代码时查看拼写错误。

## 定义一个 SimpleSpellcheckingStrategy {id="define-a-simplespellcheckingstrategy"}

[`SimpleSpellcheckingStrategy`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSpellcheckingStrategy.java) 扩展了
[`SpellcheckingStrategy`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/tokenizer/SpellcheckingStrategy.java)

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleSpellcheckingStrategy.java" include-symbol="SimpleSpellcheckingStrategy"}

## 注册 SimpleSpellcheckingStrategy {id="register-the-simplespellcheckingstrategy"}

实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spellchecker.support"/></include> 注册到 IntelliJ 平台。

```xml
<extensions defaultExtensionNs="com.intellij">
  <spellchecker.support language="Simple" implementationClass="org.intellij.sdk.language.SimpleSpellcheckingStrategy"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

打开 <path>test.simple</path> 文件并故意拼写错误。
IDE 将高亮错误并提供快速修复建议。

![拼写检查](spell_checking.png)
