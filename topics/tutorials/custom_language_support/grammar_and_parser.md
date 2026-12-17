<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 3. 语法和解析器

<link-summary>Simple 语言的语法和解析器的示例实现。</link-summary>

<tldr>

**引用**：[](implementing_lexer.md)，[](implementing_parser_and_psi.md)

**代码**：[`SimpleTokenType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenType.java)，
[`SimpleElementType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementType.java)
</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

为了让 IntelliJ 平台解析 Simple 语言文件，必须基于 [`IElementType`](%gh-ic%/platform/core-api/src/com/intellij/psi/tree/IElementType.java) 定义标记和元素。
Simple 语言的语法也必须定义以生成解析器。

## 定义一个标记类型 {id="define-a-token-type"}

创建 [`SimpleTokenType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenType.java)
在 `org.intellij.sdk.language.psi` 包中通过继承 `IElementType` 来定义。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleTokenType.java" include-symbol="SimpleTokenType"}

## 定义一个元素类型 {id="define-an-element-type"}

在 `org.intellij.sdk.language.psi` 包中创建 [`SimpleElementType`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementType.java)，通过继承 `IElementType` 来实现。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/SimpleElementType.java" include-symbol="SimpleElementType"}

## 定义语法 {id="define-the-grammar"}

在 <path>org/intellij/sdk/language/Simple.bnf</path> 文件中为 Simple 语言定义语法。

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
}

simpleFile ::= item_*

private item_ ::= (property|COMMENT|CRLF)

property ::= (KEY? SEPARATOR VALUE?) | KEY
```

请参阅 [语法工具包](https://github.com/JetBrains/Grammar-Kit) 文档以了解 BNF 语法的更多细节。

语法定义了对语言支持的灵活性。
以上语法说明一个属性可能有键和值，也可能没有键和值。
这种灵活性使 IntelliJ 平台能够识别错误定义的属性，并提供相应的代码分析和快速修复。

注意，上述 `elementTypeHolderClass` 属性中的 `SimpleTypes` 指定了从语法中生成的类的名称，该类在 <control>Generate Parser Code</control> 操作的作用域内（参见 [](#generate-a-parser)）；此时该类尚不存在。

## 生成解析器 {id="generate-a-parser"}

现在语法已定义，可通过在 <path>Simple.bnf</path> 文件上右键菜单中的 <control>Generate Parser Code</control> 生成带有 PSI 类的解析器。
此步骤会在项目的 <path>/src/main/gen</path> 文件夹中生成解析器和 PSI 元素。

> 解析器和 PSI 类也可以在 Gradle 构建过程中生成。
> 使用 IntelliJ Platform Gradle Plugin 时请参阅 [](tools_intellij_platform_gradle_plugin_recipes.md#generate-a-lexer-and-parser-with-grammar-kit)，或在独立插件中参阅 [](tools_gradle_grammar_kit_plugin.md)。
>

![解析器](generated_parser.png){width="800"}

## 添加生成源根目录 {id="add-generated-sources-root"}

为了将生成的源代码包含进 <path>/src/main/gen</path>，必须通过在 Gradle 构建脚本中插入以下内容来展开项目的 `sourceSets`：

```kotlin
sourceSets {
  main {
    java {
      srcDirs("src/main/gen")
    }
  }
}
```

请参阅 <path>[build.gradle.kts](%gh-sdk-samples-master%/simple_language_plugin/build.gradle.kts)</path> 以获取参考信息。

重新加载 Gradle 项目以使更改生效，并构建项目。
