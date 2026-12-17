<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 向项目向导中添加新步骤

<link-summary>如何为自定义项目向导添加新步骤的教程。</link-summary>

本教程演示如何为项目向导添加一个额外步骤，以提供额外的项目配置设置。

## 前置要求 {id="pre-requirements"}

创建一个空的插件项目。
请参阅 [](creating_plugin_project.md) 部分以获取详细信息。

## 注册模块构建器 {id="register-module-builder"}

项目配置设置依赖于项目的模块类型。
在 <path>[plugin.xml](plugin_configuration_file.md)</path> 配置文件中注册新的 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.moduleBuilder"/></include>。

```xml
<extensions defaultExtensionNs="com.intellij">
  <moduleBuilder
      builderClass="org.intellij.sdk.project.wizard.DemoModuleWizardStep"
      id="DEMO_STEP"
      order="first"/>
</extensions>
```

## 创建一个自定义模块构建器 {id="create-a-custom-module-builder"}

扩展 [`ModuleBuilder`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilder.java) 以提供自定义配置。

```java
public class DemoModuleWizardStep extends ModuleBuilder {
  public void setupRootModel(ModifiableRootModel modifiableRootModel)
      throws ConfigurationException {

  }
}
```

## 定义模块类型 {id="define-module-type"}

为额外的向导步骤指定一个模块类型。
在本例中，选择一个 `EMPTY` 模块类型。

```java
public class DemoModuleWizardStep extends ModuleBuilder {
  public void setupRootModel(ModifiableRootModel modifiableRootModel)
      throws ConfigurationException {

  }

  public ModuleType getModuleType() {
    return ModuleType.EMPTY; //or it could be any other module type
  }
}
```

## 设计并实现向导步骤 {id="design-and-implement-wizard-steps"}

提供一个自定义 UI 组件的实现，以添加到向导中。
在此情况下，将其保留为标签。

```java
public class DemoModuleWizardStep extends ModuleBuilder {
  public void setupRootModel(ModifiableRootModel modifiableRootModel)
      throws ConfigurationException {

  }

  public ModuleType getModuleType() {
    return ModuleType.EMPTY;
  }

  @Override
  public ModuleWizardStep[] createWizardSteps(
      @NotNull WizardContext wizardContext,
      @NotNull ModulesProvider modulesProvider) {
    return new ModuleWizardStep[]{new ModuleWizardStep() {
      @Override
      public JComponent getComponent() {
        return new JLabel("Put your content here");
      }

      @Override
      public void updateDataModel() {

      }
    }};
  }
}
```

## 检查 UI 外观 {id="checking-ui-appearance"}

编译并运行插件后，使用 IntelliJ IDEA 的源码编译实例创建一个新项目。

![新项目](empty_project.png)

选择一个*空模块*类型，点击下一步，进入刚刚添加的额外步骤。

![额外步骤](extra_step.png)

根据需求修改和调整 UI 组件。
