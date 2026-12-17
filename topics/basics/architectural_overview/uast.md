<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# UAST – 统一抽象语法树

<link-summary>使用单一实现处理不同 JVM 语言的语法树。</link-summary>

UAST（统一抽象语法树）是针对 JVM（Java 虚拟机）上不同编程语言的语法树的抽象层。[PSI](psi_elements.md)。
它为处理常见的语言元素（如类和方法声明、字面量值以及控制流操作符）提供了统一的 API。

不同的 JVM 语言各自有其自己的 [PSI](psi_elements.md)，但许多 IDE 功能（如检查、编辑栏标记、引用注入等）在这些语言之间表现一致。
使用 UAST 可以通过单一实现为所有 [支持的 JVM 语言](#which-languages-are-supported) 提供一致的功能。

Presentation [使用 Kotlin 编写 IntelliJ 插件](https://www.youtube.com/watch?v=j2tvi4GbOr4) 详细介绍了 UAST 在实际场景中的使用方法。
参阅 _Android Lint API Guide_ 中的 [AST/UAST](https://googlesamples.github.io/android-custom-lint-rules/api-guide.md.html#astanalysis) 部分。

### 在什么情况下应使用 UAST？ {id="when-should-i-use-uast"}

对于插件而言，应确保其在所有 JVM 语言中表现一致。

一些已知示例包括：
* [Spring 框架](spring_api.md)
* [Android Studio](android_studio.md)
* [Plugin DevKit](%gh-ic%/plugins/devkit/devkit-core)

### 哪些语言被支持？ {id="which-languages-are-supported"}

* Java：完整支持
* Kotlin：完整支持
* Scala：beta 版本，但支持完整
* Groovy：仅支持声明，不支持方法体

### 那么修改 PSI 会怎样？ {id="what-about-modifying-psi"}

UAST 是一个只读 API。
[`UastCodeGenerationPlugin`](%gh-ic%/uast/uast-common-ide/src/org/jetbrains/uast/generate/UastCodeGenerationPlugin.kt) 和 [`JvmElementActionsFactory`](%gh-ic%/java/java-analysis-api/src/com/intellij/lang/jvm/actions/JvmElementActionsFactory.kt) 当前处于实验阶段，不推荐外部使用。

## 使用 UAST {id="working-with-uast"}

UAST 的基础元素是 [`UElement`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/baseElements/UElement.kt)。
所有常见的基础子接口位于 **uast** 模块的 [声明](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/declarations) 和 [表达式](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/expressions) 目录中。

所有这些子接口都提供了获取常见语法元素信息的方法：
关于类声明的 [`UClass`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/declarations/UClass.kt)，关于条件表达式的 [`UIfExpression`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/controlStructures/UIfExpression.kt)，等等。

### PSI 到 UAST 的转换 {id="psi-to-uast-conversion"}

要获取某一种支持语言的给定 `PsiElement` 的 UAST，可使用 [`UastFacade`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/UastContext.kt) 或 [`UastContextKt.toUElement()`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/UastContext.kt)：

<tabs group="languages">
<tab title="Java" group-key="java">

```java
UastContextKt.toUElement(element);
```

</tab>
<tab title="Kotlin" group-key="kotlin">

```kotlin
element.toUElement()
```

</tab>
</tabs>

要将 `PsiElement` 转换为特定的 `UElement`，可采用以下方法之一：

- 对于简单转换：

  <tabs group="languages">
  <tab title="Java" group-key="java">

  ```java
  UastContextKt.toUElement(element, UCallExpression.class);
  ```

  </tab>
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  element.toUElement(UCallExpression::class.java)
  ```

  </tab>
  </tabs>

- 对于转换为给定的不同选项：

  <tabs group="languages">
  <tab title="Java" group-key="java">

  ```java
  UastFacade.INSTANCE.convertElementWithParent(element,
      new Class[]{UInjectionHost.class, UReferenceExpression.class});
  ```

  </tab>
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  UastFacade.convertElementWithParent(element,
      UInjectionHost::class.java, UReferenceExpression::class.java)
  ```

  </tab>
  </tabs>

- 在某些情况下，`PsiElement` 可以表示多个 `UElement`。
  例如，在 Kotlin 中，主构造函数的参数既是 `UField` 又是 `UParameter`。
  当需要所有选项时，使用：

  <tabs group="languages">
  <tab title="Java" group-key="java">

  ```java
  UastFacade.INSTANCE.convertToAlternatives(element,
      new Class[]{UField.class, UParameter.class});
  ```

  </tab>
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  UastFacade.convertToAlternatives(element,
      UField::class.java, UParameter::class.java)
  ```

  </tab>
  </tabs>

> 始终最好将 `UElement` 转换为具体的类型，而不是先无类型转换再强制转换为具体类型：
> * 由于性能原因：带类型的 `toUElement()` 是快速失败的
> * 由于在某些情况下可能得到不同的结果：带类型的转换更可预测
>
{style="note"}

### UAST 到 PSI 的转换 {id="uast-to-psi-conversion"}

有时需要从 `UElement` 回退到底层语言的源代码。
为此，`UElement#sourcePsi` 属性返回原始语言对应的 `PsiElement`。

`sourcePsi` 是一个“物理”的 `PsiElement`，主要用于在原始文件中获取文本范围（例如用于高亮显示）。
避免将 `sourcePsi` 转换为特定类，因为这意味着从 UAST 抽象层回落到语言特定的 PSI。
一些 `UElement` 是“虚拟”的，因此没有 `sourcePsi`。
对于某些 `UElement`，`sourcePsi` 可能与获取 `UElement` 的元素不同。

此外，还存在一个 `UElement#javaPsi` 属性，返回一个“Java 风格”的 `PsiElement`。
这是一个“伪”`PsiElement`，用于使不同的 JVM 语言模拟 Java 语言，以保持与 Java API 的兼容性。
例如，当调用 `MethodReferencesSearch.search(PsiMethod)` 时，只有 Java 原生提供 `PsiMethod`；
其他 JVM 语言因此通过 `UMethod#javaPsi` 提供一个“伪”`PsiMethod`。

注意，`UElement#javaPsi` 仅对 Java 是物理存在的。
因此，`UElement#sourcePsi` 应用于获取文本范围或锚点元素，用于检查警告或编辑器边缘标记的放置。

总之：

`sourcePsi`:

 * 是物理的：表示在原始语言源码中真实存在的 `PsiElement`
 * 可用于高亮显示、PSI 修改、创建智能指针等操作。
 * 除非绝对必要（例如处理特定语言情况），否则不应进行类型转换

`javaPsi`:

 * 应仅用于表示 JVM 可见的声明：`PsiClass`、`PsiMethod`、`PsiField` 用于获取其名称、类型、参数等信息，或传递给接受 Java-PSI 声明的方法
 * 无法保证是物理的：可能在源码中不存在
 * 不可修改：调用修改方法可能会在非 Java 语言中抛出异常

注意：`sourcePsi` 和 `javaPsi` 都可以被 [转换后的](#psi-to-uast-conversion) 转换回 `UElement`。

## UAST 访问器 {id="uast-visitors"}

在 UAST 中，没有统一的方式获取 `UElement` 的_子节点_（尽管可以通过 `UElement#uastParent` 获取其父节点）。
因此，要按树结构遍历 UAST，唯一的方法是将
[`UastVisitor`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/visitor/UastVisitor.kt) 传给 `UElement.accept()` 方法。

注意：在 UAST-访问器中有一个约定，如果 `visit*()` 返回 `true`，则不会将访问器传递给子节点。
否则，`UastVisitor` 将继续深入遍历。

`UastVisitor` 可以使用 [`UastVisitorAdapter`](%gh-ic%/java/java-analysis-api/src/com/intellij/uast/UastVisitorAdapter.java) 转换为 [`PsiElementVisitor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElementVisitor.java)
或者 [`UastHintedVisitorAdapter`](%gh-ic%/java/java-analysis-api/src/com/intellij/uast/UastHintedVisitorAdapter.kt).
后者更推荐，因为它提供了更好的性能和更可预测的结果。

通常情况下，建议避免使用 `UastVisitor`：如果无需处理多种类型的 `UElement`，且元素结构不重要，则最好通过 `PsiElementVisitor` 和 [转换](#psi-to-uast-conversion) 遍历 PSI 树，并通过 `UastContext.toUElement()` 显式将每个 `PsiElement` 映射到其对应的 UAST。

参阅检查项 <control>Plugin DevKit | Code | 'UastHintedVisitorAdapter' hints problems</control>（2024.2+）。

## UAST 性能提示 {id="uast-performance-hints"}

UAST 并不是零成本的抽象：[一些方法](https://youtrack.jetbrains.com/issue/KT-29856) 在某些语言中可能意外地代价高昂，
因此在进行优化时需谨慎，否则可能导致相反的效果。

将 [转换](#psi-to-uast-conversion) 转换为 `UElement` 在某些语言和某些情况下也可能需要解析，再次可能意外地代价高昂。
仅在必要时才应进行到 UAST 的转换。
例如，将整个 `PsiFile` 转换为 `UFile` 后再仅遍历以收集 `UMethod` 的声明是低效的。
相反，应遍历 `PsiFile`，并显式地将遇到的每个匹配元素转换为 `UMethod`。

当将访问者传递给 `UElement.accept()` 或获取 `UElement#uastParent` 时，UAST 是惰性的。

对于真正困难的性能优化，可考虑使用 `UastLanguagePlugin.getPossiblePsiSourceTypes()` 预先过滤 `PsiElement`，然后再将其转换为 UAST。

## UAST 注意事项 {id="uast-caveats"}

### `ULiteralExpression` 不应用于字符串 {id="uliteralexpression-should-not-be-used-for-strings"}

[`ULiteralExpression`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/expressions/ULiteralExpression.kt) 表示字面量值，如数字、布尔值和字符串。
尽管字符串值也是字面量，但 `ULiteralExpression` 在处理它们时并不方便。
例如，它不支持 Kotlin 的字符串插值。
若要处理字符串字面量以评估其值或执行语言注入，请使用 [`UInjectionHost`](%gh-ic%/uast/uast-common/src/org/jetbrains/uast/expressions/UInjectionHost.kt)。

### `sourcePsi` 和 `javaPsi`，`psi` 和 `UElement` 作为 PSI {id="sourcepsi-and-javapsi-psi-and-uelement-as-psi"}

由于历史原因，`UElement` 与 `PsiElement` 之间的关系较为复杂。
一些 `UElement` 实现了 `PsiElement`；例如，`UMethod` 实现了 `PsiMethod`。
强烈不建议将 `UElement` 用作 `PsiElement`，且 Plugin DevKit 提供了一个相应的检查（<control>Plugin DevKit | Code | UElement as PsiElement usage</control>）。
此“实现”被视为已弃用，未来可能会被移除。

此外，还有 `UElement#psi` 属性；它返回与 `javaPsi` 相同元素或 `sourcePsi`。
由于很难猜测其返回值，因此该方式也被弃用。

因此，`sourcePsi` 和 `javaPsi` 应该是从 `UElement` 获取 `PsiElement` 的唯一方式。
请参阅 [对应部分](#uast-to-psi-conversion)。

### 使用 UAST 或 PSI {id="using-uast-or-psi"}

UAST 通过 `UMethod`、`UField`、`UClass` 等方式提供统一表示 JVM 兼容声明的途径。
但同时，所有 JVM 语言插件都实现了 `PsiMethod`、`PsiClass` 等接口，以兼容 Java。
这些实现可通过 `UElement#javaPsi` 属性进行 [获得的](#uast-to-psi-conversion)。

因此问题在于：“在代码中应使用什么来表示 Java 声明？”。
答案是：优先使用 `PsiMethod`、`PsiClass` 作为 Java 声明的通用接口，无论 JVM 语言如何。
并避免在 API 中暴露 UAST 接口。

注意：对于方法体，不存在这样的替代方案，因此暴露例如 `UExpression` 并不被劝阻。
仍然，请考虑暴露原始 `PsiElement`。

### UAST/PSI 树结构不匹配 {id="uastpsi-tree-structure-mismatch"}

UAST 是在不同语言的 PSI 基础上构建的一个抽象层级，旨在建立统一的树结构（参阅 [检查 UAST 树](#inspecting-uast-tree)）。
这导致 UAST 与原始语言之间的树结构可能严重偏离。
因此，无法保证祖先-后代关系的保持。

例如，以下结果：

```kotlin
generateSequence(uElement, UElement::uastParent).mapNotNull { it.sourcePsi }
generateSequence(uElement.sourcePsi) { it.parent }
```

可能存在差异，不仅体现在元素数量上，还体现在元素顺序上。

## 在插件中使用 UAST {id="using-uast-in-plugins"}

要在插件中使用 UAST，请在内置的 [](idea.md#java-plugin) 上添加一个 [依赖](plugin_dependencies.md)。

### 语言扩展 {id="language-extensions"}

要注册适用于 UAST 的 [扩展](plugin_extensions.md)，需在其注册中指定 `language="UAST"` 在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中。

### 检查 UAST 树 {id="inspecting-uast-tree"}

要检查 UAST 树，请调用 [内部操作](enabling_internal.md) <ui-path>Tools | Internal Actions | UAST | Dump UAST Tree (By Each PsiElement)</ui-path>。

### 代码检查 {id="inspections"}

使用 [`AbstractBaseUastLocalInspectionTool`](%gh-ic%/java/java-analysis-api/src/com/intellij/codeInspection/AbstractBaseUastLocalInspectionTool.java) 作为基类，并在注册中指定 `language="UAST"`。
如果检查仅针对默认类型的一个子集（`UFile`、`UClass`、`UField` 和 `UMethod`），请在重载构造函数中指定 `UElement` 作为提示，以提升性能。

使用 [`ProblemsHolder.registerUProblem()`](%gh-ic%/java/java-analysis-api/src/com/intellij/codeInspection/problemHolderUtil.kt) 扩展函数注册问题（2023.2）。

### 行标记 {id="line-marker"}

使用 `UastUtils.getUParentForIdentifier()` 或 `UAnnotationUtils.getIdentifierAnnotationOwner()` 进行注解，以获取合适的“标识符”元素（详情参阅 [行标记提供器](line_marker_provider.md)）。
