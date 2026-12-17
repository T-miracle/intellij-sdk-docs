<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 分离模式下的插件管理

<primary-label ref="2026.1"/>

<link-summary>了解分离模式下的兼容性检查、插件同步以及插件安装路径。</link-summary>

一个插件可以安装在后端、前端，或同时安装在两侧。
本文解释平台如何判断这一点，以及插件同步的工作原理。

一个单独的问题是，已安装插件中的哪些 *模块* 实际上会在每个进程中被加载。
对于拆分插件，模块的可加载性由内容模块依赖关系（如 `intellij.platform.backend` 和 `intellij.platform.frontend`）控制。
详情请参阅 [模块化插件](modular_plugins.md) 和 [分离模式](split_mode_and_remote_development.md)。

## 兼容性检查 {id="compatibility-check"}

一个插件可能：
- 仅与后端兼容
- 仅与前端兼容
- 与前后端均兼容

兼容性由插件及其内容模块声明的依赖关系决定。
默认情况下，内容模块是可选的，这意味着如果某个模块的依赖关系未满足，则该模块不会被加载，但这不会影响其他插件模块的加载。
因此，如果插件依赖关系得到满足，插件将被加载。
如果一个插件包含多个模块，且至少一个模块的依赖关系得到满足，则该插件会被加载。
关于模块和依赖关系的更多详情，请参阅 [模块化插件](modular_plugins.md)。

当插件从 JetBrains Marketplace 安装时，插件管理器会检查其与前端和后端的兼容性，并在满足依赖关系的条件下将其安装到相应位置。

## 插件同步流程 {id="plugin-sync-flow"}

当项目被打开时，前端和后端的插件集合会被进行比较。
如果检测到差异，IDE 将显示插件同步通知，允许用户选择在每侧安装哪些插件。

### 当前限制 {id="current-limitation"}

当前插件同步仅适用于在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上可用的插件。

如果插件仅从本地 ZIP 或 JAR 文件安装，同步流程将无法通过 Marketplace 元数据在另一端解析该插件。
与临时本地归档相比，更便捷的安装方式是将插件发布到 JetBrains Marketplace 或使用 [自定义插件仓库](custom_plugin_repository.md)。

<include from="snippets.topic" element-id="missingContent"/>
