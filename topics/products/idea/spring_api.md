<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Spring API
<primary-label ref="IntelliJIDEA"/>

<link-summary>通过 Spring API 扩展 IntelliJ IDEA 对 Spring 框架的支持。</link-summary>
<p id="excerpt">
第三方插件可以通过 Spring API 复用、集成或扩展 IntelliJ IDEA 对 Spring 框架的支持。
</p>

请参阅 [Spring 框架支持](https://lp.jetbrains.com/intellij-idea-spring/) 以获取一般功能概览。

使用 Spring API 的一个流行插件是 [hybris集成](https://plugins.jetbrains.com/plugin/7525-hybris-integration)。

开发插件需要 _IntelliJ IDEA_。

## 项目设置 {id="setting-up-project"}

配置 [Gradle](creating_plugin_project.md) 以指向 [IntelliJ IDEA](idea.md)，然后 [添加依赖](plugin_dependencies.md) 到内置的 Spring 插件，ID 为 `com.intellij.spring`。

请仅在插件中使用 <path>spring-api.jar</path> 中暴露的与 Spring 相关的功能（源码位于 <path>\$IDEA_HOME\$/lib/src/src_spring-boot-openapi.zip</path>）。
使用 Spring 插件本身（<path>spring.jar</path>）中的任何其他“内部”（实现）类是 _不支持_ 的。

### plugin.xml
将 `<depends>com.intellij.spring</depends>` 添加到 <path>[plugin.xml](plugin_configuration_file.md)</path> 中，以要求“Spring 支持”插件被激活。
所有可用的扩展点均在 `com.intellij.spring` 前缀下提供。
请注意，“Spring Support”插件本身依赖于几个其他插件，这些插件需要在沙箱中启用（请参阅启动时的通知）。

## 主要概念 {id="main-concepts"}
Spring 面板可以附加到一个模块上。
几乎所有 Spring 功能都需要一个已存在且正确的 Spring 面板配置。

Spring 面板通常包含一个或多个由用户配置或自动提供文件集，这些文件集将一组与 Spring 相关的配置文件（XML、代码、.properties 或其他配置文件）分组在一起。

一个文件集通常对应于运行时的实际应用上下文配置。
可以通过依赖于另一个文件集（可能来自另一个模块）来建模层次结构。

API 使用者通常更倾向于使用 `SpringModel`，它建立在文件集之上。

## API 更新 {id="api-updates"}
> 2017.3: `LocalXmlModel#setActiveProfiles` & `LocalAnnotationModel#setActiveProfiles` 已被弃用，并将在 2018.1 中移除。
>
{style="note"}

> 自 2016.2 版本起，bean _type_ 的内部表示已从 `PsiClass` 更改为 `PsiType`，请注意弃用情况。
>
{style="note"}

> 一些核心类在 14(.1) 中发生了变更；请参阅 "_版本 14(.1)_" 中的说明，了解如何替换现有的 API 调用。
>
{style="note"}

## 如何操作... {id="how-do-i"}

> 请参阅 [](spring_extension_point_list.md) 以获取完整列表。
>
{style="note"}

### Spring 配置 {id="spring-setup"}
要检查 Spring/Spring 组件是否存在，请参阅 `com.intellij.spring.model.utils.SpringCommonUtils`。

_2016.2_ 请参阅 `com.intellij.spring.SpringLibraryUtil` 以获取当前使用的 Spring 版本信息。

### Spring 模型 {id="spring-model"}

#### 通过文件、PSI 元素等获取 Spring 模型 {id="obtain-spring-model-by-a-file-psi-element"}
参阅 `SpringManager#getSpringModel(s)...` 和 `com.intellij.spring.model.utils.SpringModelUtils`。

#### 贡献隐式模型 {id="contribute-implicit-model"}
请参阅 `com.intellij.spring.SpringModelProvider` 以提供隐式文件集（例如由另一个框架在特定配置文件中提供）。

_版本 15_
请参阅 `com.intellij.spring.facet.SpringAutodetectedFileSet` 以获取一个便捷的基类。
请注意，在 Spring 面板中无法由用户编辑/修改自动检测到的文件集。

#### 自定义隐式模型配置 {id="customize-implicit-models-configuration"}
_2017.1_ 请参阅 `com.intellij.spring.facet.SpringFileSetEditorCustomization` 以自定义特定自动检测文件集的显示内容和/或添加额外设置/操作。

#### 贡献隐式 Bean {id="contribute-implicit-beans"}
请参阅 `com.intellij.spring.model.jam.CustomComponentsDiscoverer` 或 `com.intellij.spring.model.SpringImplicitBeansProviderBase` 以提供隐式（框架特定）的 Bean（例如“servletContext”由 Spring MVC 提供）。

_版本 15_
`CustomComponentsDiscoverer` 已分别拆分为 `com.intellij.spring.model.custom.CustomLocalComponentsDiscoverer` 和 `com.intellij.spring.model.custom.CustomModuleComponentsDiscoverer`。

#### 贡献自定义 Bean 作用域 {id="contribute-custom-bean-scope"}
_版本 14_
请参阅 `com.intellij.spring.model.scope.SpringCustomBeanScope` 以提供自定义（例如 框架特定）的 Bean 作用域。

#### 获取/创建 Spring 配置文件 {id="obtaincreate-spring-profiles"}
_版本 14.1_
`com.intellij.spring.profiles.SpringProfilesFactory`

### Bean {id="beans"}

#### 按名称搜索 Bean {id="search-for-bean-by-name"}
`com.intellij.spring.CommonSpringModel#findBeanByName`

_版本 14_：`com.intellij.spring.model.utils.SpringModelSearchers#findBean`

#### 按类型搜索 Bean {id="search-for-beans-by-type"}
选择 `com.intellij.spring.CommonSpringModel#findBeansByPsiClassXXX` 的一个变体（请注意已弃用的方法）。

_版本 14_：`com.intellij.spring.model.utils.SpringModelSearchers#findBeans`

_版本 16_：注意 `SpringModelSearchParameters.BeanClass#withInheritors(GlobalSearchScope)` 的弃用

#### 检查是否存在具有给定名称/类型的 Bean {id="check-if-a-bean-with-given-nametype-exists"}
_版本 14_：`com.intellij.spring.model.utils.SpringModelSearchers#doesBeanExist`（请注意已弃用的方法）

#### 将 Bean 标记为基础设施 Bean {id="mark-bean-as-infrastructure-bean"}
_版本 14_：实现 `SpringInfrastructureBean`，此类 Bean 会获得特殊图标，并可在 UI 的多个位置进行过滤。

### XML 配置 {id="xml-configuration"}
所有基于 XML 的 Spring 配置文件的支持均通过 [DOM API](xml_models_dom.md) 提供。

#### 增加对额外 Spring 命名空间的支持 {id="add-support-for-additional-spring-namespace"}
参阅 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spring.customNamespaces"/></include>，注册的命名空间键必须与插件通过 `@Namespace` 注册的 DOM 元素命名空间键一致。
通过标准 `DomExtender<Beans>` 扩展点或 `com.intellij.spring.dom.SpringCustomNamespaces#registerExtensions`（版本 14）注册可用元素。

请注意 `getModelVersion` 和 `getStubVersion`（参阅 Javadoc）。

#### 在 DOM 元素中添加对 Spring Bean 的引用 {id="add-reference-to-spring-bean-in-dom-element"}
使用以下模板：

```java
@Convert(SpringBeanResolveConverter.class)
@RequiredBeanType("fqn.to.required.class") // optional
GenericAttributeValue<SpringBeanPointer> getMyAttributeName();
```

### 代码配置 {id="code-configuration"}

#### 在 JAM 元素中添加对 Spring Bean 的引用 {id="add-reference-to-spring-bean-in-jam-element"}
_版本 14_

```java
JamStringAttributeMeta.Single<SpringBeanPointer> ATTRIBUTE_META =
    JamAttributeMeta.singleString("attributeName",
        new SpringBeanReferenceJamConverter("fqn.to.required.class"));
```

#### @AliasFor
_版本 16_
请参阅 `com.intellij.spring.model.aliasFor.SpringAliasForUtils` 以获取相应的 `@AliasFor` JAM。

### spring.factories
_版本 15_
请参阅 `com.intellij.spring.spi.SpringSpiManager`。

### IDE 功能 {id="ide-features"}

#### 为 Spring Validator 添加检查 {id="add-inspections-to-spring-validator"}
为 Spring Validator（*设置）添加额外的检查（例如用于自定义命名空间）|编译器|通过 `com.intellij.spring.SpringInspectionsRegistry$Contributor` 在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spring.inspectionsRegistryContributor"/></include> 中进行验证。

#### 为 Spring Validator 添加额外文件 {id="add-additional-files-to-spring-validator"}
_版本 14.1_
通过 `com.intellij.spring.SpringInspectionsRegistry$AdditionalFilesContributor` 注册由 Spring Validator 注册的检查可处理的额外文件（例如特定的 <path>.properties</path> 配置文件）

#### 配置其他框架的 Spring 支持 {id="configure-spring-support-for-other-frameworks"}
使用 `com.intellij.spring.facet.SpringConfigurator` 在通过框架向导添加 Spring 组件时提供“自动”配置。

#### 用户界面/展示 {id="uipresentation"}
请不要直接引用 `SpringApiIcons` 中的 bean 图标，而应使用 `SpringPresentationProvider` 以复用统一的图标/bean 名称。
请参阅 `SpringBeansPsiElementCellRenderer` 作为弹出框/列表渲染器。

## Spring Boot
_2018.1_

Spring Boot API 允许在 IDE 中扩展或访问 Spring Boot 特定的支持功能。

> 虽然 JetBrains 试图保持兼容性，请做好政策可能更加宽松的准备。
>
{style="warning"}

### 设置 {id="setting-up"}
将 [添加依赖](plugin_dependencies.md) 添加到内置的 Spring Boot 插件（ID 为 `com.intellij.spring.boot`）。
Spring Boot API 的源代码可在 <path>\$IDEA_HOME\$/lib/src/src_spring-boot-openapi.zip</path> 中获取。

### 更新 plugin.xml {id="update-pluginxml"}
将 `<depends>com.intellij.spring.boot</depends>` 添加到 <path>[plugin.xml](plugin_configuration_file.md)</path> 中，以要求激活“Spring Boot”插件。
所有可用的扩展点均在 `com.intellij.spring.boot` 前缀下提供。

### Spring Boot 库 {id="spring-boot-library"}
使用 `com.intellij.spring.boot.library.SpringBootLibraryUtil` 查询常用附加库的版本和可用性。

### 自定义配置文件格式 {id="custom-configuration-files-format"}
`com.intellij.spring.boot.model.SpringBootModelConfigFileContributor` 支持添加对自定义配置文件格式的支持。

### 自动配置支持 {id="auto-configuration-support"}
在 IDE 设计时，可通过 `com.intellij.spring.boot.model.autoconfigure.conditions.ConditionalContributor` 模拟现有的 `Condition` 实现。

实现 `com.intellij.spring.boot.model.autoconfigure.conditions.jam.ConditionalOnJamElement` 的自定义 `@ConditionalOn...` 注解将被自动加入评估过程。

### Spring Initializr
`com.intellij.spring.boot.initializr.SpringInitializrModuleBuilderPostTask` 允许在模块创建后执行自定义设置步骤（例如与构建系统集成）。

### 端点选项卡 {id="endpoint-tab"}
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spring.boot.run.endpoint"/></include> 来添加自定义 Actuator 端点选项卡。
所有设置都应通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.spring.boot.run.endpointTabConfigurable"/></include> 在“Spring Boot”设置选项卡中暴露。
