<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 错误报告

<web-summary>
如何让用户从 IDE 报告插件错误，如何在后台接收自动错误报告，以及如何安全地处理冻结报告。
</web-summary>

<link-summary>面向用户的自动报告 API，用于插件属性异常和冻结事件的上报。</link-summary>

IntelliJ 平台可以检测由插件代码引起的许多错误，并将其归因于相应的插件。
插件开发者可以通过两种方式集成该流程：

- [`ErrorReportSubmitter`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSubmitter.java) 处理来自 IDE “致命错误” 界面的用户-facing 报告流程。
- [`ErrorReportSink`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSink.kt) 接收关于未处理异常和 UI 冻结的自动后台报告，这些异常和冻结被归因于插件。

这些 API 相互补充。
`ErrorReportSubmitter` 是面向用户的报告 API。
当用户从 IDE 界面选择提交报告时触发，因此用户明确参与该过程。
通常用于问题跟踪器集成、自定义后端提交、隐私声明以及账户感知的报告。
提交者会收到 `IdeaLoggingEvent` 实例，以及用户评论、任何附加文件，
和一个用于完成提交流程的回调。

`ErrorReportSink` 是自动背景报告 API。
当平台自动转发插件相关的异常或冻结事件时触发，无需用户操作。
接收端接收的是 [`UnhandledExceptionReport`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSink.kt)
或 [`UnhandledFreezeReport`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSink.kt)，
这使其适用于可观测性场景，即使用户从未点击报告操作。

<video src="https://www.youtube.com/watch?v=F4ZQe3AU3v4"/>

## 手动报告 {id="manual-reporting"}

### JetBrains Marketplace 异常分析器 {id="jetbrains-marketplace-exception-analyzer"}

如果插件发布在 JetBrains Marketplace 上，且内置报告流程已足够，这是最简单的支持配置。

注册 [`JetBrainsMarketplaceErrorReportSubmitter`](%gh-ic%/platform/platform-impl/src/com/intellij/diagnostic/JetBrainsMarketplaceErrorReportSubmitter.kt)
作为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.errorHandler"/> 扩展点的实现：</include>
在 <path>plugin.xml</path> 中：

```xml
<extensions defaultExtensionNs="com.intellij">
  <errorHandler implementation="com.intellij.diagnostic.JetBrainsMarketplaceErrorReportSubmitter"/>
</extensions>
```

该方法在插件中无需自定义 `ErrorReportSubmitter` 实现。
IDE 使用内置的提交器将报告发送到由 JetBrains 提供的后端。

