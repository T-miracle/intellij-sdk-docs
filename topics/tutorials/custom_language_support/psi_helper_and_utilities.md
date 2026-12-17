<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 6. PSI 辅助工具和实用方法

<link-summary>通过实用方法和辅助方法扩展 Simple 语言 PSI 类。</link-summary>

<tldr>

**代码**：[`SimplePsiImplUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimplePsiImplUtil.java),[`SimpleUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleUtil.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

辅助类和工具可以嵌入 Grammar-Kit 生成的代码中。

> 请注意，由于 [两遍生成的缺乏支持](https://github.com/JetBrains/gradle-grammar-kit-plugin/issues/3) 的原因，通过 utils 扩展 PSI 元素的方法在 [Gradle Grammar-Kit 插件](tools_gradle_grammar_kit_plugin.md) 中不被支持。
>
{style="warning"}

## 为生成的 PSI 元素定义辅助方法 {id="define-helper-methods-for-generated-psi-elements"}

[PSI](psi.md) 类中的自定义方法是单独定义的，Grammar-Kit 会将其嵌入生成的代码中。
定义一个包含这些辅助方法的工具类：

```java
package org.intellij.sdk.language.psi.impl;

import com.intellij.lang.ASTNode;
import org.intellij.sdk.language.psi.SimpleProperty;
import org.intellij.sdk.language.psi.SimpleTypes;

public class SimplePsiImplUtil {

  public static String getKey(SimpleProperty element) {
    ASTNode keyNode = element.getNode().findChildByType(SimpleTypes.KEY);
    if (keyNode != null) {
      // IMPORTANT: Convert embedded escaped spaces to simple spaces
      return keyNode.getText().replaceAll("\\\\ ", " ");
    } else {
      return null;
    }
  }

  public static String getValue(SimpleProperty element) {
    ASTNode valueNode = element.getNode().findChildByType(SimpleTypes.VALUE);
    if (valueNode != null) {
      return valueNode.getText();
    } else {
      return null;
    }
  }

}
```

解析器生成 `SimpleProperty`，在上述代码中被引用。

## 更新语法并重新生成解析器 {id="update-grammar-and-regenerate-the-parser"}

现在通过 `psiImplUtilClass` 全局属性将工具类添加到语法文件中。
为特定规则添加 `methods` 属性，以指定用于 PSI 类的工具类。

将下面的 `property` 规则与 [之前的定义](grammar_and_parser.md#define-the-grammar) 进行对比。

```bnf
{
  parserClass="org.intellij.sdk.language.parser.SimpleParser"

  extends="com.intellij.extapi.psi.ASTWrapperPsiElement"

  psiClassPrefix="Simple"
  psiImplClassSuffix="Impl"
  psiPackage="org.intellij.sdk.language.psi"
  psiImplPackage="org.intellij.sdk.language.psi.impl"

  elementTypeHolderClass="org.intellij.sdk.language.psi.SimpleTypes"
  elementTypeClass="org.intellij.sdk.language.psi.SimpleElementType"
  tokenTypeClass="org.intellij.sdk.language.psi.SimpleTokenType"

  psiImplUtilClass="org.intellij.sdk.language.psi.impl.SimplePsiImplUtil"
}

simpleFile ::= item_*

private item_ ::= (property|COMMENT|CRLF)

property ::= (KEY? SEPARATOR VALUE?) | KEY
{
  methods=[getKey getValue]
}
```

在将上述更改包含到语法文件后，[重新生成](grammar_and_parser.md#generate-a-parser) 解析器和 PSI 类。

## 定义一个用于搜索属性的工具类 {id="define-a-utility-to-search-properties"}

创建 [`SimpleUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleUtil.java) 工具类，用于在项目中搜索定义的 PSI 元素属性。
它将在实现 [代码补全](completion_contributor.md) 时被使用。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleUtil.java" include-symbol="SimpleUtil"}
