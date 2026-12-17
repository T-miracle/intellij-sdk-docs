<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 市场推广

> 请务必遵循 [插件概览页面](https://plugins.jetbrains.com/docs/marketplace/best-practices-for-listing.html) 中的指南，以在 JetBrains Marketplace 上获得最佳插件展示效果。
>
> 《忙碌的插件开发者 第2集》更详细地讨论了 [优化 JetBrains 市场插件页面的 5 个技巧](https://youtu.be/oB1GA9JeeiY?t=52)。
>
> 插件供应商也可以向 JetBrains 平台博客提交博客文章，详情请参阅 [为博客做出贡献](https://plugins.jetbrains.com/docs/marketplace/contributing-to-the-blog.html)。

<link-summary>用于市场材料的控件和徽章</link-summary>

## 可嵌入控件 {id="embeddable-widgets"}

[JetBrains Marketplace](https://plugins.jetbrains.com) 提供了可嵌入的控件，插件作者可通过简单的代码片段将其放置在自己的网站上：

- 可嵌入的 **插件卡片** – 渲染一个包含插件名称、图标、描述、最后更新时间和下载次数的信息卡片，
- 可嵌入的“安装插件”按钮 – 提供一个按钮，允许用户在当前打开的 IDE 中直接安装插件。

有关更多详情，请参阅 [可嵌入内容](https://plugins.jetbrains.com/docs/marketplace/embeddable-content.html) 部分在 JetBrains Marketplace 文档中的说明。

## 读取说明徽章 {id="readme-badges"}

在开源项目中将徽章添加到 <path>README</path> 文件中是常见的做法，用于为用户提供额外信息。

下面列出了一些由 [shields.io](https://shields.io) 提供的与 IntelliJ SDK 和插件开发相关的徽章：

> 以下代码片段包含 `:pluginId` 和 `:packageName` 占位符。
>
> `:pluginId` 可以从插件页面 URL 获取，例如：`https://plugins.jetbrains.com/plugin/6954-kotlin`——在此情况下为 `6954`。
>
> `:pluginId` 也接受可在 <control>Versions</control> 选项卡中找到的字符串 ID，例如 `https://plugins.jetbrains.com/plugin/6954-kotlin/versions`。
>
> `:packageName` 用于 ReSharper 仅接受字符串 ID。
>
{style="note"}

### 下载 {id="downloads"}

IntelliJ 插件

![下载](https://img.shields.io/badge/downloads-10M-brightgreen)

```md
![Downloads](https://img.shields.io/jetbrains/plugin/d/:pluginId)
```

ReSharper 插件

![下载](https://img.shields.io/badge/downloads-90k-brightgreen)

```md
![Downloads](https://img.shields.io/resharper/dt/:packageName)
```

### 评分 {id="rating"}

IntelliJ 插件数值评分

![评分](https://img.shields.io/badge/rating-4.5/5-brightgreen)

```md
![Rating](https://img.shields.io/jetbrains/plugin/r/rating/:pluginId)
```

IntelliJ 插件星级评分

![评分](https://img.shields.io/badge/rating-%E2%98%85%E2%98%85%E2%98%85%E2%98%85%C2%BD-brightgreen){ignore-vars="true"}

```md
![Rating](https://img.shields.io/jetbrains/plugin/r/stars/:pluginId)
```

### 版本 {id="version"}

IntelliJ 插件

![版本](https://img.shields.io/jetbrains/plugin/v/IdeaVim)

```md
![Version](https://img.shields.io/jetbrains/plugin/v/:pluginId)
```

ReSharper 插件

![版本](https://img.shields.io/badge/resharper-v2017.2.0-blue)

```md
![Version](https://img.shields.io/resharper/v/:packageName)
```

ReSharper 插件（含预发布版本）


![版本](https://img.shields.io/badge/resharper-v2017.3.0--pre0001-yellow)

```md
![Version](https://img.shields.io/resharper/v/:packageName?include_prereleases)
```

### 其他徽章 {id="other-badges"}

GitHub 操作流程

![构建](https://github.com/JetBrains/intellij-sdk-docs/actions/workflows/code-samples.yml/badge.svg)

```md
![Build](https://github.com/<OWNER>/<REPOSITORY>/actions/workflows/<WORKFLOW_FILE>/badge.svg)
```
