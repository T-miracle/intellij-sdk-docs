<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IDE 基础架构

<web-summary>
如何记录日志消息、报告错误、访问运行时信息、帮助用户报告严重错误以及在 IDE 中管理插件。
</web-summary>

<link-summary>通用的 IDE 级功能（日志记录、错误报告、环境/安装信息）。</link-summary>

### 日志记录 {id="logging"}

> 如果插件直接使用 **log4j** 库：自 2022.1 版本起已从 IntelliJ 平台移除；请参阅 [博客文章](https://blog.jetbrains.com/platform/2022/02/removing-log4j-from-the-intellij-platform/) 获取迁移说明。
>
{style="note"}

IntelliJ 平台使用 [`Logger`](%gh-ic%/platform/util/src/com/intellij/openapi/diagnostic/Logger.java) 抽象类来屏蔽底层日志实现和配置。

插件应获取一个专用实例：

<tabs>
<tab title="Java">

```java
import com.intellij.openapi.diagnostic.Logger;

public class MyClass {
  private static final Logger LOG = Logger.getInstance(MyClass.class);

  public void someMethod() {
    LOG.info("someMethod() was called");
  }
}
```

</tab>

<tab title="Kotlin">

```kotlin
import com.intellij.openapi.diagnostic.logger

private val LOG = logger<MyClass>()

class MyClass {
  fun someMethod() {
    LOG.info("someMethod() was called")
  }
}
```

如果日志仅用于报告异常，请使用便捷方法 `thisLogger()` 而非专用实例：

```kotlin
try {
  // some code
} catch (e: Throwable) {
  thisLogger().error("some code failed", e)
}
```

</tab>
</tabs>

默认情况下，所有级别为 `INFO` 及以上的消息都会写入日志输出文件 <path>idea.log</path>。
为了为特定类别启用 `DEBUG`/`TRACE` 日志记录，请使用 <ui-path>Help | Diagnostic Tools | Debug Log Settings</ui-path>。

要找到日志文件，请选择 <ui-path>Help | Show Log in Finder/Explorer</ui-path> 操作。
当 [内部模式](enabling_internal.md) 启用时，可以使用 <ui-path>Help | Open Log in Editor</ui-path> 打开当前运行的 IDE 日志文件。

要为特定安装定位它，请参阅此 [知识库文章](https://intellij-support.jetbrains.com/hc/en-us/articles/206544519)。
请参阅 [开发实例沙箱目录](ide_development_instance.md#the-development-instance-sandbox-directory) 以了解如何在开发实例中找到它。

请参阅 [测试常见问题](testing_faq.md) 以了解如何在测试期间启用 `DEBUG`/`TRACE` 级日志记录，并为失败的测试获取独立日志。

为了为 [报告致命错误](#error-reporting) 提供额外上下文，请使用接受额外 `Attachment` 的 `Logger.error()` 方法（请参阅 [`CoreAttachmentFactory`](%gh-ic%/platform/core-impl/src/com/intellij/diagnostic/CoreAttachmentFactory.java) 和 [`AttachmentFactory`](%gh-ic%/platform/util/src/com/intellij/openapi/diagnostic/AttachmentFactory.java)）。

## 错误报告 {id="error-reporting"}

IDE 将显示其自身捕获的严重错误以及带有 `ERROR` 级的日志消息，显示在 <control>IDE Fatal Errors</control> 对话框中：
- 对于 IDE 平台：在 EAP 版本中或在 [内部模式](enabling_internal.md) 模式下运行时
- 对于第三方插件：始终

对于后者，默认情况下不会报告错误——相反，有一个选项可以禁用引发异常的插件。

为了让插件报告错误，可采用以下解决方案：

- 使用 [JetBrains 异常分析器（EA）](https://plugins.jetbrains.com/docs/marketplace/exception-analyzer.html) 将错误发送到由 JetBrains 提供的后端（2023.3+）。
- 实现自定义 [`ErrorReportSubmitter`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSubmitter.java) 并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.errorHandler"/></include> 中。
- 为了实现自动背景可观测性，插件还可以实现实验性的 [`ErrorReportSink`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/diagnostic/ErrorReportSink.kt) 并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.errorReportSink"/></include> 中。

有关完整设置和API详情，请参阅 [](error_reporting.md)。
该页面说明在何时使用 `ErrorReportSubmitter` 或 `ErrorReportSink`，
如何在不冻结UI的情况下提交报告，以及为何特定冻结附件很重要。

状态栏中的红色感叹号通知图标由 `idea.fatal.error.notification` 系统属性控制。
该属性可以在通过 <ui-path>Help | Edit Custom Properties...</ui-path> 打开的 <path>idea.properties</path> 文件中进行编辑：
- `idea.fatal.error.notification=disabled` 隐藏该组件
- 任何其他值或属性缺失均启用该组件

## 运行时信息 {id="runtime-information"}

[`ApplicationInfo`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/ApplicationInfo.java) 提供关于 IDE 版本和供应商的信息。
注意：为限制兼容性，需通过 <path>[plugin.xml](plugin_configuration_file.md)</path> 声明 [IDEs](plugin_compatibility.md) 和 [版本](build_number_ranges.md)。

要获取操作系统和 Java 虚拟机信息，请使用 [`SystemInfo`](%gh-ic%/platform/util/src/com/intellij/openapi/util/SystemInfo.java)。

要访问相关配置目录，请参阅 [`PathManager`](%gh-ic%/platform/util/src/com/intellij/openapi/application/PathManager.java)。

要获取唯一的安装 UUID，请使用 [`PermanentInstallationID`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/application/PermanentInstallationID.java)。
对于付费插件，请参阅 [市场平台文档](https://plugins.jetbrains.com/docs/marketplace/identify-user-of-paid-plugin.html)。

## 上下文帮助 {id="context-help"}

要为插件功能（例如[对话框](dialog_wrapper.md)）提供在线上下文帮助，请实现 [`WebHelpProvider`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/help/WebHelpProvider.java) 并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.webHelpProvider"/></include> 中注册。

> 为了 [定位](providing_translations.md) 帮助页面的 URL，从 [动态捆绑](providing_translations.md#getting-the-current-locale-programmatically) 中获取当前的区域设置和语言标签。

## 一次性运行任务 {id="running-tasks-once"}

使用 [`RunOnceUtil`](%gh-ic%/platform/ide-core/src/com/intellij/ide/util/RunOnceUtil.kt) 在每个项目/应用中仅运行一次任务。

## 应用程序事件 {id="application-events"}

应用程序生命周期事件可通过 [`AppLifecycleListener`](%gh-ic%/platform/ide-core/src/com/intellij/ide/AppLifecycleListener.java) [监听器](plugin_listeners.md) 进行跟踪。
参阅 [](plugin_components.md#application-startup) 和 [](plugin_components.md#project-and-application-close)。

注册 [`ApplicationActivationListener`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/application/ApplicationActivationListener.java) [监听器](plugin_listeners.md) 以接收“应用程序聚焦/失焦”事件通知。

要请求重启 IDE，使用 [`Application.restart()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java)

## 启动浏览器 {id="launching-browser"}

使用 [`BrowserLauncher`](%gh-ic%/platform/platform-api/src/com/intellij/ide/browsers/BrowserLauncher.kt)。

## 在系统文件管理器中打开文件 {id="open-file-in-system-file-manager"}

使用 [`RevealFileAction.openFile()`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/actions/RevealFileAction.java) 或 `openDirectory()`。

## 主题变更 {id="theme-change"}

使用 [`LafManagerListener`](%gh-ic%/platform/platform-api/src/com/intellij/ide/ui/LafManagerListener.java) 主题接收变更通知（例如以刷新 UI）。

## 电源节省模式 {id="power-save-mode"}

<ui-path>File | Power Save Mode</ui-path> 可启用以限制笔记本电脑上的耗电功能。
使用 [`PowerSaveMode`](%gh-ic%/platform/core-api/src/com/intellij/ide/PowerSaveMode.java) 服务和 `PowerSaveMode.Listener` 主题，根据需要在插件中禁用此类功能。

## 插件管理 {id="plugin-management"}

可通过 [`PluginManagerCore.isPluginInstalled()`](%gh-ic%/platform/core-impl/src/com/intellij/ide/plugins/PluginManagerCore.kt) 检查已安装的插件。

参阅 [](dynamic_plugins.md#pluginLoadUnloadEvents)。

### 插件建议 {id="plugin-suggestions"}

对于特定功能（例如[文件类型](registering_file_type.md)，[模块配置（Facet）](facet.md)，...），IDE 将自动建议安装匹配的插件。
请参阅市场文档中的 [推荐插件](https://plugins.jetbrains.com/docs/marketplace/intellij-plugin-recommendations.html) 以获取详细信息。

为建议其他相关插件，请使用 [`PluginsAdvertiser.installAndEnable()`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/updateSettings/impl/pluginsAdvertisement/PluginsAdvertiser.kt)。

### 取消使用插件 {id="deprecating-a-plugin"}

为建议将当前已弃用的插件替换为新版本，需实现 [`PluginReplacement`](%gh-ic%/platform/platform-api/src/com/intellij/ide/plugins/PluginReplacement.java)，该注册项位于 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.pluginReplacement"/></include> 中。

## 网络 {id="network"}

使用 [`HttpConnectionUtils`](%gh-ic%/platform/platform-api/src/com/intellij/util/net/HttpConnectionUtils.kt)
使用平台网络设置（例如代理）（2024.3）。
早期版本请参阅 [`HttpConfigurable`](%gh-ic%/platform/platform-api/src/com/intellij/util/net/HttpConfigurable.java)。
