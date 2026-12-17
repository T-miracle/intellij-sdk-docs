<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 进度指示器

<link-summary>使用进度指示器的用户界面指南。</link-summary>

<tldr>

**实现**：在 [进度 API](background_processes.md#tracking-progress) 和 [Kotlin 协程](execution_contexts.topic#progress-reporting) 中进行进度跟踪

</tldr>

进度指示器向用户表明某个操作正在进行，应用程序并未冻结。

## 何时使用 {id="when-to-use"}

对持续时间超过 1 秒的操作显示进度指示器。
对于持续时间较短的操作不要显示。
操作完成后移除指示器。

## 类型 {id="types"}

IntelliJ 平台中使用两种类型的进度指示器：进度条和 loader。

![](01.png){width=706}

### 加载器 {id="loader"}
对于本地或内联操作使用 [loader](loader.md)：

* 在字段、组合框、组合框、树节点或列表节点中加载内容
* 在一个 [空状态](empty_state.md) 中加载内容
* 显示某个操作正在进行，例如应用过滤器或刷新数据


### 进度条 {id="progress-bar"}
使用一个 [进度条](progress_bar.md) 用于后台或系统操作：

* 更新主窗口、工具窗口或编辑器的内容
* 显示需要视觉跟踪的长时间运行任务

