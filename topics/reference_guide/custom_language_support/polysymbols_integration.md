<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Poly Symbols 与语言特性集成
<primary-label ref="2025.2"/>

<link-summary>如何将 Poly Symbols 与特定语言特性集成。</link-summary>

IDE 为 Poly Symbols 与 HTML、CSS、JavaScript、TypeScript 等主要语言特性集成提供了内置支持。
静态符号的贡献可以通过 Web Types 或自定义元素清单（Custom Elements Manifest）实现。
通过源代码分析得到的动态符号，应通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 贡献。

符号贡献的概念与代码补全的工作方式类似。
平台运行多个代码补全贡献者，以构建特定代码位置下可用项的列表。
之后，该列表会显示给用户。
查询执行器则使用给定位置的贡献 [`PolySymbolScope`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolScope.kt) 列表，来列出所有可用符号、获取代码补全建议，或将名称与可用符号列表进行匹配。

实现应通过调用 `registrar` 参数方法来注册查询作用域提供者。
注册器充当构建器，但每次调用都会创建新实例，因此构建阶段可以被复用，例如：

```kotlin
registrar
  .inFile(AstroFileImpl::class.java)
  .inContext { it.framework == AstroFramework.ID }
  .apply {
    // Default scopes
    forAnyPsiLocationInFile()
      .contributeScopeProvider {
        mutableListOf(
          AstroFrontmatterScope(it.containingFile as AstroFile),
          AstroAvailableComponentsScope(it.project)
        )
      }

    // AstroStyleDefineVarsScope
    forPsiLocation(CssElement::class.java)
      .contributeScopeProvider { location ->
        location.parentOfType<XmlTag>()
          ?.takeIf {
            it.name.equals(HtmlUtil.STYLE_TAG_NAME, ignoreCase = true)
          }
          ?.let { listOf(AstroStyleDefineVarsScope(it)) }
        ?: emptyList()
      }
  }
```

构建方法调用的顺序不会影响最终性能。
框架会以最高效的方式重新排列条件，以便将贡献者与代码中的位置进行匹配。

### 一个符号引用模式 {id="a-symbol-referencing-pattern"}

贡献符号的常见模式是使用引用模式将一种符号类型映射到另一种符号类型。
假设一个插件可以生成一个表示消息包文件属性键的符号列表。
这些符号可以具有一个带限定类型的名称：`message-bundle/properties`。
假设这些消息包属性可以作为字符串字面量参数用于某些 Java 方法调用。
一个作用域贡献者将提供一个包含所有 `properties` 符号的作用域，以及一个具有引用模式的符号，该模式将从 `message-bundle/properties` 映射到 ` java/string-literals ` 类型。
定义此类符号的一种便捷方式是使用 `ReferencingPolySymbol`。

因此，在代码的某个位置，所有提供的消息包属性都应被视为可能的字符串字面量值。
采用这种方法，符号贡献者可以抽象掉在特定语言中注册补全提供者或引用提供者的实际实现细节，专注于构建符号模型。

## 支持的语言特性 {id="supported-language-features"}

### HTML

