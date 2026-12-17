<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 持久化模型

<link-summary>IntelliJ 平台持久性模型简介。</link-summary>

IntelliJ 平台持久化模型用于存储多种信息。
例如，[运行配置](run_configurations.md) 和 [设置](settings.md) 使用持久化模型进行存储。

有两种不同的方法，具体取决于要持久化的数据类型：
* [组件状态的持久化](persisting_state_of_components.md)
* [敏感数据的持久化](persisting_sensitive_data.md)

为了在不同 IDE 安装之间共享应用级设置，请参阅 [](roaming_settings.md)。

[将插件拆分](split_mode_and_remote_development.md) 可能还需要为持久化设置显式同步元数据。
请参阅 [](persistent_state_in_split_mode.md)。
