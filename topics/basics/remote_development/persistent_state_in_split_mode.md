<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 分离模式下的持久化状态组件

<primary-label ref="2026.1"/>

<link-summary>在分离模式下，正确同步前端和后端的持久化插件设置。</link-summary>

本文展示了如何使 [持久化状态组件](persisting_state_of_components.md) 在前端和后端之间正确同步。

从高层次来看，需要：

1. [创建一个持久化状态组件。](#1-create-a-persistentstatecomponent)
2. [使用 `RemoteSettingInfoProvider` 注册同步元数据](#2-register-a-remotesettinginfoprovider)
3. [在 XML 中声明设置，以便初始同步可以执行。](#3-declare-the-settings-in-xml)
4. [为特定使用场景选择合适的同步方向。](#4-choose-the-right-sync-direction)

此配置在 [分离模式](split_mode_and_remote_development.md) 中尤为重要，因为设置可能同时存在于两侧，需要保持同步。

## 1. 创建一个 `PersistentStateComponent` {id="1-create-a-persistentstatecomponent"}

首先以标准方式实现一个设置组件。

在扩展 [`SimplePersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/SimplePersistentStateComponent.kt) 的情况下，建议重写 `noStateLoaded()`。
这有助于处理远程端发送空状态的情况：而不是让组件处于意外状态，而是显式将其重置为默认值。

```kotlin
@State(
  name = "MySettings",
  storages = [Storage("my-settings.xml")]
)
class MySettings :
    SimplePersistentStateComponent<MySettings.State>(State()) {

  class State {
    var mySetting: Boolean = true
  }

  override fun noStateLoaded() {
    // Reset to defaults when remote sends empty state:
    loadState(State())
  }
}
```

这很重要，因为在同步过程中，一侧可能不会接收到之前存储的状态。
如果发生这种情况，`noStateLoaded()` 将提供安全且可预测的回退方案。

## 2. 注册一个 `RemoteSettingInfoProvider` {id="2-register-a-remotesettinginfoprovider"}

接下来需要通知平台，持久化状态组件应参与前端/后端的同步。

这是通过在共享模块中实现 [`RemoteSettingInfoProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/settings/RemoteSettingInfoProvider.kt)，并在前端和后端均进行注册来完成的。

实际上，这通常意味着以下两种情况之一：

* 在共享的 XML 模块描述符中注册它，或者
* 在前端和后端的 XML 模块描述符中注册相同的提供者。

示例：

```kotlin
class MySettingsRemoteInfoProvider : RemoteSettingInfoProvider {
  override fun getRemoteSettingsInfo() = mapOf(
    "MySettings" to RemoteSettingInfo(direction = Direction.InitialFromFrontend)
    // Use InitialFromBackend for project-level settings
  )
}
```

然后在 `plugin.xml` 中注册它：

```xml
<extensions defaultExtensionNs="com.intellij">
  <rdct.remoteSettingProvider
    implementation="com.example.MySettingsRemoteInfoProvider"/>
</extensions>
```

`RemoteSettingInfoProvider` 为持久化状态组件提供同步元数据。
特别地，它告知平台应同步哪个组件，以及初始状态的流向方向。

## 3. 在 XML 中声明设置 {id="3-declare-the-settings-in-xml"}

此步骤是初始同步所必需的。

如果设置未在 XML 中声明，同步将在用户首次手动更改设置时才开始。

根据设置的作用域，使用以下之一声明：

```xml
<!-- application-level settings: -->
<applicationSettings service="com.example.MySettings"/>

<!-- project-level settings: -->
<projectSettings service="com.example.MySettings"/>
```

这些声明使设置从一开始就对同步基础设施可见。
没有这些声明，平台不会知道这些设置应包含在初始同步中。

## 4. 选择正确的同步方向 {id="4-choose-the-right-sync-direction"}

在注册设置时，必须定义 [`RemoteSettingInfo.direction`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/settings/RemoteSettingInfo.kt) 以确定初始值的来源。

大多数情况下，正确选择取决于设置是应用级还是项目级。
请参考以下指导来选择正确的方向：

| 方向             | 推荐使用                                                                                                                       |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| `InitialFromFrontend` | 应用级设置的默认选择。除非有特定原因，否则请使用它。                                   |
| `InitialFromBackend`  | 项目级设置的默认选择。除非有特定原因，否则请使用它。                                       |
| `OnlyFromFrontend`    | 当设置完全由前端模块拥有，而后端模块无法解释和管理该设置时使用。 |
| `OnlyFromBackend`     | 当设置完全由后端模块拥有，而前端模块无法解释和管理该设置时使用。 |

<include from="snippets.topic" element-id="missingContent"/>
