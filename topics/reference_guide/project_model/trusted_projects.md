<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 可信项目

<link-summary>防止在不受信任的项目中执行恶意代码。</link-summary>

<tldr>

**产品帮助**：[项目安全](https://www.jetbrains.com/help/idea/project-security.html)

</tldr>

> 该 API 从平台版本 2021.2.4/2021.3.1 及以后版本开始可用。
>

当项目首次在 IDE 中打开时，用户将被询问是否信任该项目。
如果用户选择在安全模式下预览项目，则不会自动或意外执行任何潜在危险的功能。

插件可以通过 Kotlin 扩展方法 `Project.isTrusted()` 或通过 Java 静态方法 [`TrustedProjects.isTrusted(Project)`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/impl/TrustedProjects.kt) 检查项目是否被信任。

以安全模式打开的项目之后可以变为可信状态：要么用户可以在编辑器顶部显示的通知面板中点击 <control>Trust Project</control> 链接，
要么可以通过程序方式更改状态，例如当用户执行一个危险操作，且该操作建议切换到可信模式时。

因此，插件可以订阅可信状态的变化 via [应用级监听器](plugin_listeners.md#defining-application-level-listeners) [`TrustStateListener`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/impl/TrustedProjects.kt)，以在安全模式下被禁用的功能启用。
插件应实现 `TrustStateListener.onProjectTrusted()`。
或者更好，使用接受 lambda 的一个 [`TrustedProjects.whenProjectTrusted()`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/impl/TrustedProjects.kt) 帮助方法，分别为 Kotlin 和 Java 提供一个。

## 该功能是否危险？ {id="is-the-feature-dangerous"}

假设该功能可能执行恶意代码，且无法明确判断该代码是否会执行。
在这种情况下，该功能必须在安全模式下禁用，并且启用该功能必须通过一个 [确认](misc_swing_components.md#messages) 进行保护。

示例：
* 用户可能没有意识到，在 IDE 中打开文件夹会执行 Gradle 构建脚本，进而调用项目中的恶意代码。因此，安全模式会禁用 Gradle 导入。
* 用户明确知道运行或调试源代码可能执行恶意代码，因此无须为这类操作添加确认步骤。
