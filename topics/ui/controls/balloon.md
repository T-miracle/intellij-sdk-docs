<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 通知气泡

<link-summary>使用通知气泡的 UI 设计指南。</link-summary>

<tldr>

**实现**：[`Notifications`](%gh-ic%/platform/ide-core/src/com/intellij/notification/Notifications.java)

**相关**: [](notification_balloons.md)

</tldr>

提示气泡向用户传达与项目或 IDE 相关的事件或系统状态。

![一个关于发现的数据库连接的通知气泡，并带有连接到该数据库的行动按钮](notification_balloon.png){width=706}

## 建议和时间线提示 {id="suggestion-and-timeline-notifications"}

提示气泡有两种类型：
* **建议** 提示以明显的按钮形式显示推荐操作。
  用于建议对项目或 IDE 进行自动配置，或请求用户输入。
* **时间线** 提示以链接形式显示有用的操作。
  用于展示长时间进程、自动配置或无上下文操作的结果。

这些类型出现在通知工具窗口的不同部分：

![通知工具窗口，包含建议和时间线通知的不同部分](notification_balloon_toolwindow.png){width=706}

## 何时使用 {id="when-to-use"}

### 显示可能耗时较长的过程结果 {id="show-result-of-a-potentially-long-process"}

使用时间线提示。

![两个表示长时间进程结果的通知：项目构建和 git push](notification_balloon_timeline_long_process.png){width=706}

### 显示无上下文操作的结果 {id="show-result-of-an-action-without-context"}

当一个操作从已关闭的上下文（如对话框或弹出窗口）中调用时，使用时间线通知。

![两个与特定对话框无关的操作结果通知：界面语言已更改，项目文件夹已从 Windows Defender 中排除](notification_balloon_timeline_no_context_action.png){width=706}

### 显示自动配置的结果 {id="show-result-of-an-automatic-configuration"}

当项目或 IDE 设置被自动配置时，使用时间线通知，并提示用户检查变更。

![关于自动项目配置的通知：检出分支后恢复工作区](notification_balloon_timeline_automatic_configuration.png){width=706}

### 建议配置项目或 IDE 的操作 {id="suggest-an-action-to-configure-a-project-or-an-ide"}

使用建议通知，当不采取该操作可能导致功能不佳或错误时，推广配置项目或 IDE 的操作。

![两个项目或 IDE 配置的建议通知示例：Windows Defender 影响 IDE，建议将项目从其排除；建议切换到可用的语言](notification_balloon_suggestion_configuration.png){width=706}

### 请求用户输入 {id="request-user-input"}

使用建议通知，请求用户输入额外信息或操作，这些操作与用户自身工作流无关。

![两个需要用户输入的建议通知：请求填写调查问卷，关于 PhpStorm 的折扣提示](notification_balloon_suggestion_request_input.png){width=706}


## 使用方法 {id="how-to-use"}

### 粘性或定时 {id="sticky-or-timed"}

