<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 20. 文档

<link-summary>展示文档提供者样例实现，包含 Simple 语言属性的定义。</link-summary>

<tldr>

**引用**: [](documentation.md)

**代码**：[`SimpleDocumentationProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java)，
[`SimpleUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleUtil.java)

**测试**：[](documentation_test.md)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

> 针对 IntelliJ 平台 2023.1 或更高版本的插件，建议使用
> [](documentation.md#documentation-target-api).
>
{style="note"}

[`DocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/DocumentationProvider.java)
通过在编辑器中显示方法调用等符号的文档来帮助用户。
本教程为 Simple 语言实现该扩展点，
以显示键值对、定义它们的文件以及相关文档注释。

## 实现一个文档提供者并注册该扩展点 {id="implement-a-documentation-provider-and-register-the-ep"}

在第一步中，创建一个空类并扩展
[`AbstractDocumentationProvider`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/documentation/AbstractDocumentationProvider.java)
并将其注册到 <path>[plugin.xml](plugin_configuration_file.md)</path> 中。

```java
final class SimpleDocumentationProvider extends AbstractDocumentationProvider { }
```

确保扩展在 <path>plugin.xml</path> 中注册，如下所示：

```xml
<extensions defaultExtensionNs="com.intellij">
  <!-- Other extensions… -->
  <lang.documentationProvider
      language="Simple"
      implementationClass="org.intellij.sdk.language.SimpleDocumentationProvider"/>
</extensions>
```

## 确保使用正确的 PSI 元素 {id="ensure-that-the-correct-psi-element-is-used"}

对于 Simple 语言，考虑两种使用场景：

1. 一个简单的键是 [用于 Java 字符串字面量内部](reference_contributor.md)，
   并且键/值的文档应在 Java 文件中的引用处立即显示。
2. 光标已经位于 Simple 文件中的某个键/值定义上，此时也应显示其文档说明。

为确保 IntelliJ 平台在调用 <ui-path>View | Quick Documentation</ui-path> 时选择正确的 `SimpleProperty` 类型元素，
创建一个 `generateDoc()` 的占位实现：

```java
@Override
public @Nullable String generateDoc(PsiElement element,
                                    @Nullable PsiElement originalElement) {
  return super.generateDoc(element, originalElement);
}
```

现在在占位实现中设置断点，调试插件，并调用 <ui-path>View | Quick Documentation</ui-path>
对 Simple 属性在 Java 文件和 Simple 文件中均进行调用。
通过将光标置于键上并调用 <ui-path>View | Quick Documentation</ui-path> 来显示文档说明。

在两种情况下，提供的元素均为 `SimplePropertyImpl`，这正是预期的元素。
然而，存在两个缺点：在 Java 字符串内部，光标必须直接位于字符串中的 `key` 位置 `"simple:key"` 才能使 <emphasis> 快速文档 </emphasis> 功能生效。
由于 Simple 语言仅允许每个字符串中定义一个属性，
如果 <emphasis> 快速文档 </emphasis> 无论光标在字符串中的哪个位置，只要字符串包含一个 Simple 属性，都能正常工作，那就太好了。
在 Simple 文件内部，情况类似，只有当光标位于键上时，调用 <ui-path>View | Quick Documentation</ui-path> 才能生效。

参阅 [补充说明](#addendum) 下方内容，其中说明了如何通过额外重写 `getCustomDocumentationElement()` 方法来改善此情况。

## 从键/值定义中提取文档注释 {id="extract-documentation-comments-from-keyvalue-definitions"}

虽然 `SimpleProperty` 元素提供了其键和值，但无法直接访问可能位于键/值定义之前的注释文本。
为了在文档中也显示该注释，可添加一个小型辅助函数来提取注释文本。
该函数将位于 `SimpleUtil` 中，并能查找例如以下简短示例中位于 `apikey` 之前的注释：

```properties
# An application programming interface key (API key) is a unique
# identifier used to authenticate a user, developer, or calling
# program to an API.
apikey=ph342m91337h4xX0r5k!11Zz!
```

以下实现将检查是否存在位于 `SimpleProperty` 之前的任何注释，如果存在，
将收集所有注释行，直到遇到前一个键/值定义或文件开头。
一个需要注意的点是，由于注释行是反向收集的，因此在将它们合并为单个字符串之前必须反转列表。
使用一个简单的正则表达式来移除每行开头的井号字符和空白字符。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleUtil.java" include-symbol="findDocumentationComment"}


## 渲染文档 {id="render-the-documentation"}

通过便捷方式访问键、值、文件以及可能的文档注释，
所有要素均已就位，可以提供一个实用的 `generateDoc()` 实现。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java" include-symbol="generateDoc"}


渲染文档的创建在单独的方法中完成，以提高可读性。
它使用 `DocumentationMarkup` 来对齐和格式化内容。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java" include-symbol="renderFullDoc"}


使用的 `addKeyValueSection()` 方法只是一个用于减少重复的辅助函数。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java" include-symbol="addKeyValueSection"}


在完成上述所有步骤后，当调用 <ui-path>View | Quick Documentation</ui-path> 时，IDE会显示Simple键的渲染文档。


## 实现额外功能 {id="implement-additional-functionality"}

一个 `DocumentationProvider` 也可以实现额外功能。
例如，当简单地将鼠标悬停在代码上时，也会在短暂延迟后显示文档。
这个弹出窗口显示的信息不必与调用 <ui-path>View | Quick Documentation</ui-path> 时完全相同，但本教程恰好如此。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java" include-symbol="generateHoverDoc"}


当鼠标悬停在代码上且按住 <shortcut>Ctrl</shortcut>/<shortcut>Cmd</shortcut> 时，IDE会显示光标下符号的导航信息，
例如其命名空间或包名。
下面的实现将显示Simple键及其定义的文件。

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleDocumentationProvider.java" include-symbol="getQuickNavigateInfo"}


最后，<ui-path>View | Quick Documentation</ui-path> 也可以从自动补全弹出框中选中的条目处调用。
在这种情况下，语言开发者需要确保为生成文档提供正确的 PSI 元素。
在 Simple 语言的情况下，查找元素本身已经是 `SimpleProperty`，无需额外工作。
在其他情况下，重写 `getDocumentationElementForLookupItem() ` 并返回正确的 PSI 元素。

## 附注：选择更好的目标元素
{id="addendum"}

为了在 Java 字符串字面量的任何位置都能调用 <ui-path>View | Quick Documentation</ui-path> 用于简单属性，需要完成两个步骤：

1. 扩展点需要从 `com.intellij.lang.documentationProvider` 更改为 `com.intellij.documentationProvider`，因为只有这样，当 PSI 元素属于不同语言时才会调用简单 DocumentationProvider。
2. 需要实现 `getCustomDocumentationElement()` 方法，以找到创建文档的正确目标 PSI 元素。

因此，当前代码版本可以扩展以检查 <ui-path>View | Quick Documentation</ui-path> 是否在 Java 字符串或 Simple 文件内部被调用。
然后它使用 PSI 和 `PsiReference` 的功能来确定正确的目标元素。
这使得无论在 Java 字符串字面量还是 Simple 属性定义中如何调用，都能获取 Simple 属性的文档。

```java
@Override
public @Nullable PsiElement getCustomDocumentationElement(@NotNull Editor editor,
                                                          @NotNull PsiFile file,
                                                          @Nullable PsiElement context,
                                                          int targetOffset) {
  if (context != null) {
    // In this part the SimpleProperty element
    // is extracted from inside a Java string
    if (context instanceof PsiJavaToken &&
        ((PsiJavaToken) context).getTokenType().equals(JavaTokenType.STRING_LITERAL)) {
      PsiElement parent = context.getParent();
      PsiReference[] references = parent.getReferences();
      for (PsiReference ref : references) {
        if (ref instanceof SimpleReference) {
          PsiElement property = ref.resolve();
          if (property instanceof SimpleProperty) {
            return property;
          }
        }
      }
    }
    // In this part the SimpleProperty element is extracted
    // when inside of a .simple file
    else if (context.getLanguage() == SimpleLanguage.INSTANCE) {
      PsiElement property =
        PsiTreeUtil.getParentOfType(context, SimpleProperty.class);
      if (property != null) {
        return property;
      }
    }
  }
  return super.getCustomDocumentationElement(
      editor, file, context, targetOffset);
}
```
