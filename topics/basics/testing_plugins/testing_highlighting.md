<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 测试高亮显示

<link-summary>使用各种 API 测试代码高亮显示。</link-summary>

<include from="testing_plugins.md" element-id="testSamples"/>

<include from="tests_and_fixtures.md" element-id="testFrameworkDependencies"/>

在编写插件测试时，一个常见任务是测试各种类型的高亮显示（检查、注解器、解析器错误高亮等）。
IntelliJ 平台为此任务提供了专用工具和标记格式。

要测试当前加载到内存编辑器中的文件的高亮显示，请调用 [`CodeInsightTestFixture.checkHighlighting()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestFixture.java)。
方法的参数指定了在将结果与预期结果进行比较时应考虑哪些严重性级别：错误始终被考虑，而警告、弱警告和信息则为可选。
为了忽略额外高亮的验证，请将参数 `ignoreExtraHighlighting` 设置为 `true`。

另一种方法是使用 `CodeInsightTestFixture.testHighlighting()`，它会将一个 [测试数据文件](test_project_and_testdata_directories.md) 加载到内存编辑器中，并以单次操作进行高亮显示。

**示例：**
[自定义语言支持教程：测试注解器](annotator_test.md)

### 代码检查 {id="inspections"}

要测试的检查必须显式启用。
这是通过在测试的 setup 方法中或在测试方法中直接调用 `CodeInsightTestFixture.enableInspections()` 完成的，调用 `CodeInsightTestFixture.checkHighlighting()` 之前。

### 语法高亮 {id="syntax-highlighting"}

为了测试由 [词法分析器](implementing_lexer.md) 提供的语法高亮功能，请使用 [`EditorTestUtil.testFileSyntaxHighlighting()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/EditorTestUtil.java)。

该方法接收被测试的文件以及描述每个标记预期高亮信息的响应文件。
响应文件的格式如下：

```text
token_value
    EXPECTED_TEXT_ATTRIBUTE_KEY => FALLBACK_KEY
string␣value
    MY_TEXT_ATTRIBUTE_KEY => MY_FALLBACK_KEY => DEFAULT_STRING
```

它从标记值开始，即来自被测试文件的实际标记值（标记值中的空格字符会被替换为 `␣`）。
接着是缩进的文本属性键列表，从为该标记定义的键开始，随后是通过 ` => ` 分隔的备用键。

从零开始创建答案文件将是一个繁琐的过程，因此建议仅提供被测试的文件并执行测试。
测试将失败，并生成预期的答案文件。
仔细审查生成的文件，并在需要时对语法高亮器和答案文件进行修正。

## 预期的高亮结果 {id="expected-highlighting-results"}

语法高亮的预期结果直接在源文件中指定。
平台支持一种类似 XML 的标记语言来实现这一点。
最简单形式的标记如下所示：

```xml
<warning descr="expected warning message">code to be highlighted</warning>
```

一个更现实的例子，嵌入在 Java 测试数据中以被高亮显示：

```xml
public int <warning descr="The compareTo() method does not reference 'foo' which is referenced from equals(); inconsistency may result">compareTo</warning>(Simple other) {
  return 0;
}
```

### 严重性 {id="severities"}
标签名称指定了预期高亮显示的严重性。
支持以下严重性：

* `<error>`
* `<warning>`
* `<weak_warning>`
* `<info>`
* `<inject>` 用于 [注入片段](language_injection.md)
* `<symbolName>` 用于一个根据其类型高亮显示标识符的标记
* 任何自定义严重性都可以通过其名称引用

### 可选属性 {id="optional-attributes"}

标签还可以具有以下可选属性。

**消息**
* `descr` 与高亮器关联的预期消息（若未指定，则任意文本均可匹配）。
  如果消息中包含引号，可通过在其前添加两个反斜杠进行转义。
* `tooltip` 预期的工具提示消息

**视觉**
* `textAttributesKey` 预期的 [`TextAttributesKey`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/colors/TextAttributesKey.java) 通过其 `externalName` 引用
* `foregroundColor`, `backgroundColor`, `effectColor` 期望的高亮颜色
* `effectType` 期望的高亮效果类型（参见 [`EffectType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/markup/EffectType.java)）
* `fontType` 期望的高亮字体样式（`0`- 正常，`1`- 粗体，`2`- 斜体，`3`- 粗斜体）

### 特殊情况 {id="special-cases"}

*嵌套* 标签是被支持的：

```xml
<warning>warning_highlight<info>warning_and_info_highlight</info>warning_highlight</warning>
```

*重叠* 标签（注解）目前在测试框架中 **不被支持**（但在编辑器中正确显示，尽管这并非官方支持的场景）：

```xml
<warning>warning_highlight<info>warning-and_info_highlight</warning>info_highlight</info>
```

### 生成测试数据 {id="generating-test-data"}

为测试生成期望的高亮结果文件：

1. 确保 Plugin DevKit 插件已安装并 [内部模式已启用](enabling_internal.md)。
2. [创建一个草稿文件](https://www.jetbrains.com/help/idea/scratches.html#create-scratch-file) 针对测试语言的配置。
3. 编写导致测试高亮的代码。
4. 调用 <ui-path>Tools | Internal Actions | DevKit | Toggle Expected Highlighting Markup</ui-path> 操作。
