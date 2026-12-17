<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 支持的模块类型

<link-summary>添加自定义模块类型。</link-summary>

IntelliJ 平台提供了一组标准模块类型。
然而，应用程序可能需要一种尚未支持的模块类型。
本教程将演示如何注册一个新的模块类型，并将其与项目创建流程和 UI 关联起来。

本教程中使用的 [`module`](%gh-sdk-samples-master%/module) 和 [`project_wizard`](%gh-sdk-samples-master%/project_wizard) 代码示例的源代码贯穿始终。

## 前置要求 {id="pre-requirements"}

创建一个空的插件项目。
请参阅 [](creating_plugin_project.md) 部分以获取详细信息。

> 选择模块类型和通过项目向导创建模块的 UI 是 IntelliJ IDEA 特定的。
>
{style="note"}

## 注册一个新的模块类型 {id="register-a-new-module-type"}

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 配置文件中添加一个新 `com.intellij.moduleType` 的实现。

```xml
<extensions defaultExtensionNs="com.intellij">
  <moduleType
      id="DEMO_MODULE_TYPE"
      implementationClass="org.intellij.sdk.module.DemoModuleType"/>
</extensions>
```

## 实现 `ModuleType` 接口 {id="implement-moduletype-interface"}

基于 [`ModuleType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/module/ModuleType.java) 创建 `DemoModuleType` 的实现。

`getNodeIcon()` 应返回特定模块类型的图标。

```java
```
{src="module/src/main/java/org/intellij/sdk/module/DemoModuleType.java" include-symbol="DemoModuleType"}

## 实现自定义模块构建器 {id="implement-custom-module-builder"}

基于 [`ModuleBuilder`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilder.java) 创建 `DemoModuleBuilder`。

```java
```
{src="module/src/main/java/org/intellij/sdk/module/DemoModuleBuilder.java" include-symbol="DemoModuleBuilder"}

## 提供自定义向导步骤 {id="provide-custom-wizard-steps"}

为项目创建阶段提供简洁的UI组件实现。
基于 [`ModuleWizardStep`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleWizardStep.java) 创建一个通用的 `DemoModuleWizardStep`

```java
```
{src="module/src/main/java/org/intellij/sdk/module/DemoModuleWizardStep.java" include-symbol="DemoModuleWizardStep"}

## 创建新类型的模块 {id="creating-a-module-of-new-type"}

在开发实例中编译并运行插件后，创建一个新项目。
选择 <ui-path>File | New | Module...</ui-path>。
项目向导中可看到新的模块类型及其设置面板。

![新模块类型](new_module_type.png){width="800"}
