<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 注册文件类型

<link-summary>注册语言文件类型，将文件扩展名和模式与语言关联。</link-summary>

<tldr>

**产品帮助**：[文件类型关联](https://www.jetbrains.com/help/idea/creating-and-registering-file-types.html)

</tldr>

开发自定义语言插件的第一步是注册与语言关联的文件类型。

IDE 通常通过查看文件名或扩展名来确定文件类型。

自定义语言文件类型是继承自 [`LanguageFileType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/LanguageFileType.java) 的类，其构造函数会传递一个 [`Language`](%gh-ic%/platform/core-api/src/com/intellij/lang/Language.java) 子类给基类。

### 注册 {id="registration"}

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.fileType"/></include> 中使用 `implementationClass` 和 `fieldName` 属性注册 `LanguageFileType` 的实现和实例。
同时，`name` 和 `language` 必须分别与 `FileType.getName()` 和由 `LanguageFileType.getLanguage()` 返回的语言 ID 相匹配。

为了在 IDE 中关联文件类型，请指定以下表格中列出的一个或多个关联项。

| 关联类型        | 属性                                          | 属性值                                                 |
|-------------------------|----------------------------------------------------|-----------------------------------------------------------------|
| 文件名扩展名   | `extensions`                                       | 不包含 `.` 前缀的分号分隔的扩展名列表      |
| 硬编码的文件名 | <p>`fileNames`/<br/>`fileNamesCaseInsensitive`</p> | 分号分隔的精确（不区分大小写）文件名列表 |
| 文件名模式     | `patterns`                                         | 分号分隔的模式列表（`*` 和 `?`）              |
| Hashbang                | `hashBangs`                                        | 分号分隔的 hash bang 模式列表                  |

**示例**
- [自定义语言支持教程：语言与文件类型](language_and_filetype.md)
- [`LanguageFileType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/LanguageFileType.java) 在 [属性语言插件](%gh-ic%/plugins/properties/properties-psi-api/src/com/intellij/lang/properties/PropertiesFileType.java) 中的子类

为验证文件类型注册正确，实现 [`LanguageFileType.getIcon()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/LanguageFileType.java) 方法，并确认与该文件类型关联的文件正确显示图标（参阅 [](icons.md)）。

### 其他功能 {id="additional-features"}

为了让 IDE 显示提示，告知用户插件支持特定文件类型，请参阅 [推荐插件](https://plugins.jetbrains.com/docs/marketplace/intellij-plugin-recommendations.html)。

为了在操作系统中控制文件类型与 IDE 的关联，请实现 [`OSFileIdeAssociation`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/OSFileIdeAssociation.java)。
