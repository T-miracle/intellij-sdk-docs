<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 国际化

<link-summary>关于实现消息包、组织翻译等的提示。</link-summary>

为了启用基于 IntelliJ 的 IDE 和插件的 _国家语言支持 (NLS)_，代码中的所有 `String` 实例可以分为三类：
- **NLS 字符串** - 在 UI 中显示给用户的字符串：对话框中的文本、菜单项、检查的描述、错误消息等。
- **非 NLS 字符串** - 用于内部且不显示在 UI 中的字符串：配置文件中的属性、索引和缓存中的键等。
- **NLS 安全字符串** - 无需本地化但可显示在 UI 中的字符串：用户编写的字符串（例如）、程序代码部分、文件名、URL 等，框架名称（在某些情况下框架名称可能被翻译，例如如果包含多个单词）等。

默认情况下，字符串被视为非 NLS。

## NLS 注解 {id="nls-annotations"}

有一组与 NLS 相关的注解，可用于标注 IDE 或插件代码中的字符串。
标注字符串可检查 NLS 字符串内容的正确性。

例如，如果 API 方法参数被标注为 NLS 字符串，任何硬编码的字符串作为值传递都将被报告，并建议提取到消息包中作为快速修复。
另一个例子是检查给定字符串值是否符合其使用场景的正确大小写格式。

> 与国际化相关的检查可在 <ui-path>Settings | Editor | Inspections</ui-path> 中启用，以下组别中（部分检查需要启用 _Java Internationalization_ 内置插件）：
> - <ui-path>Java | Internationalization</ui-path>
> - <ui-path>Java | Properties files</ui-path>
> - <ui-path>Properties files</ui-path>

建议使用以下注解：
- [`@Nls`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/Nls.java)- 用于 NLS 字符串。
  `capitalization` 属性可用于指定所需的大小写格式。
- [`@NonNls`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/NonNls.java)- 用于非 NLS 字符串
- [`NlsSafe`](%gh-ic%/platform/util/base/multiplatform/src/com/intellij/openapi/util/NlsSafe.kt) - 用于 NLS 安全字符串

### NLS 上下文注解 {id="nls-context-annotations"}

NLS 上下文注解是描述注解字符串预期使用场景的语义注解。
例如，[`@InspectionMessage`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/util/InspectionMessage.java) 应用于由检查报告的提示消息显示的字符串。

NLS 上下文注解必须带有 `@Nls` 注解，并且可以定义：
- 大小写要求 - 通过 `@Nls.capitalization` 属性
- [`NlsContext`](%gh-ic%/platform/util/multiplatform/src/com/intellij/openapi/util/NlsContext.kt) - 指定属性键的默认前缀和后缀，将由 <control>I18nize hardcoded string literal</control> 提供的 <ui-path>Java | Internationalization | Hardcoded strings</ui-path> 检查中的快速修复建议

IntelliJ 平台提供了 NLS 上下文注解，包括：
- 通用上下文：[`NlsContexts`](%gh-ic%/platform/util/multiplatform/src/com/intellij/openapi/util/NlsContexts.kt) 嵌套注解
- 操作上下文：[`NlsActions`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/util/NlsActions.java) 嵌套注解
- 其他上下文：
  [`@InspectionMessage`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/util/InspectionMessage.java),
  [`@IntentionFamilyName`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/util/IntentionFamilyName.java),
  [`@IntentionName`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/util/IntentionName.java),
  [`@GutterName`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/GutterName.java),
  [`@TooltipTitle`](%gh-ic%/platform/platform-api/src/com/intellij/ide/TooltipTitle.java)

要查找所有可用注解，请在 [intellij-community](%gh-ic%/README.md) 源代码中搜索 `@NlsContext` 的使用情况。

如果提供的 NLS 上下文注解不足以满足需求，则创建自定义注解。

### 单一 NLS 类别限制 {id="a-single-nls-category-restriction"}

避免将同一字符串实例同时用于 NLS 和非 NLS 类别。
如果需要将某个类作为配置文件中的键并在 UI 中显示，应创建两个独立的方法（`getId`，`getDisplayName`），即使它们在默认语言环境中返回相同值。

### 避免在消息包中使用非 NLS 字符串 {id="avoiding-non-nls-strings-in-message-bundle"}

