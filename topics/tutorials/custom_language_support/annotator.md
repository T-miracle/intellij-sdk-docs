<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 7. 注解器

<link-summary>Java 字符串中 Simple 语言属性的已解析和未解析注释的示例实现。</link-summary>

<tldr>

**引用**: [](syntax_highlighting_and_error_highlighting.md#annotator)

**代码**：[`SimpleAnnotator`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java)

**测试**：[](annotator_test.md)
</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

一个 `Annotator` 可根据特定规则突出显示和注释任意代码。
本节添加注释功能，以支持 Java 代码中的 Simple 语言。

## 所需项目配置更改 {id="required-project-configuration-changes"}

本节定义的类在运行时依赖于 `com.intellij.psi.PsiLiteralExpression`（Java 代码中字符串字面量的 PSI 表示）。

必须在 [显式声明](plugin_dependencies.md) 中声明对 [Java 插件](idea.md#java-plugin) 的依赖。
首先，在 Gradle 构建脚本中添加对 Java 插件的依赖：

```kotlin
dependencies {
  intellijPlatform {
    // ...
    bundledPlugin("com.intellij.java")
  }
}
```

请参阅 <path>[build.gradle.kts](%gh-sdk-samples-master%/simple_language_plugin/build.gradle.kts)</path> 以获取参考信息。

然后在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中声明依赖（使用代码洞察功能）：

```xml
<depends>com.intellij.java</depends>
```

## 定义注解器 {id="define-an-annotator"}

[`SimpleAnnotator`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java) 继承自 [`Annotator`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/Annotator.java)。
考虑以 "simple:" 为前缀的字面字符串，作为 Simple 语言键的标识。
它不属于 Simple 语言本身，但是一种在其他语言（如 Java）中检测嵌入的 Simple 语言键的有用约定。
为 `simple:key` 字面表达式添加注解，并区分良好格式与未解析的属性。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleAnnotator.java" include-symbol="SimpleAnnotator"}

> 如果在此教程阶段复制了上述代码，则请移除注释 _** 教程步骤 19. …_ 下面的那行。
> `SimpleCreatePropertyQuickFix` 在教程中的 [之后](quick_fix.md) 处之前未被定义。
>
{title="SimpleCreatePropertyQuickFix"}

## 注册注解器 {id="register-the-annotator"}

使用插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.annotator"/></include>，为 `JAVA` 语言注册 Simple 语言的注解器类：

```xml
<extensions defaultExtensionNs="com.intellij">
  <annotator
      language="JAVA"
      implementationClass="org.intellij.sdk.language.SimpleAnnotator"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

作为测试，定义一个包含 Simple 语言 `prefix:value` 对的 Java 文件：

```java
public class Test {
  public static void main(String[] args) {
    System.out.println("simple:website");
  }
}
```

在运行 `simple_language_plugin` 的 IDE 开发实例中打开此 Java 文件，以检查 IDE 是否能解析属性：

![注解器](annotator.png){width="800"}

如果属性是未定义的名称，注解器会为代码标记错误。

![未解析的属性](unresolved_property.png){width="800"}

尝试将 Simple 语言 [颜色设置](syntax_highlighter_and_color_settings_page.md#run-the-project) 更改为区分注解与默认语言颜色设置。
