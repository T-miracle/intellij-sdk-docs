<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 新项目向导 API
<primary-label ref="2024.2"/>

<link-summary>实现自定义项目和模块创建向导。</link-summary>

> 本节描述新项目向导 API，该 API 也用于在项目内创建模块。
> 该页面为简洁起见使用“项目向导”这一术语。

[新项目](https://www.jetbrains.com/help/idea/new-project-wizard.html) 向导项可以分为两大类：
- [](#language-project-generators)
- [](#framework-project-generators)

> 本页描述的 [语言](#language-project-generators) 和 [框架](#framework-project-generators) 项目生成器仅在支持 Java 的 IDE 中可用。
> 请参阅 [](#how-to-implement-a-project-wizard-for-non-java-ides) 中的 FAQ 部分。
>
{style="warning"}

## 语言项目生成器 {id="language-project-generators"}

语言项目生成器允许创建通用项目，而无需特定框架（用户可稍后自行添加框架）。
示例：
- 一个 Kotlin 项目
- 一个 Python 项目

这些项目在 <control>New Project</control> 对话框的左侧侧边栏顶部显示。

语言项目生成器实现
[`LanguageGeneratorNewProjectWizard`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/language/LanguageGeneratorNewProjectWizard.kt)
并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.newProjectWizard.languageGenerator"/></include> 中。

生成器实现必须提供：
- `name` 和 `icon` 用于 UI 的组件
- `ordinal` 用于在生成器列表中对生成器进行排序
- `isEnabled(WizardContext)` 用于根据当前上下文控制菜单项的显示
- `createStep(NewProjectWizardStep)` 创建用户在项目创建过程中经过的步骤树。
   注意提供的父步骤，它暴露了向导上下文、数据持有者以及其他共享属性。
   详情请参阅 [](#wizard-steps)。

**示例：**
- [`KotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/idea/src/org/jetbrains/kotlin/tools/projectWizard/KotlinNewProjectWizard.kt) 生成 Kotlin 项目
- [`PythonNewProjectWizard`](%gh-ic%/python/pluginJava/src/com/intellij/python/community/plugin/java/PythonNewProjectWizard.kt) 生成 Python 项目

## 框架项目生成器 {id="framework-project-generators"}

框架项目向导允许创建与特定技术相关的项目，例如：
- 一个 Spring Boot 项目
- 一个从 Maven Archetype 生成的项目
- 一个 React 项目

这些项目在 <control>New Project</control> 对话框左侧侧边栏的“语言生成器”项下显示。

框架项目向导实现
[`GeneratorNewProjectWizard`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/GeneratorNewProjectWizard.kt)
并注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.newProjectWizard.generator"/></include> 中。

该接口暴露：
- 唯一的 `id`
- `name` 和 `icon` 用于 UI 的组件
- `ordinal` 用于在生成器列表中对生成器进行排序
- `isEnabled()` 用于根据当前 IDE 上下文控制菜单项的显示
- `createStep(WizardContext)` 创建用户在项目创建过程中经过的步骤树。
   详情请参阅 [](#wizard-steps)。

**示例：** [`MavenArchetypeNewProjectWizard`](%gh-ic%/plugins/maven/src/main/java/org/jetbrains/idea/maven/wizards/archetype/MavenArchetypeNewProjectWizard.kt) 从选定的模板创建 Maven 项目

## 向导步骤 {id="wizard-steps"}

每个项目向导由一个或多个步骤组成，用户在创建项目过程中依次完成这些步骤。
每个步骤包含用于创建项目的必要数据的 UI 元素。
所有步骤都在项目向导对话框的单个屏幕上显示，该对话框显示 <control>Create</control> 按钮以创建项目。

> 使用旧 API（`ModuleBuilder`）实现的向导可以创建多个垂直步骤，用户可通过向导对话框中的 <control>Next</control> 和 <control>Previous</control> 按钮进行导航。
> 这导致许多屏幕半空，为改善用户体验，新向导将所有步骤显示在单个屏幕上。

项目向导步骤实现
[`NewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardStep.kt).
最重要的方法是：
- `setupUI()`— 定义步骤的 UI 组件。
  步骤 UI 通过 [](kotlin_ui_dsl.md) 构建
- `setupProject()` — 将 UI 中提供的参数应用到生成的项目中

请参阅 [`intellij-community`](%gh-ic%/README.md) 仓库中的示例实现。

步骤构建树结构（详情请参阅本节其余内容），因为某些步骤的显示取决于之前选择的选项。
`setupUI()` 和 `setupProject()` 构建树结构的步骤按从根到叶的顺序应用。
注意，对于隐藏的步骤，`setupProject()` 将不会被调用。

为了方便，平台提供了
[`AbstractNewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/AbstractNewProjectWizardStep.kt),
这是一个基础步骤类，接受一个父步骤并将其常见的属性访问器委托给父步骤。
它允许所有后代步骤共享 [根步骤的](#root-step) 的属性。

### 链式步骤 {id="chaining-steps"}

如前所述，所有步骤都在单个屏幕上显示。
将多个步骤合并为一个屏幕步骤以实现链式显示，是通过
[`NewProjectWizardChainStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardChainStep.kt).
其伴生对象暴露了一个辅助方法 `NewProjectWizardChainStep.nextStep()`，允许以流畅的形式链式调用步骤，例如：

```kotlin
override fun createStep(context: WizardContext): NewProjectWizardStep {
  return RootNewProjectWizardStep(context)
    .nextStep(::FirstProjectWizardStep)
    .nextStep(::SecondProjectWizardStep)
    .nextStep(::ThirdProjectWizardStep)
}
```

以上所有步骤都将被创建在单个 `NewProjectWizardChainStep` 内部，并显示在单个对话页中（除了根步骤，其存在是为了持有共享数据）：

```plantuml
@startsalt
scale 1.2
title New Project
{+
  [] First Step Input 1
  First Step Input 2 | "value  "
  ..
  Second Step Input  | ^Selection^
  ..
  [] Third Step Input
  --
  [Cancel]|[Create]
}
@endsalt

```

### 根步骤 {id="root-step"}

根项目向导步骤会初始化一个数据持有者及其他在所有子步骤中共享的属性。

在 [语言项目生成器](#language-project-generators) 的情况下，`LanguageGeneratorNewProjectWizard.createStep(NewProjectWizardStep)` 会接收一个父步骤，因此无需初始化这些值并创建根步骤。

在 [框架项目生成器](#framework-project-generators) 的情况下，根步骤可以使用 [`RootNewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/RootNewProjectWizardStep.kt) 创建，该方法会初始化共享属性。

### 共享步骤 {id="common-steps"}

几乎每个项目都需要提供项目名称以及其应创建的位置。
此外，项目通常会共享在 Git 仓库中。
IntelliJ 平台提供：
- [`NewProjectWizardBaseStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardBaseStep.kt),
处理项目 <control>Name</control> 和 <control>Location</control> 字段
- [`GitNewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/GitNewProjectWizardStep.kt)，负责在用户启用时处理 Git 仓库初始化

注意 [语言项目生成器](#language-project-generators) 已经内置了这些步骤，无需在向导实现中重复创建。

### 资产步骤 {id="asset-steps"}

> 注意 `AssetsNewProjectWizardStep` **需要** Java 插件上的 [依赖](plugin_dependencies.md)。
> 此外，它被标记为实验性 API。
>
{style=warning}

通常需要在创建项目时填充初始资产，例如：
- 目录结构，例如在 Gradle Java 项目中为 <path>src/main/java</path>、<path>src/main/resources</path>、<path>src/test/java</path>、<path>src/test/resources</path>
- 一个特定构建工具的 <path>.gitignore</path> 文件，用于忽略构建和其他目录和文件
- 示例代码

这可以通过创建一个扩展 [`AssetsNewProjectWizardStep`](%gh-ic%/java/idea-ui/src/com/intellij/ide/projectWizard/generators/AssetsNewProjectWizardStep.kt) 的步骤来实现。
它允许添加目录、静态资源、从 [Freemarker 模板](https://freemarker.apache.org/docs/dgui_quickstart_template.html) 生成的资源，并为其设置正确的文件权限。

请参阅 [`intellij-community`](%gh-ic%/README.md) 仓库中的示例实现。

### 分支向导流程的步骤 {id="steps-forking-the-wizard-flow"}

有时，向导需要根据用户的选中项显示不同的选项。
例如，根据所选的构建工具，会显示特定于该构建工具的字段。

这种行为可以通过
[`AbstractNewProjectWizardMultiStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/AbstractNewProjectWizardMultiStep.kt).

`AbstractNewProjectWizardMultiStep` 内部处理向导流程的步骤分支。
它负责：
- 配置切换器
- 配置所选步骤的 UI
- 将所选步骤的选项应用到创建的项目中

提供了带有 [扩展点](plugin_extension_points.md) 实现的分支步骤
[`NewProjectWizardMultiStepFactory`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardMultiStepFactory.kt).
除了父步骤外，`AbstractNewProjectWizardMultiStep` 的构造函数接收实现 `NewProjectWizardMultiStepFactory` 的扩展点名称，并使用注册的 [扩展](plugin_extensions.md) 来创建步骤。

> 插件必须实现一个自定义扩展点，这可能允许为其他插件支持的新的分叉步骤（例如，构建工具）添加功能。

[](#adding-support-for-custom-build-systems-in-language-project-wizards) 部分列出了 `AbstractNewProjectWizardMultiStep` 的示例实现。

#### 在语言项目向导中添加对自定义构建系统的支持 {id="adding-support-for-custom-build-systems-in-language-project-wizards"}

一些语言项目生成器包含 <control>Build system</control> 字段，用于选择项目所使用的构建系统。
这是通过实现上述描述的 `AbstractNewProjectWizardMultiStep` 来完成的。
示例实现如下：
- [`JavaNewProjectWizard.Step`](%gh-ic%/java/idea-ui/src/com/intellij/ide/projectWizard/generators/JavaNewProjectWizard.kt)——用于 Java 语言
- [`KotlinNewProjectWizard.Step`](%gh-ic%/plugins/kotlin/project-wizard/idea/src/org/jetbrains/kotlin/tools/projectWizard/KotlinNewProjectWizard.kt)——用于 Kotlin 语言
- [`GroovyNewProjectWizard.Step`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/config/wizard/GroovyNewProjectWizard.kt)——用于 Groovy 语言

可以通过实现特定于这些语言的扩展来添加对自定义构建系统的支持。
下表列出了受支持的语言及其对应的接口和扩展点：

| 语言 | 接口和扩展点                                                                                                                                                                                                                                                                                  | 示例                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Java     | [`BuildSystemJavaNewProjectWizard`](%gh-ic%/java/idea-ui/src/com/intellij/ide/projectWizard/generators/BuildSystemJavaNewProjectWizard.kt)<br/><include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.newProjectWizard.java.buildSystem"/></include>                            | [`IntelliJJavaNewProjectWizard`](%gh-ic%/java/idea-ui/src/com/intellij/ide/projectWizard/generators/IntelliJJavaNewProjectWizard.kt)<br/>[`MavenJavaNewProjectWizard`](%gh-ic%/plugins/maven/src/main/java/org/jetbrains/idea/maven/wizards/MavenJavaNewProjectWizard.kt)<br/>[`GradleJavaNewProjectWizard`](%gh-ic%/plugins/gradle/java/src/service/project/wizard/GradleJavaNewProjectWizard.kt)                                                                                                      |
| Kotlin   | [`BuildSystemKotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/idea/src/org/jetbrains/kotlin/tools/projectWizard/BuildSystemKotlinNewProjectWizard.kt)<br/><include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.newProjectWizard.kotlin.buildSystem"/></include> | [`IntelliJKotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/idea/src/org/jetbrains/kotlin/tools/projectWizard/IntelliJKotlinNewProjectWizard.kt)<br/>[`MavenKotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/maven/src/org/jetbrains/kotlin/tools/projectWizard/maven/MavenKotlinNewProjectWizard.kt)<br/>[`GradleKotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/gradle/src/org/jetbrains/kotlin/tools/projectWizard/gradle/GradleKotlinNewProjectWizard.kt) |
| Groovy   | [`BuildSystemGroovyNewProjectWizard`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/config/wizard/BuildSystemGroovyNewProjectWizard.kt)<br/><include from="snippets.topic" element-id="epLink"><var name="ep" value="com.intellij.newProjectWizard.groovy.buildSystem"/></include>                   | [`IntelliJGroovyNewProjectWizard`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/config/wizard/IntelliJGroovyNewProjectWizard.kt)<br/>[`IntelliJGroovyNewProjectWizard`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/config/wizard/IntelliJGroovyNewProjectWizard.kt)<br/>[`GradleGroovyNewProjectWizard`](%gh-ic%/plugins/gradle/java/groovy/src/service/project/wizard/GradleGroovyNewProjectWizard.kt)                                                                  |

### 步骤间的数据共享 {id="sharing-data-between-steps"}

具有多个步骤的项目向导可能需要在步骤之间共享数据。
推荐的方法包括以下实现步骤：

<procedure>

1. 创建一个暴露步骤共享属性的接口，例如，`ExampleData`：
   ```kotlin
   interface ExampleData {
     val value: String
   }
   ```

2. 添加一个伴生对象，包含数据键和一个辅助 `NewProjectWizardStep.exampleData` 扩展属性。

   ```kotlin
   interface ExampleData {
     // ...
     companion object {
       val KEY: Key<ExampleData> = Key.create(ExampleData::class.java.name)
       @JvmStatic
       val NewProjectWizardStep.exampleData: ExampleData?
        get() = data.getUserData(KEY)
     }
   }
   ```

3. 使步骤实现创建的接口，并实现数据属性和一个图属性（详情参阅 [](#property-graph)）：

   ```kotlin
   class ExampleStep(parent: NewProjectWizardStep) :
     AbstractNewProjectWizardStep(parent), ExampleData {
     private val valueProperty = propertyGraph.property(false)
     override var value: String by valueProperty
     // ...
   }
   ```
   图属性用于将值与 UI 组件绑定。
   如果其他步骤可能依赖它，请考虑通过数据接口暴露它。

4. 在步骤实例初始化期间，将数据存储在所有步骤共享的数据持有器中：
   ```kotlin
   class ExampleStep(parent: NewProjectWizardStep) :
     AbstractNewProjectWizardStep(parent), ExampleData {
     // ...
     init {
       data.putUserData(ExampleData.KEY, this)
     }
   }
   ```

</procedure>

其他步骤中可以按以下方式访问共享数据：

```kotlin
class AnotherStep(parent: NewProjectWizardStep) :
   AbstractNewProjectWizardStep(parent) {

   override fun setupProject(project: Project) {
     // exampleData is available via this
     if (exampleData?.value == true) {
       doSomething()
     }
     // ...
   }
   // ...
}
```

### 属性图 {id="property-graph"}

[`PropertyGraph`](%gh-ic%/platform/observable/src/com/intellij/openapi/observable/properties/PropertyGraph.kt) 创建了一个可观察的依赖图，能够自动在相关属性之间传播变更。
它在 [根步骤](#root-step) 中创建，并通过 [`AbstractNewProjectWizardStep.propertyGraph`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/AbstractNewProjectWizardStep.kt) 在所有后代步骤间共享。

`PropertyGraph` 广泛用于向导步骤中，以创建响应式 UI，使其根据用户的操作动态更新。
它支持：
- 根据其他选择条件显示字段
- 对用户输入进行动态验证
- 当主属性变更时，自动更新相关属性
- 以及更多功能

考虑 [`NewProjectWizardBaseStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardBaseStep.kt)。
它为项目名称和路径实现了两个图属性：

```kotlin
override val nameProperty: GraphProperty<String> =
  propertyGraph.lazyProperty(::suggestName)
override val pathProperty: GraphProperty<String> =
  propertyGraph.lazyProperty { suggestLocation().toCanonicalPath() }
```

这两个属性均基于当前上下文以懒加载方式初始化，默认值来自上下文。

数据属性会委托给图属性：

```kotlin
override var name: String by nameProperty
override var path: String by pathProperty
```

任何对数据属性或图属性的读取或更新操作都会同步更新其对应属性。


属性之间的依赖关系在步骤实例初始化期间定义：

```kotlin
init {
  nameProperty.dependsOn(pathProperty, ::suggestUniqueName)
}
```

这意味着每当 `pathProperty` 发生变化时，`nameProperty` 将使用提供的 `suggestUniqueName()` 函数进行更新。

属性也与 UI 绑定，从而支持双向同步到 UI：

```kotlin
textField()
  .bindText(nameProperty.trim())
...
textFieldWithBrowseButton(fileChooserDescriptor, context.project)
   .bindText(pathProperty.toUiPathProperty())
```

此外，还从路径和名称图属性创建了另一个图属性：

```kotlin
val locationProperty = pathProperty.joinCanonicalPath(nameProperty)
```

`locationProperty` 将在 `pathProperty` 或 `nameProperty` 更新时被更新，并包含由路径和名称组合而成的路径。
属性的值与位于位置行下方的注释组件绑定：

```kotlin
textFieldWithBrowseButton(fileChooserDescriptor, context.project)
  // ...
  .locationComment(context, locationProperty)
```

`PropertyGraph` 具有多种可能性，详细描述起来十分困难。
建议尝试现有的项目向导和 [探索其实现](explore_api.md)。

#### 保存默认设置 {id="persisting-default-settings"}

便于用户记住常用设置，因此无需再次填写。
考虑在创建项目时，将“初始化 Git 仓库”选项框作为默认设置。
当用户首次选择该选项后，若之后再创建新项目，该选项框将自动被选中。

此行为可通过使用来自
[`BindUtil`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/observable/util/BindUtil.kt),
例如：

```kotlin
private val gitProperty = propertyGraph.property(false)
    .bindBooleanStorage(GIT_PROPERTY_NAME)
```

内部实现中，属性通过 [PropertiesComponent](persisting_state_of_components.md#using-propertiescomponent-for-simple-non-roamable-persistence) 在 `GIT_PROPERTY_NAME` 键下以应用级别进行存储。

### Kotlin 项目向导步骤结构示例 {id="example-project-wizard-steps-structure"}

以下图表展示了由 Kotlin 语言项目向导实现的步骤流程
[`KotlinNewProjectWizard`](%gh-ic%/plugins/kotlin/project-wizard/idea/src/org/jetbrains/kotlin/tools/projectWizard/KotlinNewProjectWizard.kt).

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

card "NewProjectWizardChainStep" {
  rectangle "RootNewProjectWizardStep" as RootStep
  rectangle "NewProjectWizardBaseStep" as BaseStep
  rectangle "GitNewProjectWizardStep" as GitStep
  rectangle "NewProjectWizardLanguageStep" as LanguageStep

  rectangle "KotlinNewProjectWizard.Step" as KotlinStep
  rectangle "MavenKotlinNewProjectWizard" as KotlinMavenWizard
  rectangle "MavenKotlinNewProjectWizard.Step" as KotlinMavenStep
  rectangle "MavenKotlinNewProjectWizard.AssetsStep" as KotlinMavenAssetsStep
  rectangle "GradleKotlinNewProjectWizard" as KotlinGradleWizard
  rectangle "GradleKotlinNewProjectWizard.Step" as KotlinGradleStep
  rectangle "GradleKotlinNewProjectWizard.AssetsStep" as KotlinGradleAssetsStep

  RootStep -down-> BaseStep
  BaseStep -down-> GitStep
  GitStep -down-> LanguageStep
  LanguageStep -down-> KotlinStep

  KotlinStep -down-> KotlinMavenWizard : "select Maven"
  KotlinMavenWizard -down-> KotlinMavenStep : "creates"
  KotlinMavenStep -down-> KotlinMavenAssetsStep

  KotlinStep -down-> KotlinGradleWizard : "select Gradle"
  KotlinGradleWizard -down-> KotlinGradleStep : "creates"
  KotlinGradleStep -down-> KotlinGradleAssetsStep
}

@enduml
```

以下步骤始终存在于 [语言项目生成器](#language-project-generators) 中，并由平台在后台创建：
- `RootNewProjectWizardStep` — 初始化共享属性，如数据容器和属性图
- `NewProjectWizardBaseStep` — 显示项目名称和位置选项
- `GitNewProjectWizardStep` — 允许为新项目创建 Git 仓库
- `NewProjectWizardLanguageStep` — 一个不可见的步骤，用于保存所选语言的信息（此步骤已弃用，仅用于技术原因；插件不应使用该步骤）

所有步骤均被包含在 `NewProjectWizardChainStep` 中，使其在单个屏幕上显示。

`KotlinNewProjectWizard.Step` 是一个 [多步骤](#steps-forking-the-wizard-flow)，根据用户在 <control>Build system</control> 切换器中的选择，将向导流程分为两条路径：
1. Maven 特定路径，如果用户选择了 <control>Maven</control>
2. 针对 Gradle 的特定情况，如果用户选择了 <control>Gradle</control>

它通过使用已注册的步骤工厂扩展（`MavenKotlinNewProjectWizard` 和 `GradleKotlinNewProjectWizard`）来创建实际的步骤。

根据选择情况，平台会执行已启用步骤的 `setupUI()` 和 `setupProject()` 方法。

## FAQ

### 如何判断当前上下文是项目创建还是模块创建？ {id="how-to-determine-whether-the-current-context-is-a-project-or-a-module-creation"}

使用 [`WizardContext.isCreatingNewProject()`](%gh-ic%/platform/lang-core/src/com/intellij/ide/util/projectWizard/WizardContext.java)。
魔法引导上下文可通过 [`NewProjectWizardStep.context`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/NewProjectWizardStep.kt) 在每个步骤中获取。

### 如何为项目引导添加提示？ {id="how-to-add-a-project-wizard-hint"}

有时，项目引导需要对引导目的进行说明，或提供到替代项的链接。
要添加简单注释，使用 [`CommentNewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/comment/CommentNewProjectWizardStep.kt)，例如 [`EmptyProjectGeneratorNewProjectWizard.CommentStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/language/EmptyProjectGeneratorNewProjectWizard.kt)

要额外渲染指向另一个引导的可点击链接，使用 [`LinkNewProjectWizardStep`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/wizard/comment/LinkNewProjectWizardStep.kt)，例如 [`MavenArchetypeNewProjectWizard.CommentStep`](%gh-ic%/plugins/maven/src/main/java/org/jetbrains/idea/maven/wizards/archetype/MavenArchetypeNewProjectWizard.kt)。

### 如何为非 Java IDE 实现项目引导？ {id="how-to-implement-a-project-wizard-for-non-java-ides"}

为非 Java IDE（例如 [PyCharm](https://www.jetbrains.com/pycharm/)）创建项目引导，需实现
[`DirectoryProjectGenerator`](%gh-ic%/platform/platform-impl/src/com/intellij/platform/DirectoryProjectGenerator.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.directoryProjectGenerator"/></include> 中注册它。

<include from="snippets.topic" element-id="missingContent"/>
