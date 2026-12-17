<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 实时模板

<link-summary>实时模板支持概述。</link-summary>

<tldr>

**产品帮助**：[实时模板](https://www.jetbrains.com/help/idea/using-live-templates.html)

</tldr>

*实时模板* 是可定制的规则，允许开发者用缩写形式表示重复的文本模式，或在编辑器中用重复的构造包围代码片段。

当用户输入指定的缩写后跟一个可配置的 *扩展键*（通常为 <shortcut>Tab</shortcut>）时，IDE 会将前面的输入序列转换为其完整长度的输出，并更新光标位置。

例如，考虑一个 Java `for` 循环。
通常，最终用户需要输入 `for (int i = 0; i < 10; i++) {<Enter><Tab><Enter><Enter>}<Up>`。
此模式可缩短为 `fori<Tab>`，其余内容将被展开，形成以下结构：

```java
for (int i = [|]; i < []; i++) {
  []
}
```

当用户完成 `for` 循环的每一部分并按下 `Tab` 时，光标会移动到编辑器中的下一个位置。

实时模板的另一个使用场景是围绕选中的代码添加额外的构造。
当用户选中一段代码并调用 <ui-path>Code | Surround With...</ui-path> 操作，从列表中选择模板时，该代码将被包裹在模板定义的内容中。

考虑以下 Java 方法，其中 `<selection>` 处为选中片段：

```java
public void testMethod() {
  <selection>getActions()</selection>
}
```

调用 <ui-path>Code | Surround With...</ui-path> 操作并选择 <control>Iterate Iterable or array</control> 模板将把代码转换为：

```java
public void testMethod() {
  for (Action action : getActions()) {
    <cursor>
  }
}
```

> 请参阅 [](surround_with.md) 部分以了解如何实现更高级的代码周围内容。
>
{style="note"}

关于创建自定义实时模板的更多信息，请参阅 [对应的文档](https://www.jetbrains.com/idea/help/creating-and-editing-live-templates.html)。

这些部分描述了如何将实时模板及其相关构建模块添加到插件中。
 * [](providing_live_templates.md)
   * [](live_templates_configuration_file.md)
 * [](creating_live_template_functions.md)
