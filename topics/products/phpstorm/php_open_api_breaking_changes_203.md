<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PhpStorm 2020.3 中不兼容的 PHP OpenAPI 变更

<link-summary>2020.3 版本中已知的不兼容 PHP Open API 变更列表。</link-summary>

## PHP 8 支持 {id="php-8-support"}
PhpStorm 2020.3 引入了对即将发布的 PHP 8 的支持，这导致了 PhpStorm 内部的若干显著变化。

### 抛出表达式 {id="throw-expression"}
在 PHP 8 中，[抛出表达式已转换为语句](https://wiki.php.net/rfc/throw_expression) 已引入，因此现在可以用于箭头函数和合并及三元表达式中。

引入了以下变更：
* PSI 元素 `com.jetbrains.php.lang.psi.elements.PhpThrow` 现已弃用，取而代之的是新的 PSI 元素 `com.jetbrains.php.lang.psi.elements.PhpThrowExpression`。

* 优先使用 `PhpThrowExpression`，因为此类表达式可以在更多位置出现。

* `PhpThrow`PSI 布局已更改：现在是一个 `Statement`，其仅有一个子元素 `PhpThrowExpression`。`PhpThrow#getArgument` 目前会委托给 `PhpThrowExpression#getArgument`。

* 在 PhpStorm2020.2 版本中，`PhpThrow` 将被移除，并替换为 `StatementImpl`。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54357) 以获取详细信息。

### 参数列表中的尾随逗号 {id="trailing-comma-in-parameter-lists"}
之前仅在参数列表的参数列表中支持，即 [参数列表中现在可以使用尾随逗号](https://wiki.php.net/rfc/trailing_comma_in_parameter_list)。

引入了以下变更：
* 参数列表的最后一个 PSI 元素现在可以是 `PhpTokenTypes.opCOMMA`。这可能会影响获取最后一个参数：以前 `ParameterList` 的最后一个 PSI 元素始终是参数，但现在它也可能是一个逗号。

* 如果插件使用 `PsiElement.getLastChild()` 获取最后一个参数，现在建议改用通过 `ParameterList.getParameter(int)` 按索引获取参数。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54481) 以获取详细信息。

### 非捕获异常 {id="non-capturing-catches"}
通过此 PHP 8 的变更，现在可以使用 [而且无需将其捕获到变量中](https://wiki.php.net/rfc/non-capturing_catches) 捕获异常。

引入了以下变更：
* `Catch` 内部现在可能没有变量。
  用于返回变量的方法 `Catch.getException()` 的 `@Nullable` 注解已经存在。
  然而，如果插件以不同方式从 `Catch` 获取变量，或忽略 `@Nullable` 注解，必须在 PHP 8.0 中有效处理这种情况。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54484) 以获取详细信息。

### 构造函数属性推广 {id="constructor-property-promotion"}
新的简写语法允许通过 [“提升”构造函数参数](https://wiki.php.net/rfc/constructor_promotion) 定义类属性，并指定访问修饰符（`public`、`protected` 或 `private`）。

引入了以下变更：
* `com.jetbrains.php.lang.psi.elements.Parameter` 现在可以包含一个 `com.jetbrains.php.lang.lexer.PhpTokenTypes#tsVARIABLE_MODIFIERS` 作为子元素。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54485) 以获取详细信息。

### 空安全运算符 {id="nullsafe-operator"}
[新的空安全运算符](https://wiki.php.net/rfc/nullsafe_operator) `?->` 支持完全短路，允许将空合并行为应用于方法调用，从而消除额外的空值检查。

引入了以下变更：
* `com.jetbrains.php.lang.psi.elements.MemberReference` 现在在类引用和 `com.jetbrains.php.lang.lexer.PhpTokenTypes#ARROW` 之间可选地包含一个子元素 `com.jetbrains.php.lang.lexer.PhpTokenTypes#opQUEST`。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54639) 以获取详细信息。

### 命名参数 {id="named-parameters"}
使用 [命名参数](https://wiki.php.net/rfc/named_params) 时，可以根据参数名称而非位置向函数传递参数。

引入了以下变更：
* `com.jetbrains.php.lang.psi.elements.ParameterList` 在调用位置的布局已更改。
  以前是逗号分隔的参数列表；现在每个参数可以有可选的前驱兄弟：`com.jetbrains.php.lang.lexer.PhpTokenTypes#IDENTIFIER` 和 `com.jetbrains.php.lang.lexer.PhpTokenTypesopCOLON`。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54640) 以获取详细信息。

### 属性 {id="attributes"}
使用 [属性](https://wiki.php.net/rfc/attributes_v2)，可以为类、属性、函数、方法、参数和常量的声明提供结构化、语法化的元数据。

引入了以下变更：
* 新增了 PSI 元素 `PhpAttribute` 和 `PhpAttributesList`。

* 可能属性的所有者（`com.jetbrains.php.lang.psi.elements.Function`、`com.jetbrains.php.lang.psi.elements.Parameter` 等）现在可以拥有零个或多个 `PhpAttributesList` 作为第一个子元素。
  这意味着现在不能假设 `PhpPsiElement#getFirstChild` 会返回某个词法单元。
  优先通过 `IElementType` 手动查找所需的词法单元。

* 如果某个命名元素的 PHPDoc 注释前面有 `PhpAttribute`，它将不再是命名元素的兄弟节点，而是其子节点。
  优先使用 `PhpNamedElement#getDocComment`（该元素已更新以反映变更）而不是手动查找 PHPDoc 注释。

* 某些元素的存根树结构已发生变化。
  如果这在插件中引起问题，请考虑使用更高层次的设施或 [联系技术支持](https://www.jetbrains.com/help/phpstorm/getting-started.html#contact-support) 获取额外帮助。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-53163) 以获取详细信息。

### 匹配表达式 {id="match-expression"}
新的 [匹配表达式](https://wiki.php.net/rfc/match_expression_v2) 提供与 `switch` 相似的功能，但语义更安全，并且可以返回值。

引入了以下变更：
* 新的 PSI 元素：`PhpMatchExpression` 和 `PhpMatchArm`。

* 通过 `PhpMatchExpression#getMatchArms()` 获取匹配臂列表。默认匹配臂不包含在该列表中，而是通过调用 `PhpMatchExpression#getDefaultMatchArm()` 获取。

* 每个 `PhpMatchArm` 通过 `PhpMatchArm#getConditions()` 提供一组条件。默认匹配分支的方法返回空列表。

* 匹配分支体表达式通过调用 `PhpMatchArm#getBodyExpression()` 获取。

请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/WI-54356) 以获取详细信息。

## Twig 支持变更 {id="twig-support-changes"}
引入了以下变更：
* Twig 变量和字段的 PSI 布局已更改。
  之前，Twig 变量和字段被解析为 `PsiIdentifier`；现在它们被封装到新的 PSI 元素：`TwigVariable` 和 `TwigField` 中。

* `TwigField` 可以嵌套，并可能包含变量或其他字段。
