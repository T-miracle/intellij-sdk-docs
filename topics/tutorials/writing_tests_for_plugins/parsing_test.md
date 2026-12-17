<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 2. 解析测试

<link-summary>实现并运行解析器测试，该解析器是自定义语言支持教程的一部分。</link-summary>

<tldr>

**测试功能**：[](lexer_and_parser_definition.md)

</tldr>

<include from="tests_prerequisites.md" element-id="custom_language_testing_tutorial_header"></include>

对于更复杂的词法分析器（例如包含额外逻辑）建议添加继承自 [`LexerTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/LexerTestCase.java) 的独立测试。

## 更新语法并重新生成解析器 {id="update-grammar-and-regenerate-the-parser"}
在创建解析测试之前，请确保解析器定义（<path>Simple.bnf</path>）包含以下行。
这些额外的行有助于测试错误的键。

如果 <path>Simple.bnf</path> 中没有包含以下行，请用下面的行替换现有的 `property` 定义。
更新文件后，请别忘了重新生成解析器！
右键点击 <path>Simple.bnf</path> 文件，选择 <control>Generate Parser Code</control>。

```bnf
property ::= (KEY? SEPARATOR VALUE?) | KEY {
  pin=3
  recoverWhile="recover_property"
  mixin="org.intellij.sdk.language.psi.impl.SimpleNamedElementImpl"
  implements="org.intellij.sdk.language.psi.SimpleNamedElement"
  methods=[getKey getValue getName setName getNameIdentifier getPresentation]
}
private recover_property ::= !(KEY|SEPARATOR|COMMENT)
```

## 定义输入测试数据 {id="define-input-test-data"}
在 <path>testData</path> 文件夹中创建 <path>ParsingTestData.simple</path> 属性文件。
注意最后几行定义了一个故意错误的键。

```properties
```
{src="simple_language_plugin/src/test/testData/ParsingTestData.simple"}

## 复制预期的 PSI 树 {id="copy-the-expected-psi-tree"}
获取任意文件的预期 PSI 结构最简单的方法是使用 [内置 PSI 查看器](explore_api.md#internalMode)。
运行项目并使用 <ui-path>Tools | View PSI Structure...</ui-path>
（如果菜单不可用，请显式启用 [内部模式](enabling_internal.md) 以供 IDE 实例使用）。

![PSI 树复制](plugin_copy_psi.png)

使用 <control>Copy PSI</control> 按钮将预期的 PSI 结构复制到剪贴板。

## 定义输出引用测试数据 {id="define-the-output-reference-test-data"}
创建一个名为 <path>ParsingTestData.txt</path> 的文件，并将复制的 PSI 树内容写入其中。

```properties
```
{src="simple_language_plugin/src/test/testData/ParsingTestData.txt"}

## 定义一个解析测试 {id="define-a-parsing-test"}
继承 [`ParsingTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/ParsingTestCase.java) 以创建 `SimpleParsingTest`：
重写 `getTestDataPath()`，并返回从该插件模块根目录到 <path>testData</path> 目录的路径。

```java
```
{src="simple_language_plugin/src/test/java/org/intellij/sdk/language/SimpleParsingTest.java"}

## 运行测试 {id="run-the-test"}

<include from="custom_language_testing_snippets.md" element-id="runTests"/>
