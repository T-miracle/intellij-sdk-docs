<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 进度条

<link-summary>使用进度条的用户界面指南。</link-summary>

<tldr>

**实现**：[`JProgressBar`](https://docs.oracle.com/javase/tutorial/uiswing/components/progress.html)

</tldr>

进度条向用户传达长时间操作的进度信息。

![](01 progress_bar.png){width=706}

## 何时使用 {id="when-to-use"}

### 长时间的后台操作 {id="long-running-background-operations"}
使用进度条指示那些不阻塞用户界面但需要视觉跟踪的长时间操作。

![](14 in_status_bar.png){width=706}

### 背景内容更新 {id="background-content-update"}
当需要表明内容正在更新时，使用内联进度条进行后台更新。
用户可以在后台进程执行期间继续使用内容。
不为内联进度显示操作名称。

![](09 inline_processes.png){width=706}

### 下载和安装 {id="downloading-and-installing"}
在执行操作时，在按钮附近显示一个进度条。

![](17 downloading.png){width=706}

## 使用方法 {id="how-to-use"}

### 类型 {id="types"}
如果已知处理过程的持续时间，请使用确定性进度条。
否则，请使用 **非确定性** 进度条：

![](02 determinate_and_ indeterminate.png){width=706}

如果非确定性过程在某个阶段可以确定其持续时间，则切换为确定性进度条：

![](04 determinate_to_indeterminate.png){width=706}

### 进程名称和详细信息 {id="process-name-and-details"}

进度条可以包含进程名称和进程详细信息。

#### 进程名称 {id="process-name"}
在进度条上方显示正在执行的操作名称。
使用描述该操作的动词的连续形式。
在末尾添加省略号，以表明该过程正在进行中。

![](05_process name.png){width=706}

如果垂直空间有限，请将进程名称与冒号置于左侧：

![](07 process_name_on_the_left.png){width=706}

#### 进程详细信息 {id="process-details"}
显示操作当前阶段的信息，以使长时间运行的任务更加可预测和可控。


在进度条下方以单行形式显示详细信息。
详细信息的长度受限于进度条的宽度。

![](05_process details.png){width=706}

详细信息示例：
* 当前步骤：“上传文件 3/10”
* 文件、模块或库的名称：“获取 guava-31.1.jar”
* 剩余时间或已完成的百分比。
* 将剩余时间四舍五入到以下值之一：1、2、3、5、10、15、20 或 30 秒（或分钟）。
  例如，若剩余 7 分钟 50 秒，则显示“约 10 分钟后完成”。
  若剩余时间少于 5 秒，则显示“约 5 秒后完成”。
* 如果用户可以控制该过程（例如，在特定时间后停止），则每秒动态更新计时器。


### 进程控制 {id="process-controls"}

将进程控制按钮放置在进度条右侧。
当鼠标悬停在图标上时，显示控制名称在进度条下方，而不是进程详情。

![](17 stop_button.png){width=706}

#### 取消或停止按钮 {id="cancel-or-stop-button"}
如果进程可以安全中断，则添加一个取消按钮。
如果中断进程无法将系统恢复到之前状态，则将按钮命名为“停止”。

![](17 cancel_button.png){width=706}

#### 暂停按钮 {id="pause-button"}

如果进程耗时较长且会阻止用户执行其他任务，则提供暂停进程的选项。

> 建议将进程在后台运行，以避免中断用户操作，而不是提供暂停选项。
>
{style="note"}

<table style="none" border="false">
  <tr>
    <td width="378">
      <img src="18 pause_button.png" alt="暂停按钮"/>
    </td>
    <td>
      <p>当悬停在暂停图标上时，用“暂停”注释替代进程详情。</p>
    </td>
  </tr>
  <tr>
     <td width="378">
         <img src="19 resume_button.png" alt="暂停时处理"/>
        </td>
        <td>
        <p>如果用户暂停了进程，则在进度条下方显示“已暂停”。
        将暂停图标替换为“继续”图标。</p>
     </td>
  </tr>
  <tr>
     <td width="378">
         <img src="20 resume_button.png" alt="恢复按钮"/>
        </td>
        <td>
        <p>在进度条下方以及悬停在“Resume”按钮上时显示“Resume”。</p>
     </td>
  </tr>
</table>

#### 进程状态 {id="process-status"}

如果一个进程包含可失败但不会终止进程的子步骤，则使用绿色和红色来显示中间状态。
例如，显示正在运行的测试状态：

![](15 process_status.png){width=706}

### 在对话框或弹出窗口中的位置 {id="placement-in-dialog-or-popup"}
> 如果 IDE 在进程完成前无法正常工作，则将进度条置于一个模态对话框中。
>
{style="note"}

使用进程名称作为对话框或弹出窗口的标题，标题首字母大写，并移除省略号。
进程详情显示在进度条上方。
对于单个进度条，使用按钮来取消或暂停进程，而不是使用图标：

![](13 in_dialog.png){width=706}


对于一组多个进程，添加一个公共标题，并使用图标作为进程控制：

![](16 process_control.png){width=706}


#### 进程完成 {id="process-completion"}

进程完成后立即隐藏进度条。

