<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 10. 引用贡献者

<link-summary>引用贡献者的示例实现，为 Java 字符串中的 Simple 语言添加引用。</link-summary>

<tldr>

**引用**：[](references_and_resolve.md)，[](psi_references.md)

**代码**：[`SimpleNamedElement`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleNamedElement.java)，
[`SimpleNamedElementImpl`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimpleNamedElementImpl.java),
[`SimpleReference.java`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReference.java),
[`SimpleReferenceContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReferenceContributor.java),
[`SimpleRefactoringSupportProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleRefactoringSupportProvider.java)

**测试**：[](completion_test.md)，[](rename_test.md)，[](reference_test.md)，

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

引用功能是实现自定义语言支持中最重要的一部分。
解析引用意味着能够从元素的使用位置跳转到其声明位置，补全、重命名重构、查找使用等操作。

> 每个可以被重命名或引用的 PSI 元素都需要实现 [`PsiNamedElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java)。
>
{style="note"}

## 定义一个命名元素类 {id="define-a-named-element-class"}

下面的类展示了 Simple 语言如何满足实现 `PsiNamedElement` 的需求。

[`SimpleNamedElement`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleNamedElement.java) 是 [`PsiNameIdentifierOwner`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNameIdentifierOwner.java) 的子类。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleNamedElement.java" include-symbol="SimpleNamedElement"}

[`SimpleNamedElementImpl`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimpleNamedElementImpl.java) 实现了 `SimpleNamedElement` 并扩展了 [`ASTWrapperPsiElement`](%gh-ic%/platform/core-impl/src/com/intellij/extapi/psi/ASTWrapperPsiElement.java)。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimpleNamedElementImpl.java" include-symbol="SimpleNamedElementImpl"}

## 为生成的 PSI 元素定义辅助方法 {id="define-helper-methods-for-generated-psi-elements"}

修改 `SimplePsiImplUtil` 以支持 Simple 语言PSI类中新增的方法。
注意 `SimpleElementFactory` 在 [下一步](#define-an-element-factory) 定义之前未被定义，因此目前显示为错误。

```java
public class SimplePsiImplUtil {

  // ...

  public static String getName(SimpleProperty element) {
    return getKey(element);
  }

  public static PsiElement setName(SimpleProperty element, String newName) {
    ASTNode keyNode = element.getNode().findChildByType(SimpleTypes.KEY);
    if (keyNode != null) {
      SimpleProperty property =
          SimpleElementFactory.createProperty(element.getProject(), newName);
      ASTNode newKeyNode = property.getFirstChild().getNode();
      element.getNode().replaceChild(keyNode, newKeyNode);
    }
    return element;
  }

  public static PsiElement getNameIdentifier(SimpleProperty element) {
    ASTNode keyNode = element.getNode().findChildByType(SimpleTypes.KEY);
    return keyNode != null ? keyNode.getPsi() : null;
  }

  // ...

}
```

## 定义一个元素工厂 {id="define-an-element-factory"}

`SimpleElementFactory` 提供了创建 `SimpleFile` 的方法。

```java
package org.intellij.sdk.language.psi;

import com.intellij.openapi.project.Project;
import com.intellij.psi.*;
import org.intellij.sdk.language.SimpleFileType;

public class SimpleElementFactory {

  public static SimpleProperty createProperty(Project project, String name) {
    SimpleFile file = createFile(project, name);
    return (SimpleProperty) file.getFirstChild();
  }

  public static SimpleFile createFile(Project project, String text) {
    String name = "dummy.simple";
    return (SimpleFile) PsiFileFactory.getInstance(project).
        createFileFromText(name, SimpleFileType.INSTANCE, text);
  }
}
```

## 更新语法并重新生成解析器 {id="update-grammar-and-regenerate-the-parser"}

现在通过将下面的行替换 `property` 的定义，对 <path>Simple.bnf</path> 语法文件进行相应修改。
请记得在更新文件后重新生成解析器！
右键点击 <path>Simple.bnf</path> 文件，选择 **生成解析器代码**。

```bnf
property ::= (KEY? SEPARATOR VALUE?) | KEY {
  mixin="org.intellij.sdk.language.psi.impl.SimpleNamedElementImpl"
  implements="org.intellij.sdk.language.psi.SimpleNamedElement"
  methods=[getKey getValue getName setName getNameIdentifier]
}
```

## 定义一个引用 {id="define-a-reference"}

现在定义一个引用类 [`SimpleReference.java`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReference.java)，用于解析其使用中的属性。
由于单个引用可 [解析为多个](references_and_resolve.md#resolving-to-multiple-targets) 处理简单属性，因此实现了 [`PsiPolyVariantReference`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiPolyVariantReference.java)。
为简化实现，[`PsiPolyVariantReferenceBase`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiPolyVariantReferenceBase.java) 被用作基类。


```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReference.java" include-symbol="SimpleReference"}

## 定义一个引用贡献者 {id="define-a-reference-contributor"}

一个引用贡献者允许 `simple_language_plugin` 从其他语言（如 Java）的元素中提供对 Simple 语言的引用。
通过继承 [`PsiReferenceContributor`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReferenceContributor.java) 创建 [`SimpleReferenceContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReferenceContributor.java)。
为每个属性的使用提供一个引用：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleReferenceContributor.java" include-symbol="SimpleReferenceContributor"}

## 注册引用贡献者 {id="register-the-reference-contributor"}

`SimpleReferenceContributor` 的实现通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.psi.referenceContributor"/></include> 注册，并指定 `language="JAVA"`。

```xml
<extensions defaultExtensionNs="com.intellij">
  <psi.referenceContributor
      language="JAVA"
      implementation="org.intellij.sdk.language.SimpleReferenceContributor"/>
</extensions>
```

## 使用引用贡献者运行项目 {id="run-the-project-with-the-reference-contributor"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

IDE 现在可以解析属性并提供 [补全](https://www.jetbrains.com/help/idea/auto-completing-code.html#basic_completion) 建议：

![引用贡献者](reference_contributor.png){width="800"}

[重命名重构](https://www.jetbrains.com/help/idea/rename-refactorings.html#invoke-rename-refactoring) 功能现在可以从定义和使用处获取。

![重命名](rename.png){width="800"}

## 定义一个重构支持提供者 {id="define-a-refactoring-support-provider"}

对于原地重构的支持在重构支持提供者中显式指定。
通过继承 [`RefactoringSupportProvider`](%gh-ic%/platform/refactoring/src/com/intellij/lang/refactoring/RefactoringSupportProvider.java) 创建 [`SimpleRefactoringSupportProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleRefactoringSupportProvider.java)
只要元素是 `SimpleProperty`，就允许对其进行重构：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleRefactoringSupportProvider.java" include-symbol="SimpleRefactoringSupportProvider"}

## 注册重构支持提供者 {id="register-the-refactoring-support-provider"}

`SimpleRefactoringSupportProvider` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.refactoringSupport"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <lang.refactoringSupport
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleRefactoringSupportProvider"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

IDE 现在支持 [重构](https://www.jetbrains.com/help/idea/rename-refactorings.html) 建议：

![原地重命名](in_place_rename.png){width="800"}
