<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PhpStorm 2020.2 中不兼容的 PHP OpenAPI 变更

<link-summary>2020.2 版本中已知的PHP Open API 不兼容变更列表。</link-summary>

## 联合类型支持 {id="union-types-support"}
PhpStorm 在 2020.2 版本中引入了对 [PHP 联合类型](https://wiki.php.net/rfc/union_types_v2) 的支持，这导致了一些 不兼容的 PSI 变更。

在早期版本中，参数、属性和返回类型的类型提示解析不一致：
* 返回类型使用了一个独立的 `PhpReturnType` 包装元素，其中包含空值性问号和实际类型类引用。
* 参数和属性未使用包装元素：类引用和空值性问号是 `Parameter` 或 `CLASS_FIELDS` 的普通子元素。

自 PhpStorm2020.2版本起，带有问号的类引用被统一包装到 `PhpTypeDeclaration` 元素中，该元素是 `PhpReturnType`、`PhpFieldType` 和 `PhpParameterType` 的父元素。

如果现有代码直接从父元素获取类引用，现在必须先获取 `PhpTypeDeclaration`，然后调用 `PhpTypeDeclaration#getClassReferences()`。

在2020.2版本之前：

```java
private void handleParameterBefore(Parameter parameter) {
  ClassReference classReference = PsiTreeUtil.getChildOfType(parameter, ClassReference.class);
  handleReference(classReference);
}
```

在2020.2版本之后：

```java
private void handleParameterAfter(Parameter parameter) {
  PhpTypeDeclaration typeDeclaration = PsiTreeUtil.getChildOfType(parameter, PhpTypeDeclaration.class);
  for (ClassReference classReference : typeDeclaration.getClassReferences()) {
    handleReference(classReference);
  }
}
```

## 已弃用 `PhpReturnType.getClassReference()` {id="deprecated-phpreturntypegetclassreference"}
自 PhpStorm2020.2版本起，`PhpReturnType.getClassReference()` 已被弃用，因为可能存在多个类引用。
此方法也变为可空，因为在早期版本中，不完整的 `?` 类型会被解析为问号，但现在它被解析为 `PhpTypeDeclaration` 并带有空的 `getClassReferences()`。

在2020.2版本之前：

```java
private void handleReturnTypeBefore(PhpReturnType returnType) {
  ClassReference classReference = returnType.getClassReference();
  handleReference(classReference);
}
```

在2020.2版本之后：

```java
private void handleReturnTypeAfter(PhpReturnType returnType) {
  for (ClassReference classReference : returnType.getClassReferences()) {
    handleReference(classReference);
  }
}
```
