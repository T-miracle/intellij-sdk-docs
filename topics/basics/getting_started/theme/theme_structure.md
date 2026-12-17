<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 主题结构

<link-summary>主题插件项目结构概览及最重要的元素。</link-summary>

主题是 [IntelliJ 平台插件](plugin_structure.topic) 中的组件。
主题插件应独立存在，不应与其他插件功能结合。

<include from="developing_themes.md" element-id="themeSamplePlugin"/>

主题包含多个组件：
* 主题插件项目 <path>resources</path> 文件夹中的必需主题描述（JSON）文件。
* 插件的 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中必须包含一个 `themeProvider` 声明，该文件位于插件项目中的 <path>META-INF</path> 文件夹内。
* 可选的编辑器方案描述（XML）文件，源自导出的 IDE 编辑器方案。
  该文件位于插件项目中的 <path>resources</path> 文件夹内。
* 可选的背景图像文件，位于插件项目中的 <path>resources</path> 文件夹内。
* 可选的图标图像文件，位于插件项目中的 <path>resources</path> 文件夹内。

![主题组件](theme_components.png)

## 主题描述文件 {id="theme-description-file"}

每个主题项目中最重要的是主题描述文件。
使用 [主题向导](creating_theme_project.md) 生成的默认文件内容是一组简短的键值对：

```json
{
  "name": "theme_basics",
  "author": "",
  "dark": false,
  "editorScheme": "/theme_basics.xml",
  "ui": {
  }
}
```

* `name` 键与主题描述 <path>\$THEME_NAME\$.theme.json</path> 文件名的前半部分匹配。
  `name` 的值在主题插件安装到 IDE 时会显示在 [主题](https://www.jetbrains.com/help/idea/settings-appearance.html)<control>Settings</control> 下拉列表中。
* `author`- 指定主题作者（默认为空）。
* `dark`- 确定基础主题（_Light_ 或 _Darcula_）进行定制。
* `editorScheme`- 指定描述编辑器中字体和颜色的编辑器方案文件（更多详情请参阅 [](themes_extras.md#adding-a-custom-editor-scheme)）。
* `ui`- 允许覆盖基础主题（_Light_ 或 _Darcula_）的属性（更多详情请参阅 [](themes_customize.md#custom-ui-control-colors)）。

向导还会在插件的 [`<extensions>`](plugin_configuration_file.md#idea-plugin__extensions) 部分的 <path>plugin.xml</path> 文件中创建一个 `themeProvider` 声明。
该声明通过生成的唯一 `id` 将主题描述文件绑定到主题提供者扩展。

```xml
<extensions defaultExtensionNs="com.intellij">
  <themeProvider
      id="eb9b7461-397b-4b98-a422-224fc0a74564"
      path="/theme_basics.theme.json"/>
</extensions>
```

> 不要修改或重用生成的 `id` 属性的现有值。
>
{style="warning"}

## 主题定制 {id="theme-customization"}

以下部分详细描述了主题定制的可能性：
* [](themes_customize.md#customizing-icons)
* [](themes_customize.md#customizing-ui-controls)
* [](themes_extras.md#adding-a-custom-editor-scheme)
* [](themes_extras.md#adding-a-custom-background-image)
