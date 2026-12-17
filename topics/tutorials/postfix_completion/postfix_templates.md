<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 后缀模板

<link-summary>后缀模板实现了在不将光标退回原位置的情况下，对现有代码进行修改或包装的可能。</link-summary>

IntelliJ 平台允许插件为支持的语言、框架或库提供自定义后缀模板。

为现有或自定义语言提供自定义后缀模板时，需注册一个
[`PostfixTemplateProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplateProvider.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.codeInsight.template.postfixTemplateProvider"/></include> 中。

`PostfixTemplateProvider` 扩展包含扩展的模板列表，这些模板用于增强
[`PostfixTemplate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplate.java)
类。
在代码补全机制中，会查询当前语言注册的所有后缀模板提供者以获取其模板。
当前上下文中所有启用且适用的模板都将被添加到补全弹出项集合中。

**示例：**
- [`JavaPostfixTemplateProvider`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/JavaPostfixTemplateProvider.java) 提供 Java 后缀模板
- [`PyPostfixTemplateProvider`](%gh-ic%/python/src/com/jetbrains/python/codeInsight/postfix/PyPostfixTemplateProvider.java) 提供 Python 后缀模板

## 后缀模板实现 {id="postfix-templates-implementation"}

创建后缀模板最简单的方式是扩展类并实现关键方法：
[`PostfixTemplate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplate.java)
类和实现关键方法：
- `boolean isApplicable()` 判断模板是否可以在参数描述的上下文中使用
- `void expand()` 在编辑器中插入模板内容

**示例：**
- [`InstanceofExpressionPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/InstanceofExpressionPostfixTemplate.java) 用 _instanceof_ 检查包围一个表达式
- [`TryWithResourcesPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/TryWithResourcesPostfixTemplate.java) 将选中的表达式包装在 _try-with-resources_ 块中

> 请参阅 [](advanced_postfix_templates.md) 部分以了解如何实现具有更高级功能和编辑可能性的后缀模板。
>
{style="note"}

## 后缀模板说明 {id="postfix-template-description"}

所有后缀模板都必须提供描述和示例，展示模板展开前后的代码。
描述模板的文件必须放置在插件的 <path>resources</path> 中的 <path>postfixTemplates/\$TEMPLATE_NAME\$</path> 目录下，其中 _\$TEMPLATE_NAME\$_ 目录名必须与模板类的简单名称相匹配，
例如 对于在 `com.example.IntroduceVariablePostfixTemplate` 中实现的模板，目录名称应命名为 <path>IntroduceVariablePostfixTemplate</path>。

通过创建 <path>description.html</path> 文件来提供模板目的和上下文细节的说明。

通过相应的 <path>before.\$EXTENSION\$.template</path> 和 <path>after.\$EXTENSION\$.template</path> 文件来提供展示模板在“展开前”和“展开后”状态的代码片段。
_\$EXTENSION\$_ 占位符应替换为模板语言的扩展名，例如<path>before.kt.template</path> 用于 Kotlin 模板。

> 如果插件项目是多模块结构，并且将资源合并为单个 JAR 文件，请确保所有模板描述文件具有唯一名称或路径。
> 否则，仅最后一个打包的描述文件将在分发包中存在。
>
{style="warning"}

> 请参阅 [](providing_translations.md#bundled-translations) 部分以了解如何在插件中提供后缀模板描述的翻译。

示例文件中的代码片段可以使用 `<spot>` 标记，该标记应包围最重要的代码部分，例如表达式以展开后光标的位置。
标记部分将在 <ui-path>Settings | Editor | General | Postfix Completion</ui-path> 设置页面中高亮显示，使用户更容易理解模板是如何展开的，例如：
- <path>before.java.template</path>:
  ```java
  <spot>cart.getProducts()</spot>.var
  ```

- <path>after.java.template</path>:
  ```java
  List<Product> products = cart.getProducts();<spot></spot>
  ```

模板示例文件也可以使用 `$key` 占位符，该占位符在预览 UI 中会被实际的模板键替换，例如例如一个具有 `var` 键的模板：

<compare first-title="源内容" second-title="渲染效果">

```java
cart.getProducts()$key
```

```java
cart.getProducts().var
```

</compare>

后缀模板类的边栏图标可用来导航至插件资源中的相应描述文件和前后文件。

**示例：**
[`TryWithResourcesPostfixTemplate`](%gh-ic%/java/java-impl/resources/postfixTemplates/TryWithResourcesPostfixTemplate)
包含描述文件的目录用于
[`TryWithResourcesPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/TryWithResourcesPostfixTemplate.java)
模板。
