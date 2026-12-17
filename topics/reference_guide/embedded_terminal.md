<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 内嵌终端

<primary-label ref="2025.3"/>

<link-summary>描述了在 IDE 内部的终端 API，用于与 shell 交互。</link-summary>

IntelliJ 平台提供了多个终端实现：

* Classic Terminal — 最初的实现，长期作为默认选项。
* [重设计的终端](https://blog.jetbrains.com/platform/2025/07/the-reworked-terminal-becomes-the-default-in-2025-2/) — 自 2025.2 版本起成为默认选项。
* [实验性终端](https://blog.jetbrains.com/idea/2024/02/the-new-terminal-beta-is-now-in-jetbrains-ides/) — 已弃用的实验性实现。

所有三个实现暴露了不同的 API，建议使用 _重设计终端 API_（本文档中描述）。
从本处开始，_终端_ 一词始终指代 _重设计终端_。

> 终端 API 自 2025.3 版本起可用。
> 该 API 仍处于开发阶段，处于实验状态。
> 其某些方面在未来版本中可能会发生变化。
>
{style="warning" title="实验性功能"}

## 向终端插件添加依赖 {id="adding-dependency-to-the-terminal-plugin"}

终端 API 由 _Terminal_ 插件提供，该插件内置在基于 IntelliJ 平台的 IDE 中。
要使用该 API，请在终端插件（ID：`org.jetbrains.plugins.terminal`）上 [添加依赖](plugin_dependencies.md)。

## 获取终端实例 {id="getting-a-terminal-instance"}

终端实例由 [`TerminalView`](%gh-ic%/plugins/terminal/frontend/src/com/intellij/terminal/frontend/view/TerminalView.kt) 表示。
目前，重写后的终端仅在 <control>Terminal</control> 工具窗口中可用
其标签页由 [`TerminalToolWindowTabsManager`](%gh-ic%/plugins/terminal/frontend/src/com/intellij/terminal/frontend/toolwindow/TerminalToolWindowTabsManager.kt) 管理。

* 使用 `TerminalToolWindowTabsManager.getTabs()` 访问已打开的终端标签页。
* 使用 `TerminalToolWindowTabsManager.createTabBuilder()` 创建一个新的终端标签页。
* 使用 `TerminalView.DATA_KEY` 从 [操作的](action_system.md#action-implementation)[`DataContext`](%gh-ic%/platform/core-ui/src/openapi/actionSystem/DataContext.java) 获取 `TerminalView`。

## 访问终端输出 {id="accessing-the-terminal-output"}

终端有两个输出缓冲区：
- regular — 用于执行命令并显示其输出
- alternative — 通常用于“全屏”终端应用程序，如 vim、nano、mc 等

两个缓冲区均由 [`TerminalOutputModel`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/TerminalOutputModel.kt) 表示，
存储在 [`TerminalOutputModelsSet`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/TerminalOutputModelsSet.kt) 中，
并可通过 `TerminalView.outputModels` 访问。

`TerminalOutputModel` 是终端屏幕和输出历史的只读视图。
它可以看作是一个字符串，包含当前显示的文本以及一些被定期移除（“修剪”）的先前历史记录，以避免消耗过多内存。

由于修剪操作，该模型使用绝对偏移量来在其中导航。
它们由 [`TerminalOffset`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/TerminalOutputModel.kt) 和 [`TerminalLineIndex`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/TerminalOutputModel.kt) 表示。
当前可用的“窗口”长度为 `TerminalOutputModel.textLength`
并位于 `TerminalOutputModel.startOffset` 和 `TerminalOutputModel.endOffset` 之间。

## 向 Shell 发送输入 {id="sending-input-to-the-shell"}

可以使用 `TerminalView.sendText()` 将文本发送到 Shell。
它会异步地将文本原样发送到进程的输入流中。

通过使用 `TerminalView.createSendTextBuilder()` 创建的 [`TerminalSendTextBuilder`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/TerminalSendTextBuilder.kt) 提供了额外的选项：

* `shouldExecute()`- 在提供文本后插入换行，以执行命令。
  优先使用此选项，而不是手动在文本中添加换行符。
* `useBracketedPasteMode()` - 将提供的文本包装成括号包裹的粘贴模式转义序列（如果shell支持）。
  这会使shell将文本视为从剪贴板粘贴的内容。
  并且确保文本不会被解释为shell键绑定。

## 在终端中添加操作 {id="adding-actions-to-the-terminal"}

为了在终端中为快捷键提供自定义处理，
[`AnAction`](action_system.md#action-implementation) 应被实现。
但终端中的键事件处理与其他 IDE 区域不同，
因此仅在 [<path>plugin.xml</path>](plugin_configuration_file.md) 中注册操作是不够的。

终端有一个选项 [*覆盖 IDE 快捷键*](https://www.jetbrains.com/help/idea/settings-tools-terminal.html#application-settings)，用于限制终端中快捷键可执行的操作列表，以避免 IDE 操作与shell键绑定发生冲突。
例如，它允许通过 shell 处理 <shortcut>Ctrl+R</shortcut> 快捷键（并调用命令历史中的搜索），而不是在 IDE 中启动一个 [运行配置](run_configurations.md)。

要使操作在终端中通过快捷键可用，
需要通过实现将其 ID 提供给终端。
[`TerminalAllowedActionsProvider`](%gh-ic%/plugins/terminal/frontend/src/com/intellij/terminal/frontend/view/TerminalAllowedActionsProvider.kt)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="org.jetbrains.plugins.terminal.allowedActionsProvider"/></include> 中注册提供。

请参阅以下示例。

<path>MyTerminalAction.kt</path>

```kotlin
class MyTerminalAction : DumbAwareAction() {
  override fun actionPerformed(e: AnActionEvent) {
    val terminal = e.getData(TerminalView.DATA_KEY) ?: return
    // perform the action in the terminal
  }
}

class MyTerminalAllowedActionsProvider : TerminalAllowedActionsProvider {
  override fun getActionIds(): List<String> {
    return listOf("MyPlugin.MyTerminalAction")
  }
}
```

<path>plugin.xml</path>

```xml
<actions>
  <action id="MyPlugin.MyTerminalAction" class="com.example.MyTerminalAction">
    <keyboard-shortcut first-keystroke="shift ENTER" keymap="$default"/>
  </action>
</actions>

<extensions defaultExtensionNs="org.jetbrains.plugins.terminal">
  <allowedActionsProvider
      implementation="com.example.MyTerminalAllowedActionsProvider"/>
</extensions>
```

## Shell 集成 {id="shell-integration"}

当启动 shell 进程时，Terminal 插件会将其注入的 shell 脚本加入启动流程，以获取环境信息并订阅事件。
例如，这使得可以跟踪 shell 输出中提示符、命令和命令输出的位置。

所有依赖于 shell 集成的 API 都在 [`TerminalShellIntegration`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/shellIntegration/TerminalShellIntegration.kt) 中可用。
可通过 `TerminalView.shellIntegrationDeferred` 访问。
在 shell 进程启动且 shell 集成初始化之前，该功能不可用。
为等待 shell 集成初始化，请使用 `shellIntegrationDeferred.await()`。

> 当前 shell 集成仅支持 *Bash*、*Zsh* 和 *PowerShell*。
> 对于其他 shell，`TerminalView.shellIntegrationDeferred.await()` 调用可能永远无法成功。
> 即使在支持的 shell 中，其成功与否也无法保证，因为高度依赖用户的 shell 配置。
> 同时，它还依赖于终端设置中 [*shell 集成*](https://www.jetbrains.com/help/idea/settings-tools-terminal.html#application-settings) 选项的状态。
>
{style="warning"}

### 探索终端输出结构 {id="exploring-terminal-output-structure"}

关于之前执行的命令和当前命令的信息存储在 [`TerminalBlocksModel`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/shellIntegration/TerminalBlocksModel.kt) 中。
该模型由 _终端块_ 构成。

终端块表示 **常规** `TerminalOutputModel` 中的文本范围
并包含有关该文本内容和意义的一些附加信息。
目前，仅存在一种块类型：[`TerminalCommandBlock`](%gh-ic%/plugins/terminal/src/org/jetbrains/plugins/terminal/view/shellIntegration/TerminalBlocks.kt)。

`TerminalCommandBlock` 表示 shell 输出范围，可能包含提示符、命令及其输出内容。
同时，它还提供了关于命令的额外元数据，例如工作目录、执行的命令和退出码。
注意，并非每个命令块都是实际执行的终端命令。
通常，它只是从 shell 提示符开始到下一个提示符之间的文本范围。

### 监听命令执行 {id="listening-for-command-execution"}

要在 shell 中执行命令时收到通知，请使用 `TerminalShellIntegration.addCommandExecutionListener()` 添加监听器。
注意，该监听器仅在 shell 将输入的文本解释为有效命令时才会被调用。
例如，如果输入的命令文本为空且用户按下了 <shortcut>Enter</shortcut>，则可能不会触发该监听器。

要了解 shell 的当前状态，例如是否正在执行命令，请使用 `TerminalShellIntegration.outputStatus`。
同时，它还允许监听 shell 输出状态的变化。

<include from="snippets.topic" element-id="missingContent"/>
