<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 通知

<link-summary>使用通知的用户界面指南。</link-summary>

通知用于告知用户关于用户或系统启动操作的状态。
根据消息内容，通知可能具有不同的操作选项。

通知的类型：

- 提示
- [顶部横幅](banner.md)
- [通知气泡](balloon.md)

## 应使用哪种通知 {id="what-notification-to-use"}

根据以下两个因素的组合选择通知类型：

1. 是否需要**用户操作**来继续？
    - [立即需要](#action-is-required-immediately)
    - [需要但不立即](#action-is-required-but-not-immediately)
    - [不需要](#action-is-not-required-to-proceed)

2. 通知是从哪个**上下文**中启动的？
    - 编辑器
    - 工具窗口
    - 对话框
    - 其他任何位置


### 需要立即采取操作 {id="action-is-required-immediately"}
在任何上下文中使用提示：
![一个提示“打开项目”的警报，询问打开“myJavaProject”的位置，并提供取消、在新窗口中打开或在当前窗口中打开的选项](notification_type_alert.png){width=706}

### 需要操作但不立即 {id="action-is-required-but-not-immediately"}
如果上下文是编辑器、工具窗口或对话框，请使用 [顶部横幅](banner.md)：
![在编辑器中显示一个带有警告“项目JDK未定义”的横幅，并提供“设置JDK”操作](notification_type_banner_action_required_editor.png){width=706}

在其他任何上下文中，请使用 [通知气泡](balloon.md)。

### 执行操作无需强制进行 {id="action-is-not-required-to-proceed"}
除对话框外，在任何上下文中使用一个 [通知气泡](balloon.md)：
![一个通知气泡，警告存在快捷键冲突，并附带描述和操作“修改快捷键”以及“不再显示”](notification_type_balloon_action_not_required.png){width=706}

在对话框中使用一个 [顶部横幅](banner.md)：
![在对话框中显示一个带有通知“交互式课程可用”的横幅，并提供“打开课程”操作以及一个关闭横幅的图标按钮](notification_type_banner_action_required_dialog.png){width=706}