**粘性**通知在用户点击其操作或关闭之前一直保留在屏幕上。
默认情况下，为 [建议通知](#suggestion-and-timeline-notifications) 使用此行为。

**定时**通知在屏幕上显示 10 秒后自动隐藏。
默认情况下，为 [时间线通知](#suggestion-and-timeline-notifications) 使用此行为。

如果在特定使用场景下合理，可更改默认行为。


### 通知严重性 {id="message-severity"}

#### 错误 {id="error"}

用于提示可能破坏用户体验的关键事件或状态。

![关于插件被挂起的错误通知，原因是该插件依赖的其他插件缺失](notification_balloon_severity_error.png){width=706}

#### 警告 {id="warning"}

用于提示可能减缓用户工作或需要采取行动来修复项目或 IDE 设置的事件或状态。

![关于 IDE 快捷键与 macOS 快捷键冲突的警告通知](notification_balloon_severity_warning.png){width=706}

#### 信息 {id="information"}

用于所有其他情况。

![请求填写插件调查问卷的信息通知](notification_balloon_severity_info.png){width=706}

<br/>

尽可能使用插件或功能图标代替 <control>Info</control> 图标。
这有助于更快地识别通知的来源。

![两个带有专用图标的通知：数据库连接使用数据库图标，建议插件使用通用插件图标](notification_balloon_plugin_icon.png){width=706}


### 文本 {id="text"}

#### 写作 {id="writing"}

[写得简短且清晰](writing_short.md) 因为通知空间有限且可能仅显示短暂时间。

标题和正文均使用句子大小写。

遵循 [标点符号规则](punctuation.md) 的规范。

#### 标题 {id="title"}
描述事件及其发生上下文。
上下文可以是插件、库或功能的名称。

#### 正文 {id="body"}
提供事件或系统状态的详细信息，以帮助用户决定下一步该做什么。
请考虑回答以下问题：
* 这种状态的成因是什么？
* 会产生什么后果？
* 哪些内容受到影响：文件、库、版本、插件等？

#### 仅使用标题或正文 {id="using-only-title-or-body"}

当标题简短且能容纳在一行时，仅使用标题。

![仅包含标题的通知，关于 git pull 后更新的文件数量](notification_balloon_title_only.png){width=706}

当正文能容纳两行且标题会重复其含义时，仅使用正文文本。

<format color="Green" style="bold">正确</format>

![仅包含正文的通知，关于分支检出后工作区被恢复](notification_balloon_body_only_correct.png){width=706}

<format color="Red" style="bold">错误</format>

![与上述通知相同，但标题中重复了信息内容](notification_balloon_body_only_incorrect.png){width=706}

#### 长消息会被折叠 {id="long-messages-are-collapsed"}

默认仅可见正文文本的前两行，其余内容在展开后显示。
将最重要的信息放在正文开头，以确保默认可见。

![一个关于 Windows Defender 在折叠和展开状态下减慢 IDE 的通知，通知内容较长，占用 9 行](notification_balloon_body_two_lines.png){width=706}


### 操作 {id="actions"}

为帮助用户采取下一步操作添加操作：修复问题、查看相关信息、配置设置等。


#### 操作数量 {id="number-of-actions"}

推荐的操作数量为两个，因为用户更容易做出选择。
如果有用的操作超过两个，将最可能被使用的操作置于首位，并将其余操作隐藏在 <control>More</control> 下拉菜单中：

![包含“排除文件夹”作为主要操作的 Windows Defender 通知，左侧显示，并在“更多”下拉链接下提供 3 个额外操作](notification_balloon_more_actions.png){width=706}


#### 错误和警告通知中的操作 {id="actions-in-error-and-warning-notifications"}
如果通知报告了错误或警告，始终提供一个操作以帮助用户解决问题：

![一个关于插件被暂停的通知，原因是该插件需要另一个插件配合使用，操作包括“管理插件”和“禁用已暂停的插件”](notification_balloon_error_actions.png){width=706}

如果没有可用的操作，请在正文内容中提供更多细节：如何修复或问题的根源是什么。

<format color="Green" style="bold">正确</format>

![一个关于插件与当前 IDE 版本不兼容的通知，并建议更新插件](notification_balloon_error_actions_text_correct.png){width=706}

<format color="Red" style="bold">错误</format>

![名称通知，但未包含更新插件的建议](notification_balloon_error_actions_text_incorrect.png){width=706}


#### “不再显示”操作 {id="the-don-t-show-again-action"}

如果通知是信息性提示，且存在频繁出现的可能性，添加 <control>Don’t show again</control> 操作：

![一个关于发现数据库连接的通知，包含“不再显示此信息”链接](notification_balloon.png){width=706}


#### 大小写规范 {id="capitalization"}

通知气泡中所有操作均使用句子大写格式。



## 为通知组命名 {id="naming-a-notification-group"}

每个通知气泡属于一个组。
组可以在 <ui-path>Settings | Appearance & Behavior | Notifications</ui-path> 中查看。

命名通知组需遵循以下规则：

* 使用以“本组通知向用户传达关于……”结尾的短语来命名该组。
  示例：_Automatic indent detection_，_Content root duplicates_。
* 如果无法为特定过程或事件命名，则使用子系统或插件的名称。
  示例：_HTTP Client_，_Power Save Mode_。
* 当组包含关于错误或问题的通知时，不要使用动词。
  示例：_Debugger errors_，而不是 _Debugger errors ~~found~~_。
* 不要使用“notification”或“group”这两个词。
  这些词已在设置上下文中隐含。

