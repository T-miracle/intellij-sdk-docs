<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 后缀补全

<link-summary>后缀补全允许在不将光标移回的情况下，生成或包装现有代码为额外的构造。</link-summary>

<tldr>

**产品帮助**：[后缀补全](https://www.jetbrains.com/help/idea/auto-completing-code.html#postfix_completion)

</tldr>

后缀补全功能允许开发者在表达式后直接输入模板缩写，将代码片段包装进预定义的模板中，并展开或修改该片段。
它使开发者无需手动输入重复或复杂的代码，或帮助更快地生成代码，例如通常在编写代码片段时，无需将光标向后移动，即可直接将其包裹在所需代码块中。

考虑一种情况，开发者对当前 Java 项目 API 不熟悉，不清楚如何为他们想要输入的表达式结果命名变量。
后缀补全功能允许用户先编写表达式，然后通过在表达式末尾添加后缀模板缩写，生成带有建议名称的变量赋值。

假设用户输入了以下 Java 代码：

```java
void confirmOrder(Cart cart) {
  cart.getDeliveryType().getDeliveryCost()<caret>
}
```

为了避免将光标移动到行首，用户可以快速通过添加 `.var` 后缀缩写并展开模板来创建变量赋值：

```java
void confirmOrder(Cart cart) {
  cart.getDeliveryType().getDeliveryCost().var<ENTER>
}
```

当模板被应用时，上述代码会被展开为：

```java
void confirmOrder(Cart cart) {
  Money deliveryCost = cart.getDeliveryType().getDeliveryCost();<caret>
}
```

此外，用户可以从名称建议弹窗中选择最合适的变量名。

这些部分描述了如何在插件中实现后缀模板及其相关构建模块：
- [](postfix_templates.md)
- [](advanced_postfix_templates.md)
