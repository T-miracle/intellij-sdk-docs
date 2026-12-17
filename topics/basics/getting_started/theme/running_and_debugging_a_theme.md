<!-- Copyright 2000-2023 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 运行和调试主题

<link-summary>在实际的 IDE 实例中运行和调试主题。</link-summary>

大多数情况下，可以通过在 [主题描述文件](themes_customize.md) 编辑器中执行 <control>Preview Theme</control> 操作来预览主题插件的结果。
有时，当实现了更高级的样式选项时，预览主题可能不足以看到所有更改。
本页面说明了如何在作为 [项目 SDK](setting_up_theme_environment.md) 一部分配置的 IDE 中运行或调试主题插件。

## 创建插件运行配置 {id="create-plugin-run-configuration"}

要从主题插件项目直接运行和调试插件，必须添加一个 _Plugin_ 运行配置。

> 关于创建运行配置的更多信息，请参阅 IntelliJ IDEAWeb Help 中的 [运行/调试配置](https://www.jetbrains.com/help/idea/run-debug-configuration.html) 部分。
>

<procedure title="添加插件运行配置">

1. 转到 <ui-path>Run | Edit Configurations...</ui-path>。
2. 点击 <control>Add New Configuration...</control> 按钮（<control>+</control>）并选择 <control>Plugin</control> 类型。
3. 提供配置 <control>Name</control>、例如_运行主题_。
4. 确保 <control>Use classpath of module</control> 指定当前主题插件模块。
5. 点击 <control>Apply</control> 按钮。

</procedure>

请参阅 [](ide_development_instance.md) 部分以了解高级运行配置设置信息。
如果需要额外设置，例如系统属性，请参阅 [运行/调试配置：插件](https://www.jetbrains.com/idea/help/run-debug-configuration-plugin.html) 中关于如何配置它们的说明。

## 运行/调试主题插件 {id="rundebug-theme-plugin"}

要在 IDE 开发实例中运行主题，请选择 <ui-path>Run | Run...</ui-path> 并选择已创建的运行配置。
调试主题与之类似，但应选择 <control>Debug...</control> 操作而非 <control>Run...</control>。
