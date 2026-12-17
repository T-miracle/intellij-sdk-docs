<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 语言注入

<link-summary>将语言注入到不同的语言元素中。</link-summary>

<tldr>

**产品帮助**：[语言注入](https://www.jetbrains.com/help/idea/language-injections-settings.html)

</tldr>

语言注入是 IntelliJ 平台处理同一源文件中多种语言的方式。
典型示例包括：

* Java 字符串字面量中的正则表达式
* Java 字符串字面量中的 SQL 查询
* Markdown 文件中的代码块

注入的代码始终与特定上下文绑定，该上下文依赖于周围代码，IntelliJ 平台将注入片段视为处于不同语言中的独立小文件。
为确保高亮和代码洞察功能正常工作，这些片段必须是注入语言中的有效语句或表达式。
上面的三个示例在 IntelliJ IDE 中将显示如下：

<tabs>
<tab title="正则表达式">

![正则表达式语言注入](regex_language_injection.png){border-effect="line"}

</tab>
<tab title="SQL">

![SQL 语言注入](sql_language_injection.png){border-effect="line"}

</tab>
<tab title="Markdown">

![Markdown 语言注入](markdown_code_language_injection.png){border-effect="line"}

</tab>
</tabs>

注入片段分散在多个字符串中，例如通过拼接的方式分发，这在 SQL 查询中是常见的做法。
为了解决这个问题，IntelliJ 平台允许一次将语言注入到多个片段中。
多个部分随后被视为属于一个整体。

插件可以通过多种方式提供语言注入：

* 对于简单情况，内置的 [IntelliLang 插件](https://plugins.jetbrains.com/plugin/13374-intellilang) 可以处理注入，
  且插件作者需要提供配置，其中包含模式，以指定语言应注入的上下文。
  IntelliLang 也可以被扩展以支持未知的自定义语言。
* 实现 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionContributor"/></include> 提供了其他语言注入的高层 API。
  为了更精确地控制语言如何被注入，插件作者使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionPerformer"/></include>。
* 实现 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.multiHostInjector"/></include> 使插件作者对语言注入的位置和方式拥有最大控制权。

下面各节将更详细地讨论这三种选项。

## IntelliLang

首先，请阅读 IntelliLang 上的可用 [文档](https://www.jetbrains.com/help/idea/language-injections-settings.html)。
一个良好的起点是检查 <ui-path>Settings | Editor | Language Injections</ui-path> 设置下的 IntelliLang 语言注入选项。
所显示的注入配置通过 XML 文件完成，并自动加载。

### 示例 {id="example"}

考虑 Java`String.matches()` 方法，该方法将 RegExp 语言注入到第一个参数的字符串中。
在 IntelliLang 设置中，它被定义为 Java 代码中的一个可能的注入点。

![语言注入设置](language_injection_settings.png){border-effect="line"}

双击该条目会显示 RegExp 可以注入的确切上下文，而 `String.matches()` 是几种可能性之一。
在插件侧，这些条目在文件 [`javaInjections.xml`](%gh-ic%/java/langInjection/resources/resources/javaInjections.xml) 中定义：

```xml
<injection language="RegExp" injector-id="java">
  <display-name>String (java.lang)</display-name>
  ...
  <place><![CDATA[
    psiParameter()
      .ofMethod(0, psiMethod().withName("matches")
      .withParameters("java.lang.String")
      .definedInClass("java.lang.String"))
  ]]></place>
</injection>
```

包含注入配置的 XML 文件通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="org.intellij.intelliLang.injectionConfig"/></include> 在文件中加载
[`intellij.java.langInjection.xml`](%gh-ic%/java/langInjection/resources/intellij.java.langInjection.xml).

```xml
<extensions defaultExtensionNs="org.intellij.intelliLang">
  <languageSupport
      implementation="org.intellij.plugins.intelliLang.inject.java.JavaLanguageInjectionSupport"/>
  <injectionConfig config="resources/javaInjections.xml"/>
  ...
</extensions>
```

### 实现 {id="implementation"}

需要明确区分：希望为现有语言提供注入的插件作者，与希望为其自定义语言提供 IntelliLang 注入支持的插件作者。
两者都通过提供 XML 配置并使用 <path>[plugin.xml](plugin_configuration_file.md)</path> 加载配置来定义注入。
然而，自定义语言作者需要实现 <include from="snippets.topic" element-id="ep"><var name="ep" value="org.intellij.intelliLang.languageSupport"/></include>，以使他们的语言和 PSI 元素模式被 IntelliLang 所知晓。
因此，希望为现有语言提供注入的插件作者可以跳过第一步。

#### 实现 `org.intellij.intelliLang.languageSupport` 扩展点 {id="implement-orgintellijintellilanglanguagesupport-ep"}

实现 <include from="snippets.topic" element-id="ep"><var name="ep" value="org.intellij.intelliLang.languageSupport"/></include> 并使用
[`AbstractLanguageInjectionSupport`](%gh-ic%/plugins/IntelliLang/src/org/intellij/plugins/intelliLang/inject/AbstractLanguageInjectionSupport.java) 作为基类。
请参阅
[`LanguageInjectionSupport`](%gh-ic%/plugins/IntelliLang/src/org/intellij/plugins/intelliLang/inject/LanguageInjectionSupport.java)
关于如何重写和使用方法的信息
[`JavaLanguageInjectionSupport`](%gh-ic%/java/langInjection/src/org/intellij/plugins/intelliLang/inject/java/JavaLanguageInjectionSupport.java)
作为示例实现。

#### 创建注入配置 {id="create-injection-configuration"}

创建包含注入配置的 XML 文件。
从 IntelliLang 设置中导出现有的注入以创建模板，然后编辑该模板。
[元素模式](element_patterns.md) 用于指定注入发生的具体上下文。
自定义语言作者可以使用其实现返回的特定模式
[`JavaLanguageInjectionSupport.getPatternClasses`](%gh-ic%/java/langInjection/src/org/intellij/plugins/intelliLang/inject/java/JavaLanguageInjectionSupport.java).

`injection` 标签需要属性 `language` 和 `injector-id`。
第一个属性指定 `language-id`
（参阅 [`Language.getID()`](%gh-ic%/platform/core-api/src/com/intellij/lang/Language.java)） 的语言。
第二个是宿主语言的 ID
（参阅 [`JavaLanguageInjectionSupport.getId()`](%gh-ic%/java/langInjection/src/org/intellij/plugins/intelliLang/inject/java/JavaLanguageInjectionSupport.java)）。
例如，将 SQLite 注入到 Python 代码中由以下开标签指定：

```xml
<injection language="SQLite" injector-id="python">
  ...
</injection>
```

在注入内容中，可以使用以下标签：

| XML 标签                   | 说明                                                                                                                                                                                                                                                             |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `<display-name>`          | 注入的简短名称。                                                                                                                                                                                                                                         |
| `<place>`                 | 定义注入发生位置的元素模式。内容被包裹在 `![CDATA[...]]` 中。                                                                                                                                                         |
| `<prefix>` 和 `<suffix>` | 包裹注入代码的静态内容，例如以使其成为一个有效的表达式。例如，在字符串中插入 CSS 颜色指定时，可以使用前缀 `div { color:` 和后缀 `;}` 来使其成为一个有效的 CSS 表达式。        |
| `<value-pattern>`         | 用于指定何时应用该注入的内容正则表达式。正则表达式组可以指定注入的文本范围（例如 `^javascript:(.+)`，参阅 [`xmlInjections-html.xml`](%gh-ic%/xml/langInjection/resources/resources/xmlInjections-html.xml)）。 |
| `<ignore-pattern>`        | 一个用于内容的正则表达式，指定在此注入不应应用的情况。                                                                                                                                                                                       |

#### 创建一个 XML 文件以加载配置 {id="create-an-xml-file-to-load-the-configuration"}

创建一个位于 <path>plugin.xml</path> 旁边的 XML 文件 <path>myLanguageID-injections.xml</path>，用于加载上述配置。
自定义语言作者也在此注册其 <include from="snippets.topic" element-id="ep"><var name="ep" value="org.intellij.intelliLang.languageSupport"/></include> 的实现。

```xml
<idea-plugin>
  <extensions defaultExtensionNs="org.intellij.intelliLang">
    <injectionConfig config="path/to/your/injections.xml"/>
  </extensions>
</idea-plugin>
```

#### 在 plugin.xml 中加载注入配置 {id="load-the-injection-configuration-in-pluginxml"}

注入是可选依赖，仅在 IntelliLang 启用时才生效。
因此，在主 <path>plugin.xml</path> 中可选地加载配置：

````xml
<depends
    optional="true"
    config-file="myLanguageID-injections.xml">org.intellij.intelliLang</depends>
````

## `LanguageInjectionContributor` 和 `LanguageInjectionPerformer` {id="languageinjectioncontributor-and-languageinjectionperformer"}

<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionContributor"/></include> 以_要注入什么_的形式提供给定上下文的注入信息。
作为插件作者，实现 [`LanguageInjectionContributor`](%gh-ic%/platform/core-api/src/com/intellij/lang/injection/general/LanguageInjectionContributor.java) 以提供上下文特定的注入。

例如，根据某些条件向字面语言注入 YAML 或 JSON 时，应像这样实现该接口：

```java
final class MyInjector implements LanguageInjectionContributor {

  @Override
  public @Nullable Injection getInjection(@NotNull PsiElement context) {
    if (!isConfigPlace(context)) return null;
    if (shouldInjectYaml(context)) {
      return new SimpleInjection(
          YAMLLanguage.INSTANCE, "", "", null
      );
    } else if (shouldInjectJSON(context)) {
      return new SimpleInjection(
          JsonLanguage.INSTANCE, "", "", null
      );
    }
    return null;
  }
}
```

在 <path>plugin.xml</path> 中注册实现：

```xml
<languageInjectionContributor
    implementationClass="MyInjector"
    language="YourLanguage"/>
```

为了更精确地控制注入方式，需实现 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionPerformer"/></include>，以支持复杂的语言注入，例如 用于字符串的拼接或插值。
如果未实现，则使用默认行为。
[`DefaultLanguageInjectionPerformer`](%gh-ic%/plugins/IntelliLang/src/org/intellij/plugins/intelliLang/inject/DefaultLanguageInjectionPerformer.java)
将被采用。

对于 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionPerformer"/></include>，需要在 [`LanguageInjectionPerformer`](%gh-ic%/platform/core-api/src/com/intellij/lang/injection/general/LanguageInjectionPerformer.java) 中实现两个方法。
首先，`isPrimary()` 会判断该语言是否使用 `LanguageInjectionPerformer` 作为默认注入方式，并确认其是否处理大部分注入场景。
如果未找到主 `LanguageInjectionPerformer`，则执行备用注入。

方法 `performInjection()` 会将内容实际注入到上下文 PSI 元素中，必要时还会注入其周围相关元素（例如拼接注入场景）。

> 要在项目中使用语言注入 API，需在 `org.intellij.intelliLang` 插件中配置 [添加依赖](plugin_dependencies.md#project-setup)。
>
{style="note"}

## `MultiHostInjector`

[`MultiHostInjector`](%gh-ic%/platform/core-api/src/com/intellij/lang/injection/MultiHostInjector.java) 在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.multiHostInjector"/></include> 中注册的是非常底层的 API，但它为插件开发者提供了最大的自由度。
它在其他 PSI 元素内部执行语言注入，例如，在 XML 标签文本中注入 SQL，或在 Java 字符串字面量中注入正则表达式。

插件开发者需要实现 `getLanguagesToInject()` 以提供语言注入的位置列表，并实现 `elementsToInjectIn()` 以返回需要注入的元素列表。

例如，在 Java 字符串字面量中注入正则表达式：

```java
final class MyRegExpToJavaInjector implements MultiHostInjector {

  @Override
  public void getLanguagesToInject(@NotNull MultiHostRegistrar registrar,
                                   @NotNull PsiElement context) {
    if (context instanceof PsiLiteralExpression && shouldInject(context)) {
      registrar
        .startInjecting(RegExpLanguage.INSTANCE)
        .addPlace(null, null,
                  (PsiLanguageInjectionHost)context,
                  innerRangeStrippingQuotes(context))
        .doneInjecting();
    }
  }

  @Override
  public @NotNull List<? extends Class<? extends PsiElement>> elementsToInjectIn() {
    return List.of(PsiLiteralExpression.class);
  }
}
```

在 <path>plugin.xml</path> 中注册实现：

```xml
<multiHostInjector
    implementation="MyRegExpToJavaInjector"/>
```

更复杂的例子是同时注入到多个片段中。
例如，考虑一个基于 XML 的 DSL：

```xml
<myDSL>
  <method>
    <name>foo</name>
    <body>System.out.println(42);</body>
  </method>
</myDSL>
```

应该转换为等效的 Java 代码：

```java
class MyDsl { void foo() { System.out.println(42); } }
```

在此情况下，插件需要同时在多个位置注入 Java 代码，即方法名及其主体：

```java
final class MyDSLInjector implements MultiHostInjector {

  @Override
  public void getLanguagesToInject(@NotNull MultiHostRegistrar registrar,
                                   @NotNull PsiElement context) {
    if (context instanceof XmlText && isMethodTag(context)) {
      registrar.startInjecting(JavaLanguage.INSTANCE);

      // construct class header, method header,
      // inject method name, append code block start
      registrar.addPlace("class MyDsl { void ", "() {",
                         (PsiLanguageInjectionHost)context,
                         rangeForMethodName(context));

      // inject method body, append closing braces
      // to form a valid Java class structure
      registrar.addPlace(null, "}}", context, rangeForBody(context));
      registrar.doneInjecting();
    }
  }

  @Override
  public @NotNull List<? extends Class<? extends PsiElement>> elementsToInjectIn() {
    return List.of(XmlText.class);
  }
}
```

现在，在编辑器中注入的部分将按预期工作，其中 foo 是方法名，`System.out.println(42);` 将看起来像一个方法体，并具有高亮、补全以及跳转到定义功能。

## 格式化 {id="formatting"}
<primary-label ref="2022.3"/>

为了控制格式化对包含文件的委托，需实现 [`InjectedFormattingOptionsProvider`](%gh-ic%/platform/code-style-api/src/com/intellij/formatting/InjectedFormattingOptionsProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.formatting.injectedOptions"/></include> 中注册。

## 注入高亮 {id="injection-highlighting"}

为了在 <ui-path>Settings | Editor | Color Scheme | General</ui-path> 设置中抑制来自 <control>Code | Injected language fragment</control> 的高亮，注入宿主必须实现 [`InjectionBackgroundSuppressor`](%gh-ic%/platform/analysis-impl/src/com/intellij/psi/impl/source/tree/injected/InjectionBackgroundSuppressor.java)。
