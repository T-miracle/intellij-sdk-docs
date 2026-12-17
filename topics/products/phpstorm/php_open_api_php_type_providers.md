<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PHP 类型提供者

<link-summary>为 PHP 类型推断机制提供元素类型信息。</link-summary>

PhpStorm 中的类型推断建立在类型提供者之上，
每个提供者负责推断特定 PSI 元素的类型。
例如，`com.jetbrains.php.lang.psi.resolve.types.PhpArrayAccessTP` 负责推断像 `$arr[10]` 这样的表达式的类型。
这样的提供者有数十个，它们会依次工作，在需要时提供类型信息。

所有提供者都继承自 `com.jetbrains.php.lang.psi.resolve.types.PhpTypeProvider4`，
并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.jetbrains.php.typeProvider4"/></include> 中。

## PhpStorm 中的类型 {id="types-in-phpstorm"}

类型推断的第一阶段发生在索引阶段。
在此阶段，PhpStorm 会调用每个类型提供者的 `PhpTypeProvider4.getType()`。
PhpStorm 仅能访问当前文件的本地信息，无法使用其他文件以及索引中的信息，因为此时索引尚未构建。
有时，它能从这些信息中推导出确切的类型，但在其他情况下这是不可能的，因为 PhpStorm 需要来自其他文件的信息。

由于这一点，PhpStorm 中存在两种类型的类型：

- 完整类型
- 不完整类型

### 完整类型 {id="complete-types"}

完整类型是指仅基于当前文件的本地信息即可精确确定的类型。

```php
<?php

$a = 100;
```

赋值给 `$a` 变量的表达式的类型是完整类型 `int`，因为 PhpStorm 可以明确推断出数值字面量的类型是 `int`。

```php
<?php

function foo(string $a): string {
  echo $a;
}
```

在这里，由于 `$a` 参数具有 `string` 类型的提示，PhpStorm 可以推断出完整类型 `string`。

### 不完整类型 {id="incomplete-types"}

不完整类型是指需要从项目中其他文件获取额外信息才能确定的类型。

考虑两个文件：

<path>foo.php</path>:

```php
<?php

function foo(): string {
  return "Hello World!";
}
```

<path>main.php</path>:

```php
<?php

$a = foo();
echo $a;
```

在 <path>main.php</path> 文件中，调用了 `foo()`，该定义位于另一个 <path>foo.php</path> 文件中。
由于这一点，PhpStorm 在索引阶段无法推断 `$a` 变量的类型，因为它依赖于另一个文件中 `foo()` 的定义。

在这种情况下，PhpStorm 将创建一个不完整类型，在索引完成时会写入所有必要的信息以解析该类型。
在这种情况下，是被调用函数的名称，因此 PhpStorm 将创建一个不完整类型 `#F\foo`。

#### 不完整类型结构 {id="incomplete-types-structure"}

开始处有一个 `#` 字符，作为类型为不完整类型的标记。

其后是类型提供者的唯一键。
PhpStorm 使用该键来决定将不完整类型传递给哪个类型提供者以解析。

行的其余部分是编码的信息。
在上述示例中，这是函数的全限定名称。

PhpStorm 将在索引完成后进一步将创建的不完整类型传递以解析为完整类型。
它将选择 `PhpTypeProvider4` 实例，该实例的 `PhpTypeProvider4.getKey()` 等于 `#` 之后的字符。
换句话说，相同的提供者应提供以 `#`+`PhpTypeProvider4.getKey()` 调用结果开头的不完整类型，这将导致该类型在解析时被传递给同一个 `PhpTypeProvider4.complete()` 实例。

在索引过程中，PhpStorm 收集通过这种方式获得的所有元素类型信息，并将其存储在索引中。
当需要某个表达式的类型时，PhpStorm 会将索引阶段获得的不完整类型传递用于解析。

#### 不完整类型的解析 {id="incomplete-types-resolving"}

类型推断的第二阶段是全局不完整类型解析。
在此阶段，PhpStorm 会调用每个类型提供者的 `PhpTypeProvider4.complete()`。
所有不完整类型都会被传递给创建它们的提供者。
此时，PhpStorm 可以访问其他文件中的任何信息以解析不完整类型。

