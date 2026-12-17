<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 代码文档

<tldr>

**产品帮助**：[快速文档](https://www.jetbrains.com/help/idea/viewing-reference-information.html#inline-quick-documentation)

</tldr>

<link-summary>编辑器内代码元素的文档说明。</link-summary>

快速文档通过在编辑器中显示类、函数或方法的文档说明，例如
插件作者实现
[`DocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/DocumentationProvider.java)
以展示特定 [PSI 元素](psi_elements.md) 的文档说明。

`DocumentationProvider` 的实现可以注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.documentationProvider"/></include>
或者在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.documentationProvider"/></include> 中。
当创建针对特定语言的文档时，建议使用后者，因为注册为 `com.intellij.lang.documentationProvider` 的提供者只会对来自该语言的元素被调用。
这是他们在注册扩展点时需要 `language` 属性的原因，位于 <path>[plugin.xml](plugin_configuration_file.md)</path> 中。
更大的背景是，文档提供者共存，如果同一元素有多个提供者，
那么第一个返回值不同于 `null` 的提供者将获胜。

尽管不被推荐，但可以通过在注册扩展时使用 `order` 属性来影响文档提供者的顺序。
例如，PythonCore[`plugin.xml`](%gh-ic%/python/pluginCore/resources/META-INF/plugin.xml) 使用以下方式在默认提供者（注册时使用 `id="pythonDocumentationProvider"`）之前调用外部文档提供者：

```xml
<lang.documentationProvider
  language="Python"
  implementationClass="com.jetbrains.python.documentation.PythonExternalDocumentationProvider"
  order="before pythonDocumentationProvider"/>
```

关于如何实现一个 `DocumentationProvider` 的详细说明，请参阅 [自定义语言支持](documentation.md)
部分和 [自定义语言支持教程](documentation_provider.md) 中的描述。
