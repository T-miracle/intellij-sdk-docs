<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 配色方案管理

<link-summary>为现有语言和自定义语言开发新的颜色方案。</link-summary>

在 IntelliJ IntelliJ IDEA 12.1 中，颜色方案管理发生了变更，以简化方案设计人员的工作，并确保不同编程语言下的方案外观一致，即使这些方案并非专门为此类语言设计。
以前，语言插件使用固定的默认颜色，这些颜色与暗色主题不兼容，例如。

新的实现允许指定对一组标准文本属性的依赖，这些属性与主题相关，但不与任何特定语言相关。
方案设计者仍可按需设置语言特定属性，但这是可选的。
新的颜色方案新增了一个 <path>.icls</path>（Idea CoLor 方案）扩展点，以避免与旧平台版本的兼容性问题混淆：
如果仅设置了标准属性，这些属性在 12.1 版本之前不会被使用，从而导致高亮颜色不同。

## 插件开发者 {id="plugin-developers"}

### 文本属性键依赖 {id="text-attribute-key-dependency"}

指定高亮文本属性的最简单且最佳方式是依赖于 [`DefaultLanguageHighlighterColors`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/DefaultLanguageHighlighterColors.java) 中定义的标准键之一：

```java
static final TextAttributesKey MY_KEYWORD =
  TextAttributesKey.createTextAttributesKey("MY_KEYWORD", DefaultLanguageHighlighterColors.KEYWORD);
```

颜色方案管理器会首先查找由 `MY_KEYWORD` 键指定的文本属性。
如果这些属性未明确定义，或者所有属性都为空（未定义），则会使用 `DEFAULT_KEYWORD` 键进行查找。
如果两者均未定义，将进一步回退到默认方案。

文本属性键可以链式定义，例如，定义另一个键为：

```java
static final TextAttributesKey MY_PREDEFINED_SYMBOL =
  TextAttributesKey.createTextAttributesKey("MY_PREDEFINED_SYMBOL", MY_KEYWORD);
```

规则相同：如果无法通过 `MY_PREDEFINED_SYMBOL` 键找到文本属性或属性为空，颜色方案管理器将查找 `MY_KEYWORD`，若未找到（为空）则进一步查找 `DEFAULT_KEYWORD`。

> 使用固定默认属性是_强烈不推荐_的。
>
{style="note"}

如果不清楚应使用哪个基础键，最好选择最通用的一个，例如 `DefaultLanguageHighlighterColors.IDENTIFIER`。
请记住，使用固定默认属性*将强制*方案设计者必须显式为该元素设置颜色。
否则，其默认颜色可能会与颜色方案在视觉上产生冲突。
如果方案设计者没有语言插件，他就无法解决这个问题。

### 为特定方案提供属性 {id="providing-attributes-for-specific-schemes"}

语言插件可以为“Default”和“Darcula”内置方案提供默认文本属性，或者在知道方案名称的情况下，为任何其他方案提供默认属性。
这可以在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中通过添加一个 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.additionalTextAttributes"/></include> 来实现，该配置指定包含所需文本属性的文件名称，例如：

```xml
<extensions defaultExtensionNs="com.intellij">
  ...
  <additionalTextAttributes
      scheme="Default"
      file="colorSchemes/MyLangDefault.xml"/>
  ...
</extensions>
```

它告诉 IDE 必须在 <path>colorSchemes</path> 目录下的资源中查找文件 <path>MyLangDefault.xml</path>。
注意路径不应以反斜杠开头，且其完整名称（在此示例中为 <path>colorSchemes/MyLangDefault.xml</path>）*必须唯一*，以避免不同提供者之间的命名冲突。
因此，添加语言前缀，例如“MyLang”，是高度推荐的。

该文件本身是从一个颜色方案中提取的，包含必需属性，例如：

```xml
<?xml version='1.0'?>
<list>
  <option name="MY_VAR">
    <value>
      <option name="FOREGROUND" value="660000"/>
    </value>
  </option>
  <option name="MY_SPECIAL_CHAR">
    <value>
      <option name="FOREGROUND" value="008000"/>
      <option name="BACKGROUND" value="e3fcff"/>
      <option name="FONT_TYPE" value="1"/>
    </value>
  </option>
</list>
```

*注意*：当通过 <control>Save as...</control> 复制方案时，所有属性，包括扩展中定义的属性，都将被复制到新方案中。
颜色方案设计者可能需要检查这些复制的属性是否与自身的颜色方案冲突，尽管在这种情况下插件已安装，不应引起任何问题。
无论如何，尽可能保持简单的键依赖（注意，对于“Darcula”效果表现良好），仅在必要时提供明确的属性。

## 方案设计者 {id="scheme-designers"}

<procedure title="创建新方案的典型工作流程">

1. 选择将作为基础的方案，例如“Default”。
2. 点击 <control>Save As...</control> 并为新方案命名。
3. 首先在 <control>General</control> 部分设置属性，并进行 <control>Language Defaults</control>。
4. 检查所有语言并根据需要调整语言特定的文本属性。
  大多数情况下这并不需要，但有两种情况可能需要额外操作：

    * 存在一个已废弃的插件，未使用新的颜色方案管理 API，因此未利用 <control>Language Defaults</control> 中设置的属性。
      最理想的情况是为语言插件创建一份报告，以便其作者最终修复该问题。
    * 某个插件有意设置了某些默认颜色，如果该方案是从默认方案创建的，那么这些颜色会被复制到新创建的方案中。
      这可以通过将所有属性重置以恢复对 <control>Language Defaults</control> 的继承（见下文）来修复，或者通过设置适合该方案的其他颜色来解决。

    第一种方式更优，因为后续更改颜色方案时所需的工作量更少。

</procedure>

### 文本属性继承 {id="text-attributes-inheritance"}

对于许多没有具体值的语言文本属性，将有一行说明这些属性是从特定部分/属性继承而来，例如 <control>Keyword</control> 在 <control>Language Defaults</control> 中所示。
如果元素设置了*任何*属性，则仅使用这些属性。
基础元素的所有属性都将被忽略。
要*恢复*继承，请取消选中所有复选框，并点击 <control>Apply</control>。
