<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 15. 基于结构的导航栏

<link-summary>提供带结构感知的导航栏示例，显示包含当前文件位置和 Simple 语言元素的路径片段。</link-summary>

<tldr>

**引用**: [](navbar.md)

**代码**：[`SimpleStructureAwareNavbar`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureAwareNavbar.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

启用结构感知功能后，
[导航栏](https://www.jetbrains.com/help/idea/guided-tour-around-the-user-interface.html#navigation-bar)
会根据光标位置显示当前文件中的结构元素。
例如，在 Java 中，它用于显示光标当前位置所在的类和方法。

## 定义一个结构感知的导航栏 {id="define-a-structure-aware-navbar"}

[`SimpleStructureAwareNavbar`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureAwareNavbar.java) 实现了
[`StructureAwareNavBarModelExtension`](%gh-ic%/platform/structure-view-impl/src/com/intellij/ide/navigationToolbar/StructureAwareNavBarModelExtension.kt).

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleStructureAwareNavbar.java" include-symbol="SimpleStructureAwareNavbar"}

## 注册结构感知的导航栏 {id="register-the-structure-aware-navbar"}

`SimpleStructureAwareNavbar` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.navbar"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <navbar implementation="org.intellij.sdk.language.SimpleStructureAwareNavbar"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

打开 <path>test.simple</path> 文件，并将光标定位在任意属性上。
导航栏显示该属性的名称和图标。

![带结构感知的导航栏](structure_aware_navbar.png)
