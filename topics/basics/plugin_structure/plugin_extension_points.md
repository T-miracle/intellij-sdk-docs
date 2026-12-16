<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 扩展点

<web-summary>
Extend a plugin's functionality by defining extension points for other plugins.
</web-summary>

<link-summary>Allowing extending a plugin's functionality by other plugins.</link-summary>

> See [Plugin Extensions](plugin_extensions.md) for _using_ extension points in a plugin.
>
{style="note"}

通过在插件中定义 _扩展点_，你可以允许其他插件扩展你的插件功能。扩展点有两种类型：

* _接口_ 扩展点允许其他插件用 _代码_ 扩展你的插件。
  定义接口扩展点时，指定一个接口，其他插件将提供实现该接口的类。
  提供插件随后可以调用该接口上的方法。
  在大多数情况下，接口可以使用 `@ApiStatus.OverrideOnly` 注解（见 [](verifying_plugin_compatibility.md#override-only-api)）。

* _Bean_ 扩展点允许其他插件通过 _数据_ 扩展插件。
  指定扩展类的完全限定名后，其他插件提供的数据将转换成该类的实例。

<procedure title="声明扩展点" id="declaring-extension-points">

1. 如果 <path>plugin.xml</path> 中还没有 [`<extensionPoints>`](plugin_configuration_file.md#idea-plugin__extensionPoints)，请添加该元素。
2. 添加子元素 [`<extensionPoint>`](plugin_configuration_file.md#idea-plugin__extensionPoints__extensionPoint)。
3. 通过 `name` 或 `qualifiedName` 属性指定扩展点名称。
4. 根据扩展点类型，指定 `interface` 或 `beanClass` 属性。
5. 如有需要，指定 `area` 属性。

详见[示例](#example)和 [`<extensionPoint>`](plugin_configuration_file.md#idea-plugin__extensionPoints__extensionPoint) 的属性说明。

</procedure>

贡献扩展点的插件将从 <path>plugin.xml</path> 文件中读取这些属性。

如果扩展实现根据 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 进行过滤，则基类应标记为 [`PossiblyDumbAware`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/PossiblyDumbAware.java) 以突出显示这一点。  
使用 [`DumbService.getDumbAwareExtensions()`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/DumbService.kt) 来检索支持索引模式（Dumb Mode）的实现。

需要键的扩展的基类：

- [`LanguageExtension`](%gh-ic%/platform/core-api/src/com/intellij/lang/LanguageExtension.java)
- [`FileTypeExtension`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/FileTypeExtension.java)
- [`ClassExtension`](%gh-ic%/platform/core-api/src/com/intellij/openapi/util/ClassExtension.java)
- [`KeyedExtensionCollector`](%gh-ic%/platform/core-api/src/com/intellij/openapi/util/KeyedExtensionCollector.java)

> 参见 [](bundling_plugin_openapi_sources.md) 部分，解释如何将扩展点源暴露给其他插件。
>
{style="note"}

## 示例 {id="example"}

以下示例展示了如何声明扩展点：

<path>myPlugin/META-INF/plugin.xml</path>

```xml
<idea-plugin>
  <id>my.plugin</id>

  <extensionPoints>
    <extensionPoint
        name="myExtensionPoint1"
        interface="com.example.MyInterface"/>

    <extensionPoint
        name="myExtensionPoint2"
        beanClass="com.example.MyBeanClass"/>
  </extensionPoints>

</idea-plugin>
```

The `com.example.MyBeanClass` bean class used in the above `plugin.xml` file is implemented as follows:

<path>myPlugin/src/com/myplugin/MyBeanClass.java</path>

```java
public final class MyBeanClass extends AbstractExtensionPointBean {

  @Attribute("key")
  public String key;

  @Attribute("implementationClass")
  public String implementationClass;

  public String getKey() {
    return key;
  }

  public String getClass() {
    return implementationClass;
  }

}
```

> 请参见 [扩展属性代码洞察](plugin_extensions.md#extension-properties-code-insight)，了解如何提供智能补全/验证。
>

对于上述扩展点，在 _anotherPlugin_ 中的使用方式如下（另见 [声明扩展](plugin_extensions.md#declaring-extensions)）：

<path>anotherPlugin/META-INF/plugin.xml</path>

```xml
<idea-plugin>
  <id>another.plugin</id>

  <!-- 声明对定义扩展点插件的依赖： -->
  <depends>my.plugin</depends>

  <!-- 使用 "my.plugin" 命名空间： -->
  <extensions defaultExtensionNs="my.plugin">
    <myExtensionPoint1
            key="someKey"
            implementationClass="com.example.MyImplementation"/>

    <myExtensionPoint2
            implementation="another.MyInterfaceImpl"/>
  </extensions>

</idea-plugin>
```

## 使用扩展点 {id=using-extension-points}

要在运行时引用所有已注册的扩展实例，请声明一个具有私有可见性的 [`ExtensionPointName`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ExtensionPointName.kt)，并传入与其 [在 plugin.xml 中的声明](#declaring-extension-points) 匹配的完全限定名。  
如果需要，提供一个公共方法来查询已注册的扩展（示例：[`TestSourcesFilter.isTestSources()`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/TestSourcesFilter.java)）。

<path>myPlugin/src/com/myplugin/MyExtensionUsingService.java</path>

```java
@Service
public final class MyExtensionUsingService {

  private static final ExtensionPointName<MyBeanClass> EP_NAME =
      ExtensionPointName.create("my.plugin.myExtensionPoint1");

  public void useRegisteredExtensions() {
    for (MyBeanClass extension : EP_NAME.getExtensionList()) {
      String key = extension.getKey();
      String clazz = extension.getClass();
      // ...
    }
  }

}
```

`ExtensionPointName` 声明的代码边栏图标允许导航到 <path>plugin.xml</path> 中相应的 [`<extensionPoint>`](plugin_configuration_file.md#idea-plugin__extensionPoints__extensionPoint) 声明。  
对于扩展点名称的字符串字面量（2022.3版本），可以提供代码洞察。

### 错误处理 {id=error-handling}

在处理扩展实现或注册时，可能会遇到错误、兼容性和配置问题。  
使用 [`PluginException`](%gh-ic%/platform/core-api/src/com/intellij/diagnostic/PluginException.java) 来记录并正确归因于导致问题的插件，以便进行 [内建错误报告](ide_infrastructure.md#error-reporting)。

要报告使用了已弃用的 API，请使用 `PluginException.reportDeprecatedUsage()` 方法。

**示例：**
- [`CompositeFoldingBuilder.assertSameFile()`](%gh-ic%/platform/core-api/src/com/intellij/lang/folding/CompositeFoldingBuilder.java)
- [`InspectionProfileEntry.getDisplayName()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/InspectionProfileEntry.java)

## 动态扩展点 {id=dynamic-extension-points}
<primary-label ref="2020.1"/>

为了支持 [动态插件](dynamic_plugins.md)，扩展点必须遵循特定的使用规则：

- 每次使用时都会枚举扩展，扩展实例不会存储在任何地方
- 或者，可以使用 [`ExtensionPointListener`](%gh-ic%/platform/extensions/src/com/intellij/openapi/extensions/ExtensionPointListener.kt) 来执行任何必要的数据结构更新（通过 `ExtensionPointName.addExtensionPointListener()` 注册）

符合这些条件的扩展点可以通过在其声明中添加 `dynamic="true"` 来标记为 _动态_：

```xml
<extensionPoints>
  <extensionPoint
          name="myDynamicExtensionPoint"
          beanClass="com.example.MyBeanClass"
          dynamic="true"/>
</extensionPoints>
```

所有非动态扩展点将通过 <control>Plugin DevKit | Plugin descriptor | Plugin.xml dynamic plugin verification</control> 检查进行高亮显示。
