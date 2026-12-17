<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 项目向导

<link-summary>实现项目向导的 API，用于收集项目设置并生成新项目。</link-summary>

在基于 IntelliJ 的 IDE 中创建项目是通过 [项目向导](https://www.jetbrains.com/help/idea/new-project-wizard.html) 收集关于新项目的信息并生成项目实现的。

IntelliJ 平台提供了实现向导的 API：
- [](new_project_wizard.md) — 自 2024.2 版本起可用
- [](legacy_project_wizard.md) — 一个旧的 API，不建议在目标版本为 2024.2 及更高版本的插件中使用
