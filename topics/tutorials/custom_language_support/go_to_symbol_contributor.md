<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 13. 跳转到符号贡献者

<link-summary>“跳转到符号”贡献者的示例实现，支持搜索并导航到 Simple 语言属性定义。</link-summary>

<tldr>

**引用**: [](go_to_class_and_go_to_symbol.md)

**代码**：
[`SimpleChooseByNameContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleChooseByNameContributor.java),
[`SimplePsiImplUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimplePsiImplUtil.java)

</tldr>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

一个 _跳转到符号贡献者_ 可帮助用户通过名称导航到任意 PSI 元素。

## 为生成的 PSI 元素定义一个辅助方法 {id="define-a-helper-method-for-generated-psi-elements"}

为了指定 PSI 元素在 <ui-path>Navigate | Symbol</ui-path> 弹出窗口、<control>Structure</control> 工具窗口或其他组件中的外观，它应实现 `getPresentation()`。
此方法在工具类 `SimplePsiImplUtil` 中定义，且解析器和 PSI 类需要重新生成。
在 [`SimplePsiImplUtil`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimplePsiImplUtil.java) 中添加以下方法：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/psi/impl/SimplePsiImplUtil.java" include-symbol="getPresentation"}

此外，为了为显示项提供图标，需扩展 [`IconProvider`](%gh-ic%/platform/core-api/src/com/intellij/ide/IconProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.iconProvider"/></include> 中注册它。
参阅 [`SimplePropertyIconProvider`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimplePropertyIconProvider.java)：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimplePropertyIconProvider.java" include-symbol="SimplePropertyIconProvider"}

## 更新语法并重新生成解析器 {id="update-grammar-and-regenerate-the-parser"}

现在在 <path>Simple.bnf</path> 语法文件的 `property` 方法定义中添加 `SimplePsiImplUtil.getPresentation()`，通过将 `property` 的定义替换为以下内容来实现。
更新文件后，请别忘了重新生成解析器！
右键点击 <path>Simple.bnf</path> 文件，选择 <control>Generate Parser Code</control>。

```bnf
property ::= (KEY? SEPARATOR VALUE?) | KEY {
  mixin="org.intellij.sdk.language.psi.impl.SimpleNamedElementImpl"
  implements="org.intellij.sdk.language.psi.SimpleNamedElement"
  methods=[getKey getValue getName setName getNameIdentifier getPresentation]
}
```

## 定义一个跳转到符号的贡献者 {id="define-a-go-to-symbol-contributor"}

为了向 <ui-path>Navigate | Symbol</ui-path> 结果中添加项目，需继承 [`ChooseByNameContributorEx`](%gh-ic%/platform/lang-impl/src/com/intellij/navigation/ChooseByNameContributorEx.java)
以创建 [`SimpleChooseByNameContributor`](%gh-sdk-samples-master%/simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleChooseByNameContributor.java)：

```java
```
{src="simple_language_plugin/src/main/java/org/intellij/sdk/language/SimpleChooseByNameContributor.java" include-symbol="SimpleChooseByNameContributor"}

## 注册 Go To Symbol 贡献者 {id="register-the-go-to-symbol-contributor"}

`SimpleChooseByNameContributor` 的实现通过插件配置文件中的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.gotoSymbolContributor"/></include> 注册到 IntelliJ 平台中。

```xml
<extensions defaultExtensionNs="com.intellij">
  <gotoSymbolContributor
      implementation="org.intellij.sdk.language.SimpleChooseByNameContributor"/>
</extensions>
```

## 运行项目 {id="run-the-project"}

安装插件 [运行](creating_plugin_project.md#running-the-plugin)。

IDE 现在支持通过 <ui-path>Navigate | Symbol</ui-path> 操作按名称模式跳转到属性定义。

![跳转到符号](go_to_symbol.png){width="800"}
