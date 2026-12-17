<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 模块化插件（实验性）

<primary-label ref="2026.1"/>

<link-summary>将插件拆分为模块以支持远程开发及其他使用场景。</link-summary>

<tldr>

**代码**：[IntelliJ 平台模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template)

</tldr>

一个经典插件有一个 [类加载器](plugin_class_loaders.md)，用于加载插件的所有类。
这种方法对许多插件来说效果良好，但在某些情况下需要更细粒度的控制：

* 为了在远程开发模式下正常工作，插件的不同部分应在后端和前端进程中分别加载；这些部分具有不同的依赖关系。
* 如果插件 `A` 中的某些类依赖于插件 `B` 中的类，应使用独立的类加载器加载，以便在不重启 IDE 的情况下卸载插件 `B`。

在这种情况下，可以使用新的模块化插件格式：插件模型版本 2。

> 新格式目前仍处于实验阶段，未来可能会发生变化。
> 除了为远程开发编写插件之外，不推荐在其他情况下使用该格式。
>
> 模块化插件只能使用 [](tools_intellij_platform_gradle_plugin.md) 开发。
>
{style="note"}

## 典型的 Split Mode 布局 {id="typical-split-mode-layout"}

一个 [分离插件](split_mode_and_remote_development.md) 通常包含至少三个模块：

- 共享模块：DTOs、RPC 接口、远程主题以及其他双方共用的代码
- 前端模块：用户界面、编辑器侧交互以及其他对延迟敏感的行为
- 后端模块：PSI、VFS、索引、项目模型、执行以及其他项目本地逻辑

请参阅 [分离模式功能指南](split_mode_feature_development.md) 了解迁移流程，参阅 [RPC 指南](remote_procedure_calls.md) 了解模块间的通信，参阅 [API 安装指南](frontend_backend_shared_apis.md) 了解常见 API 的放置指导。

## 插件模块 {id="plugin-modules"}

一个插件由一个或多个在 `content` 标签中注册的模块组成（在 [插件描述文件](plugin_configuration_file.md) 中）：

```xml

<content>
  <module name="example.core" loading="required"/>
  <module name="example.optional"/>
  <module name="example.backend"
          required-if-available="intellij.platform.backend"/>
</content>
```

模块的名称由一个必需的 `name` 属性指定，并且必须在插件内唯一。

当 IntelliJ 平台加载一个插件时，它会尝试加载其所有模块。
一个模块只有在其所有依赖项都可用时才能被加载。
如果某个模块无法加载，其行为取决于一个可选的 `loading` 属性值：

* `required`：模块是插件的必需部分；如果模块无法加载，整个插件不会被加载，并向用户显示错误。
* `optional`：模块是插件的可选部分；如果模块无法加载，将被跳过，不会阻止插件中其他模块的加载。
* 其他选项目前仅用于内部使用。

如果未指定 `loading` 属性，模块将默认被视为可选。

如果模块是可选的，可以通过 `required-if-available` 属性指定在 IDE处于特定模式时将其视为必需：

* `intellij.platform.backend`: 如果当前进程是常规 IDE 进程，或者是一个远程开发后端进程，则需要该模块；
* `intellij.platform.frontend`: 如果当前进程是常规 IDE 进程，或者是一个远程开发前端进程（JetBrains 客户端），则需要该模块。

这些依赖关系控制模块在插件安装后是否被加载。
IDE 如何确定插件的安装位置，以及后端/前端插件集如何同步，请参阅 [插件管理](plugin_management_in_split_mode.md)。

模块的源代码和资源文件必须位于独立的 Gradle 项目中，并注册在主模块的 [子模块](tools_intellij_platform_gradle_plugin_plugins.md#module) 中。

## 模块描述文件 {id="module-descriptor-file"}

一个模块必须有一个描述文件，其名称等于模块名称，并带有 <path>xml</path> 扩展名（例如，<path>example.my.module.xml</path>），直接位于相应 Gradle 项目中的 <path>main/resources</path> 目录下（**而不是** 在 <path>META-INF</path> 目录下！）。

模块描述文件使用与 [插件配置文件](plugin_configuration_file.md) 相同的格式，但仅允许以下顶层标签：
* `<resource-bundle>`
* `<extensions>`
* `<extensionPoints>`
* `<actions>`
* `<applicationListeners>`
* `<projectListeners>`

`<depends>` 标签也是不允许的。
可以使用一个特殊的 `<dependencies>` 标签来指定对其他模块和插件的依赖：

```xml
<dependencies>
  <module name="example.core"/>
  <plugin id="com.example.plugin"/>
</dependencies>
```

`<module>` 子标签用于指定对名称为给定名称的另一个模块的依赖。
`<plugin>` 子标签用于指定对 ID 为给定值的经典插件的依赖。
依赖项在运行时用于确定模块是否可以被加载，以及配置模块的类加载器。

与经典插件中的 `<depends>` 标签类似，也需要指定 [Gradle 构建脚本中的依赖关系](plugin_dependencies.md#intellij-platform-gradle-plugin-2x) 以确保其被包含在编译类路径中。

如果未指定依赖项，模块将在插件加载时始终被加载，无论当前 IDE 及其运行模式如何。

### 类加载器 {id="class-loaders"}

每个模块都有自己的类加载器。
类加载器将模块描述符中 `<dependencies>` 标签指定的模块和插件的类加载器作为其父加载器，因此如果在模块自身中未找到类，会将其委托给这些父加载器进行加载。
此外，IntelliJ 平台的核心类加载器会自动作为父类加载器添加。

如果经典插件使用 `<depends>` 标签声明对模块化插件的依赖，那么所有插件模块的类加载器都将被添加为父类加载器。

## 插件配置文件 {id="plugin-configuration-file"}

模块化插件的插件配置文件使用与 [经典插件的插件配置文件](plugin_configuration_file.md) 相同的格式。
然而，以下与类注册相关的顶层标签在该文件中是不允许的；这些标签必须位于所引用类定义的模块描述文件中：
* `<extensions>`
* `<extensionPoints>`
* `<actions>`
* `<applicationListeners>`
* `<projectListeners>`

也禁止使用 `<depends>` 标签。
依赖关系必须在模块描述文件中使用 `<dependencies>` 标签指定。
IDE 会自动将标记为 `required` 的模块的依赖项视为插件的必要依赖项，并在安装插件时建议安装或启用相应的插件。

<include from="snippets.topic" element-id="missingContent"/>