#### 元素 {id="html-elements"}
{#html-elements}

**命名空间**：`html`

**类型**：`elements`

表示可用 HTML 元素的 Poly Symbol。
HTML 元素符号可以静态贡献或动态贡献（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- [`HtmlTag`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/html/HtmlTag.java) - Poly Symbol 应表示可用的 HTML 元素。
  在构建作用域时，不应考虑 HTML 标签的实际名称。
- `CssElement`- Poly Symbols 应表示特定 CSS 文件中可用的 HTML 元素。

匹配到的 Poly Symbol 标签被用作匹配该标签 HTML 属性的范围。

#### 属性 {id="html-attributes"}
{#html-attributes}

**命名空间**：`html`

**类型**：`attributes`

Poly Symbols 表示可用的 HTML 属性。
HTML 属性符号可以静态贡献或动态贡献（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。
如果包含的标签匹配到一个 Poly Symbol，则该标签被添加到属性匹配的范围中。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- [`XmlAttribute`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlAttribute.java)- Poly Symbols 应表示用于匹配的可用 HTML 属性。
  在构建范围时，不应考虑 HTML 属性的实际名称。
  然而，在构建范围时可以考虑父级 HTML 标签和其他属性。
- [`HtmlTag`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/html/HtmlTag.java)- Poly Symbols 应表示用于匹配的可用 HTML 属性。
  在构建范围时可以考虑 HTML 标签和其他属性。

为 `PolySymbol` 修饰符提供专用支持：
- `required` - 如果存在，当属性缺失时将显示警告。
  不适用于 `virtual` 属性。
- `optional` - 在 `PolySymbolMatch` 修饰符合并过程中，最终集合中仅会存在 `required` 和 `optional` 修饰符之一。
  `optional` 修饰符可用于强制属性不为 `required`。
- `virtual` - 指定由 Web 框架使用的虚拟属性。
  通常在模板编译期间使用，最终 DOM 中不会包含这些属性。

针对 `PolySymbol` `get` 属性的专用支持：
- `HtmlAttributeValueProperty` - 一种特殊属性，用于支持表示 HTML 属性的符号。
  它可以指定类型（`plain`, `expression`, `no-value`）、类型（`boolean`, `number`, `string`, `enum`, `complex`, `of-match`）、属性值是否必需、默认值，以及在适当语言中值表达式的返回类型。
  如果 `COMPLEX` 类型被设置，则使用 `langType` 的值，如果 `OF_MATCH`，则使用 `symbol` 的类型。
  当在 PolySymbolMatch 中合并多个段的信息时，优先使用第一个非空的属性值。
  默认情况下——当属性是 `null` 时——属性值为普通类型且为必填项。

### CSS

#### 属性 {id="css-properties"}
{#css-properties}

**命名空间**：`css`

**类型**：`properties`

表示可用 CSS 属性的 Poly Symbols。
[自定义 CSS 属性（变量）](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties) 的名称应前缀以 `--`。
CSS 属性可以通过静态方式或动态方式（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）进行贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

在 CSS 文件中，匹配属性的额外作用域是从与包含规则集中的终端选择器匹配的 HTML 元素名称的 Poly Symbols 构建的。

在 HTML 元素 `style` 的属性值中，额外作用域是从与包含的 HTML 元素匹配的 Poly Symbols 构建的。

自定义属性（变量）引用（[`var()`](https://developer.mozilla.org/en-US/docs/Web/CSS/var) 函数的参数）的作用域构建方式与属性相同。
仅考虑名称以 `--` 开头的属性。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssDeclaration`- Poly Symbols 应表示可用于匹配的 CSS 属性。
  在构建作用域时，不应考虑 CSS 声明的实际名称。

#### 伪元素 {id="css-pseudo-elements"}
{#css-pseudo-elements}

**命名空间**：`css`

**类型**：`pseudo-elements`

表示可用 [CSS 伪元素](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-elements) 的 Poly Symbols。
符号名称*不应*以 `::` 开头。
CSS 伪元素可以通过静态方式或通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 动态贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

用于匹配伪元素的额外作用域是从匹配 HTML 元素名称（位于伪元素关键字前）的 Poly Symbols 构建的。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssPseudoSelector`- Poly Symbols 应表示可用于匹配的 CSS 伪元素。
  构建作用域时不应考虑 CSS 伪元素的实际名称。

可以使用 `CSS_PSEUDO_ELEMENTS_SYMBOL_QUERY_PATTERNS` 常量作为模式。

针对 `PolySymbol` `get` 属性的专用支持：
- `CssArgumentsProperty` - `true` 如果伪元素关键字接受参数。

#### 伪类 {id="css-pseudo-classes"}
{#css-pseudo-classes}

**命名空间**：`css`

**类型**：`pseudo-classes`

表示可用 [CSS 伪类](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes) 的 Poly Symbols。
符号名称*不应*以 `:` 开头。
CSS 伪类可以静态或动态（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

用于匹配伪类的额外作用域是从匹配 HTML 元素名称（位于伪类关键字前）的 Poly Symbols 构建的。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssPseudoSelector` - Poly Symbols 应表示可用于匹配的 CSS 伪类。
  构建作用域时不应考虑 CSS 伪类的实际名称。

可以使用 `CSS_PSEUDO_CLASSES_SYMBOL_QUERY_PATTERNS` 常量作为模式。

针对 `PolySymbol` `get` 属性的专用支持：
- `CssArgumentsProperty` - `true` 如果伪元素关键字接受参数。

#### 函数 {id="css-functions"}
{#css-functions}

**命名空间**：`css`

**类型**：`functions`

表示可用 [CSS 函数](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Functions) 的 Poly Symbols。
CSS 函数可以静态或动态（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

匹配函数的额外作用域是基于与 CSS 属性名匹配的 Poly Symbols 构建的，其值将被计算。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssFunction`- Poly Symbols 应表示可用于匹配的 CSS 函数。
  在构建作用域时，不应考虑 CSS 函数的实际名称。

可以使用 `CSS_FUNCTIONS_SYMBOL_QUERY_PATTERNS` 常量作为模式。

#### 类 {id="css-classes"}
{#css-classes}

**命名空间**：`css`

**类型**：`classes`

表示可用 CSS 类的 Poly Symbols。
符号名称*不应*以 `.` 开头。
CSS 类可以静态或动态（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

在 CSS 文件中，匹配类的额外作用域是基于匹配 HTML 元素名称（在 class 关键字前）的 Poly Symbols 构建的。

在 HTML 属性 `class` 中，匹配类的额外作用域是基于匹配包含的 HTML 元素名称的 Poly Symbols 构建的。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssClass`- Poly Symbols 应表示可用于匹配的 CSS 类。
  构建作用域时不应考虑 CSS 类的实际名称。
- [`XmlAttributeValue`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/xml/XmlAttributeValue.java) - Poly Symbol 应表示属性值中可匹配的 CSS 类。

可以使用 `CSS_CLASSES_SYMBOL_QUERY_PATTERNS` 常量作为模式。

#### 部分 {id="css-parts"}
{#css-parts}

**命名空间**：`css`

**类型**：`parts`

表示与 [CSS `::part`](https://developer.mozilla.org/en-US/docs/Web/CSS/::part) 伪元素匹配的 HTML 元素部分的 Poly Symbol。
CSS 部分可以静态或动态（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

在 CSS 文件中，会从匹配 `::part` 关键字前的 HTML 元素名称的 Poly Symbol 中构建额外的类匹配作用域。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `CssTermImpl` - Poly Symbol 应表示可匹配的 CSS 部分。
  构建作用域时不应考虑 CSS 部分的实际名称。

可以使用 `CSS_PARTS_SYMBOL_QUERY_PATTERNS` 常量作为模式。

### JavaScript

#### 字符串字面量 {id="js-string-literals"}
{#js-string-literals}

**命名空间**：`js`

**类型**：`string-literals`

表示特定位置中可用的 JavaScript 或 TypeScript 字符串字面量的 Poly Symbol。
仅通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 动态贡献的字符串字面量符号具有内置支持。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- a `JSLiteralExpression`
- 一个无限定的 `JSReferenceExpression`，其父级不是 `JSIndexedPropertyAccessExpression`，也不是 `JSCallExpression` 或 `JSProperty`

可以使用 `JS_STRING_LITERALS_SYMBOL_QUERY_PATTERNS` 常量作为模式。

#### 属性 {id="js-properties"}
{#js-properties}

**命名空间**：`js`

**类型**：`properties`

多态符号表示对象的属性，该对象是 JavaScript 或 TypeScript 表达式的结果。
仅通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 动态贡献的属性符号具有内置支持。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- `JSObjectLiteralExpression`- 多态符号应表示预期的属性
- `JSExpression`- 多态符号应表示表达式结果可用的属性。
  父表达式是 `JSReferenceExpression` 或 `JSIndexedPropertyAccessExpression`。

可以使用 `JS_PROPERTIES_SYMBOL_QUERY_PATTERNS` 常量作为模式。

为 `PolySymbol` 修饰符提供专用支持：
- `required`- JavaScript 属性被视为非可选
- `readonly`- JavaScript 属性被视为只读

针对 `PolySymbol` `get` 属性的专用支持：
- `JSTypeProperty`- 类型将在 JavaScript 类型评估器中作为属性的类型使用

#### 符号 {id="js-symbols"}
{#js-symbols}

**命名空间**：`js`

**类型**：`symbols`

多态符号表示 JavaScript 或 TypeScript 符号，这些符号可用于解析无限定的 JavaScript 引用表达式。
仅通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt) 动态贡献的符号具有内置支持。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- 一个无限定名的 `JSReferenceExpression`- Poly Symbols 应表示 JavaScript 引用可能解析到的符号。
  在构建作用域时，不应考虑实际名称的引用。

可以使用 `JS_SYMBOLS_SYMBOL_QUERY_PATTERNS` 常量作为模式。

针对 `PolySymbol` `get` 属性的专用支持：
- `JSTypeProperty`- 类型将在 JavaScript 类型评估器中作为符号的类型使用。
- `JsSymbolKindProperty`- 符号的种类，为 [`JsSymbolSymbolKind`](%gh-ic%/platform/polySymbols-web/src/com/intellij/polySymbols/js/JsSymbolSymbolKind.kt) 值之一。
  种类将用于在代码补全弹出窗口中渲染适当的图标。

  *与无限定引用解析的集成在 TypeScript 代码中不可用*

#### DOM 事件 {id="js-events"}
{#js-events}

**命名空间**：`js`

**类型**：`events`

表示可用 DOM 事件的 Poly Symbols。
DOM 事件可以通过静态方式或动态方式（通过 [`PolySymbolQueryScopeContributor`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryScopeContributor.kt)）贡献。
静态贡献的符号在全局范围内可用，具体取决于贡献的 Web Types 文件的上下文设置。

用于匹配 DOM 事件的额外作用域是从匹配封闭 HTML 元素名称的 Poly Symbols 构建的。

对于动态贡献，贡献者应使用以下 `PsiElement` 类进行注册：
- [`HtmlTag`](%gh-ic%/xml/xml-psi-api/src/com/intellij/psi/html/HtmlTag.java) - Poly Symbol 应表示可用于匹配的 DOM 事件。
