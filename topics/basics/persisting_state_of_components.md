<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 组件状态的持久化

<!-- https://jb.gg/ij-psoc -->

<web-summary>
为 IntelliJ 平台插件持久化组件状态，并在不同 IDE 安装之间共享设置。
</web-summary>

<link-summary>持久化 IDE 启动后可用的数据，并可在不同 IDE 安装之间共享。</link-summary>

IntelliJ 平台提供了一个 API，允许组件或服务在 IDE 重启之间持久化其状态。
该 API 支持持久化简单的键值对条目以及复杂的状态类。

> [将插件拆分](split_mode_and_remote_development.md) 可能需要额外的前端和后端同步元数据，以配合常规的 `PersistentStateComponent` 实现。
> 请参阅 [](persistent_state_in_split_mode.md)。
>
{style="note" title="分离模式"}

> 有关持久化敏感数据（如密码），请参阅 [](persisting_sensitive_data.md)。
>
{style="warning"}

## 使用 `PersistentStateComponent` {id="using-persistentstatecomponent"}

[`PersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/PersistentStateComponent.java) 支持持久化状态类，并为定义需要持久化的值、其格式和存储位置提供了最大灵活性。

使用方法如下：
- 将一个 [服务](plugin_services.md)（用于存储项目或应用数据的项目级或应用级服务）标记为实现 `PersistentStateComponent`
- 定义状态类
- 使用 [`@State`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/State.java) 指定 [存储位置](#defining-the-storage-location)

注意：扩展插件的实例不能通过实现 `PersistentStateComponent` 来持久化其状态。
如果扩展需要持久化状态，则应定义一个独立的服务来管理该状态。

### 实现 `PersistentStateComponent` 接口 {id="implementing-the-persistentstatecomponent-interface"}

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

使用 Kotlin 实现持久化状态组件的推荐方法是继承其中一个基础类：
1. [`SimplePersistentStateComponent`](#SimplePersistentStateComponent)
2. [`SerializablePersistentStateComponent`](#SerializablePersistentStateComponent)（自 2022.3 版本起可用且推荐）

两个类都实现了 [`PersistentStateComponentWithModificationTracker`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/PersistentStateComponentWithModificationTracker.java)，并内部跟踪修改次数（在大多数情况下；详见下文）。
`getStateModificationCount()` 方法有助于避免调用 `PersistentStateComponent.getState()` 来检查状态是否已更改并需要保存。

<chapter title="SimplePersistentStateComponent" id="SimplePersistentStateComponent">

[`SimplePersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/SimplePersistentStateComponent.kt) 由 [`BaseState`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/BaseState.kt) 的子类进行参数化。
`BaseState` 提供了一组便捷的 [属性代理](https://kotlinlang.org/docs/delegated-properties.html)，便于创建具有默认值的属性。

委托对象内部跟踪简单的属性修改。
注意，集合的增量修改（添加、删除或修改集合对象）可能需要手动调用 `BaseState.incrementModificationCount()`（详情请参阅其 Javadoc）。

示例：

```kotlin
@Service
@State(...)
class MySettings : SimplePersistentStateComponent<MySettings.State>(State()) {
  class State : BaseState() {
    var value by string("default value")
  }
}
```

</chapter>

<chapter title="SerializablePersistentStateComponent" id="SerializablePersistentStateComponent">
<primary-label ref="2022.3"/>

[`SerializablePersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/SerializablePersistentStateComponent.kt) 参数化为一个不可变的状态数据类。

状态属性通过持久化状态组件类的属性暴露，供读取和修改。
状态属性的修改是通过复制状态并在 `SerializablePersistentStateComponent.updateState()` 中覆盖修改后的值实现的，这确保了修改的原子性与线程安全性。

复制写入（copy-on-write）方法支持对内部修改的完整跟踪。

示例：

```kotlin
import com.intellij.util.xmlb.annotations.Property

@Service
@State(...)
class MySettings : SerializablePersistentStateComponent<MySettings.State>(State()) {

  var stringValue: String
    get() = state.stringValue
    set(value) {
      updateState {
        it.copy(stringValue = value)
      }
    }

  data class State (
    @Property val stringValue: String = "default value"
  )
}
```

</chapter>

</tab>
<tab title="Java" group-key="java">

`PersistentStateComponent` 的实现必须参数化为状态类的类型。
状态类可以是一个独立的类，也可以是实现 `PersistentStateComponent` 的类。

<chapter title="带有独立状态类的持久化组件">

在这种情况下，状态类实例通常作为 `PersistentStateComponent` 实现中的一个字段进行存储。
当状态从存储中加载时，会将其赋值给状态字段（参见 `loadState()`）：

```java
@Service
@State(...)
class MySettings implements PersistentStateComponent<MySettings.State> {

  static class State {
    public String value;
  }

  private State myState = new State();

  @Override
  public State getState() {
    return myState;
  }

  @Override
  public void loadState(State state) {
    myState = state;
  }
}
```

使用独立的状态类是推荐的做法。

</chapter>

<chapter title="持久化组件作为一个状态类">

在这种情况下，`getState()` 返回组件本身，而 `loadState()` 将从存储中加载的状态属性复制到组件实例：

```java
@Service
@State(...)
class MySettings implements PersistentStateComponent<MySettings> {

  public String stateValue;

  @Override
  public MySettings getState() {
    return this;
  }

  @Override
  public void loadState(MySettings state) {
    XmlSerializerUtil.copyBean(state, this);
  }
}
```

</chapter>

</tab>
</tabs>

### 实现状态类 {id="implementing-the-state-class"}

`PersistentStateComponent` 的实现通过将公共字段、[标注的](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations) 私有字段（另见 [自定义持久化值的 XML 格式](#customizing-the-xml-format-of-persisted-values)）以及bean属性序列化为XML格式来完成。

要排除某个公共字段或bean属性的序列化，请在字段或getter上使用 [`@Transient`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Transient.java) 注解。

注意，状态类必须具有默认构造函数。
它应返回组件的默认状态：在XML文件中尚未保存任何内容时使用的状态。

状态类应具有 `equals()` 方法，但如果未实现，则状态对象将通过字段进行比较。

以下类型的值可以被持久化：

- 数值（包括基本类型，如 `int`，以及包装类型，如 `Integer`）
- 布尔值
- 字符串
- 集合
- 映射
- 枚举

对于其他类型，请扩展 [`Converter`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/api.kt)。
请参阅下面的例子。

#### 转换器示例 {id="converter-example"}
{collapsible="true"}

```java
class LocalDateTimeConverter extends Converter<LocalDateTime> {
  public LocalDateTime fromString(@NotNull String value) {
    long epochMilli = Long.parseLong(value);
    ZoneId zoneId = ZoneId.systemDefault();
    return Instant.ofEpochMilli(epochMilli)
        .atZone(zoneId)
        .toLocalDateTime();
  }

  public String toString(LocalDateTime value) {
    ZoneId zoneId = ZoneId.systemDefault();
    long toEpochMilli = value.atZone(zoneId)
        .toInstant()
        .toEpochMilli();
    return Long.toString(toEpochMilli);
  }
}
```

在 [`@OptionTag`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/OptionTag.java) 或 [`@Attribute`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Attribute.java) 中定义上述转换器：

```java
class State {
  @OptionTag(converter = LocalDateTimeConverter.class)
  public LocalDateTime dateTime;
}
```

### 定义存储位置 {id="defining-the-storage-location"}

为了精确指定持久化值的存储位置，请在 `PersistentStateComponent` 实现上添加 ` @State ` 注解。

它具有以下字段：
- `name`（必需）– 指定状态的名称（XML 中根标签的名称）。
- `storages`– 一个或多个 [`@Storage`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/Storage.java) 注解，用于指定存储位置。
  项目级值可选 – 此情况下使用标准项目文件。
- `reloadable`（可选）– 如果设置为 false，则当 XML 文件被外部修改且状态发生变化时，需要重新加载整个项目（或应用程序）。

指定 `@Storage` 注解的最简单方式如下：
- `@Storage(StoragePathMacros.WORKSPACE_FILE)`——用于存储在项目工作区文件中的值（仅限项目级组件）。
- `@Storage("yourName.xml")`——如果组件是项目级的，对于基于 <path>.ipr</path> 的项目，会自动使用标准项目文件，无需额外指定。

通过为 `value` 参数指定不同的设置，将状态保存到单独的文件中，这之前是 `file` 参数的功能（在 2016.x 版本之前）。

> 对于应用级存储，强烈建议使用自定义文件。
> 使用 <path>other.xml</path> 已被弃用。
>
{style="note"}

在规划存储位置时，请考虑其预期用途。
存储插件设置时，应优先使用项目级自定义文件。
用于存储缓存值时，请使用 `@Storage(StoragePathMacros.CACHE_FILE)`。
参阅 [`StoragePathMacros`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/StoragePathMacros.java) 以了解常用的宏。

`roamingType` 参数指定 `@Storage` 注解中的设置是否以及如何在不同 IDE 安装之间共享。
详情请参阅 [](roaming_settings.md#roaming-types)。

### 自定义持久化值的 XML 格式 {id="customizing-the-xml-format-of-persisted-values"}

> 仅使用注解参数来实现向后兼容性。
> 否则，可自由提交关于特定序列化外观问题的工单。
>
{style="note"}

要使用默认的 bean 序列化，但自定义 XML 存储格式（例如，以兼容插件的旧版本或外部定义的 XML 格式），请使用
[`@Tag`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Tag.java),
[`@Attribute`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Attribute.java),
[`@Property`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/Property.java),
[`@MapAnnotation`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/MapAnnotation.java),
[`@XMap`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/XMap.java),
和 [`@XCollection`](%gh-ic%/platform/util/src/com/intellij/util/xmlb/annotations/XCollection.java)
注解。

如果需要序列化的状态无法清晰地映射到一个 JavaBean，则可以将 `org.jdom.Element` 作为状态类使用。
在这种情况下，使用 `getState()` 方法构建具有任意结构的 XML 元素，然后直接将其保存到状态 XML 文件中。
在 `loadState()` 方法中，使用任何自定义逻辑反序列化 JDOM 元素树。
这不被推荐，应尽可能避免。

为了禁用存储值中路径宏（[`PathMacro`](%gh-ic%/platform/macro/src/com/intellij/ide/macro/PathMacro.java)）的展开，
实现 [`PathMacroFilter`](%gh-ic%/jps/model-serialization/src/com/intellij/openapi/application/PathMacroFilter.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.pathMacroFilter"/></include> 中注册。

### 迁移持久化值 {id="migrating-persisted-values"}

如果底层持久化模型或存储格式已更改，一个 [`ConverterProvider`](%gh-ic%/platform/lang-impl/src/com/intellij/conversion/ConverterProvider.java) 可以提供 [`ProjectConverter`](%gh-ic%/platform/lang-impl/src/com/intellij/conversion/ProjectConverter.java)，其 `getAdditionalAffectedFiles()` 方法返回受影响的文件以进行迁移，并对存储的值执行程序化迁移。

### 持久化组件生命周期 {id="persistent-component-lifecycle"}

`PersistentStateComponent.loadState()` 方法在以下两种情况下被调用：
1. 组件创建之后（仅当组件存在非默认状态被持久化时）
2. 当包含持久化状态的 XML 文件被外部修改之后（例如，项目文件从版本控制系统中更新时）

在后一种情况下，组件负责根据状态变化更新 UI 及其他相关组件。

`PersistentStateComponent.getState()` 方法在每次保存设置时被调用（例如，在框架失活或关闭 IDE 时）。
如果 `getState()` 方法返回的状态等于默认状态（通过使用默认构造函数创建状态类获得），则不会在 XML 中持久化。
否则，返回的状态会被序列化为 XML 并存储。

## 使用 `PropertiesComponent` 进行简单非可迁移持久化 {id="using-propertiescomponent-for-simple-non-roamable-persistence"}

使用 [`PropertiesComponent`](%gh-ic%/platform/core-api/src/com/intellij/ide/util/PropertiesComponent.java) 服务来持久化少量简单值，
例如开关状态、计数器或字符串。

这种类似映射的 API 支持基本类型（`boolean`、`int`、`long` 和 `float`），
`String` 值，以及 `String` 值的集合。
它可以持久化应用级和项目级的值。

> [漫游](roaming_settings.md) 在 `PropertiesComponent` 中被禁用，因此仅适用于本地或临时属性，这些属性无需备份或同步。
>
{style="warning"}

要获取 `PropertiesComponent` 实例，请使用：

* `PropertiesComponent.getInstance()` 用于应用级别的值。
* `PropertiesComponent.getInstance(Project)` 用于项目级别的值。

> 使用 `PropertiesComponent` 时，请遵循以下指南：
> - `PropertiesComponent` 是一个类似服务的类，因此 [服务获取规则](plugin_services.md#retrieving-a-service) 不适用。
> - 使用插件ID前缀键名，因为所有插件共享相同的持久化命名空间。
>
{style="warning"}

### 持久化一个开关、切换或其他布尔值 {id="persisting-a-toggle-switch-or-other-boolean-values"}

要持久化一个默认为禁用的布尔值：

<tabs>
<tab title="Java">

```java
// Key is prefixed with plugin ID to prevent conflicts
private static final String PREVIEW_KEY = "com.example.plugin.preview";

// Persist a toggle
PropertiesComponent.getInstance().setValue(PREVIEW_KEY, value);
```

</tab>
<tab title="Kotlin">

```kotlin
// Key is prefixed with plugin ID to prevent conflicts
private const val PREVIEW_KEY = "com.example.plugin.preview"

// Persist a toggle
PropertiesComponent.getInstance().setValue(PREVIEW_KEY, value)
```

</tab>
</tabs>

调用 `setValue(PREVIEW_KEY, true)` 会将 `true` 存储在键下。
调用 `setValue(PREVIEW_KEY, false)` 不会存储 `false`。
相反，它会移除该键，因为 `false` 是两个参数 `setValue()` 的默认值。

为了获取该值：

<tabs>
<tab title="Java">

```java
// Enable the preview if the stored value is "true" (a missing key counts as "false")
if (PropertiesComponent.getInstance().isTrueValue(PREVIEW_KEY)) {
  enablePreview();
}
```

</tab>
<tab title="Kotlin">

```kotlin
// Enable the preview if the stored value is "true" (a missing key counts as `false`)
if (PropertiesComponent.getInstance().isTrueValue(PREVIEW_KEY)) {
  enablePreview()
}
```

</tab>
</tabs>

`isTrueValue()` 会使用 [`Boolean.parseBoolean()`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Boolean.html#parseBoolean(java.lang.String)) 解析存储的值，
因此，只有当值是字符串 `true`（忽略大小写）时才会返回 `true`，否则返回 `false`。

若要持久化一个默认启用的布尔值，请指定默认值。

<tabs>
<tab title="Java">

```java
// Persist a value only when it differs from the default
PropertiesComponent.getInstance().setValue(PREVIEW_KEY, value, true);
```

</tab>
<tab title="Kotlin">

```kotlin
// Persist a value only when it differs from the default
PropertiesComponent.getInstance().setValue(PREVIEW_KEY, value, true)
```

</tab>
</tabs>

三个参数的 `setValue()` 仅在值与默认值不同时才存储该值。
否则，它会移除该键。

要检索该值，请将相同的默认值传递给 `getBoolean()`：

<tabs>
<tab title="Java">

```java
// Retrieve a value with `true` as the default
boolean isPreviewVisible = PropertiesComponent.getInstance().getBoolean(PREVIEW_KEY, true);
```

</tab>
<tab title="Kotlin">

```kotlin
// Retrieve a value with `true` as the default
val isPreviewVisible = PropertiesComponent.getInstance().getBoolean(PREVIEW_KEY, true)
```

</tab>
</tabs>

如果键不存在，`getBoolean()` 将返回指定的默认值。

当值的更改必须触发额外操作时，请使用 `updateValue()`：

<tabs>
<tab title="Java">

```java
if (PropertiesComponent.getInstance().updateValue(PREVIEW_KEY, enabled)) {
  updatePreview();
}
```

</tab>
<tab title="Kotlin">

```kotlin
if (PropertiesComponent.getInstance().updateValue(PREVIEW_KEY, enabled)) {
  updatePreview()
}
```

</tab>
</tabs>

`updateValue()` 始终存储 `true` 或 `false`，仅在值发生变化时返回 `true`。
与 `setValue()` 不同，它在值等于默认值时不会移除该键。

### 持久化基本值 {id="persisting-primitive-values"}

对于 `int`、`float` 和 `String` 类型的值，请使用带类型的方法。
在获取器和设置器中使用相同的默认值。

<tabs>
<tab title="Java">

```java
// Keys are prefixed with plugin ID to prevent conflicts
private static final String PREVIEW_LIMIT_KEY = "com.example.plugin.previewLimit";
private static final String PREVIEW_ZOOM_KEY = "com.example.plugin.previewZoom";
private static final String PREVIEW_STYLE_KEY = "com.example.plugin.previewStyle";

PropertiesComponent properties = PropertiesComponent.getInstance();
// Persist values only when they differ from the defaults
properties.setValue(PREVIEW_LIMIT_KEY, limit, 20);
properties.setValue(PREVIEW_ZOOM_KEY, zoom, 1.0f);
properties.setValue(PREVIEW_STYLE_KEY, style, "compact");
```

</tab>
<tab title="Kotlin">

```kotlin
// Keys are prefixed with plugin ID to prevent conflicts
private const val PREVIEW_LIMIT_KEY = "com.example.plugin.previewLimit"
private const val PREVIEW_ZOOM_KEY = "com.example.plugin.previewZoom"
private const val PREVIEW_STYLE_KEY = "com.example.plugin.previewStyle"

val properties = PropertiesComponent.getInstance()
// Persist values only when they differ from the defaults
properties.setValue(PREVIEW_LIMIT_KEY, limit, 20)
properties.setValue(PREVIEW_ZOOM_KEY, zoom, 1.0f)
properties.setValue(PREVIEW_STYLE_KEY, style, "compact")
```

</tab>
</tabs>

为了获取值，请传递相同的默认值：

<tabs>
<tab title="Java">

```java
PropertiesComponent properties = PropertiesComponent.getInstance();
// Retrieve values with the same defaults as used when persisting them
int limit = properties.getInt(PREVIEW_LIMIT_KEY, 20);
float zoom = properties.getFloat(PREVIEW_ZOOM_KEY, 1.0f);
String style = properties.getValue(PREVIEW_STYLE_KEY, "compact");
```

</tab>
<tab title="Kotlin">

```kotlin
val properties = PropertiesComponent.getInstance()
// Retrieve values with the same defaults as used when persisting them
val limit = properties.getInt(PREVIEW_LIMIT_KEY, 20)
val zoom = properties.getFloat(PREVIEW_ZOOM_KEY, 1.0f)
val style = properties.getValue(PREVIEW_STYLE_KEY, "compact")
```

</tab>
</tabs>

`getInt()` 和 `getFloat()` 在键不存在或无效时返回默认值，
而 `getValue()` 仅在键不存在时返回默认值。
每个三个参数的 `setValue()` 都遵循相同的默认值规则：
它仅在值与默认值不同时存储该值，否则会移除该键。

### 保存多个字符串 {id="persisting-multiple-strings"}

使用 `setList()` 和 `getList()` 来持久化字符串集合。

<tabs>
<tab title="Java">

```java
// Key is prefixed with plugin ID to prevent conflicts
private static final String RECENT_PREVIEWS_KEY = "com.example.plugin.recentPreviews";

// Persist a list of strings
PropertiesComponent.getInstance().setList(RECENT_PREVIEWS_KEY, recentPreviews);
```

</tab>
<tab title="Kotlin">

```kotlin
// Key is prefixed with plugin ID to prevent conflicts
private const val RECENT_PREVIEWS_KEY = "com.example.plugin.recentPreviews"

// Persist a list of strings
PropertiesComponent.getInstance().setList(RECENT_PREVIEWS_KEY, recentPreviews)
```

</tab>
</tabs>

`setList()` 会存储集合的副本。

为了获取列表：

<tabs>
<tab title="Java">

```java
// Retrieve the list, or `null` if no list is stored
List<String> recentPreviews = PropertiesComponent.getInstance().getList(RECENT_PREVIEWS_KEY);
```

</tab>
<tab title="Kotlin">

```kotlin
// Retrieve the list, or `null` if no list is stored
val recentPreviews = PropertiesComponent.getInstance().getList(RECENT_PREVIEWS_KEY)
```

</tab>
</tabs>

如果键缺失，`getList()` 将返回 `null`，因此在使用列表前需处理此情况。

### 重置存储的值 {id="resetting-stored-values"}

使用 `unsetValue()` 来移除某个键的存储值。

<tabs>
<tab title="Java">

```java
PropertiesComponent.getInstance().unsetValue(PREVIEW_STYLE_KEY);
```

</tab>
<tab title="Kotlin">

```kotlin
PropertiesComponent.getInstance().unsetValue(PREVIEW_STYLE_KEY)
```

</tab>
</tabs>

下一次读取将返回默认值，因为该键已不存在。

### 检测值是否存在 {id="detecting-the-presence-of-a-value"}

<tabs>
<tab title="Java">

```java
boolean hasSavedStyle = PropertiesComponent.getInstance().isValueSet(PREVIEW_STYLE_KEY);
```

</tab>
<tab title="Kotlin">

```kotlin
val hasSavedStyle = PropertiesComponent.getInstance().isValueSet(PREVIEW_STYLE_KEY)
```

</tab>
</tabs>

仅在必须区分保存的值与缺失键时使用 `isValueSet()`。

### 存储机制 {id="storage-mechanism"}

所采用的底层存储机制是内部实现细节。

项目级别的值存储在项目的 `.idea/workspace.xml` 文件中，而应用级别的值存储在 IDE 的 [配置目录](https://www.jetbrains.com/help/idea/directories-used-by-the-ide-to-store-settings-caches-plugins-and-logs.html#config-directory) 中。

## 旧版 API（`JDOMExternalizable`） {collapsible="true"} {id="legacy-api-jdomexternalizable"}

旧组件使用 [`JDOMExternalizable`](%gh-ic%/platform/util/src/com/intellij/openapi/util/JDOMExternalizable.java) 来持久化状态。
它使用 `readExternal()` 方法从 JDOM 元素读取状态，并使用 `writeExternal()` 写入状态。

实现可以手动将状态存储在属性和子元素中，或使用 [`DefaultJDOMExternalizer`](%gh-ic%/platform/util/src/com/intellij/openapi/util/DefaultJDOMExternalizer.java) 自动存储所有公共字段的值。

组件将状态保存在以下文件中：

- 项目级别：项目（<path>.ipr</path>）文件。
  然而，如果 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中的工作区选项设置为 `true`，则使用工作区（<path>.iws</path>）文件代替。
- 模块级：模块（<path>.iml</path>）文件。
