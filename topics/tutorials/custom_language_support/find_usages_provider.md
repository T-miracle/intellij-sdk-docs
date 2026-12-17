<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 11. 查找用法提供者

<link-summary>Simple 语言属性查找使用的示例实现。</link-summary>

<tldr>

**引用**: [](find_usages.md)

**代码**：[`SimpleFindUsagesProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFindUsagesProvider.java)

**测试**：[](find_usages_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

一个 `FindUsagesProvider` 使用单词扫描器为每个文件构建单词索引。
扫描器将文本分解为单词，并为每个单词定义上下文。

## 定义一个查找使用提供者 {id="define-a-find-usages-provider"}

[`SimpleFindUsagesProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFindUsagesProvider.java) 实现了 [`FindUsagesProvider`](%gh-ic%/platform/indexing-api/src/com/intellij/lang/findUsages/FindUsagesProvider.java)。
使用 [`DefaultWordsScanner`](%gh-ic%/platform/indexing-impl/src/com/intellij/lang/cacheBuilder/DefaultWordsScanner.java) 确保扫描器实现是线程安全的。
请参阅 `FindUsagesProvider` 中的注释以获取更多信息。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleFindUsagesProvider.java" include-symbol="SimpleFindUsagesProvider"}

## 注册查找使用提供者 {id="register-the-find-usages-provider"}

`SimpleFindUsagesProvider` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.findUsagesProvider"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.findUsagesProvider
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleFindUsagesProvider"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

IDE 现在支持 [查找用法](https://www.jetbrains.com/help/idea/find-highlight-usages.html) 为任何具有引用的属性提供查找使用功能：

![查找用法](find_usages.png)
