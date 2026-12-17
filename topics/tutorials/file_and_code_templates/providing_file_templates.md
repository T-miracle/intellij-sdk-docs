<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 提供文件和代码模板

<link-summary>创建文件模板并将其分配给类别。</link-summary>

IntelliJ 平台允许插件提供特定于插件功能的自定义文件模板。
为了在插件中包含自定义模板，必须创建一个模板文件，并将其放置在插件资源的特定位置，具体位置取决于模板的用途。

## 创建文件模板 {id="creating-file-templates"}

创建文件模板有多种方式：
* [使用“File | Save File as Template…”操作](https://www.jetbrains.com/help/idea/using-file-and-code-templates.html#save-file-as-template)
* [创建一个新的文件模板](https://www.jetbrains.com/help/idea/using-file-and-code-templates.html#create-new-template)
* [复制现有的文件模板](https://www.jetbrains.com/help/idea/using-file-and-code-templates.html#copy-existing-template)

一旦文件模板创建并保存，应将其复制到插件项目中的 <path>resources</path> 目录。
创建的模板可以在 [IDE 配置目录](https://www.jetbrains.com/help/idea/directories-used-by-the-ide-to-store-settings-caches-plugins-and-logs.html#config-directory) 目录下的 <path>fileTemplates</path> 目录中找到，或者通过 <ui-path>File | Manage IDE Settings | Export Settings</ui-path> 导出，选中 <control>File Templates (schemes)</control> 复选框。
导出的 ZIP 文件将包含 <path>fileTemplates</path> 目录及其内的创建模板。
<path>fileTemplates</path> 目录应移动到插件项目中的 <path>resources</path> 文件夹，且 <path>.ft</path> 扩展点必须添加到模板文件中，例如<path>My Class.java</path> 必须重命名为 <path>My Class.java.ft</path>。

在 IDE 设置中显示的模板名称和扩展名将自动从文件名中提取。
如果模板内容包含 `#[[$` 片段，则 <control>Enable Live Templates</control> 选项将被启用。
请注意，[实时模板](live_templates.md) 表达式应使用 `#[[` 和 `]]#` 标记包围，以避免被 Apache Velocity 模板引擎解析。

> 请注意，目前在自定义插件中添加包含子文件/多个文件的模板是不被支持的。
>
{style="note"}

### 文件模板类别 {id="file-templates-categories"}

文件模板可以根据其用途和类型分配到预定义的类别中。

#### 文件 {id="files"}

<control>Files</control> 类别包含用于创建新文件的模板。
这是主分类，包含所有直接放置在 <path>fileTemplates</path> 目录中的模板。
它应仅包含给定语言核心实体的模板，如 例如、类、接口或其他用户频繁创建的项目。
如果该语言定义了大量核心实体，请参阅 [](using_file_templates.md#custom-create-file-from-template-actions) 以获得更友好的解决方案。

#### 包含 {id="includes"}

<control>Includes</control> 分类包含使用 Apache Velocity `#parse()` 指令 例如、许可证头或文档注释骨架的可复用片段。
包含位于 <path>fileTemplates/includes</path> 目录中的模板。

#### 代码 {id="code"}

<control>Code</control> 分类包含用于在现有文件中插入的模板，如 例如、在 [意图操作](code_intentions.md) 或 [快速修复](code_inspections.md#quick-fix-implementation) 中使用的代码片段。
包含位于 <path>fileTemplates/code</path> 目录中的模板。

#### 内部 {id="internal"}

<control>Internal</control> 类别包含默认情况下在 IDE设置中不可见且无法由用户编辑的模板。
包含位于 <path>fileTemplates/internal</path> 目录中的模板。

#### 其他 {id="other"}

<control>Other</control> 类别包含其他按组组织的模板。
它包含位于 <path>fileTemplates/j2ee</path> 目录中的模板，并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileTemplateGroup"/></include> 进行注册。
注意，<path>j2ee</path> 目录名称是历史遗留的，与J2EE技术无关。
该类别适用于不用于创建核心语言实体或用户使用频率较低的模板，例如 例如特定的XML配置文件，Java语言中的框架特定类等。
为了将文件模板包含在 <control>Other</control> 部分的 <ui-path>Settings | Editor | File and Code Templates</ui-path> 设置页面中，请提供一个扩展点的实现
[`FileTemplateGroupDescriptorFactory`](%gh-ic%/platform/lang-api/src/com/intellij/ide/fileTemplates/FileTemplateGroupDescriptorFactory.java)
并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileTemplateGroup"/></include> 进行注册。

**示例：**
[`MavenFileTemplateGroupFactory`](%gh-ic%/plugins/maven/src/main/java/org/jetbrains/idea/maven/utils/MavenFileTemplateGroupFactory.java)

注意
[`FileTemplateGroupDescriptor`](%gh-ic%/platform/lang-api/src/com/intellij/ide/fileTemplates/FileTemplateGroupDescriptor.java)
是 的子类
[`FileTemplateDescriptor`](%gh-ic%/platform/core-api/src/com/intellij/ide/fileTemplates/FileTemplateDescriptor.java),
允许创建嵌套组。

## 创建文件模板描述 {id="creating-file-template-description"}

默认情况下，描述内容包含关于该模板语法和属性的通用文本。
高度建议提供自定义描述，说明其用途以及所有可用属性。
通过创建一个名称与模板名称相同但扩展名为 <path>.html</path> 的 HTML 文件来覆盖默认描述。
示例：
* 模板文件名：<path>My Class.java.ft</path>
* 描述文件名：<path>My Class.java.html</path>

描述文件必须与模板文件位于同一目录下。
建议遵循来自
[`default.html`](%gh-ic%/platform/platform-resources-en-file-templates/src/fileTemplates/default.html)
文件的约定。

> 如果插件项目是多模块结构，并且将资源合并为单个 JAR 文件，请确保所有模板描述文件具有唯一名称或路径。
> 否则，仅最后一个打包的描述文件将在分发包中存在。
>
{style="warning"}

> 请参阅 [](providing_translations.md#bundled-translations) 部分，了解如何在插件中提供文件模板描述文件的翻译。

## 提供默认文件模板属性 {id="providing-default-file-template-properties"}

一个文件模板体可以使用 IntelliJ 平台内置的 [预定义属性](https://www.jetbrains.com/help/idea/file-template-variables.html#predefined_template_variables) 集合。
某些语言或框架可能需要向现有模板暴露额外的属性。
为了提供自定义属性，需实现
[`DefaultTemplatePropertiesProvider`](%gh-ic%/platform/lang-api/src/com/intellij/ide/fileTemplates/DefaultTemplatePropertiesProvider.java)
并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.defaultTemplatePropertiesProvider"/></include> 进行注册。

**示例：** Java 插件的
[`TemplatePackagePropertyProvider`](%gh-ic%/java/java-impl/src/com/intellij/ide/fileTemplates/TemplatePackagePropertyProvider.java)
基于文件创建目录提供 `PACKAGE_NAME` 属性。
