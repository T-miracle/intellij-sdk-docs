<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 集成测试

<primary-label ref="2024.2"/>

<link-summary>如何创建 UI 和功能集成测试的教程</link-summary>

创建集成测试有多个重要原因，包括：

* 测试复杂场景：某些场景，尤其是 UI 交互，仅靠单元测试无法有效覆盖。
* 全产品测试：集成测试针对完整产品运行，而非孤立组件。
  这有助于发现单元测试可能遗漏的问题，例如模块交互问题、类路径冲突以及插件声明问题。
* 用户故事验证：集成测试通常模拟真实用户场景，确保插件从开始到结束都能可靠运行。


1. [](integration_tests_intro.md)
2. [](integration_tests_ui.md)
3. [](integration_tests_api.md)

