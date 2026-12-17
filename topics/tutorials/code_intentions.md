<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 意图操作

<link-summary>意图操作允许修复代码问题或将代码转换为不同的形式。</link-summary>

<tldr>

**产品帮助**：[意图操作](https://www.jetbrains.com/help/idea/intention-actions.html)

**UI 规范**：[](inspections.md)

</tldr>

本主题描述了 [条件运算符意图操作](%gh-sdk-samples-master%/conditional_operator_intention)，一个示例插件，为 IDE 意图列表添加了一个新的 [意图操作](https://www.jetbrains.com/help/idea/intention-actions.html)。
此外，示例插件包含一个基于 JUnit 的测试。

## 关于意图操作 {id="about-intention-actions"}

IntelliJ 平台分析代码，并帮助处理可能导致错误的情况。
当怀疑存在潜在问题时，IDE 会建议适当的意图操作，并以特殊图标标识。

参阅 UI 指南中关于命名、编写描述和消息文本的 [代码检查](inspections.md) 主题，用于检查/意图。

你可以通过 [意图列表](https://www.jetbrains.com/help/idea/intention-actions.html#intention-settings) 在 <ui-path>Settings | Editor | Intentions</ui-path> 中查看所有可用的意图操作，并启用或禁用它们。

请参阅 [意图操作预览](code_intentions_preview.md) 主题，了解如何提供执行意图时可进行的变更预览。

> 请使用 [](mod_command.md)API 而不是 [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) 来实现新的意图。
> 基于 ModCommand 的意图在后台计算变更并自动获取预览，且同一操作也可作为快速修复使用。
> 仅当意图需要 UI 或 ModCommandAPI 不支持的修改（例如自定义对话框）时，才使用 `IntentionAction`。
> 下面描述的示例插件使用了 `IntentionAction`。
>
{style="tip"}

## 使用的技术 {id="techniques-used"}

[条件运算符意图操作](%gh-sdk-samples-master%/conditional_operator_intention) 示例插件展示了以下技术的使用：

- 如何分析一个 [PSI 树](psi_files.md)。
- 如何在 PSI 树中找到感兴趣的 Java 令牌。
- 如何使用 [`PsiElementBaseIntentionAction`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/intention/PsiElementBaseIntentionAction.java) 为光标下令牌元素调用快速修复操作。
- 如何为该插件创建一个 JUnit 测试使用 [`IdeaTestFixtureFactory`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/IdeaTestFixtureFactory.java)。
- 如何在设置对话框中添加意图描述以及前后示例

> 在为单个元素提供多个意图操作的情况下，由于性能原因，其排序是不确定的。
> 可以通过实现相应的方法来将特定项目向上或向下移动。
> [`HighPriorityAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/HighPriorityAction.java)
> 或
> [`LowPriorityAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/LowPriorityAction.java)
> 相应地。
>
{style="note"}

## 示例插件 {id="sample-plugin"}

启动时，示例插件会将 <control>SDK: Convert ternary operator to if statement</control> 项添加到 <control>SDK intentions</control> 组的 <ui-path>Settings | Editor | Intentions</ui-path> 中。

#### 运行插件 {id="running-the-plugin"}

请参阅 [代码示例](code_samples.md) 了解如何设置和运行插件。

#### 它是如何工作的？ {id="how-does-it-work"}

插件会分析编辑器中当前打开代码下光标所在位置的符号。
如果光标位于 `?` 条件运算符上，IntelliJ IDEA 将建议用“if-then-else”语句替换该条件（三元）运算符：

![将三元运算符意图弹窗转换](ternary_operator_intention.png)
{width=675}

调用 <control>SDK: Convert ternary operator to if statement</control> 意图操作将使表达式转换为 [预览](code_intentions_preview.md) 弹出窗口中显示的形式（右侧代码片段）。

#### 意图描述和示例 {id="intention-description-and-examples"}

意图描述在 UI 中有两个位置可用：
- 在 <ui-path>Settings | Editor | Intentions | SDK Intentions | SDK: Convert ternary operator to if statement</ui-path> 处。
- 当 [预览](code_intentions_preview.md) 无法显示时，在编辑器中 [上下文操作](https://www.jetbrains.com/help/idea/intention-actions.html#apply-intention-actions) 弹出窗口靠近所选意图操作的位置。

before/after 示例可在 UI 中的 <ui-path>Settings | Editor | Intentions | SDK Intentions | SDK: Convert ternary operator to if statement</ui-path> 处找到。

插件在 <path>resources/intentionDescriptions/ConditionalOperatorConverter</path> 目录中提供描述和“之前/之后”示例文件：
- <path>description.html</path>- 提供关于意图的一般信息
- <path>before.java.template</path>- 显示意图可修改的代码片段
- <path>after.java.template</path>- 显示应用意图后的代码片段

默认情况下，意图描述目录名称与意图类名称相同。
可通过在 <path>plugin.xml</path> 中的 `<intentionAction>` 元素中使用 `<descriptionDirectoryName>` 元素进行自定义。

> 如果意图类名在 [插件分发](plugin_content.md) 中被混淆，始终声明 `<descriptionDirectoryName>` 元素。
>
{style="warning"}

“之前”和“之后”文件名模式分别为 <path>before.\$LANG_FILE_EXTENSION\$.template</path> 和 <path>after.\$LANG_FILE_EXTENSION\$.template</path>。
如果无须预览操作前后的差异，请在 <path>plugin.xml</path> 的 `<intentionAction>` 元素中指定 `<skipBeforeAfter>true</skipBeforeAfter>`。

> 如果插件项目是多模块结构，并且将资源合并为单个 JAR，请确保所有意图描述文件具有唯一的名称或路径。
> 否则，仅最后一个打包的描述文件将在分发包中存在。
>
{style="warning"}

> 请参阅 [](providing_translations.md#bundled-translations) 部分，了解如何在插件中提供意图描述翻译。

#### 插件测试 {id="testing-the-plugin"}

> 注意，运行测试需要在 Gradle 构建脚本的 `test` 任务配置中设置系统属性 `idea.home.path`。
>
{style="note"}

示例插件包含 `ConditionalOperatorConverterTest` 个 Java 类以及位于 <path>test/testData/</path> 目录中的测试数据。
为了执行插件测试，请运行 `ConditionalOperatorConverterTest.testIntention()` 方法。