为了启用本地化，所有 NLS 字符串必须放置在 [资源包](#message-bundles) 文件中。
避免将非 NLS 字符串添加到资源包中。
最坏的情况是为翻译人员增加不必要的工作量，而且如果此类字符串被翻译，可能会导致某些功能失效。

## 消息包 {id="message-bundles"}

模块中的所有 NLS 字符串都应添加到一个 <path>*.properties</path> 文件中。
JAR 中消息文件的标准位置是 <path>/messages/\*.properties</path>。
在 [基于 Gradle 的插件](creating_plugin_project.md) 项目源码中，消息文件位于 <path>\$MODULE_ROOT\$/src/main/resources/messages/\*.properties</path>。

> 命名消息包属性文件的标准约定是 <path>*Bundle.properties</path>。
>
> 如果插件项目是多模块结构，并且将资源合并到单个 JAR 中，请确保所有包文件具有唯一的名称或路径。
> 否则，仅最后一个打包的包文件将在分发包中存在。
>
{style="warning"}

应使用相应的 [捆绑类](#message-bundle-class) 来从代码中访问字符串。

> 启用 <control>Plugin DevKit | Plugin descriptor | Plugin.xml i18n verification</control> 检查以报告在 [插件描述文件](plugin_configuration_file.md) 中的硬编码文本。

### 消息包类 {id="message-bundle-class"}

创建包类的推荐方法是将获取消息的逻辑委托给 [`DynamicBundle`](%gh-ic%/platform/core-api/src/com/intellij/DynamicBundle.java)、e.g：

<tabs group="languages">

<tab title="Kotlin" group-key="kotlin">

```kotlin
@NonNls
private const val BUNDLE = "messages.ExampleBundle"

internal object ExampleBundle {
  private val INSTANCE = DynamicBundle(ExampleBundle::class.java, BUNDLE)

  fun message(
      key: @PropertyKey(resourceBundle = BUNDLE) String,
      vararg params: Any
  ): @Nls String {
    return INSTANCE.getMessage(key, *params)
  }

  fun lazyMessage(
      @PropertyKey(resourceBundle = BUNDLE) key: String,
      vararg params: Any
  ): Supplier<@Nls String> {
    return INSTANCE.getLazyMessage(key, *params)
  }
}
```
</tab>
<tab title="Java" group-key="java">

```java
final class ExampleBundle {
  @NonNls
  private static final String BUNDLE = "messages.ExampleBundle";
  private static final DynamicBundle INSTANCE =
      new DynamicBundle(ExampleBundle.class, BUNDLE);

  private ExampleBundle() {}

  public static @NotNull @Nls String message(
      @NotNull @PropertyKey(resourceBundle = BUNDLE) String key,
      Object @NotNull ... params
  ) {
    return INSTANCE.getMessage(key, params);
  }

  public static Supplier<@Nls String> lazyMessage(
      @NotNull @PropertyKey(resourceBundle = BUNDLE) String key,
      Object @NotNull ... params
  ) {
    return INSTANCE.getLazyMessage(key, params);
  }
}
```
</tab>

</tabs>

不要在包类中扩展 `DynamicBundle`。

使用 [`@PropertyKey`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/PropertyKey.java) 注解消息键参数，可在客户端代码中启用 IDE 支持，例如报告未解析的消息键。

### 将字符串移动到消息包中 {id="moving-strings-to-message-bundles"}

> 确保包文件的编码设置为 UTF-8（在 <ui-path>Settings | Editor | File Encodings | Properties Files (*.properties)</ui-path> 中）。

IntelliJ IDEA 提供带有修复的检查，可帮助将字符串移动到消息包中，例如<ui-path>Editor | Inspections | Java | Internationalization | Hardcoded strings</ui-path> 适用于 Java 和 Kotlin 代码。

可以批量将多个硬编码字符串移动到消息包中。

<procedure title="将硬编码字符串移动到消息包中">

1. 调用 <ui-path>Code | Analyse Code | Run Inspection by Name...</ui-path> 操作。
2. 选择 <control>Hardcoded strings</control> 检查。
3. 选择检查范围并运行检查。
4. 在 <control>Problems</control> 工具窗口中，选择需要本地化的项目。
5. 调用 <control>I18nize hardcoded string literal</control> 快速修复。
6. 提供消息包文件和资源包表达式。
7. 审查本地化后的消息。
   可以删除项目并调整其键。
8. 点击 <control>OK</control> 按钮。

</procedure>

## 本地化提示 {id="internationalization-tips"}

### 属性键 {id="property-keys"}

为描述 UI 字符串使用上下文的属性键指定前缀非常重要，特别是对于短字符串。

例如，`set=Set` 属性难以翻译，因为消息的使用上下文不明确。
必须查找该消息的使用情况，才能正确翻译，这是非常耗时的过程。
此外，其他开发者可能会为不同的含义重用相同的属性，之后将无法正确翻译它。

为属性指定前缀最简单的方法是使用其中一个 [`@NlsContext` annotations](#nls-context-annotations) 对参数进行注解。
这将导致 IDE 在字符串被移动到消息包时自动生成前缀和后缀。

### 在 Messages 中使用 `&` {id="using-in-messages"}

消息包中的 `&` 符号用于指定 [缩写词](mnemonics.md) 字符，用于按钮和标签。
在值中使用 `&` 时，需用反斜杠进行转义（注意，反斜杠符号本身也需要转义）：

```properties
section.title=Drag \\\& Drop
```

### 长值 {id="long-values"}

若要将长值包裹在消息包中，可在行尾添加反斜杠，并在下一行缩进后继续该值：
下一行的起始空格会被忽略，因此如果需要在下一行的单词前添加空格，请在反斜杠前添加一个空格：

```properties
key=very, very long \
  description
```

在上述示例中，`message("key")` 的值为 `very, very long description`。

注意，行尾的反斜杠不会在结果值中产生换行。
若要插入换行，使用 `\n`。

### 避免程序化字符串转换 {id="avoid-programmatic-string-transformations"}

这些转换包括但不限于：
- 大小写转换（例如 "usage" 和 "Usage"）
- 复数形式转换（例如 "child" 和 "children"）
- 语法格。例如，德语中的“项目”随语法格变化，主格为“das Projekt”，与格为“dem Projekt”。
- 基于性别的变体（例如 "nuevo" 和 "nueva" —— 西班牙语中“new”根据主语是阳性和阴性而变化）

这些转换基于错误的假设：
- 另一种语言中存在转换（例如 某些语言中可能根本没有大小写规则）
- 另一种语言中转换规则（例如 大小写规则可能不同）
- 转换字符串的上下文（例如 相同的词可能在不同语境中使用）

在以上所有情况下，最好将结果字符串放入资源包中。
示例：

<table>
    <tr>
        <td width="50%">
            <b>错误</b>
        </td>
        <td>
            <b>正确</b>
        </td>
    </tr>
    <tr>
        <td width="50%">
            消息资源包：
            <code-block>
              term.node=node
              ‎
            </code-block>
            代码：
            <code-block lang="java">
              message("term.node")
              pluralize(message("term.node"))
            </code-block>
        </td>
        <td>
            消息资源包：
            <code-block>
              term.node=node
              term.nodes=nodes
            </code-block>
            代码：
            <code-block lang="java">
              message("term.node")
              message("term.nodes")
            </code-block>
        </td>
    </tr>
</table>

### 字符串拼接的国际化 {id="internationalization-of-string-concatenations"}

#### 定义本地化字符串与用户输入的拼接 {id="concatenation-of-localized-strings-and-user-input"}

如果 NLS 字符串不是简单的字面量，而是由多个值拼接而成，始终使用 [MessageFormat](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/text/MessageFormat.html) 模式将其提取到消息包中。

例如，为了本地化 `"Delete Class " + className`，请添加以下属性：

```properties
title.delete.class=Delete Class {0}
```

并在客户端代码中使用 `message("title.delete.class", className)` 访问该字符串。

即使字符串中变化的部分是拼接中的最后一个或第一个元素，也应使用此类模式，因为当消息翻译到语法不同的语言时，这部分可能发生变化。

> 注意，在 `MessageFormat` 模式中使用单引号进行转义，若要使用 `'` 字符，则需将其转义为 `''`。
>
> 例如，以下为正确的句子：
> ```
> # single quote in the value below is not escaped,
> # because MessageFormat pattern is not used:
> checkbox.text.do.not.show.again=Don't show again
>
> # single quote in the value below is escaped,
> # because MessageFormat pattern is used (notice "{0}"):
> error.message.file.does.not.exist=File {0} doesn''t exist
> ```
>
{title="在 MessageFormat 模式中转义单引号"}

#### 避免从部分拼接生成 NLS 字符串 {id="avoid-composing-nls-strings-from-parts"}

如果需要将动态获取的字符串包含在消息中，必须如上所述使用消息模式。
然而，在其他情况下，最好避免从单独的属性中拼接 NLS 字符串：
- 句子中单词的拼接错误地假设翻译后的句子在其他语言中会保持相同的单词和顺序及形式
- 正确翻译消息会更加困难

以下示例在使用单词大小写的语言中将无法正确翻译：

英文消息：

```properties
dialog.title.add.0=Add {0}
dialog.title.edit.0=Edit {0}
dialog.title.name.0.1={0} ''{1}''
concept.library=Library
concept.dependency=Dependency
```

波兰语翻译：

```properties
dialog.title.add.0=Dodaj {0}
dialog.title.add.0=Edytuj {0}
concept.library=Bibilioteka
concept.dependency=Zależność
```

正确结果：

```kotlin
message("dialog.title.name.0.1", message("concept.library"), "foo")
// Biblioteka 'foo'
```

错误结果：

```kotlin
message("dialog.title.add.0", message("concept.library"))
// Dodaj Biblioteka
// wrong case and capitalization (correct: "Dodaj bibliotekę")
```

如果使用多个本地化字符串（非用户输入）进行字符串拼接，则可以采用以下技术（按优先级顺序）：
1. 考虑重新设计用户界面以避免字符串拼接（如果组织中有用户体验专家，请咨询，或参阅 [IntelliJ 平台 UI 设计指南](ui_guidelines_welcome.topic)）。
   - 将字符串部分放入不同的 UI 元素中。
   - 移除显示拼接字符串的 UI 元素。
2. 重新表述该字符串。
   - 使用通用术语：
     `"Select " + term + " to preview"` 其中 term 为 `"usage"` 或 `"occurrence"` 或 `"match"`→ `"Select result to preview"`。
   - 完全不使用该术语：
     `"Preview " + term` → `"Preview"`

     用户界面仍可能需要轻微调整，以明确将预览什么（如有条件，建议咨询用户体验专家）。
   - 在某些情况下，使用句子拼接可能是正确的：

     ```properties
     guidelines.browser.tab.name={0} | IntelliJ Platform UI Guidelines
     google.docs.browser.tab.name={0} - Google Docs
     ```

3. 为每个上下文和术语对提供完整的字符串：

   ```properties
   dialog.title.add.library=Add Library
   dialog.title.edit.library=Edit Library
   dialog.title.name.library.0=Library ''{0}''
   dialog.title.add.dependency=Add Dependency
   dialog.title.edit.dependency=Edit Dependency
   dialog.title.name.dependency.0=Dependency ''{0}''
   ```

   此方法是最不推荐的：
   - 给定 X 个术语和 Y 个上下文，将生成 X*Y 个字符串。
     当 X 和 Y 较小时，拥有多个字符串是可以接受的。
     对于更多情况，翻译可能会变得难以维护。
   - 如果插件通过扩展点提供术语，扩展点 API 将需要变更以提供完整字符串。

#### 依赖数字的消息 {id="messages-depending-on-numbers"}

有时需要根据数字改变消息，例如对名词进行复数化或使用动词的正确形式。
在这种情况下，请使用 ChoiceFormat 模式。

它以用于选择变体的参数索引开始，然后是 `choice` 字词，
后续部分指定数字与对应值的配对，由 `|` 分隔。

例如，对于模式：

```properties
title.selected.files=Selected {0,choice,1#File|2#Files}
```

表达式 `message("title.selected.files", count)` 将评估为：
- `"Selected File"` 如果 `count` 小于或等于 `1`
- `"Selected Files"` 如果 `count` 大于或等于 `2`

`#` 前的数字不指定确切值，而是表示范围的起始点。
如果参数大于或等于本条款中的数字且小于下一个条款中的数字，则将使用相应的变体。
例如，对于模式：

```properties
label.selected.files={0,choice,0#No files are|1#One file is|2#A few files are|10#Many files are} selected
```

表达式 `message("label.selected.files", 6)` 将评估为 `"A few files are selected"`。

如果某个变体中引用了参数，则该参数本身会成为消息模式，这**会增加单引号的转义层级**，因此要在这样的变体中添加 `'` 字符，应添加：`''''`。
例如，下面是一个正确的句子：

```properties
warning.message={0,choice,1#One person doesn''t|2#{0} people don''''t} like MessageFormat
```

在某些情况下，序数格式可能很有用。
它为数字添加了适当的结尾，因此会变成 `1st`，`2nd`，`3rd`，`10th`，依此类推：

```properties
parameter.cast.fix=Cast {0,number,ordinal} parameter to {1}
```

### 非文本值的格式化 {id="formatting-non-textual-values"}

不同国家和语言以本地化方式显示数字、日期和时间、持续时间、文件大小等值。
IntelliJ 平台提供了一些工具来正确地显示这些值。

#### 日期和时间 {id="date-and-time"}

- [`DateFormatUtil`](%gh-ic%/platform/platform-api/src/com/intellij/util/text/DateFormatUtil.java)（[IDE 的区域设置](providing_translations.md#getting-the-current-locale-programmatically) 自 2024.1 版本起支持）
- [`NlsMessages.formatDateLong()`](%gh-ic%/platform/ide-core-impl/src/com/intellij/ide/nls/NlsMessages.java)

#### 持续时间 {id="durations"}

- [`NlsMessages.formatDuration()`](%gh-ic%/platform/ide-core-impl/src/com/intellij/ide/nls/NlsMessages.java)

#### 文件大小 {id="file-sizes"}

- [`Formats.formatFileSize()`](%gh-ic%/platform/util/base/src/com/intellij/openapi/util/text/Formats.java)（单位未本地化，使用默认 JVM 本地化设置而非 [IDE 的区域设置](providing_translations.md#getting-the-current-locale-programmatically)）

<include from="snippets.topic" element-id="missingContent"/>
