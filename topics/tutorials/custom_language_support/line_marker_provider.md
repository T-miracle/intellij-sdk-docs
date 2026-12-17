<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 8. 行标记提供器

<link-summary>一个用于在 Java 文件中为 Simple 语言属性添加边栏图标，并允许导航到属性定义的行标记提供者示例实现。</link-summary>

<tldr>

**代码**：[`SimpleLineMarkerProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLineMarkerProvider.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

行标记有助于在边栏上为代码添加图标。
这些标记可以提供到相关代码的导航目标。

## 定义一个行标记提供者 {id="define-a-line-marker-provider"}

一个行标记提供者会在 Java 代码中注释 Simple 语言属性的使用，并提供到这些属性定义的导航。
视觉标记是编辑器窗口边栏中的 Simple 语言图标。

[`SimpleLineMarkerProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLineMarkerProvider.java) 继承自 [`RelatedItemLineMarkerProvider`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/RelatedItemLineMarkerProvider.java)。
以本示例为例，重写 `collectNavigationMarkers()` 方法以收集 Simple 语言 [关键字和分隔符](language_and_filetype.md#define-the-language) 的使用情况：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleLineMarkerProvider.java" include-symbol="SimpleLineMarkerProvider"}

从 [`GutterIconDescriptor`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/GutterIconDescriptor.java) 继承可配置在 gutter 中显示图标的方式通过 <ui-path>Settings | Editor | General | Gutter Icons</ui-path>。

## 实现行标记提供器的最佳实践 {id="best-practices-for-implementing-line-marker-providers"}

本节详细说明实现标记提供器的重要细节。

`collectNavigationMarkers()` 方法应：
* 仅返回与传入方法的元素一致的行标记信息。
  例如，如果 `getLineMarkerInfo()` 被调用时传入的是对应于_方法_的元素，则不应返回_类_标记。
* 返回 PSI 树中适当元素的行标记信息，并在正确的作用域内。
  仅返回叶元素——即即最小可能的元素。
  例如，不应为 [`PsiMethod`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiMethod.java) 返回方法标记。
  相反，应为包含方法名称的 [`PsiIdentifier`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiIdentifier.java) 返回该标记。

![行标记位置](line_marker_location.png){width="900"}

当 `LineMarkerProvider` 为 PSI 树中更高层级的 `PsiElement` 节点返回标记信息时会发生什么？
例如，如果 `MyWrongLineMarkerProvider()` 错误地返回了 `PsiMethod` 元素而非 `PsiIdentifier` 元素：

```java
final class MyWrongLineMarkerProvider implements LineMarkerProvider {
  public LineMarkerInfo getLineMarkerInfo(@NotNull PsiElement element) {
    if (element instanceof PsiMethod) {
      return new LineMarkerInfo(element, ...);
    }
    return null;
  }
}
```

`MyWrongLineMarkerProvider()` 实现的后果与 IntelliJ 平台执行检查的方式有关。
由于性能考虑，检查（尤其是 [`LineMarkersPass`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/daemon/impl/LineMarkersPass.java) 查询）会将所有 [`LineMarkerProviders`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/LineMarkerProviders.java) 元素分两阶段处理：
* 第一次遍历是针对编辑器窗口中可见的所有元素，
* 第二次遍历是针对文件中其余元素。

如果提供者对任一区域均未返回任何内容，则行标记会被清除。
然而，如果像 `actionPerformed()` 这样的方法在编辑器窗口中并非完全可见（如上图所示），且 `MyWrongLineMarkerProvider()` 为 `PsiMethod` 而非 `PsiIdentifier` 返回标记信息，则：
* 第一次遍历会移除行标记信息，因为整个 `PsiMethod` 并未可见。
* 第二遍尝试添加行标记，因为调用了 `MyWrongLineMarkerProvider()` 用于 `PsiMethod`。

因此，_行标记图标会令人烦躁地闪烁_。
为解决此情况，将 `MyWrongLineMarkerProvider` 重写为返回 `PsiIdentifier` 的信息，而不是 `PsiMethod`，如下所示：

```java
final class MyCorrectLineMarkerProvider implements LineMarkerProvider {
  public LineMarkerInfo getLineMarkerInfo(@NotNull PsiElement element) {
    if (element instanceof PsiIdentifier &&
            element.getParent() instanceof PsiMethod) {
      return new LineMarkerInfo(element, ...);
    }
    return null;
  }
}
```

## 注册行标记提供者 {id="register-the-line-marker-provider"}

`SimpleLineMarkerProvider` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.codeInsight.lineMarkerProvider"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <codeInsight.lineMarkerProvider
      language="JAVA"
      implementationClass="org.intellij.sdk.language.SimpleLineMarkerProvider"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

打开 Java [测试文件](annotator.md#run-the-project)。
现在图标出现在第3行的边栏。
用户可以点击图标跳转到属性定义。

![行标记](line_marker.png)
