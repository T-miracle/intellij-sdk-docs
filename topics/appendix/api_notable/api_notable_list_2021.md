<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ 平台和插件 API 2021.* 中的重要变更

<link-summary>2021.* 版本中已知的重要 API 变更列表</link-summary>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

## 2021.3

### IntelliJ 平台 2021.3 {id="intellij-platform-20213"}

外部代码格式化工具 API
: 允许集成独立工具，例如：`shfmt`: [](code_formatting.md#external-code-formatter)。

`CustomComponentAction` 的简化 API
: 使用新方法 [`CustomComponentAction.updateCustomComponent(Component, Presentation)`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ex/CustomComponentAction.java) 同步给定的 Presentation 和组件状态。

高亮 API 暴露优先级范围
: 在 [`AnnotationSession`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/AnnotationSession.java)/[`LocalInspectionToolSession`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionToolSession.java) 中使用 `getPriorityRange()` 以优化粗粒度文件（例如包含单节点的 `PsiPlainTextFile` 文件）的高亮效果。

## 2021.2

### IntelliJ 平台 2021.2 {id="intellij-platform-20212"}

单元测试模式：非生产环境的 `IconManager`
: 现在 `com.intellij.ui.IconManager.createDeferredIcon()` 不再使用 `iconProducer`，这可能导致“错误”的复合图标和断言失败。
  重写 `UsefulTestCase.isIconRequired()` 返回 `true` 以恢复生产环境图标。
  或者，在 `Registry.get("psi.deferIconLoading").setValue(false)` 中调用 `setUp()` 和 `Registry.get("psi.deferIconLoading").resetToDefault()` 中的 `tearDown()`。

扩展的构造函数注入已禁用
: 请仅在需要时获取必要组件（现在已记录为 ERROR）。

语言注入
: 使用 [`LanguageInjectionContributor`](%gh-ic%/platform/core-api/src/com/intellij/lang/injection/general/LanguageInjectionContributor.java)（<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionContributor"/></include>）
  和 [`LanguageInjectionPerformer`](%gh-ic%/platform/core-api/src/com/intellij/lang/injection/general/LanguageInjectionPerformer.java)（<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.languageInjectionPerformer"/></include>）
  以自定义 [语言注入](language_injection.md#languageinjectioncontributor-and-languageinjectionperformer)。

### IntelliJ IDEA 2021.2

解耦插件
: 多个插件（Arquillian，AspectJ，CoffeeScript，JSP 调试支持（JSR45），Drools，Guice，Helidon，Java EE：企业 Java Bean（EJB），Spring OSGi，Spring Web Flow）已从内置中移除。
  如果项目包含相关框架依赖，IDE 将提示安装。
  如果插件依赖于它们，用户需要从 [JetBrains Marketplace](https://plugins.jetbrains.com) 中安装它们。

## 2021.1

### IntelliJ 平台 2021.1 {id="intellij-platform-20211"}

为自定义语言提供实时明确的导入。
: 重写 [`ReferenceImporter#isAddUnambiguousImportsOnTheFlyEnabled()`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/daemon/ReferenceImporter.java) 并提供相应的用户设置。
  使用 `HintAction` 实现 `fixSilently()`，并将其与未解析引用的高亮提示关联作为快速修复。

支持按 `VirtualFile` 单独设置编码。
: 实现 [`FileEncodingProvider`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/encoding/FileEncodingProvider.java) 并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileEncodingProvider"/></include> 中。

[JCEF](embedded_browser_jcef.md)：`CefBrowser` 的包装器。
: [`JBCefOsrHandlerBrowser`](%gh-ic%/platform/ui.jcef/jcef/JBCefOsrHandlerBrowser.java) 将请求转发至自定义 `CefRenderHandler`，例如 等，用于屏幕外渲染。

### Java 插件 2021.1 {id="java-plugin-20211"}

测试框架：`LightJavaCodeInsightFixtureTestCase` 的 JUnit4 变体
: 使用 [`LightJavaCodeInsightFixtureTestCase4`](%gh-ic%/java/testFramework/src/com/intellij/testFramework/fixtures/LightJavaCodeInsightFixtureTestCase4.kt)。
