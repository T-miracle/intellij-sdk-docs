<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# ModCommand
<primary-label ref="2024.1"/>

<web-summary>
使用 ModCommand API 在 IntelliJ 平台插件中实现意图和快速修复，该 API 在后台计算变更，并以声明性命令的形式返回，供 IDE 预览和执行。
</web-summary>

<link-summary>实现通过声明式命令而非直接修改代码来返回意图和快速修复。</link-summary>

<tldr>

**引用**：[](code_intentions.md)，[](code_inspections.md)，[](code_intentions_preview.md)

</tldr>

A [`ModCommand`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommand.java)
是对项目或工作区状态变更的声明式描述，例如更新文件、移动光标或显示弹出窗口。
使用 ModCommandAPI 实现的意图或快速修复不会直接修改代码。
相反，它在后台读操作中计算一个 `ModCommand` 并返回该结果，由 IntelliJ 平台执行该命令。

与经典 [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java)
和 [`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java)API 相比，这对插件具有以下优势：

* 该操作在计算变更时不会阻塞 UI 线程。
* IntelliJ 平台从命令中构建 [意图预览](code_intentions_preview.md)，因此该操作无需单独的预览实现。
* 同一个操作可以作为意图操作、快速修复，以及批量模式下的操作，例如用户对文件中所有问题应用修复时。
* 所有命令都是记录类型，因此 IntelliJ 平台可以序列化它们，例如发送到另一个进程。

命令集合被限制在 `ModCommand` 密封层级结构中，该结构列于 [](#available-commands)。
需要其他额外功能的操作（如自定义对话框或复杂的跨文件重构）无法使用 ModCommandAPI 实现。

> `ModCommand` 与 [`CommandProcessor`](%gh-ic%/platform/core-api/src/com/intellij/openapi/command/CommandProcessor.java) 的 [命令](documents.md)（用于撤销组的修改）无关。
>
{style="note"}

## 关键类 {id="key-classes"}

ModCommandAPI 将变更计算与执行分离。
以下图表展示了关键类之间的关系：

```plantuml
@startuml
skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

interface ModCommandAction
abstract class PsiBasedModCommandAction<E>
abstract class PsiUpdateModCommandAction<E>
class ActionContext
interface ModCommand
interface ModCommandExecutor

ModCommandAction <|.. PsiBasedModCommandAction
PsiBasedModCommandAction <|-- PsiUpdateModCommandAction
ModCommandAction ..> ActionContext : uses
ModCommandAction ..> ModCommand : produces
ModCommandExecutor ..> ModCommand : executes
@enduml
```

[`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java)
是一个产生 [`ModCommand`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommand.java) 的操作。
它替代了 [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java)，并作为意图操作注册或用作快速修复。
名称中的 _action_ 指的是 `IntentionAction`，而不是 [`AnAction`](action_system.md)。
基类
[`PsiBasedModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiBasedModCommandAction.java)
和 [`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java)
实现它，并在 [](#implementing-an-action) 中有描述。

[`ActionContext`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ActionContext.java)
描述操作被调用的位置：项目、文件、光标位置、选择项，以及可选地，操作所作用的 PSI 元素。

`ModCommand` 是生成的命令。
[命令](#available-commands) 可以组合成一个复合命令，依次执行这些命令。

[`ModCommandExecutor`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandExecutor.java)
是执行命令的应用服务：在编辑器中交互式执行，批量模式下无用户交互，或在文件复制时用于构建预览。

当用户调用操作时，IntelliJ 平台：

1. 调用 `ModCommandAction.getPresentation()` 以检查操作在当前上下文中的可用性，并获取其名称、图标和优先级。
2. 在后台读操作中调用 `ModCommandAction.perform()` 来计算命令。
3. 在 UI 线程上使用 `ModCommandExecutor` 执行该命令。

为了显示 [预览](#preview)，IntelliJ 平台也会调用 `perform()` 并将命令应用到文件的副本上。

## 实现一个操作 {id="implementing-an-action"}

仅当操作需要完全控制目标查找时，才直接实现 [`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java)。
在大多数情况下，扩展以下基类之一，这些基类会查找操作所作用的 PSI 元素。

### 基于 PSI 的操作 {id="psi-based-actions"}

[`PsiBasedModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiBasedModCommandAction.java)
是针对特定类型 PSI 元素的操作的基类。
它有两个构造函数：

* 具有元素类的构造函数会使操作从光标位置开始，从叶元素向上查找该类的元素，并继续查找其父元素。
  用于意图操作。
* 具有元素绑定的构造函数将操作绑定到该元素上。
  用于为特定问题创建的快速修复。

以下方法用于自定义行为：

* `perform(ActionContext, E)` 返回找到元素的命令。
  此方法是必需的。
* `getPresentation(ActionContext, E)` 如果该操作对元素不可用，则返回 `null`。
  默认情况下，操作始终可用，并使用其家族名称作为文本显示。
* `isElementApplicable()` 在光标位置过滤操作所查找的元素。
  如果返回 `false`，操作将继续在父元素上进行查找。
  `stopSearchAt()` 在指定元素处停止此搜索。
* `isFileAllowed()` 检查操作是否在文件中被允许。
  默认情况下，操作仅在可被修改的文件中可用。

例如，[`GrCopyStringConcatenationContentIntention`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/intentions/other/GrCopyStringConcatenationContentIntention.java)
在光标位置查找 Groovy 字符串拼接，并返回一个将内容复制到剪贴板的命令。

### PSI 更新操作 {id="psi-update-actions"}

[`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java)
扩展 [`PsiBasedModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiBasedModCommandAction.java) 以支持修改包含该元素的文件以及可选地修改编辑器状态的操作。
代替 `perform()`，它需要 `invoke()`，该方法接收元素的可写副本以及一个 [`ModPsiUpdater`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModPsiUpdater.java)。
该操作会像修改原始元素一样修改副本，而 IntelliJ 平台会将记录的变更转换为命令，如 [](#psi-updates) 所述。

例如，[`GrCreateFieldForParameterIntention`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/intentions/declaration/GrCreateFieldForParameterIntention.java)
为 Groovy 类添加一个字段并开始将其重命名。

### 展示 {id="presentation"}

[`Presentation`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/Presentation.java)
定义该操作在意图列表和快速修复列表中的显示方式。
使用 `Presentation.of()` 创建它，并通过以下方法进行自定义：

* `withPriority()` 设置 [优先级](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/PriorityAction.java)，用于在其他操作中对本操作进行排序。
* `withIcon()` 设置显示在操作名称旁边的图标。
* `withHighlighting()` 在操作被选中时，在编辑器中高亮显示文本范围。
  [`PsiBasedModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiBasedModCommandAction.java) 自动高亮显示其作用的元素。
* `withFixAllOption()` 添加一个选项，用于将该操作应用于文件中所有类似问题。

若要更改现有操作的显示方式，例如在选择器中显示的操作名称，请调用 [`ModCommandAction.withPresentation()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java)。

### 预览 {id="preview"}

[`ModCommandAction.generatePreview()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java) 的默认实现会调用 `perform()`，并通过将生成的命令应用到文件的副本上构建 [预览](code_intentions_preview.md)。
因此，`perform()` 不应有任何副作用：它不得修改物理 PSI、文档或设置。

与 [`IntentionAction.generatePreview()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) 不同，`ModCommandAction.generatePreview()` 接收包含物理文件的上下文，而非副本。
仅在默认预览无法准确描述该操作时才需要覆盖它，并返回一个
[`IntentionPreviewInfo`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/preview/IntentionPreviewInfo.java).

### 具有多个目标的操作 {id="actions-with-multiple-targets"}

如果一个操作可应用于多个目标，它可以允许用户从中选择一个。
为此，返回一个使用 [`ModCommand.chooseAction()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommand.java) 创建的命令，该命令显示一个 [弹出窗口](#user-interaction)，每个目标对应一个操作。
这些操作仅在弹出菜单中使用，因此无需单独的类。
可以通过以下方法创建它们：

* `ModCommand.psiBasedStep()` 创建一个操作，该操作从给定元素计算命令，类似于 [`PsiBasedModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiBasedModCommandAction.java)。
* `ModCommand.psiUpdateStep()` 创建一个操作，该操作修改给定元素的可写副本，类似于 [`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java)。

两种方法都接收弹出菜单中显示的文本。
当操作在弹出菜单中被选中时，编辑器会高亮显示元素的文本范围或由可选 `range` 函数返回的范围。

当用户在弹出菜单中选择一个操作时，IntelliJ 平台会执行该操作并运行相应命令。
例如，[`EliminateParenthesesIntention`](%gh-ic%/java/java-impl/src/com/siyeh/ipp/expression/eliminate/EliminateParenthesesIntention.java)
为围绕光标每一对括号创建一个带有 `ModCommand.psiUpdateStep()` 的操作，这些括号可以被移除，用户可从中选择一个。

## 使用操作 {id="using-the-action"}

[`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java) 无需适配器即可作为意图操作工作，并可作为任何报告问题的快速修复添加。

### 意图操作 {id="intentions"}

为了将一个 [`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java) 注册为一个 [意图](code_intentions.md)，
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.intentionAction"/></include> 的 `<className>` 元素中指定其类，方式与 [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) 相同。
[意图描述](code_intentions.md#intention-description-and-examples) 也是必需的。

要将一个操作传递给期望接收 `IntentionAction` 的 API，请调用 `ModCommandAction.asIntention()`。

### 快速修复 {id="quick-fixes"}

要将一个 [`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java) 作为快速修复添加到由 [检查](code_inspections.md) 报告的问题中，可使用以下方法之一：

* 调用 [`ProblemsHolder.problem()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemsHolder.java) 并添加带有 `fix()` 或 `maybeFix()` 的返回操作
  [`ProblemBuilder`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemsHolder.java).
* 将操作通过 [`LocalQuickFix.from()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java) 转换
  并传递给任何接受 `LocalQuickFix` 的方法，例如 `ProblemsHolder.registerProblem()`。

IntelliJ 平台会使用从问题创建的 [`ActionContext`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ActionContext.java) 来调用该操作：
光标位置和选择范围对应于高亮区域，上下文元素是问题的起始元素。
对于需要报告问题本身的快速修复，扩展
[`ModCommandQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandQuickFix.java)
并实现 `perform()`，该方法接收
[`ProblemDescriptor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemDescriptor.java)
并返回命令。
对于仅修改问题起始元素的快速修复，扩展
[`PsiUpdateModCommandQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandQuickFix.java)
并实现 `applyFix()`，该方法接收元素的可写副本和一个 [`ModPsiUpdater`](#psi-updates)，如 [`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java) 所示。
例如，请参阅 [`RemoveProhibitedPropertyFix`](%gh-ic%/json/backend/src/com/jetbrains/jsonSchema/impl/fixes/RemoveProhibitedPropertyFix.java)。

扩展 `ModCommandQuickFix` 的类不得实现 `ModCommandAction` 或 `IntentionAction`。
若要将同一代码同时用作意图操作和快速修复，请实现 `ModCommandAction` 并使用 `LocalQuickFix.from()` 进行转换。

为由一个 [注解器](syntax_highlighting_and_error_highlighting.md#annotator) 报告的问题提供快速修复，
将操作传递给 [`AnnotationBuilder.withFix()`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/annotation/AnnotationBuilder.java) 或 `AnnotationBuilder.newFix()`，它们也接受 `ModCommandAction`。

### 批量模式 {id="batch-mode"}

除了在编辑器中交互式应用快速修复外，用户还可以一次性应用到多个问题上，例如从检查结果中。
在此批量模式下，[`ModCommandExecutor`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandExecutor.java) 在无需用户交互的情况下执行命令：
它会跳过导航、冲突视图和重命名操作，执行选择器中的第一个操作，并使用模板字段的默认值。

如果该操作在没有用户交互的情况下没有意义，则将其排除在批量模式之外：

<tabs>

<tab title="2026.2+">

重写 [`ModCommandAction.availableInBatchMode()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java) 并返回 `false`。
此时 IntelliJ 平台不会在批量模式下提供由该操作创建的快速修复。

</tab>

<tab title="2026.2 之前">

使用以下方法创建快速修复
[`LocalQuickFix.from(ModCommandAction, boolean)`](%gh-ic-261-master%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java)
并将 `false` 作为第二个参数传递。
该方法在 2026.2 版本中已被移除。

</tab>

</tabs>

## PSI 更新 {id="psi-updates"}

大多数意图操作和快速修复会修改代码，然后调整编辑器，例如将光标移动到插入的代码位置，或开始重命名新变量。
使用 ModCommand API 时，该操作会在文件的非物理副本中进行这些修改，而 IntelliJ 平台会将其转换为一个命令：

1. 创建包含该元素的文件的非物理副本。
2. 使用操作代码调用一个可写副本的元素和一个
   [`ModPsiUpdater`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModPsiUpdater.java).
3. 记录副本中的所有更改以及从 `ModPsiUpdater` 请求的所有编辑器操作。
4. 返回一个命令，该命令将更改应用到原始文件并执行编辑器操作。

[`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java)
和 [`PsiUpdateModCommandQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandQuickFix.java)
自动执行此操作，并将副本和更新器传递给 `invoke()` 和 `applyFix()`。

为了将修改与其他 `perform()` 中的命令组合，应使用
[`ModCommand.psiUpdate()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommand.java).
例如，[`ConvertInterfaceToClassIntention`](%gh-ic%/java/java-impl/src/com/intellij/codeInsight/daemon/impl/quickfix/ConvertInterfaceToClassIntention.java)
查找接口的继承者，显示冲突，然后使用 `showConflicts(conflicts).andThen(psiUpdate(...))` 转换接口。

`psiUpdate()` 接收一个元素和一个接收元素可写副本的函数，可选地还接收一个 `ModPsiUpdater`。
另一个重载版本接收一个 [`ActionContext`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ActionContext.java)，并仅传递更新器，从其中函数请求可写副本。

`ModPsiUpdater` 提供以下功能：

* 修改其他文件：`getWritable()` 返回另一个文件中元素的可写副本。
  对于一个 [`PsiDirectory`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiDirectory.java)，副本仅支持创建新文件。
  在修改任何副本之前，请求所有可写副本，因为从已修改的文件中无法创建副本。
* 调整编辑器：`moveCaretTo()` 移动光标，`select()` 选择一个元素或文本范围，`highlight()` 高亮一个元素或文本范围。
  如果代码之后做出更多更改，偏移量会自动调整。
* 让用户完成变更：`rename()` 以建议的名称开始重命名元素，`templateBuilder()` 返回一个
  [`ModTemplateBuilder`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModTemplateBuilder.java)
  用于启动 [实时模板](live_templates.md)，并为用户提供填写字段。
* 通知用户：`showConflicts()` 在任何修改之前显示冲突，用户可以取消变更。
  `message()` 显示一条消息，而 `cancel()` 则丢弃所有更改并显示错误消息。

实验性方法 `trackDeclaration()`、`editorAction()` 和 `registerTabOut()` 创建了在 [](#available-commands) 中描述的命令。
在修改声明之前，请调用 `trackDeclaration()`。

## 执行命令 {id="executing-commands"}

意图操作和快速修复不会自行执行命令，因为 IntelliJ 平台会为它们完成此操作。
从其他代码中（例如从 [操作](action_system.md)）调用命令时，需在 UI 线程上调用 [`ModCommandExecutor.executeInteractively()`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandExecutor.java)。
它在后台计算命令，用户若觉得耗时可取消，然后在编辑器中执行该命令。

[`ActionContext`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ActionContext.java) 的调用是通过 `ActionContext.from()` 从编辑器和文件，或从 [`ProblemDescriptor`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemDescriptor.java) 创建的。
如果文件包含 [注入的语言片段](language_injection.md)，`ActionContext.mapToInjected()` 将返回片段的上下文。
自2026.3版本起，无参数的重载方法会在光标位置查找片段。

## 可用命令 {id="available-commands"}

[`ModCommand`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommand.java) 层次结构是封闭的，因此仅存在以下列出的命令。
请使用 `ModCommand` 或 [`ModPsiUpdater`](#psi-updates) 中的静态工厂方法创建它们，而不是使用其构造函数。
要组合多个命令，请调用 `ModCommand.andThen()`。

### 文件修改 {id="file-modifications"}

| 命令                                                                                                    | 由谁创建                                        | 说明                                                         |
|------------------------------------------------------------------------------------------------------------|---------------------------------------------------|---------------------------------------------------------------------|
| [`ModUpdateFileText`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModUpdateFileText.java)     | `psiUpdate()`                                     | 更新文件内容。                                      |
| [`ModCreateFile`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCreateFile.java)             | 使用目录的可写副本调用 `psiUpdate()`。 | 创建具有给定内容的文件或目录。              |
| [`ModDeleteFile`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModDeleteFile.java)             | `psiUpdate()`                                     | 删除文件。                                                     |
| [`ModMoveFile`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModMoveFile.java)                 | `ModCommand.moveFile()`                           | 移动或重命名文件。                                            |
| [`ModUpdateReferences`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModUpdateReferences.java) | `ModPsiUpdater.trackDeclaration()`                | 更新变更声明的引用。实验性功能。         |

### 编辑器 {id="editor"}

| 命令                                                                                                | 由谁创建                                                     | 说明                                                                 |
|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`ModNavigate`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModNavigate.java)             | `ModCommand.moveTo()`, `ModCommand.select()`                   | 移动光标并更改选择。                                  |
| [`ModHighlight`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModHighlight.java)           | `ModCommand.highlight()`                                       | 在编辑器中高亮显示文本范围。                                       |
| [`ModStartTemplate`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModStartTemplate.java)   | `ModPsiUpdater.templateBuilder()`                              | 在编辑器中启动实时模板。                                       |
| [`ModStartRename`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModStartRename.java)       | `ModPsiUpdater.rename()`                                       | 在编辑器中开始重命名符号。                                     |
| [`ModLaunchEditorAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModLaunchEditorAction.java) | `ModPsiUpdater.editorAction()`                          | 执行一个编辑器操作，例如代码补全。实验性功能。          |
| [`ModRegisterTabOut`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModRegisterTabOut.java) | `ModPsiUpdater.registerTabOut()`                               | 允许用户将光标移出某个范围，使用 <shortcut>Tab</shortcut>。  |

### 用户交互 {id="user-interaction"}

| 命令                                                                                                | 由谁创建                                         | 说明                                                                                   |
|--------------------------------------------------------------------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------|
| [`ModChooseAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModChooseAction.java)     | `ModCommand.chooseAction()`                        | 显示一个弹出窗口，供用户选择接下来执行的 `ModCommandAction`。                               |
| [`ModEditOptions`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModEditOptions.java)       | `ModCommand.chooseMultipleMembers()`               | 允许用户编辑选项，例如选择成员，并计算下一个命令。       |
| [`ModShowConflicts`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModShowConflicts.java)   | `ModCommand.showConflicts()`                       | 显示冲突情况，并仅在用户确认后继续执行。                                      |
| [`ModDisplayMessage`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModDisplayMessage.java) | `ModCommand.info()`, `ModCommand.error()`          | 在编辑器中显示信息或错误消息。                                        |

在预览模式和批量模式下，`ModChooseAction` 使用第一个操作。
例如，[`IncompletePropertyInspection`](%gh-ic%/plugins/properties/properties-psi-impl/src/com/intellij/lang/properties/codeInspection/IncompletePropertyInspection.java) 中的快速修复
为每个缺少翻译的 properties 文件创建一个带有 `ModCommand.psiUpdateStep()` 的操作，并允许用户从中选择一个。

### IDE 状态 {id="ide-state"}

| 命令                                                                                                          | 由谁创建                                                                                           | 说明                                                                           |
|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| [`ModUpdateSystemOptions`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModUpdateSystemOptions.java) | `ModCommand.updateInspectionOption()`, `ModCommand.updateOption()`, `ModCommand.updateOptionList()` | 修改 [检查选项](inspection_options.md) 或其他 IDE 选项。实验性功能。 |
| [`ModCopyToClipboard`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCopyToClipboard.java)         | `ModCommand.copyToClipboard()`                                                                       | 将文本复制到剪贴板。                                                         |
| [`ModOpenUrl`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModOpenUrl.java)                         | `ModCommand.openUrl()`                                                                               | 在浏览器中打开一个 URL。                                                           |

### 其他命令 {id="other-commands"}

| 命令                                                                                                    | 由谁创建                                   | 说明                                         |
|------------------------------------------------------------------------------------------------------------|----------------------------------------------|-----------------------------------------------------|
| [`ModNothing`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModNothing.java)                   | `ModCommand.nop()`                           | 不做任何事。                                       |
| [`ModCompositeCommand`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCompositeCommand.java) | `ModCommand.andThen()`                       | 依次执行多个命令。        |

## 迁移现有意图和快速修复 {id="migrating-existing-intentions-and-quick-fixes"}

<procedure id="migrating-quick-fixes" title="将快速修复转换为操作">

大多数实现 [`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java) 的快速修复可以转换为 [`PsiUpdateModCommandQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandQuickFix.java)：

1. 将 `implements LocalQuickFix` 替换为 `extends PsiUpdateModCommandQuickFix`。
2. 将 `applyFix(Project, ProblemDescriptor)` 的主体内容移动到 `applyFix(Project, PsiElement, ModPsiUpdater)` 中。
3. 将对 [`ProblemDescriptor.getStartElement()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/ProblemDescriptor.java) 或 `ProblemDescriptor.getPsiElement()` 的调用替换为 `element` 参数。
4. 将移动光标、启动模板或启动元素重命名的代码替换为相应的 [`ModPsiUpdater`](#psi-updates) 方法。

</procedure>

<procedure id="migrating-intentions" title="将意图转换为操作">

意图扩展
[`PsiElementBaseIntentionAction`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/intention/PsiElementBaseIntentionAction.java)
可以转换为 [`PsiUpdateModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/PsiUpdateModCommandAction.java)：

1. 将 `extends PsiElementBaseIntentionAction` 替换为 `extends PsiUpdateModCommandAction<E>`，并将元素的类名传递给构造函数。
2. 将 `isAvailable()` 中的代码移动到 `getPresentation()` 中。
3. 将 `invoke()` 中的代码移动到 `invoke(ActionContext, E, ModPsiUpdater)` 中。
4. 将移动光标、启动模板或启动元素重命名的代码替换为相应的 [`ModPsiUpdater`](#psi-updates) 方法。
5. 除非默认预览不足，否则移除 `generatePreview()` 的实现。

</procedure>

如果意图或快速修复无法转换，因为其需要 UI 或 ModCommandAPI 不支持的修改，则
保留它，并额外提供其简化版 [`ModCommandAction`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/ModCommandAction.java)。
仅能执行命令的环境（例如无头应用）应使用此版本。
基于 IntelliJ 平台的 IDE 仍使用原始的意图操作或快速修复。
自 2026.3 版本起，实现以下其中一个实验性接口，并返回来自 `getFallbackModCommandAction()` 的简化操作：

* 用于意图操作的 [`IntentionActionWithModCommandFallback`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionActionWithModCommandFallback.java)。
  如果意图未覆盖 `generatePreview()`，IntelliJ 平台将从备用操作中构建其预览。
* 用于快速修复的 [`LocalQuickFixWithModCommandFallback`](%gh-ic%/platform/analysis-api/src/com/intellij/modcommand/LocalQuickFixWithModCommandFallback.java)。

例如，[`RenameFix`](%gh-ic%/java/java-impl/src/com/siyeh/ig/fixes/RenameFix.java) 在 IDE 中执行重命名重构，
而其备用操作仅使用 `ModPsiUpdater.rename()` 开始对元素进行重命名。
