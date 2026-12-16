<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 扩展

<web-summary>
Declaring extensions in plugins to customize the IDE's behavior and functionality using available extension points.
</web-summary>

<link-summary>扩展是 IDE 中自定义功能的最常见方式。</link-summary>

_扩展_ 是插件扩展 IntelliJ 系列 IDE 功能最常用的方式。
扩展实现特定的接口或类，并在插件描述文件中[注册](#declaring-extensions)。
平台或其他插件调用这些实现，以自定义和扩展 IDE 功能。

## 常见的扩展用例 {id="common-extension-use-cases"}

以下是一些使用扩展实现的最常见任务：

* <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.toolWindow"/></include> 允许插件添加 [工具窗口](tool_windows.md)（显示在IDE用户界面两侧的面板）；
* <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationConfigurable"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectConfigurable"/></include> 允许插件向 [设置对话框](settings.md) 添加页面；
* [自定义语言插件](custom_language_support.md) 使用多个扩展点来扩展 IDE 中各种语言支持功能。

在平台和捆绑插件中提供了 1700 多个扩展点，允许自定义 IDE 行为的不同部分。

## 探索可用的扩展点 {id="exploring-available-extensions"}

### 文档 {id="documentation"}

- [](intellij_platform_extension_point_list.md)
- [](intellij_community_plugins_extension_point_list.md) (bundled plugins in IntelliJ IDEA)
- [](oss_plugins_extension_point_list.md)

Lists for other IDEs are available under _Product Specific_ (for example, [PhpStorm](php_extension_point_list.md)).

### IntelliJ Platform Explorer

通过 [IntelliJ Platform Explorer](https://jb.gg/ipe) 浏览开源 IntelliJ 平台插件的现有实现中的用法。

### 代码洞察 {id="code-insight"}

或者（或者在使用第三方扩展点时），可以在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中的 [`<extensions>`](plugin_configuration_file.md#idea-plugin__extensions) 块中使用自动完成列出指定命名空间 (`defaultExtensionNs`) 的所有可用扩展点。
在查找列表中使用 <ui-path>View | Quick Documentation</ui-path> 可以访问有关扩展点和实现的更多信息（如果适用）。

有关更多信息和策略，请参见 [](explore_api.md)。

## 声明扩展 {id=declaring-extensions}

> 在 <path>plugin.xml</path> 文件的扩展点标签和属性上提供自动完成、快速文档和其他代码洞察功能。

<procedure title="声明扩展">

1. 如果尚未在 <path>plugin.xml</path> 中添加 [`<extensions>`](plugin_configuration_file.md#idea-plugin__extensions) 元素，请添加一个。
   将 `defaultExtensionNs` 属性设置为以下值之一：
   * `com.intellij`，如果您的插件扩展了 IntelliJ 平台的核心功能。
   * `{插件的 ID}`，如果您的插件扩展了另一个插件的功能（必须配置 [插件依赖项](plugin_dependencies.md)）。
2. 在 `<extensions>` 元素中添加一个新的子元素。
   子元素的名称必须与所用[扩展点](plugin_extension_points.md)的名称一致。
3. 根据扩展点的类型，执行以下操作之一：
   * 如果使用 `interface` 属性声明了扩展点，请将 `implementation` 属性设置为实现指定接口的类的名称。
   * 如果使用 `beanClass` 属性声明了扩展点，请设置指定 bean 类中带有 [`@Attribute`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Attribute.java) 和 [`Tag`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Tag.java) 注解的所有属性。

   有关详细信息，请参见 [](plugin_extension_points.md#declaring-extension-points) 部分。
4. 除了扩展点定义的属性，扩展元素还可以指定基本属性，详见 [](plugin_configuration_file.md#idea-plugin__extensions__-) 中的属性列表。
5. 根据需要实现扩展 API（请参见 [](#implementing-extension)）。

</procedure>

下面的 <path>plugin.xml</path> 示例定义了两个用于访问 IntelliJ 平台扩展点的扩展，分别对应 <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.appStarter"/></include> 和 <include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.projectTemplatesFactory"/></include>，
以及一个扩展，用于访问另一个插件 `another.plugin` 中的 `another.plugin.myExtensionPoint` 扩展点：

```xml
<!--
  声明扩展以访问 IntelliJ 平台中的扩展点。
  这些扩展点已使用 "interface" 进行声明。
-->
<extensions defaultExtensionNs="com.intellij">
   <appStarter
           implementation="com.example.MyAppStarter"/>
   <projectTemplatesFactory
           implementation="com.example.MyProjectTemplatesFactory"/>
</extensions>

        <!--
          声明扩展以访问自定义插件 "another.plugin" 中的扩展点。
          "myExtensionPoint" 扩展点已使用 "beanClass" 进行声明，
          并公开自定义属性 "key" 和 "implementationClass"。
        -->
<extensions defaultExtensionNs="another.plugin">
  <myExtensionPoint
      key="keyValue"
      implementationClass="com.example.MyExtensionPointImpl"/>
</extensions>
```

<procedure id="implementing-extension" title="实现扩展">

请注意以下重要点：

- 扩展实现必须是无状态的。使用显式的[服务](plugin_services.md)来管理（运行时）数据。
- 避免在构造函数中进行任何初始化，另请参阅[服务](plugin_services.md#ctor)的说明。
- 不要执行任何静态初始化。使用检查 <control>Plugin DevKit | Code | Static initialization in extension point implementations(扩展点实现中的静态初始化)</control>（2023.3）。
- 不得将扩展实现同时注册为[服务](plugin_services.md)。
  使用检查 <control>Plugin DevKit | Code | Extension registered as service/component</control> (2023.3).
- 如果某个扩展实例在特定场景下不适用，可以在构造函数中抛出 [`ExtensionNotApplicableException`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ExtensionNotApplicableException.java)。

在使用 [Kotlin](using_kotlin.md) 时：

- 不要使用 `object`，而应使用 `class` 进行实现。[更多详细信息](using_kotlin.md#object-vs-class)
- 不要使用 `companion object`，以避免在加载扩展类时进行过多的类加载/初始化。
  而应改用顶层声明或对象。[更多详细信息](using_kotlin.md#companion-object-extensions)

</procedure>

### 扩展属性代码洞察 {id="extension-properties-code-insight"}

有几个工具功能可帮助在 <path>plugin.xml</path> 中配置 bean 类扩展点。

#### 必需属性 {id="required-properties"}

使用 [`RequiredElement`](%gh-ic%/platform/core-api/src/com/intellij/openapi/extensions/RequiredElement.java) 注解的属性会自动插入并进行验证。

如果允许该属性具有显式的空值，可以将 `allowEmpty` 设置为 `true`（2020.3+）。

#### 类名 {id=class-names}

匹配以下列表的属性名将解析为一个完全限定的类名：

- `implementation`
- `className`
- 以 `Class` 结尾（区分大小写）
- `serviceInterface` / `serviceImplementation`

可以通过在 [扩展点声明](plugin_extension_points.md) 中使用 [`<with>`](plugin_configuration_file.md#idea-plugin__extensionPoints__extensionPoint__with) 来指定所需的父类型。

```xml
<extensionPoint name="myExtension" beanClass="MyExtensionBean">
  <with
      attribute="psiElementClass"
      implements="com.intellij.psi.PsiElement"/>
</extensionPoint>
```

#### 自定义解析 {id=custom-resolve}

属性名 `language`（或以 `*Language` 结尾，2020.2+）解析为所有当前存在的 [`Language`](%gh-ic%/platform/core-api/src/com/intellij/lang/Language.java) ID。

类似地，`action` 和 `actionId`（2024.3+）解析为所有注册的 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) ID。

#### 废弃/ApiStatus {id="deprecationapistatus"}

标记为 `@Deprecated` 或使用任何以下 [`ApiStatus`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/ApiStatus.java) 注解的属性，如 `@Internal`、`@Experimental`、`@ScheduledForRemoval` 或 `@Obsolete`，将会被相应地高亮显示。

#### Enum properties

`Enum` attributes support code insight with _lowerCamelCased_ notation.
Note: The `Enum` implementation must not override `toString()`.

#### I18n

使用 [`@Nls`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/Nls.java) 注解可以根据文本属性 `Capitalization` 枚举值验证 UI `String` 的大小写。
