<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 消息基础设施

<link-summary>通过消息总线订阅和发布消息。</link-summary>

IntelliJ 平台的消息基础设施是 [发布者-订阅者模式](https://w.wiki/5xaV) 的实现，提供了诸如 _层级广播_ 和特殊 _嵌套事件_ 处理（_嵌套事件_ 是从另一个事件的回调中直接或间接触发的事件）等额外功能。

> 所有可用的监听器/主题在 [](intellij_platform_extension_point_list.md) 的 _监听器_ 部分中列出。

## 设计 {id="design"}

以下部分描述了消息 API 的主要组件：
- [主题](#topic)
- [消息总线](#message-bus)
- [连接](#connection)

### 主题 {id="topic"}

[`Topic`](%gh-ic%/platform/extensions/src/com/intellij/util/messages/Topic.java) 作为消息基础设施中的一个端点。
客户端被允许在总线内订阅特定主题，并向该主题发送消息。
为了明确对应的消息总线，`Topic` 字段声明应使用 `@Topic.AppLevel` 和/或 `@Topic.ProjectLevel` 进行注解。

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
skinparam classAttributeIconSize 0
hide empty fields
hide empty methods

left to right direction

class "com.intellij.util.messages.Topic" as Topic {
  +getDisplayName()
  +getBroadcastDirection()
}

class ListenerClass {
  +method1()
  {method} ...
  +methodN()
}

Topic o--> "1 " ListenerClass

@enduml
```

#### 主题属性 {id="topic-properties"}

显示名称
: 用于日志/监控的可读名称。

广播方向
: 请参阅 [](#broadcasting) 以获取更多详情。
  默认值是 `TO_CHILDREN`。

监听器类
: 某个主题的业务接口。
  订阅者在消息基础设施中注册该接口的实现。
  发布者随后获取符合该接口（IS-A）的对象，并调用这些实现上定义的任何方法。
  消息基础设施负责将消息分发到该主题的所有订阅者，通过在注册的实现回调上调用相同方法和相同参数来完成。

### 消息总线 {id="message-bus"}

[`MessageBus`](%gh-ic%/platform/extensions/src/com/intellij/util/messages/MessageBus.kt) 是消息系统的核心。
它在以下场景中使用：

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14

:Subscriber:
(Create connection) as (C)
note top of (C): Necessary for subscribing
Subscriber --> C

:Publisher:
(Publish)
Publisher --> Publish

@enduml
```

### 连接 {id="connection"}

连接由 [`MessageBusConnection`](%gh-ic%/platform/extensions/src/com/intellij/util/messages/MessageBusConnection.kt) 表示，并管理特定客户端在特定总线内的所有订阅。

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

class MessageBus
class MessageBusConnection
class "Default Handler" as DH
class "(Topic-Handler)" as TH

MessageBus "1" o-- "*" MessageBusConnection
MessageBusConnection o-- "0..1" DH
MessageBusConnection *-- "*" TH

@enduml
```

连接存储 *主题-处理器* 映射 - 当接收到目标主题的消息时调用的回调（同一连接内每个主题最多允许一个处理器）。

可以指定 *默认处理器* 并订阅目标主题，而无需显式提供回调。
当存储主题-处理器映射时，连接将使用该 *默认处理器*。

可以显式释放已获取的资源（参阅 `disconnect()`）。
同时，可以接入标准的半自动释放机制（[`Disposable`](%gh-ic%/platform/util/src/com/intellij/openapi/Disposable.java)）。

## 消息 API 使用方式 {id="messaging-api-usage"}

下面示例假设为项目级主题。

### 定义一个业务接口和一个主题 {id="defining-a-business-interface-and-a-topic"}

创建一个包含业务方法和绑定到业务接口的主题字段的接口：

```java
public interface ChangeActionNotifier {

  @Topic.ProjectLevel
  Topic<ChangeActionNotifier> CHANGE_ACTION_TOPIC =
      Topic.create("custom name", ChangeActionNotifier.class);

  void beforeAction(Context context);
  void afterAction(Context context);
}
```

### 订阅一个主题 {id="subscribing-to-a-topic"}

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
skinparam DefaultTextAlignment center
skinparam ActivityBorderThickness 1

left to right direction

' Define the activity
(*) --> if "" then
  --> [no connection] "Get a message\nbus reference"
  --> "Create\na connection\nto the bus"
  --> "Subscribe"
else
  --> [connection exists] "Subscribe"
endif
--> (*)
@enduml
```

> 尽可能使用 [声明式注册](plugin_listeners.md)。
>
{style="note"}

```java
project.getMessageBus().connect().subscribe(
    ChangeActionNotifier.CHANGE_ACTION_TOPIC,
    new ChangeActionNotifier() {
        @Override
        public void beforeAction(Context context) {
          // Process 'before action' event.
        }
        @Override
        public void afterAction(Context context) {
          // Process 'after action' event.
        }
});
```

`MessageBus` 实例可通过 [`ComponentManager.getMessageBus()`](%gh-ic%/platform/extensions/src/com/intellij/openapi/components/ComponentManager.java) 获取。
许多标准接口实现返回一个消息总线，例如[`Application.getMessageBus()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/application/Application.java) 和 [`Project.getMessageBus()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java)。

### 发布消息 {id="publishing-messages"}

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
skinparam DefaultTextAlignment center
skinparam ActivityBorderThickness 1

left to right direction

' Define the activity
(*) --> "Get message\nbus reference"
  --> "Ask the bus\nfor a particular\ntopic's publisher"
  --> "Call target\nmethod on\npublisher"
  --> "Messaging calls\nthe same method\non target handlers"
--> (*)
@enduml
```

```java
public void doChange(Context context) {
  ChangeActionNotifier publisher = project.getMessageBus()
      .syncPublisher(ChangeActionNotifier.CHANGE_ACTION_TOPIC);
  publisher.beforeAction(context);
  try {
    // do action
  } finally {
    publisher.afterAction(context);
  }
}
```

## 广播 {id="broadcasting"}

消息总线可以组织成层次结构。
此外，IntelliJ 平台已经内置了它们：

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

left to right direction

' Define the objects in the diagram
class "application bus" as AB
class "project bus" as PB
class "module bus" as MB

' Define the class relationships
AB o-- "*" PB
PB o-- "*" MB
@enduml
```

这使得可以通知在其中一个消息总线注册的订阅者，关于发送到另一个消息总线的消息。

示例配置：

```plantuml
@startuml

skinparam monochrome true
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle
top to bottom direction

class "application bus" as AB
class "project bus" as PB
class "connection1" as C1

class "connection2" as C2
class "connection3" as C3
class "topic1-handler1" as T1H1

class "topic1-handler2" as T1H2
class "topic1-handler3" as T1H3

AB o-- PB
AB *-- C1

PB *-- C2
PB *-- C3
C1 *-- T1H1

C2 *-- T1H2
C3 *-- T1H3

@enduml
```

示例配置展示了一个简单的层次结构（*application bus* 是 *project bus* 的父级），该结构中存在三个针对同一主题的订阅者。

如果 *topic1* 定义广播方向为 `TO_CHILDREN`，则会发生以下情况：
1. 通过 *application bus* 向 *topic1* 发送一条消息。
2. *handler1* 被通知到该消息。
3. 该消息被传递给 *project bus* 中同一主题的订阅者（*handler2* 和 *handler3*）。

广播的主要优势在于管理订阅了子总线但对父总线级别事件感兴趣的订阅者。
在上述示例中，可能存在项目特定的功能，会响应应用级别的事件。
它只需在 *项目总线* 中订阅目标主题即可。
在应用级别不会存储对项目级别订阅者的硬引用，即从而在重新打开项目时避免内存泄漏。

广播配置是按主题定义的。
可用的选项如下：

- `TO_CHILDREN`（默认）
- `TO_DIRECT_CHILDREN`
- `NONE`
- `TO_PARENT`

请参阅 [`Topic.BroadcastDirection`](%gh-ic%/platform/extensions/src/com/intellij/util/messages/Topic.java) 以了解每个选项的详细说明。

## 嵌套消息 {id="nested-messages"}

_嵌套消息_ 是在另一个消息处理过程中（直接或间接）发送的消息。
IntelliJ 平台的消息基础设施保证，发送到特定主题的所有消息都将按照发送顺序被送达。

考虑以下配置：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

top to bottom direction

class "bus" as B

class "connection1" as C1
class "connection2" as C2

class "topic-handler1" as TH1
class "topic-handler2" as TH2


B *-- C1
B *-- C2

C1 *-- TH1
C2 *-- TH2
@enduml
```

当一条消息被发送到目标主题时，会发生如下情况：

- _message1_ 被发送
- _handler1_ 接收到 _message1_，并向同一主题发送 _message2_
- _handler2_ 接收到 _message1_
- _handler2_ 接收到 _message2_
- _handler1_ 接收到 _message2_

## 技巧与提示 {id="tips-and-tricks"}

### 监听器管理优化 {id="relief-listeners-management"}

消息基础设施非常轻量，因此可以在本地子系统中复用它，以减轻 [订阅者](https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern){ignore-vars="true"} 的构建负担。
需要执行以下步骤：

1. 定义用于业务交互的接口。
2. 创建共享消息总线和主题，使用上述接口（这里的 _shared_ 指的是 _subject_ 或 _subscribers_ 会知晓它们）。

手动实现需要：

1. 定义监听器接口（业务接口）。
2. 向所有感兴趣的监听器提供对 _subject_ 的引用。
3. 在 _subject_ 中添加监听器存储和监听器管理方法（添加/移除）。
4. 手动遍历所有监听器，并在每次新事件触发时调用目标回调。

### 避免订阅者对共享数据的修改 {id="avoid-shared-data-modification-from-subscribers"}

一个问题是当两个订阅者试图同时修改同一文档时发生。
([IDEA-71701](https://youtrack.jetbrains.com/issue/IDEA-71701)).

事实是，每次文档变更都通过以下流程进行：

1. 在 _变更之前_ 会向所有文档监听器发送事件，其中一些监听器在此期间发布新消息；
2. 实际变更已执行；
3. 在变更之后，向所有文档监听器发送 _after change_ 事件；

随后发生以下情况：

1. _message1_ 被发送到具有两个订阅者的主题；
2. _message1_ 被同时排队发送给两个订阅者；
3. _message1_ 的分发开始；
4. _subscriber1_ 接收到 _message1_；
5. _subscriber1_ 在特定范围发起文档修改请求（例如 _document.delete(startOffset, endOffset)_）；
6. 向文档监听器发送 _before change_ 通知；
7. 在 _before change_ 处理过程中，其中一个标准文档监听器向同一消息总线内的另一个主题发送 _message2_；
8. 总线尝试在排队 _message2_ 之前交付所有待处理消息；
9. _subscriber2_ 接收到 _message1_，并也对文档进行了修改；
10. 调用栈被弹出，_实际变更_ 阶段的文档修改操作由 _subscriber1_ 请求开始；

**问题** 是，如果 _subscriber2_ 在 _subscriber1_ 发出初始修改请求前已更改了文档的范围，则 _subscriber1_ 使用的文档范围将无效。