### 联合类型 {id="union-types"}

由于 PHP 是动态类型语言，在类型推断阶段 PhpStorm 可能会遇到类型为“一或另一”的情况。

例如：

```php
<?php

$a = 100;
if (rand(0, 10) > 5) {
  $a = "Hello World!";
}

$a; // (1)
```

在 (1) 中，变量 `$a` 的类型为 `int|string`，因为 PhpStorm 无法准确推断执行将进入哪个分支。

PhpStorm 将这些类型作为独立字符串存储在 [`PhpType`](#phptype) 中。
每个类型可以是完整或不完整类型。
在不完整类型的解析过程中，PhpStorm 会单独解析每个联合类型。

由于某些提供者可能为同一 PSI 元素返回类型，某些元素可能会出现联合类型。

## `PhpType`

PhpStorm 使用 `com.jetbrains.php.lang.psi.resolve.types.PhpType` 来处理类型。

要向其中添加类型，请使用 `add()`，它可以接受另一个 `PhpType` 或一个 `string`。

为了检查一个类型是否完整，请使用 `isComplete()`。

为了解决不完整的类型，请使用 `global()`。
此方法不应在索引期间使用，即不在 `PhpTypeProvider4.getType()` 内部调用。

### 如何从 PSI 获取 `PhpType`？ {id="how-to-get-phptype-from-psi"}

在 PhpStorm 中，具有类型的 PSI 元素实现 `com.jetbrains.php.lang.psi.elements.PhpTypedElement`。
为了获取元素的类型，请使用 `getType()`。

## `PhpTypeProvider4` 的实现 {id="phptypeprovider4-implementation"}

`PhpTypeProvider4` 的定义：

```java
/**
 * Extension point to implement to provide Type information on various PhpPsiElements.
 */
public interface PhpTypeProvider4 {
  ExtensionPointName<PhpTypeProvider4> EP_NAME = ExtensionPointName.create("com.jetbrains.php.typeProvider4");

  /**
   * @return Your custom signature key, i.e. "Я". Do not use any of PhpTypeSignatureKey.XXX constants though!
   */
  char getKey();

  /**
   * @param element to deduce type for - using only LOCAL info. <b>THIS IS MOST CRUCIAL ASPECT TO FOLLOW</b>
   * @return type for element, null if no insight. You can return a custom signature here to be later decoded by getBySignature.
   */
  @Nullable
  PhpType getType(PsiElement element);

  /**
   * @param expression to complete - Here you can use index lookups
   * @param project well so you can reach the PhpIndex based stuff
   * @return type for element, null if no insight. You can return a custom signature here to be later decoded by getBySignature.
   */
  @Nullable
  PhpType complete(String expression, Project project);

  /**
   * Here you can extend the signature lookups
   * @param expression Signature expression to decode. You can use PhpIndex.getBySignature() to look up expression internals.
   * @param visited Recursion guard: please pass this on into any phpIndex calls having same parameter
   * @param depth Recursion guard: please pass this on into any phpIndex calls having same parameter
   * @param project well so you can reach the PhpIndex
   * @return null if no match
   */
  Collection<? extends PhpNamedElement> getBySignature(String expression, Set<String> visited, int depth, Project project);

  default boolean emptyResultIsComplete() {
    return false;
  }

  @Internal
  default boolean interceptsNativeSignature() {
    return false;
  }

}
```

为了实现 `PhpTypeProvider4`，需要重写 4 个方法：

1. `getKey()` 返回一个字符，该字符将为该类型提供者是唯一的。
   这可以是任意字符，只要它是唯一的，例如 PhpStorm 使用象形文字。
   参阅 `com.jetbrains.php.lang.psi.resolve.types.PhpCharBasedTypeKey`。

   > 在选择提供者键时，请注意其他插件可能已经使用了该键。
   > 在这种情况下，会出现键重复的错误，导致两个插件工作异常。
   >
   {style="note"}

2. `getType()` 返回给定元素表达式的类型。
   它在索引阶段被调用，因此其实现**不能访问**索引中的任何信息，**必须**仅依赖本地信息。
   如果需要某些信息，则将所需数据打包成字符串，并返回基于该字符串的不完整类型（Incomplete type）。

3. `complete()` 将不完整类型（Incomplete type）解析为完整类型（Complete type）。
   所有不完整类型的字符串会依次传递给此方法，它应为这些字符串返回完整类型。

4. `getBySignature()` 提供额外的元素或引用。

可选地，重写 `emptyResultIsComplete()`，以指示由 `complete()` 返回的 `null` 是否为有效结果，这意味着 PhpStorm 不会将 `mixed` 添加到最终类型中。

## 示例实现 {id="example-implementation"}

本示例的目标是在 `setUp` 方法中处理字段引用时，如果所包含的类是 PHPUnit 类，则提供相应的类型。

### 定义一个 `PhpUnitFiledInitializedInSetUpMethodsTP` {id="define-a-phpunitfiledinitializedinsetupmethodstp"}

```java
import com.intellij.openapi.project.Project;
import com.intellij.psi.PsiElement;
import com.intellij.util.containers.MultiMap;
import com.jetbrains.php.PhpIndex;
import com.jetbrains.php.lang.psi.elements.*;
import com.jetbrains.php.lang.psi.elements.impl.PhpClassImpl;
import com.jetbrains.php.phpunit.PhpUnitUtil;
import org.jetbrains.annotations.NotNull;
import org.jetbrains.annotations.Nullable;

import java.util.Collection;
import java.util.Set;

public class PhpUnitFiledInitializedInSetUpMethodsTP implements PhpTypeProvider4 {

  @Override
  public char getKey() {
    return 'Ю';
  }

  @Nullable
  @Override
  public PhpType getType(PsiElement element) {
    if (element instanceof Field) {
      PhpClass phpClass = ((Field) element).getContainingClass();
      if (phpClass != null) {
        MultiMap<String, AssignmentExpression> accessMap = PhpClassImpl.getPhpUnitSetUpAssignmentsPerField(phpClass);
        if (accessMap.containsKey(((Field) element).getName())) {
          Collection<AssignmentExpression> expressions = accessMap.get(((Field) element).getName());
          for (AssignmentExpression expression : expressions) {
            PhpType type = expression.getType();
            if (!type.isEmpty()) {
              PhpType phpType = new PhpType();
              String classFQN = phpClass.getFQN();
              for (String t : type.getTypes()) {
                phpType.add("#" + getKey() + classFQN + getKey() + t);
              }
              return phpType;
            }
          }
        }
      }
    }
    return null;
  }

  @Nullable
  @Override
  public PhpType complete(String expression, Project project) {
    int indexOfSign = expression.indexOf(getKey());
    int indexOfDelimiter = expression.indexOf(getKey(), indexOfSign + 1);
    String classFqn = expression.substring(indexOfSign + 1, indexOfDelimiter);
    String type = expression.substring(indexOfDelimiter + 1);
    if (isPhpUnitClass(project, classFqn)) {
      return new PhpType().add(type);
    }
    return null;
  }

  static boolean isPhpUnitClass(Project project, @NotNull String classFqn) {
    return PhpIndex.getInstance(project).getClassesByFQN(classFqn).stream().anyMatch(PhpUnitUtil::extendsRootTestClass);
  }

  @Override
  public Collection<? extends PhpNamedElement> getBySignature(String expression, Set<String> visited, int depth, Project project) {
    return null;
  }

}
```

### 注册 `PhpUnitFiledInitializedInSetUpMethodsTP` {id="register-the-phpunitfiledinitializedinsetupmethodstp"}

`PhpUnitFiledInitializedInSetUpMethodsTP` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.jetbrains.php.typeProvider4"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.jetbrains">
  <php.typeProvider4
          implementation="com.jetbrains.php.lang.psi.resolve.types.PhpUnitFiledInitializedInSetUpMethodsTP"/>
</extensions>
```
