<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# DOM 高亮与解析

<link-summary>在基于 DOM 的 XML 文件中进行错误高亮，并在 DOM 元素之间解析引用。</link-summary>

DOM 为由 [DOM 模型](defining_dom_model.md) 描述的 XML 文件提供代码洞察：
基于模型的错误高亮，以及在模型元素之间进行解析、补全、查找使用、重命名等重构操作。

## 高亮注解 {id="highlighting-annotations"}

DOM 支持基于添加到 DOM 元素的注解进行错误检查和高亮（请注意，这与 Java 注解不同）。
（不要与 Java 注解混淆）。
实现 `DomElementsAnnotator`
并从重写 `DomFileDescription.createAnnotator()` 方法中返回其实例。
在 `DomElementsAnnotator.annotate(DomElement element, DomElementsProblemsHolder annotator)` 中，
通过 [`DomElementsProblemsHolder.createProblem()`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/highlighting/DomElementsProblemsHolder.java) 报告元素子树中的所有错误和警告。

## 自动高亮 {id="automatic-highlighting"}

一个扩展 [`BasicDomElementsInspection`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/highlighting/BasicDomElementsInspection.java) 的检查会自动高亮以下错误：

- [`@Required`](defining_dom_model.md#required-children) 元素缺失或文本为空
- 无法由 `Converter` 转换的 XML 值
- 非唯一名称，而它必须是唯一的

最后一项检查需要在名称获取器上添加 [`@NameValue`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/NameValue.java) 注解。
它使用 `DomFileDescription.getIdentityScope()` 方法获取定义根作用域的元素，该作用域中名称必须唯一。

为抑制拼写检查，请在DOM元素上添加 [`@NoSpellchecking`](%gh-ic%/spellchecker/src/com/intellij/spellchecker/xml/NoSpellchecking.java) 注解。

## 解析 {id="resolving"}

[`GenericDomValue<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericDomValue.java) 及其子接口 [`GenericAttributeValue<T>`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/GenericAttributeValue.java) 接受任何类作为 `T`。
例如，`GenericDomValue<PsiClass>` 可以被解释为对一个类的引用。
通常情况下，这样的值可以被视为类 `T` 的对象引用。
这对于字符串或枚举类型来说并不太有用，但该思想适用于 DOM 元素。
XML 通常在一处声明一个对象，并在标签或属性值中另处引用它。
为了建模这种引用，可以声明一个类似 `GenericValue<MyDomElement> getMyDomElementReference()` 的方法，
并指定一个转换器，该转换器根据 `GenericDomValue` 中指定的名称在模型中查找 `MyDomElement` 的实例。

DOM 已内置提供此类转换器：`DomResolveConverter`。
引用获取方法不需要任何注解，因为 DOM 会自动解析名称。
它根据注有 `@NameValue` 的方法返回的名称来搜索元素。
`DomResolveConverter` 构造函数接受一个参数，因此该类无法在 [`@Convert`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Convert.java) 注解中被引用，但其子类可以。
为显式解析对一个 [`DomElement`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/DomElement.java) 模型范围内的引用，使用 [`@Resolve`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Resolve.java) 注解，并将其参数化为目标类。
解析范围来自 `DomFileDescription.getResolveScope()`。

在 DOM 中的自动解析也提供了 XML 编辑器中的代码洞察：错误高亮、补全、查找使用、重命名重构。
未解析的引用会被高亮并补全。
为了在自定义转换器中提供这种代码洞察，
扩展 [`ResolvingConverter`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/ResolvingConverter.java)
而不是 [`Converter`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/Converter.java)。
其 `getVariants()` 方法必须返回引用可解析到的所有目标，
与 [`PsiReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java) 类似。

为了根据其他值（例如在兄弟或父元素中）或运行时条件（例如库的存在或版本）选择 `Converter`，使用 [`WrappingConverter`](%gh-ic%/xml/dom-openapi/src/com/intellij/util/xml/WrappingConverter.java)。
参阅 [`GenericDomValueConvertersRegistry`](%gh-ic%/java/openapi/src/com/intellij/util/xml/converters/values/GenericDomValueConvertersRegistry.java) 以管理可扩展的转换器注册表。
