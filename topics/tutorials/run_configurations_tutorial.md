<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 运行配置教程

<link-summary>实现自定义运行配置教程。</link-summary>

<tldr>

**产品帮助**：[运行/调试配置](https://www.jetbrains.com/idea/help/run-debug-configuration.html)

</tldr>

本逐步指南展示了如何注册并实现一个简单的 [运行配置](run_configurations.md)。
运行配置用于在 IntelliJ 平台产品中运行内部和外部进程。

完整的实现可在 [代码示例](%gh-sdk-samples-master%/run_configuration) 中找到。

## 前置要求 {id="pre-requirements"}

创建一个空的插件项目。
请参阅 [](creating_plugin_project.md) 部分以获取详细信息。

## 实现一个 `ConfigurationType` {id="implement-a-configurationtype"}

实现 [`ConfigurationType`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationType.java)：

```java
```
{src="run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoRunConfigurationType.java" include-symbol="DemoRunConfigurationType"}

## 注册 `ConfigurationType` {id="register-the-configurationtype"}

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.configurationType"/></include> 中注册已实现的配置类型到 [plugin.xml](%gh-sdk-samples-master%/run_configuration/src/main/resources/META-INF/plugin.xml)：

```xml
<extensions defaultExtensionNs="com.intellij">
  <configurationType
      implementation="org.jetbrains.sdk.runConfiguration.DemoRunConfigurationType"/>
</extensions>
```

## 实现一个 `ConfigurationFactory` {id="implement-a-configurationfactory"}

通过实现一个新的 [`ConfigurationFactory`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationFactory.java) 来创建自定义运行配置。

```java
```
{src="run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoConfigurationFactory.java" include-symbol="DemoConfigurationFactory"}

实现一个扩展 [`RunConfigurationOptions`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfigurationOptions.kt) 的配置选项类，用于存储设置。

```java
```
{src="run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoRunConfigurationOptions.java" include-symbol="DemoRunConfigurationOptions"}

## 实现一个 `RunConfiguration` {id="implement-a-runconfiguration"}

为了让更改在 UI 中可见，需实现一个新的运行配置。

> 在大多数情况下，只需从 [`RunConfigurationBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfigurationBase.java) 派生一个自定义运行配置类即可。
> 如果需要实现特定设置的外部化规则和 I/O 行为，请使用 [`RunConfiguration`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfiguration.java)。
>
{style="note"}

```java
```
{src="run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoRunConfiguration.java" include-symbol="DemoRunConfiguration"}

## 实现 `SettingsEditor` {id="implement-the-settingseditor"}

```java
```
{src="run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoSettingsEditor.java" include-symbol="DemoSettingsEditor"}

## 编译并运行插件 {id="compile-and-run-the-plugin"}

<procedure>

1. 安装插件 [运行](creating_plugin_project.md#running-the-plugin)。
2. 转到 <ui-path>Run \| Edit Configurations...</ui-path>，点击 <control>Add</control> 按钮（<control>+</control> 图标），并选择 <control>Demo</control>。
3. 在 <control>Script file</control> 字段中提供一个示例脚本路径（例如显示“Hello world”消息）。
4. 点击 <control>Apply</control> 按钮并关闭对话框。
5. 在运行工具栏中选择已创建的配置并点击运行按钮。

脚本应被执行，其结果应在控制台中显示。

</procedure>
