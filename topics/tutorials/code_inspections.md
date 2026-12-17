<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 代码检查

<link-summary>教程：实施检查以突出显示编辑器中的代码。</link-summary>

<tldr>

**产品帮助**：[代码检查](https://www.jetbrains.com/idea/webhelp/code-inspection.html)，[创建自定义检查](https://www.jetbrains.com/idea/help/creating-custom-inspections.html)

**UI 规范**：[](inspections.md)

</tldr>

IntelliJ 平台提供了用于静态代码分析的工具，称为 _代码检查_，帮助用户在不实际执行代码的情况下维护和清理代码。
可以将自定义代码检查作为 IntelliJ 平台插件实现。
插件方法的一个示例是 [比较字符串引用检查](%gh-sdk-samples-master%/comparing_string_references_inspection) 代码示例。

请参阅 UI 指南中关于命名、描述和检查消息文本的 [代码检查](inspections.md) 主题。

## 创建一个检查插件 {id="creating-an-inspection-plugin"}

[比较字符串引用检查](%gh-sdk-samples-master%/comparing_string_references_inspection) 代码示例在 [本地检查类](https://www.jetbrains.com/help/idea/inspections-settings.html) 的 <control>Java | Probable Bugs</control> 组中添加了一个新的检查。
该检查在字符串表达式之间使用 `==` 或 `!=` 操作符时进行报告。

它展示了自定义检查插件的各个组件：

* 在插件配置文件中描述一个 [检查](#plugin-configuration-file)。
* 实现一个 [本地检查类](#inspection-implementation-java-class) 以在编辑器中检查 Java 代码。
* 创建一个 [访问者](#visitor-implementation-class) 来遍历正在编辑的 Java 文件的 PSI 树，检查有问题的语法。
* 实现一个 [快速修复](#quick-fix-implementation) 类，通过必要地修改 PSI 树来纠正语法问题。
  快速修复以 [意图操作](code_intentions.md) 的形式显示给用户。
* 编写一个 HTML [说明](#inspection-description) 用于在检查偏好设置面板中显示检查信息。
* 为已实现的检查和快速修复创建一个 [测试](#inspection-test)。

尽管代码示例展示了这些组件的实现，但查看 [IntelliJ 平台](%gh-ic%/README.md) 代码库中实现的检查示例通常很有帮助。
为了识别某个检查的实现类，尝试查找该检查的 [按名称](explore_api.md#search-for-symbol-names) 或 [按 UI 文本](explore_api.md#search-by-ui-text)。
也可考虑在 [IntelliJ 平台资源管理器](https://jb.gg/ipe?extensions=com.intellij.localInspection) 中搜索现有实现。

## 创建一个检查（Inspection） {id="creating-an-inspection"}

[比较字符串引用检查](%gh-sdk-samples-master%/comparing_string_references_inspection) 代码示例会在 String 表达式之间使用 `==` 或 `!=` 操作符时报告。
用户可以应用快速修复，将 `a==b` 改为 `a.equals(b)`，或将 `a!=b` 改为 `!a.equals(b)`。

`comparing_string_references_inspection` 实现的详细信息展示了检查插件的各个组件。

### 插件配置文件 {id="plugin-configuration-file"}

在 `comparing_string_references_inspection` 插件配置文件（[`plugin.xml`](%gh-sdk-samples-master%/comparing_string_references_inspection/src/main/resources/META-INF/plugin.xml)）中，将 `comparing_string_references_inspection` 声明为 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.localInspection"/></include>。

存在两种类型的检查扩展：

* <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.localInspection"/></include> 用于在单个文件上运行的检查，且在用户编辑文件时实时操作。
* <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.globalInspection"/></include> 用于跨多个文件运行的检查，相关修复可能例如在文件间重构代码。

最小的检查配置必须声明 `implementationClass` 和 `language` 属性（除非该检查适用于所有支持的语言）。
如 `comparing_string_references_inspection` 插件配置文件所示，可以在 `localInspection` 元素中定义其他属性，无论是带本地化还是不带本地化。
大多数情况下，将属性定义在插件配置文件中是最简单的方法，因为底层父类会根据配置文件的描述处理大部分类职责。

如果需要，检查可以通过在检查实现类中重写方法来定义所有属性信息（除 `implementationClass` 外），但一般不推荐这样做。

### 检查实现 Java 类 {id="inspection-implementation-java-class"}

针对 Java 文件的检查实现，如 [`ComparingStringReferencesInspection`](%gh-sdk-samples-master%/comparing_string_references_inspection/src/main/java/org/intellij/sdk/codeInspection/ComparingStringReferencesInspection.java)，通常基于 [`AbstractBaseJavaLocalInspectionTool`](%gh-ic%/java/java-analysis-api/src/com/intellij/codeInspection/AbstractBaseJavaLocalInspectionTool.java)。
[`AbstractBaseJavaLocalInspectionTool`](%gh-ic%/java/java-analysis-api/src/com/intellij/codeInspection/AbstractBaseJavaLocalInspectionTool.java) 提供了检查 Java 类、字段和方法的方法。

更一般地，`localInspection` 类型基于 [`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java)。
检查 `LocalInspectionTool` 的类层次结构可知，IntelliJ 平台为多种语言和框架提供了许多子检查类。
这些类中的一个可作为新检查实现的良好基础，但也可以直接基于 `LocalInspectionTool` 进行定制实现。

检查实现类的主要职责是提供：

* 一个 `PsiElementVisitor` 对象，用于遍历正在检查的文件的 PSI 树。
* 一个 `LocalQuickFix` 实现，用于修复已识别的问题（可选）。
* 一个选项面板，用于在 <control>Inspections</control> 设置对话框中显示（可选）。
  请参阅 [](inspection_options.md) 以获取更多详情。

被重写 `ComparingStringReferencesInspection` 方法在下文各节中进行讨论。

### 访问者实现类 {id="visitor-implementation-class"}

访问者类评估文件 PSI 树中的元素是否对检查感兴趣。

`ComparingStringReferencesInspection.buildVisitor()` 方法基于 [`JavaElementVisitor`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaElementVisitor.java) 创建一个匿名访问者类，以遍历正在编辑的 Java 文件的 PSI 树，并检查可疑语法。
匿名类重写 `visitBinaryExpression()`，该方法检查一个 `PsiBinaryExpression` 的运算符是否为 `==` 或 `!=`，并且两个操作数类型均为 `String`。

### 快速修复实现 {id="quick-fix-implementation"}

快速修复类与意图操作类似，允许用户在 `PsiElement`（或 `TextRange`）被检查高亮时调用它。

> 使用 [](mod_command.md)API 实现新的快速修复，而不是 [`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java)。
> 基于 ModCommand 的快速修复在后台计算变更并自动获取预览，而基于 `ModCommandAction` 实现的快速修复也可以作为意图操作使用。
> 仅在快速修复需要 UI 或 ModCommandAPI 不支持的修改（例如自定义对话框）时使用 `LocalQuickFix`。
> 下面描述的示例插件使用了 `LocalQuickFix`。
>
{style="tip"}

`ComparingStringReferencesInspection` 的实现使用嵌套类 `ReplaceWithEqualsQuickFix` 来基于 [`LocalQuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalQuickFix.java) 实现一个快速修复。
`ReplaceWithEqualsQuickFix` 允许用户将 `a == b` 和 `a != b` 表达式的使用改为 `a.equals(b)` 和 `!a.equals(b)`。

重大的工作由 `ReplaceWithEqualsQuickFix.applyFix()` 完成，它通过操作 PSI 树来转换表达式。
对 PSI 树的修改通过常规的修改方式完成：

* 获取一个 `PsiElementFactory`。
* 创建一个新的 `PsiMethodCallExpression`。
* 将原始的左操作数和右操作数代入新的 `PsiMethodCallExpression` 中。
* 将原始的二元表达式替换为新的 `PsiMethodCallExpression`。

> 在为单个元素提供多个快速修复时，由于性能原因，其排序是不确定的。
> 可以通过实现相应的方法来将特定项目向上或向下移动。
> [`HighPriorityAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/HighPriorityAction.java)
> 或
> [`LowPriorityAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/LowPriorityAction.java)
> 相应地。
>
{style="note"}

### 检查描述 {id="inspection-description"}

检查描述是一个 HTML 文件。
当从列表中选择一个检查项时，该描述会显示在 <control>Inspections</control> 设置对话框的右上角面板中。

请参阅 UI Guidelines 中 [代码检查](inspections.md) 主题，了解编写描述的重要指南。

在检查实现类层次结构中使用 [`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java) 隐含地意味着遵循某些约定。

* 检查描述文件预计应位于 <path>\$RESOURCES_ROOT_DIRECTORY\$/inspectionDescriptions/</path> 目录下。
* 描述文件的名称应为检查项 <path>\$SHORT_NAME\$.html</path>，即检查描述中提供的检查项名称，或检查实现类的名称。
  如果未提供短名称，IntelliJ 平台会通过从实现类名中移除 `Inspection` 后缀来生成一个名称。

> 如果插件项目是多模块结构，并且将资源打包成单个 JAR，必须确保所有检查描述文件具有唯一名称或路径。
> 否则，仅最后一个打包的描述文件将在分发包中存在。
>
{style="warning"}

> 请参阅 [](providing_translations.md#bundled-translations) 部分，了解如何在插件中提供检查描述文件的翻译。

#### 代码片段 {id="code-snippets"}
<primary-label ref="2023.2"/>

使用以下 HTML 结构，描述可以嵌入代码片段，这些代码片段将以语法高亮形式显示：

```html
<p>
  The following code will be shown with syntax highlighting:
</p>
<pre>
  <code>
    // code snippet
  </code>
</pre>
```

语言将根据 [检查的注册](#plugin-configuration-file)`language` 属性设置。
如果需要（例如当目标为 [UAST](uast.md) 时），可通过 `<code lang="LanguageID">...</code>` 显式指定。

#### 设置链接 {id="settings-link"}

从检查描述中直接打开相关 [设置](settings.md)，请添加一个带有 `settings://$CONFIGURABLE_ID$` 的链接，可选地后接 `?$SEARCH_STRING$` 以预先选择 UI 元素：

```html
See <em>Includes</em> tab in <a href="settings://fileTemplates">Settings | Editor | File and Code Templates</a> to configure.
```

### 检查测试 {id="inspection-test"}

> 请注意，运行测试需要在 Gradle 构建脚本的 `test` 任务配置中设置系统属性 `idea.home.path`。
>
{style="note"}

`comparing_string_references_inspection` 代码示例提供了对检查的测试。
请参阅 [](testing_plugins.md) 部分以获取关于插件测试的一般信息。

`comparing_string_references_inspection` 测试基于 [`UsefulTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/UsefulTestCase.java)，它是 JUnit 框架 API 的一部分。
该类处理了测试中的大部分底层样板代码。

通常，<path>test/testData/</path> 文件夹包含测试文件。
该文件夹中每个测试都包含一对文件，遵循名称约定 <path>∗.java</path> 和 <path>∗.after.java</path>，e.g.，<path>Eq.java</path> / <path>Eq.after.java</path>。

`comparing_string_references_inspection` 测试在 <path>∗.java</path> 文件上运行检查，应用快速修复，并将结果与包含预期结果的 <path>∗.after.java</path> 文件进行对比。

## 运行“比较字符串引用”检查示例代码 {id="running-the-comparing-string-references-inspection-code-sample"}

[比较字符串引用检查](%gh-sdk-samples-master%/comparing_string_references_inspection) 代码示例在 <control>Java | Probable Bugs</control> 组中为 [代码检查](https://www.jetbrains.com/help/idea/inspections-settings.html) 配置添加了一个新的检查。

请参阅 [](code_samples.md) 了解如何设置和运行插件。

### 它是如何工作的？ {id="how-does-it-work"}

插件检查在 IntelliJ IDEA 编辑器中打开的代码。
插件会突出显示两个 `String` 表达式通过 `==` 或 `!=` 进行比较的代码片段，并建议用 `.equals()` 替换该代码片段：

![字符串引用比较检查的高亮和快速修复](comparing_references.png)
{width=680}

在此示例中，`str1` 和 `str2` 是字符串类型的变量。
调用 <control>SDK: Use equals()</control> 将使表达式转换为 [预览](code_intentions_preview.md) 弹出窗口中显示的形式（右侧的代码片段）。
