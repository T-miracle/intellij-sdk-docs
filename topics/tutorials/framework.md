<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 框架

<link-summary>实现自定义框架类型的教程。</link-summary>

本教程将展示如何为项目支持一个自定义框架类型，并将该框架类型作为 UI 组件嵌入到 [项目向导](new_project_wizard.md) 中。
本教程中的示例严重依赖于 [framework_basics](%gh-sdk-samples-master%/framework_basics) 代码示例。

> 注意，该功能需要在 [](idea.md#java-plugin) 上配置一个 [依赖](plugin_dependencies.md)。
>
{style="warning"}

## 创建新框架 {id="creating-a-new-framework"}

为了使自定义框架对项目可用且可配置，需要扩展 [`FrameworkTypeEx`](%gh-ic%/java/idea-ui/src/com/intellij/framework/FrameworkTypeEx.java)，在此示例中扩展为 [`DemoFramework`](%gh-sdk-samples-master%/framework_basics/src/main/java/org/intellij/sdk/framework/DemoFramework.java)。

```java
final class DemoFramework extends FrameworkTypeEx {
}
```

## 注册框架 {id="registering-framework"}

新创建的框架类应注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.framework.type"/></include> 中的 [`plugin.xml`](%gh-sdk-samples-master%/framework_basics/src/main/resources/META-INF/plugin.xml) 配置文件里：

```xml
<extensions defaultExtensionNs="com.intellij">
  <framework.type
      implementation="org.intellij.sdk.framework.DemoFramework"/>
</extensions>
```

## 设置必需属性 {id="setting-up-mandatory-attributes"}

框架组件应具有一个通过字符串字面量传递给构造函数的唯一名称。
最好是该类的全限定名（FQN）：

```java
final class DemoFramework extends FrameworkTypeEx {

  public static final String FRAMEWORK_ID =
      "org.intellij.sdk.framework.DemoFramework";

  DemoFramework() {
    super(FRAMEWORK_ID);
  }
}
```

*可显示名称* 和 *图标* 定义了与框架相关的视觉组件的外观：

```java
final class DemoFramework extends FrameworkTypeEx {
  @NotNull
  @Override
  public String getPresentableName() {
    return "SDK Demo Framework";
  }

  @NotNull
  @Override
  public Icon getIcon() {
    return SdkIcons.Sdk_default_icon;
  }
}
```

## 创建提供者以启用框架支持 {id="creating-provider-for-enabling-framework-support"}

为了在执行创建项目步骤时使框架设置可用，
必须实现 `DemoFramework.createProvider()` 方法以返回类型为 [`FrameworkSupportInModuleConfigurable`](%gh-ic%/java/idea-ui/src/com/intellij/framework/addSupport/FrameworkSupportInModuleConfigurable.java) 的对象，该对象将框架添加到模块中。
在本示例中，框架被添加到任意 [`ModuleType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/module/ModuleType.java) 中而无需检查，这通常不是标准做法。

```java
@NotNull
@Override
public FrameworkSupportInModuleProvider createProvider() {
  return new FrameworkSupportInModuleProvider() {
    @NotNull
    @Override
    public FrameworkTypeEx getFrameworkType() {
      return DemoFramework.this;
    }

    @NotNull
    @Override
    public FrameworkSupportInModuleConfigurable createConfigurable(
        @NotNull FrameworkSupportModel model) {
      return new FrameworkSupportInModuleConfigurable() {

        @Override
        public JComponent createComponent() {
          return new JCheckBox("SDK Extra Option");
        }

        @Override
        public void addSupport(@NotNull Module module,
                               @NotNull ModifiableRootModel model,
                               @NotNull ModifiableModelsProvider provider) {
          // This is the place to set up a library, generate a specific file,
          // and actually add framework support to a module.
        }
      };
    }

    @Override
    public boolean isEnabledForModuleType(@NotNull ModuleType type) {
      return true;
    }
  };
}
```

## 编译并运行插件 {id="compile-and-run-the-plugin"}

请参阅 [代码示例](code_samples.md) 了解如何设置和运行插件。

在项目向导中应提供一个额外选项用于配置新创建的 Demo 自定义框架：

![自定义框架支持](custom_framework.png)
