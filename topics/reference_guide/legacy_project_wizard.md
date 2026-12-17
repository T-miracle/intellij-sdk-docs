<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 旧版项目向导 API

<link-summary>实现自定义项目创建向导。</link-summary>

> 针对 2024.2 及更高版本的插件应实现 [](new_project_wizard.md)。

## 实现新的模块类型 {id="implementing-a-new-module-type"}

针对特定工具和技术的额外支持通常通过实现某种特定的模块类型并将其附加到项目中来完成。
新的模块类型应从类 [`ModuleType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/module/ModuleType.java) 派生。

## 自定义项目向导 {id="custom-project-wizard"}

配置自定义项目向导的主要工具可在包 [`lang-api.ide.util.projectWizard`](%gh-ic%/platform/lang-api/src/com/intellij/ide/util/projectWizard) 中找到。
这些类和接口具有以下用途：

- 修改配置向导视图
- 为向导添加新步骤
- 为项目创建提供额外设置
- 处理项目创建期间的活动
- 初始环境配置

### 模块类型 {id="module-type"}

为了创建新的模块类型，需实现 [`ModuleType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/module/ModuleType.java)，其参数为 [`ModuleBuilder`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilder.java)，并注册到 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.moduleType"/></include> 中的 [<path>plugin.xml</path>](plugin_configuration_file.md) 文件中。

### 实现模块构建器 {id="implementing-module-builder"}

为了设置新的模块环境，[`ModuleBuilder`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilder.java) 应被扩展，并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.moduleBuilder"/></include> 中注册。

必须实现的功能包括：
- `void setupRootModel(ModifiableRootModel)`- 为新模块设置根模型
- `ModuleType getModuleType()`- 返回模块类型

请参阅 [`JavaModuleBuilder`](%gh-ic%/java/openapi/src/com/intellij/ide/util/projectWizard/JavaModuleBuilder.java) 以更好地理解如何实现模块构建器。

> 如果模块类型基于 Java 模块且旨在支持 Java，仅扩展 [`JavaModuleBuilder`](%gh-ic%/java/openapi/src/com/intellij/ide/util/projectWizard/JavaModuleBuilder.java) 即可。
> 无需注册任何扩展点。
> 参阅 [`GroovyAwareModuleBuilder`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/config/GroovyAwareModuleBuilder.java) 以了解如何扩展 [`JavaModuleBuilder`](%gh-ic%/java/openapi/src/com/intellij/ide/util/projectWizard/JavaModuleBuilder.java)。

> 自 2022.1 版本起，基于 IntelliJ 的 IDE 使用更新的项目向导，且一些模块构建器基类在启用新向导时从 `isAvailable()` 返回 `false`。
> 如果模块构建器在 2022.1 中不可见，请确保 `ModuleBuilder.isAvailable()` 返回 `true`。
>
{style="note"}

### 实现模块构建器监听器 {id="implementing-module-builder-listener"}

模块构建监听器会响应新模块的创建，该创建过程可以是项目创建过程的一部分，也可以是在已有项目中添加新模块。
为了在模块创建后立即执行特定行为，模块构建器必须实现 [`ModuleBuilderListener.moduleCreated(Module)`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleBuilderListener.java)。

在模块创建后立即执行的任务示例可能包括配置模块根目录、查找并设置 SDK、根据需要添加特定的面（facet）等。

### 添加新向导步骤 {id="adding-new-wizard-steps"}

可通过重写 [`AbstractModuleBuilder.createWizardSteps(WizardContext, ModulesProvider)`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/AbstractModuleBuilder.java) 来为模块向导添加新步骤。

如果该方法返回非空的 [`ModuleWizardStep`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/ModuleWizardStep.java) 对象数组，新步骤将在创建新模块时按索引顺序显示。

`ModuleWizardStep` 有两个方法需要被重写：
- `JComponent getComponent()` - 定义步骤的 UI
- `void updateDataModel()` - 将 UI 中的数据提交到 `ModuleBuilder` 和 `WizardContext`

## 模块配置（Facet） {id="facet"}

IntelliJ 平台中的 Facets 是存储多种模块特定设置的方式，例如使某种语言支持或框架在特定模块中可用。
从最终用户角度更好地理解 Facets，请参阅 [](facet.md) 文档部分。

## 实现项目结构探测器 {id="implementing-project-structure-detector"}

为了在从现有源导入项目时支持创建自定义模块，需扩展 [`ProjectStructureDetector`](%gh-ic%/java/idea-ui/src/com/intellij/ide/util/projectWizard/importSources/ProjectStructureDetector.java)。
为了检测模块支持的文件，需实现 `ProjectStructureDetector.detectRoots()`。

检测文件还不够——如果合适，还需通过实现 `setupProjectStructure()` 创建项目模块。
以下是一个示例，当项目结构中不存在其他模块时创建一个模块。

```java
@Override
public void setupProjectStructure(
    @NotNull Collection<DetectedProjectRoot> roots,
    @NotNull ProjectDescriptor projectDescriptor,
    @NotNull ProjectFromSourcesBuilder builder) {

  List<ModuleDescriptor> modules = projectDescriptor.getModules();
  if (modules.isEmpty()) {
    modules = new ArrayList<>();
    for (DetectedProjectRoot root : roots) {
      modules.add(new ModuleDescriptor(root.getDirectory(),
          MyModuleType.getInstance(), ContainerUtil.emptyList()));
    }
    projectDescriptor.setModules(modules);
  }
}
```
