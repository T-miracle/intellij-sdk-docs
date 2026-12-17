<!-- Copyright 2000-2023 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 1. 前提条件

<link-summary>在实现示例自定义语言支持之前需要完成的步骤。</link-summary>

<include from="language_and_filetype.md" element-id="custom_language_tutorial_header"></include>

## 下载并安装 IntelliJ IDEA {id="download-and-install-intellij-idea"}

从 [此处](https://www.jetbrains.com/idea/download/) 下载并安装 IntelliJ IDEA。

## 检出 IntelliJ 平台源代码文件 {id="check-out-intellij-platform-source-files"}

> 虽然不是必需的，但拥有 IntelliJ 平台及所有内置插件的完整源码以便浏览，有助于找到相关实现。
>
{style="note"}

如 IntelliJ IDEA[README](%gh-ic%/README.md) 文件所述下载 IntelliJ 平台源文件。

## 安装必需插件 {id="install-required-plugins"}

确保启用了 _Plugin DevKit__ 和 _Gradle_ 插件。

<include from="snippets.topic" element-id="pluginDevKitAvailability"/>

安装并启用 [语法工具包](https://plugins.jetbrains.com/plugin/6606-grammar-kit) 和 [PsiViewer](https://plugins.jetbrains.com/plugin/227-psiviewer)（可选）插件。

## 创建项目 {id="create-a-project"}

创建一个空的 [IntelliJ 平台插件项目](creating_plugin_project.md)。
