<!-- Copyright 2000-2023 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 高级后缀模板

<link-summary>高级后缀模板提供了额外功能，如编辑选项、表达式选择器等。</link-summary>

虽然 [简单模板](postfix_templates.md) 可以通过直接扩展
[`PostfixTemplate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplate.java)
类来处理，但更高级的模板需要额外功能，例如选择模板应应用到的表达式或编辑模板内容。
IntelliJ 平台提供了基础类，以简化高级模板功能的实现。

## 带表达式选择器的后缀模板 {id="postfix-templates-with-expression-selector"}

在某些上下文中，模板应应用到哪个表达式并不明显。
考虑以下 Java 代码，末尾带有 `var` 后缀模板：

```java
order.calculateWeight() > getMaxWeight(order.getDeliveryType()).var
```

在上述代码中，后缀模板可以应用于 `getMaxWeight()` 方法调用以及整个比较表达式，具体取决于用户的意图。
后缀模板的实现可以自动将模板应用到最顶层或最近适用的表达式上，但将表达式选择权留给用户是合理的。

基于模板语法的后缀模板可通过实现
[`PostfixTemplateWithExpressionSelector`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplateWithExpressionSelector.java)
以及
[`PostfixTemplateExpressionSelector`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplateExpressionSelector.java)
类来实现。

**示例：**
[`IntroduceFieldPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/IntroduceFieldPostfixTemplate.java)
引入了一个 Java 类字段，允许在当前偏移位置选择其中一个非 void 表达式。

## 基于实时模板语法的后缀模板 {id="live-template-syntax-based-postfix-templates"}

基于 IntelliJ 平台的 IDE 提供了 [实时模板](https://www.jetbrains.com/help/idea/using-live-templates.html) 功能。
它允许定义包含动态表达式的模板文本，根据上下文将这些表达式替换为实际值。
如果实现的后缀模板的展开行为可以通过实时模板语法实现，那么扩展该功能将比编程实现展开行为要简单得多。
[`StringBasedPostfixTemplate`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/StringBasedPostfixTemplate.java)
而不是通过编程方式实现展开行为。

**示例：** [`StreamPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/StreamPostfixTemplate.java) 将数组表达式包裹在 `Arrays.stream()` 方法中。

> 请参阅 SDK 文档中的 [](live_templates.md) 部分，了解如何在插件中实现实时模板功能。
>
{style="note"}

## 可编辑的后缀模板 {id="editable-postfix-templates"}

所有返回 `true` 的后缀模板从该
[`PostfixTemplate.isEditable()`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplate.java)
方法并具有一个以 `.`（点）开头的键可以被编辑。
在最简单的情况下，只能编辑模板的名称。
为了提供更高级的编辑功能，例如在设置对话框中创建新模板、编辑模板内容、变量、表达式条件等，插件必须实现相关的
[`PostfixTemplateProvider's`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplateProvider.java)
方法：

- `PostfixTemplateProvider.createEditor()` - 返回一个实例的
  [`PostfixTemplateEditor`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/editable/PostfixTemplateEditor.java)
  负责为特定模板构建 UI 设置并从本 UI 提供的设置中创建模板的类。
  编辑器 UI 可能包含除文本编辑器之外的设置控件，例如列表、复选框等。
- `PostfixTemplateProvider.writeExternalTemplate()` 和 `readExternalTemplate()` - 将给定的模板序列化/反序列化为 XML 元素。
  序列化的模板数据存储在的
  [`PostfixTemplateStorage`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/settings/PostfixTemplateStorage.java)
  [持久化组件](persisting_state_of_components.md).

从头实现模板、编辑器和序列化方法是一项繁琐的任务，因此 IntelliJ 平台提供了类来帮助实现可编辑的模板：
- [`EditablePostfixTemplateWithMultipleExpressions`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/editable/EditablePostfixTemplateWithMultipleExpressions.java)
  用于可编辑模板，带有表达式选择器和限制适用上下文的条件。
  类似于 [](#live-template-syntax-based-postfix-templates)，它是基于文本的，并使用相同的实时模板语法。
- [`PostfixTemplateEditorBase`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/settings/PostfixTemplateEditorBase.java)
  用于实现常见编辑功能的编辑器，例如编辑内容、表达式条件，或使用最顶层表达式进行模板展开。
- 工具类
  [`PostfixTemplatesUtils`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/PostfixTemplatesUtils.java)
  提供与可编辑模板数据序列化相关的方法

**示例：**
- [`JavaPostfixTemplateProvider`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/JavaPostfixTemplateProvider.java)
  提供 Java 可编辑模板
- [`JavaPostfixTemplateEditor`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/editable/JavaPostfixTemplateEditor.java)
  实现 Java 可编辑模板的编辑器
- [`ObjectsRequireNonNullPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/ObjectsRequireNonNullPostfixTemplate.java)
  实现将所选表达式包装在 `Objects.requireNonNull()` 方法中的模板

## 包围后缀模板 {id="surround-postfix-templates"}

现有
[`Surrounder`](%gh-ic%/platform/lang-api/src/com/intellij/lang/surroundWith/Surrounder.java)
实现 [](surround_with.md) 功能以调用 <ui-path>Code | Surround With...</ui-path> 操作的代码可以被重用，通过扩展
[`SurroundPostfixTemplateBase`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/template/postfix/templates/SurroundPostfixTemplateBase.java)
扩展类并从 `getSurrounder()` 方法返回包装对象，以用于后缀补全。

**示例：**
[`NotNullCheckPostfixTemplate`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/template/postfix/templates/NotNullCheckPostfixTemplate.java)
用一个 `if` 语句将选中的表达式包围起来，该语句检查表达式是否为 `null`。
