<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 自定义设置组

<link-summary>定义一组相关的设置。</link-summary>

如 [](settings_guide.md#extension-points-for-settings) 所述，自定义设置可以声明为现有父组（如 <ui-path>Tools</ui-path>）的子项。
这些父组是基于 IntelliJ 平台的 IDE 中现有设置类别。

然而，如果自定义设置足够丰富，需要多级结构呢？
例如，一个自定义的 Setting 实现包含多个子 Setting 实现。
扩展点声明可以创建这种多层 Setting 层级结构。

<include from="settings_guide.md" element-id="settings_ui_inspector"/>

## 用于父-子 Setting 关系的扩展点 {id="extension-points-for-parent-child-settings-relationships"}

在一组 Setting 中创建父-子关系有多种方式：在实现中，或在扩展点声明中。
然而，在实现中创建这些关系会带来性能开销，因为对象必须被实例化才能确定关系。
本节描述了在 `com.intellij.projectConfigurable` 或 `com.intellij.applicationConfigurable` EP 中声明更复杂父-子关系的语法。

> 应用配置项可以是项目配置项的父项。
>
{style="note"}

使用 `com.intellij.projectConfigurable` EP 或 `com.intellij.applicationConfigurable` EP 声明父-子关系有两种方式。
第一种方法是使用独立的扩展点声明，并通过一个属性的值将它们关联起来。
第二种方法是使用嵌套声明。

### 使用独立扩展点的父-子设置 {id="parent-child-settings-using-separate-eps"}

声明父-子关系的一种方式是使用两个独立的声明。
无论父设置声明是否在同一个插件中，都可以使用这种形式。
如果已知父级的 `id` 属性，插件可以将设置作为该父级的子设置添加。

例如，下面给出了两个项目设置的声明。
第一个被添加到 `tools` 组中，第二个被添加到父级的 `id` 中。
第二个子设置的 `id`，即子 `<projectConfigurable>`，会在父级的 `id` 上添加后缀（`servers`）。

```xml
<extensions defaultExtensionNs="com.intellij">
  <projectConfigurable
      parentId="tools"
      id="com.intellij.sdk.tasks"
      displayName="Tasks"
      nonDefaultProject="true"
      instance="com.intellij.sdk.TaskConfigurable"/>

  <projectConfigurable
      parentId="com.intellij.sdk.tasks"
      id="com.intellij.sdk.tasks.servers"
      displayName="Servers"
      nonDefaultProject="true"
      instance="com.intellij.sdk.TaskRepositoriesConfigurable"/>
</extensions>
```

有关后缀 `id` 的详细信息，请参阅 [用于父-子设置扩展点的属性](#attributes-for-parent-child-settings-eps) 部分。

### 使用嵌套扩展点的父-子设置 {id="parent-child-settings-using-nested-eps"}

使用 `configurable` 属性是独立声明方法的简写形式。
该方法将子设置的声明嵌套在 `com.intellij.projectConfigurable` 或 `com.intellij.applicationConfigurable` 扩展点内。

使用 `configurable` 时，子设置无需单独的 `parentId`，因为嵌套已隐含该属性。
与使用独立扩展点声明类似，对子设置的 `id` 属性施加格式限制——后缀（`servers`）会被自动添加。
参阅 [](#attributes-for-parent-child-settings-eps) 部分。

下面的例子展示了嵌套的 `configurable` 声明：

```xml
<extensions defaultExtensionNs="com.intellij">
  <projectConfigurable
        parentId="tools"
        id="com.intellij.sdk.tasks"
        displayName="Tasks"
        nonDefaultProject="true"
        instance="com.intellij.sdk.TaskConfigurable">
    <configurable
        id="com.intellij.sdk.tasks.servers"
        displayName="Servers"
        nonDefaultProject="true"
        instance="com.intellij.sdk.TaskRepositoriesConfigurable"/>
  </projectConfigurable>
</extensions>
```

在上述父级 `<projectConfigurable>` 扩展点声明中，还可以添加更多 `<configurable>` 声明作为同级设置。

### 用于父-子设置扩展点的属性 {id="attributes-for-parent-child-settings-eps"}

声明子设置扩展点时，只有一个唯一属性。
其他属性与 [](settings_guide.md#settings-declaration-attributes) 中所述相同。

对于父级的子设置，`id` 属性变为复合属性：

| 属性 | 必填 | 值                                                                                                                                                                                                                                             |
|:----------|:--------:|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `id`      |    Y     | <p>基于 `com.intellij.openapi.options.Configurable` 的实现的复合 FQN 形式为：`XX.YY`，其中：</p><ul><li>`XX`- 基于 FQN 的父 Settings 组件 ID</li><li>`YY`- 在其他兄弟组件中唯一的子组件标识</li></ul> |

> 所有子组件共享父组件的 `id` 作为自身 `id` 的基础。
> 所有子组件都具有一个 `id` 后缀，且在兄弟组件中是唯一的。

## 父-子 Settings 的实现 {id="implementations-for-parent-child-settings"}

实现可以基于 [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java)、[`ConfigurableProvider`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/ConfigurableProvider.java) 或其子类型之一。
关于创建 Settings 实现的更多信息，请参阅 [](settings_guide.md#implementations-for-settings-extension-points)。

### 可配置的标记接口 {id="configurable-marker-interfaces"}

`Configurable.Composite` 表示一个可配置组件具有子组件。
推荐的做法是在 [扩展点声明](#extension-points-for-parent-child-settings-relationships) 中指定子组件。
使用 `Composite` 会带来在构建 Settings Swing 组件树时加载子类的开销。
