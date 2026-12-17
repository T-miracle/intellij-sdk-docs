<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 远程过程调用（RPC）

<primary-label ref="2026.1"/>

<link-summary>在 Split 模式下，为共享、前端和后端插件模块设置 RPC 通信。</link-summary>

本文介绍了如何在 [分离模式](split_mode_and_remote_development.md) 中设置远程调用（RPC），并引用公开可用的 [模块化插件模板](https://github.com/JetBrains/intellij-platform-modular-plugin-template) 中的代码。

## 模块概览 {id="modules-overview"}

插件被划分为三个模块：**shared**、**frontend** 和 **backend**。
下面各节将说明模块依赖如何进行配置。

### 共享模块 {id="shared-module"}

共享模块定义了 RPC 接口。
它需要 `rpc` 和 `kotlinx.serialization` 插件。

[`shared/build.gradle.kts`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/build.gradle.kts):

```kotlin
plugins {
  id("rpc")
  id("org.jetbrains.kotlin.jvm")
  id("org.jetbrains.kotlin.plugin.serialization")
}
dependencies {
  intellijPlatform {
    intellijIdea(libs.versions.intellij.platform)
  }
}
```

### 前端模块 {id="frontend-module"}

前端模块依赖于 `:shared`，并且也需要 `rpc` 插件。

[`frontend/build.gradle.kts`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/frontend/build.gradle.kts):

```kotlin
plugins {
  id("rpc")
  id("org.jetbrains.kotlin.jvm")
  id("org.jetbrains.kotlin.plugin.serialization")
}
dependencies {
  intellijPlatform {
    intellijIdea(libs.versions.intellij.platform)
    bundledModule("intellij.platform.frontend")
    // ...
  }
  compileOnly(project(":shared"))
}
```

### 后端模块 {id="backend-module"}

后端模块依赖于 `:shared`，并需要 `intellij.platform.kernel.backend` 和 `intellij.platform.rpc.backend`。

[`backend/build.gradle.kts`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/build.gradle.kts):

```kotlin
plugins {
  id("rpc")
  id("org.jetbrains.kotlin.jvm")
  id("org.jetbrains.kotlin.plugin.serialization")
}

dependencies {
  intellijPlatform {
    intellijIdea(libs.versions.intellij.platform)
    bundledModule("intellij.platform.kernel.backend")
    bundledModule("intellij.platform.rpc.backend")
    bundledModule("intellij.platform.backend")
  }
  compileOnly(project(":shared"))
}
```

同时在 [`backend/src/main/resources/modular.plugin.backend.xml`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/resources/modular.plugin.backend.xml) 中声明后端平台模块的依赖：

```xml
<idea-plugin>
  <dependencies>
    <module name="intellij.platform.backend"/>
    <module name="intellij.platform.kernel.backend"/>
    <module name="modular.plugin.shared"/>
  </dependencies>
  <!-- ... -->
</idea-plugin>
```

## 实现 RPC 通信 {id="implementing-rpc-communication"}

### RPC 接口 {id="rpc-interface"}

在共享模块中引入 RPC 接口。

[`ChatRepositoryRpcApi`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/src/main/kotlin/org/jetbrains/plugins/template/ChatRepositoryRpcApi.kt):

```kotlin
@Rpc
interface ChatRepositoryRpcApi : RemoteApi<Unit> {
  companion object {
    suspend fun getInstance(): ChatRepositoryRpcApi {
      return RemoteApiProviderService.resolve(
        remoteApiDescriptor<ChatRepositoryRpcApi>()
      )
    }
  }

  suspend fun getMessagesFlow(projectId: ProjectId): Flow<List<ChatMessageDto>>
  suspend fun sendMessage(projectId: ProjectId, messageContent: String)
}
```

RPC 接口必须遵循以下规则：

1. 接口必须使用 [`@Rpc`](%gh-ic%/fleet/rpc/srcCommonMain/fleet/rpc/FleetApi.kt) 注解。
2. 所有函数必须是 [`suspend`](https://kotlinlang.org/docs/coroutines-basics.html#suspending-functions)。
3. 所有参数和返回类型必须是 `@Serializable`。
   它们本质上是数据传输对象（DTO），在客户端-服务器应用开发中被广泛使用。
   * 原始类型、`String`、`Flow`、`Deferred` 默认是可序列化的。
   * 枚举类型默认不可序列化。
     显式将其标记为 `@Serializable`。
   * 类必须使用 `@Serializable` 注解，并且仅包含其他可序列化字段。

为了方便，引入 `suspend getInstanceAsync()`，以便前端能够轻松获取实例。

### RPC 后端实现 {id="rpc-backend-implementation"}

在后端模块中添加实现 RPC 接口的类。

[`BackendChatRepositoryRpcApi`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/kotlin/org/jetbrains/plugins/template/BackendChatRepositoryRpcApi.kt):

```kotlin
class BackendChatRepositoryRpcApi : ChatRepositoryRpcApi {
  override suspend fun getMessagesFlow(projectId: ProjectId): Flow<List<ChatMessageDto>> {
    val backendProject = projectId.findProjectOrNull()
       ?: return emptyFlow()
    return BackendChatRepositoryModel.getInstance(backendProject)
      .getMessagesFlow()
  }

  override suspend fun sendMessage(
    projectId: ProjectId,
    messageContent: String
  ) {
    val backendProject = projectId.findProjectOrNull() ?: return
    return BackendChatRepositoryModel.getInstance(backendProject)
      .sendMessage(messageContent)
  }
}
```

实现 [`RemoteApiProvider`](%gh-ic%/platform/kernel/rpc.backend/src/RemoteApiProvider.kt)，该操作将 RPC 实现注册到平台中。

[`BackendRpcApiProvider`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/kotlin/org/jetbrains/plugins/template/BackendRpcApiProvider.kt):

```kotlin
internal class BackendRpcApiProvider : RemoteApiProvider {
  override fun RemoteApiProvider.Sink.remoteApis() {
    remoteApi(remoteApiDescriptor<ChatRepositoryRpcApi>()) {
      BackendChatRepositoryRpcApi()
    }
  }
}
```

在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.platform.rpc.backend.remoteApiProvider"/></include> 中注册提供者。

[`backend/src/main/resources/modular.plugin.backend.xml`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/resources/modular.plugin.backend.xml):

```xml
<idea-plugin>
  <!-- ... -->
  <extensions defaultExtensionNs="com.intellij">
    <platform.rpc.backend.remoteApiProvider
      implementation="com.example.BackendRpcApiProvider"/>
  </extensions>
</idea-plugin>
```

### 前端调用 RPC {id="calling-rpc-from-frontend"}

前端可以调用 [`ChatRepositoryRpcApi`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/src/main/kotlin/org/jetbrains/plugins/template/ChatRepositoryRpcApi.kt)：

```kotlin
val chatRepositoryApi = ChatRepositoryRpcApi.getInstance()
chatRepositoryApi.getMessagesFlow(project.projectId())
chatRepositoryApi.sendMessage(project.projectId(), messageContent)
```

注意，所有 `getInstanceAsync()`、`getMessagesFlow()` 和 `sendMessage()` 函数都是 `suspend`。
它们必须在某个 [协程](kotlin_coroutines.md) 上下文中调用。

#### RPC 错误处理 {id="rpc-error-handling"}

调用 RPC API 可能会因 `RpcClientException` 而失败，例如通信问题、服务未就绪等。
例如，这可能发生在客户端尝试执行调用时后端尚未完全初始化，或发生网络问题，或后端在调用执行过程中被重启时。

这类错误可以通过使用 [`durable`](%gh-ic%/fleet/rpc/srcCommonMain/fleet/rpc/client/Durable.kt) 包装函数来缓解。

```kotlin
durable {
  ChatRepositoryRpcApi.getInstanceAsync()
    .getMessagesFlow(project.projectId())
    .collect { valueFromBackend ->
      ... // process the message
    }
}
```

当后端 RPC 实现发现失败时，它将尝试重新执行该调用。

> 在处理长时间运行的 RPC 流时，建议特别使用 `durable`，以确保异常被妥善处理，相应功能得以持续运行。

## 可序列化类型 {id="serializable-types"}

所有参数和返回类型必须是 `@Serializable`。

> 有关 `kotlinx.serialization` 的更多信息，请参阅 [Kotlin 序列化文档](https://kotlinlang.org/docs/serialization.html)。

一般规则：

* 原始类型、`String`、`Flow`、`Deferred` 默认是可序列化的。
* 枚举类型默认 **不可序列化**，必须使用 `@Serializable` 进行注解。
* 对于像 `LocalDateTime` 这样的类型，需要实现一个自定义 `KSerializer`（参见 [](#data-transfer-objects)）。

### 数据传输对象 {id="data-transfer-objects"}

域对象并不总是可以直接序列化用于 RPC 传输。

在示例插件中，[`ChatMessage`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/src/main/kotlin/org/jetbrains/plugins/template/ChatMessage.kt) 是双方使用的域模型，但它包含 `LocalDateTime`，而 `kotlinx.serialization` 原生不支持该类型。

解决方案是在共享模块中定义一个专用的 DTO 类，例如 [`ChatMessageDto`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/src/main/kotlin/org/jetbrains/plugins/template/dtos.kt)：

```kotlin
@Serializable
data class ChatMessageDto(
  val id: String,
  val content: String,
  val author: String,
  val isMyMessage: Boolean,
  @Serializable(with = LocalDateTimeSerializer::class)
  val timestamp: LocalDateTime,
  val type: ChatMessage.ChatMessageType
)

fun ChatMessageDto.toChatMessage(): ChatMessage { /* ... */ }
fun ChatMessage.toChatMessageDto(): ChatMessageDto { /* ... */ }
```

可以自定义 `KSerializer` 实现来处理无法原生序列化的类型，例如 [`LocalDateTimeSerializer`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/shared/src/main/kotlin/org/jetbrains/plugins/template/serializers.kt)：

```kotlin
object LocalDateTimeSerializer : KSerializer<LocalDateTime> {
  private val formatter = DateTimeFormatter.ISO_LOCAL_DATE_TIME

  override val descriptor: SerialDescriptor =
    PrimitiveSerialDescriptor("LocalDateTime", PrimitiveKind.STRING)

  override fun serialize(encoder: Encoder, value: LocalDateTime) {
    encoder.encodeString(value.format(formatter))
  }

  override fun deserialize(decoder: Decoder): LocalDateTime {
    return LocalDateTime.parse(decoder.decodeString(), formatter)
  }
}
```

RPC 接口使用 DTO，每侧根据需要在域模型之间进行转换：

* 后端：在通过 `getMessagesFlow()` 发出前将 `ChatMessage -> ChatMessageDto` 转换为
* 前端：在通过 `toChatMessage()` 接收后将 `ChatMessageDto -> ChatMessage` 转换为

### ID 类型 {id="id-types"}

为了通过 RPC 传递 IntelliJ 平台中常用的类，使用 ID 类型和辅助函数，用于在完整类型和 ID 类型之间进行序列化与反序列化：

| 完整类型                                                                                          | ID 类型                                                                                            | 序列化                                        | 反序列化                                              |
|-------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------|------------------------------------------------------|--------------------------------------------------------------|
| [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java)            | [`ProjectId`](%gh-ic%/platform/project/shared/src/ProjectId.kt)                                 | `Project.projectId()`<br>`Project.projectIdOrNull()` | `ProjectId.findProject()`<br>`ProjectId.findProjectOrNull()` |
| [`VirtualFile`](%gh-ic%/platform/core-api/src/com/intellij/openapi/vfs/VirtualFile.java)        | [`VirtualFileId`](%gh-ic%/platform/platform-impl/rpc/src/com/intellij/ide/vfs/VirtualFileId.kt) | `VirtualFile.rpcId()`                                | `VirtualFileId.virtualFile()`                                |
| [`Editor`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/Editor.java)          | [`EditorId`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/editor/impl/EditorId.kt)   | `Editor.editorId()`<br>`Editor.editorIdOrNull()`     | `EditorId.findEditor()`<br>`EditorId.findEditorOrNull()`         |
| [`Icon`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/swing/Icon.html) | [`IconId`](%gh-ic%/platform/platform-impl/rpc/src/com/intellij/ide/ui/icons/IconId.kt)          | `Icon.rpcId()`<br>`Icon.rpcIdOrNull()`                   | `IconId.icon()`                                                             |

请注意，这些对象并非完全可序列化，因此前端仅接收后端对象的部分内容。
如果可能，请在前端仅使用 ID，并在后端侧处理完整对象。

## RPC 示例 {id="rpc-examples"}

### 订阅后端状态 {id="subscribing-to-the-backend-state"}

[`BackendChatRepositoryModel`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/kotlin/org/jetbrains/plugins/template/BackendChatRepositoryModel.kt) 包含后端的 `MutableStateFlow` 消息：

```kotlin
@Service(Service.Level.PROJECT)
class BackendChatRepositoryModel {
  private val _messages = MutableStateFlow(
     listOf(/* initial messages */)
  )

  fun getMessagesFlow(): Flow<List<ChatMessageDto>> {
    return _messages.map { messagesList ->
      messagesList.map(ChatMessage::toChatMessageDto)
    }
  }

  suspend fun sendMessage(messageContent: String) {
    // appends to _messages, triggering flow emissions
  }
}
```

[`BackendChatRepositoryRpcApi`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/backend/src/main/kotlin/org/jetbrains/plugins/template/BackendChatRepositoryRpcApi.kt) RPC 实现简单地将请求委托给该服务：

```kotlin
class BackendChatRepositoryRpcApi : ChatRepositoryRpcApi {
  override suspend fun getMessagesFlow(projectId: ProjectId): Flow<List<ChatMessageDto>> {
    val backendProject = projectId.findProjectOrNull()
      ?: return emptyFlow()
    return BackendChatRepositoryModel.getInstance(backendProject)
      .getMessagesFlow()
  }
}
```

在前端，[`FrontendChatRepositoryModel`](https://github.com/JetBrains/intellij-platform-modular-plugin-template/blob/main/frontend/src/main/kotlin/org/jetbrains/plugins/template/chatApp/viewmodel/FrontendChatRepositoryModel.kt) 订阅此流，并将其暴露为 `StateFlow`：

```kotlin
@Service(Level.PROJECT)
class FrontendChatRepositoryModel(
  private val project: Project,
  coroutineScope: CoroutineScope
) : ChatRepositoryApi {
  override val messagesFlow: StateFlow<List<ChatMessage>> = flow {
    durable {
      ChatRepositoryRpcApi.getInstanceAsync()
        .getMessagesFlow(project.projectId())
        .collect { valueFromBackend ->
          val mappedValue = valueFromBackend.map { messageDto ->
            messageDto.toChatMessage()
          }
          emit(mappedValue)
      }
    }
  }.stateIn(
     coroutineScope,
     initialValue = emptyList(),
     started = SharingStarted.Lazily
  )
}
```

在上述代码中，`messagesFlow` 初始化为空列表。
由于服务是懒加载初始化的，第一个订阅者将触发 RPC 连接，但状态仍为 `emptyList()`，直到后端首次发出数据为止。

如果这对已实现的功能有影响，请确保服务在首次使用前已初始化——例如，通过在专用的 [`ProjectActivity`](%gh-ic%/platform/core-api/src/com/intellij/openapi/startup/StartupActivity.kt) 中订阅后端的更新。

### 从后端向前端推送事件 {id="pushing-events-from-backend-to-frontend"}

为避免显式请求，从后端向前端推送事件时，请使用 [`ApplicationRemoteTopic`](%gh-ic%/platform/remote-topics/shared/src/com/intellij/platform/rpc/topics/ApplicationRemoteTopic.kt) 或 [`ProjectRemoteTopic`](%gh-ic%/platform/remote-topics/shared/src/com/intellij/platform/rpc/topics/ProjectRemoteTopic.kt)，而不是常规的 RPC 调用。

示例：

1. 在共享模块中定义主题和事件：

```kotlin
// shared module
@Serializable
data class NewMessageEvent(
  val projectId: ProjectId,
  val messageId: String
)

val NEW_MESSAGE_TOPIC: ProjectRemoteTopic<NewMessageEvent> =
    ProjectRemoteTopic("chat.newMessage", NewMessageEvent.serializer())
```

2. 从后端模块发送事件：

```kotlin
// backend module
class BackendChatRepositoryModel {
  suspend fun sendMessage(messageContent: String) {
    val userMessage = chatMessageFactory.createUserMessage(messageContent)
    _messages.value += userMessage

    NEW_MESSAGE_TOPIC.broadcast(
       NewMessageEvent(project.projectId(), userMessage.id)
    )
  }
}
```

3. 在前端模块中处理事件：

```kotlin
// frontend module
class NewMessageEventListener : ProjectRemoteTopicListener<NewMessageEvent> {
  override val topic = NEW_MESSAGE_TOPIC

  override fun handleEvent(event: NewMessageEvent) {
    // React to the new message event
  }
}
```

4. 通过 `modular.plugin.frontend.xml` 中的扩展点注册监听器：

```xml
<extensions defaultExtensionNs="com.intellij">
  <platform.rpc.projectRemoteTopicListener
    implementation="org.jetbrains.plugins.template.NewMessageEventListener"/>
</extensions>
```

> 请参阅 `ApplicationRemoteTopic`/`ProjectRemoteTopic` 的文档以获取更多细节。

## FAQ

### 如何处理 `AbstractMethodError`？ {id="what-to-do-with-abstractmethoderror"}

如果出现此类错误：

```text
java.lang.AbstractMethodError: Receiver class InterfaceApiClientStub
does not define or inherit an implementation of the resolved method
'abstract void foo()' of interface InterfaceApi.
```

请确保接口中的所有函数都是 `suspend`。

### 如何高效传输 `byte[]`？ {id="how-to-efficiently-transfer-byte"}

为减少序列化开销，将数据包装成 [`fleet.rpc.core.Blob`](%gh-ic%/fleet/rpc/srcCommonMain/fleet/rpc/core/Serialization.kt)。

<include from="snippets.topic" element-id="missingContent"/>