参阅 [JetBrains 异常分析器](https://plugins.jetbrains.com/docs/marketplace/exception-analyzer.html)
有关设置详情和当前产品特定行为。

### `ErrorReportSubmitter` 的自定义实现 {id="custom-implementation-of-errorreportsubmitter"}

当插件需要对后端、数据包、隐私声明或提交后的流程进行控制时，使用自定义提交器。

在 <path>plugin.xml</path> 中注册提交器：

```xml
<extensions defaultExtensionNs="com.intellij">
  <errorHandler implementation="my.plugin.MyErrorReportSubmitter"/>
</extensions>
```

公共契约由 [`ErrorReportSubmitter`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSubmitter.java) 定义。
报告以 [`IdeaLoggingEvent`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/IdeaLoggingEvent.java) 实例的形式传递，
并将最终结果通过使用返回给 IDE
[`SubmittedReportInfo`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/SubmittedReportInfo.java).

```kotlin
class MyErrorReportSubmitter : ErrorReportSubmitter() {
  override fun getReportActionText(): String = "Report to Vendor"

  override fun getPrivacyNoticeText(): String =
    "The report may contain stack traces, plugin version," +
            " IDE version, and attachments selected by the user."

  override fun submit(
    events: Array<IdeaLoggingEvent>,
    additionalInfo: String?,
    parentComponent: Component,
    consumer: Consumer<in SubmittedReportInfo>
  ): Boolean {
    // Start background work, then complete consumer later.
    return true
  }
}
```

位置：

- `getReportActionText()` 定义报告 UI 中报告按钮显示的文本
- `getPrivacyNoticeText()` 必须向用户说明发送的数据内容及其用途
- `submit()` 负责实际的提交操作

`submit()` 方法接收用于报告的 [`IdeaLoggingEvent`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/IdeaLoggingEvent.java) 数据：

- events - `IdeaLoggingEvent` 实例提供对核心报告数据的访问，例如 `Throwable`、消息文本以及报告中包含的附件。
- `additionalInfo`- 用户在评论框中输入的自由文本内容
- `parentComponent`- 用于任何必要的交互
- `consumer`- 必须接收最终 [`SubmittedReportInfo`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/SubmittedReportInfo.java) 的回调。
这是为问题跟踪器或后端服务构建自定义数据包的主要集成点。

如果 `submit()` 返回 `true`，提交者声明提交已开始，回调将在稍后完成。
回调最终必须接收到一个带有正确 `SubmissionStatus` 的 `SubmittedReportInfo`：
- `NEW_ISSUE`- 如果问题已成功提交
- `DUPLICATE`- 如果该问题实际上是现有问题的重复项
- `FAILED`- 如果提交失败

如果提交甚至无法开始，`submit()` 必须返回 `false`。

> 返回 `true` 后请勿留下未完成的回调。
> IDE 会使用该回调来更新报告 UI 和最终提交状态。
>
{style="warning"}

### 线程与协程 {id="threading-and-coroutines"}

`ErrorReportSubmitter.submit()` 应快速返回，并避免在 EDT 上执行昂贵的阻塞操作。
因此，来自 [](threading_model.md) 的一般线程规则也适用于此处。
这意味着，EDT 上的操作必须尽可能快速，以避免 UI 冻结，
而网络、文件和其他昂贵操作应放在后台线程中执行。

针对 2024.1+ 版本的插件，[Kotlin 协程](kotlin_coroutines.md) 是处理异步工作的推荐方式。

为保持 `submit()` 的轻量性，典型的实现方式是：首先从传入事件中提取所需信息，然后在后台启动昂贵操作，返回 `true`，并在提交完成时最终完成回调。

使用协程时，请优先使用 [服务作用域](launching_coroutines.md#launching-coroutine-from-service-scope) 来提交工作。
使用 [`Dispatchers.IO`](coroutine_dispatchers.md) 进行网络和文件 I/O 操作。

```kotlin
@Service
class ReportingService(
  private val cs: CoroutineScope
) {
  fun submitReport(
      report: ReportData,
      consumer: Consumer<in SubmittedReportInfo>)
  {
    cs.launch {
      val result = withContext(Dispatchers.IO) {
        sendToBackend(report)
      }
      consumer.consume(result)
    }
  }
}
```

该模式在保持报告 UI 响应性的同时，仍能与 IDE 回调契约良好集成。

此外，在收集报告数据时，请不要执行长时间运行的不可取消读操作。
背景线程上的长时间读操作可能会阻塞写操作，导致 UI 冻结。
如果报告需要额外的项目或 PSI 数据，
请保持访问时间短，并使用在 [](threading_model.md#accessing-data) 和 [](launching_coroutines.md) 中描述的现代线程和协程 API。

## 使用 `ErrorReportSink` 实现自动报告 {id="automatic-reporting-with-errorreportsink"}

[`ErrorReportSink`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSink.kt)
是一个用于自动后台报告的实验性 API。

通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.errorReportSink"/> 注册该 API。</include>
在 <path>plugin.xml</path> 中：

```xml
<extensions defaultExtensionNs="com.intellij">
  <errorReportSink implementation="com.example.MyErrorReportSink"/>
</extensions>
```

示例：

```kotlin
class MyErrorReportSink : ErrorReportSink {
  override suspend fun submit(report: UnhandledErrorReport) {
    when (report) {
      is UnhandledExceptionReport -> {
        // collect metrics or forward to backend
      }
      is UnhandledFreezeReport -> {
        // inspect duration, attachments, and thread dumps
      }
    }
  }
}
```

当前 `ErrorReportSink` 提供两种报告类型：
- `UnhandledExceptionReport` 包含异常类和堆栈跟踪。
- `UnhandledFreezeReport` 包含一条消息、冻结持续时间、附件和线程转储

`ErrorReportSink` 旨在用于插件可观测性，但无法保证报告的送达
并且每个插件在每次 IDE 会话中最多转发 10,000 条异常报告。
注意，平台不会对重复异常进行去重或去抖，
且异常报告包含的信息少于用户提交的报告。

当前平台实现会通过后台调度器异步发送接收报告。
插件仍应保持接收处理时间短，对重复失败进行去重，并在自身侧对后端流量进行速率限制。

## 附件和冻结报告 {id="attachments-and-freeze-reports"}

一条异常报告通常围绕一个 `Throwable` 及其堆栈跟踪展开。
然而，当有用时，你可以为这些报告和日志异常提供额外上下文，并附带附件：

```kotlin
try {
  // some code
}
catch (e: Throwable) {
  thisLogger().error(
      "some code failed",
      e,
      Attachment("details.txt", "extra diagnostics")
  )
}
```

这些附件可能随后出现在报告界面中，并成为发送给插件提交者的报告的一部分。

冻结报告与普通异常报告不同，因为它们描述的是UI停滞状态，通常需要更多证据来说明IDE在等待什么。
因此，当平台记录到由插件引起的UI冻结时，报告中可能包含一个或多个线程转储，以及在冻结报告期间收集到的附加附件。

对于 `ErrorReportSubmitter`，这些构件可能作为附件出现在 `IdeaLoggingEvent` 中。
对于 `ErrorReportSink`，它们明确由 `UnhandledFreezeReport.attachments` 和 `UnhandledFreezeReport.threadDumps` 表示。

冻结报告通常由锁竞争、阻塞I/O或长时间运行的工作引起，这些工作阻止了EDT（事件分派线程）前进。
在这些情况下，仅简单的异常堆栈跟踪是不够的，线程转储加上与冻结相关的附加文件有助于回答：

- EDT 正在等待什么
- 哪个线程持有相关锁
- 插件是否在执行后台任务，从而阻塞了写操作
- 延迟是临时的、重复的，还是属于更大问题的一部分。

正是由于这些原因，冻结报告通常比普通的堆栈跟踪更具诊断价值。

## 在 API 之间进行选择 {id="choosing-between-the-apis"}

使用 `ErrorReportSubmitter` 当：
- 用户应明确提交报告
- 插件需要用户评论
- 需要自定义隐私声明或账户感知的报告功能
- 后端期望更丰富的用户界面报告流程

使用 `ErrorReportSink` 当：
- 插件即使用户未采取任何操作也应监控失败情况
- 目标是实现遥测、计数、告警，或在可能的情况下将报告发送到后端，但不保证送达
- 自动冻结可见性非常重要

当插件需要在正常使用期间实现后台可观测性，并且还需要更丰富的由用户驱动的报告提交路径时，应同时使用两个 API。

## 示例实现 {id="example-implementations"}

- [ITNReporter](%gh-ic%/platform/platform-impl/src/com/intellij/diagnostic/ITNReporter.kt)
  一个完整的生产环境实现，用于提交致命错误报告、显示进度和通知，并完成 `SubmittedReportInfo` 回调。
- [`UnhandledReportSinkServiceTest.TestSink`](%gh-ic%/platform/platform-tests/testSrc/com/intellij/diagnostic/UnhandledReportSinkServiceTest.kt)
  一个在测试中使用的微型接收器，仅在 submit(report) 中接收 UnhandledErrorReport 并用于验证。
- 使用 _Sentry_ 实现错误报告的 [第三方教程](https://www.plugin-dev.com/intellij/general/error-reporting/)
