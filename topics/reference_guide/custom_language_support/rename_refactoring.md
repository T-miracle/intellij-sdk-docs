<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 重命名重构

<link-summary>重命名重构的工作流程、验证与自定义。</link-summary>

<tldr>

**产品帮助**：[重命名重构](https://www.jetbrains.com/help/idea/rename-refactorings.html)

</tldr>

重命名重构操作与 [查找用法](find_usages.md) 非常相似。
它使用相同的规则来定位需要重命名的元素，以及相同的单词索引查找可能引用该元素的文件。

执行重命名重构时，会为重命名的元素调用 [`PsiNamedElement.setName()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiNamedElement.java) 方法，并为所有引用该元素的引用调用 [`PsiReference.handleElementRename()`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReference.java)。
这些方法基本上执行相同的操作：将 PSI 元素的底层 AST 节点替换为包含用户输入新文本的节点。
从头开始创建一个完全正确的 AST 节点相当复杂。
因此，令人惊讶的是，获取替换节点最简单的方法是创建一个自定义语言的临时文件，使其在解析树中包含所需的节点，构建解析树并从中提取所需的节点。

**示例：**
- [`setName()`](%gh-ic%/plugins/properties/properties-common/src/com/intellij/lang/properties/psi/impl/PropertyImpl.java) 在 [属性语言插件](%gh-ic%/plugins/properties) 中的实现
- [自定义语言支持教程：参考贡献者](reference_contributor.md)

如果已重命名的引用扩展了 [`PsiReferenceBase`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReferenceBase.java)，则通过调用 [`ElementManipulator.handleContentChange()`](%gh-ic%/platform/core-api/src/com/intellij/psi/ElementManipulator.java) 来执行重命名，该接口负责处理内容变更并计算引用在元素内部的文本范围。

为了禁用特定元素的重命名功能，为 PsiElement 的类型 `T` 实现 `com.intellij.openapi.util.Condition<T>`
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.vetoRenameCondition"/></include> 中注册它。

### 名称验证 {id="name-validation"}
[`NamesValidator`](%gh-ic%/platform/analysis-api/src/com/intellij/lang/refactoring/NamesValidator.java) 允许插件根据自定义语言规则检查用户在 `Rename` 对话框中输入的名称是否为有效的标识符（而非关键字）。
如果插件未提供此接口的实现，则使用 Java 标识符验证规则。
`NamesValidator` 的实现被注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.lang.namesValidator"/></include> 中。

**示例：**
[`PropertiesNamesValidator`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/PropertiesNamesValidator.java) 用于 [属性语言插件](%gh-ic%/plugins/properties)

另一种检查方式是
[`RenameInputValidator`](%gh-ic%/platform/refactoring/src/com/intellij/refactoring/rename/RenameInputValidator.java),
与 `NamesValidator` 不同，它更灵活地基于 `isInputValid()` 方法中定义的规则检查输入名称的正确性。

为了确定该验证器适用于哪些元素，需重写 `getPattern()` 方法，返回需要验证的元素模式。

**示例：**
[`YAMLAnchorRenameInputValidator`](%gh-ic%/plugins/yaml/backend/src/resolve/YAMLAnchorRenameInputValidator.java) 用于验证 YAML 语言锚点名称

`RenameInputValidator` 可以扩展以
[`RenameInputValidatorEx`](%gh-ic%/platform/refactoring/src/com/intellij/refactoring/rename/RenameInputValidatorEx.java)
重写默认错误消息。
`getErrorMessage()` 方法在名称无效时应返回自定义错误消息，否则返回 `null`。

请注意，`getErrorMessage()` 仅在所有 `RenameInputValidator` 都接受 `isInputValid()` 中的新名称，并且该名称是元素语言的有效标识符时才有效。

**示例：**
验证 YAML 语言键的 [`YamlKeyValueRenameInputValidator`](%gh-ic%/plugins/yaml/src/refactoring/rename/YamlKeyValueRenameInputValidator.java)

`RenameInputValidator` 或 `RenameInputValidatorEx` 的实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.renameInputValidator"/></include> 中。

### 自定义重命名 UI 和工作流程 {id="custom-rename-ui-and-workflow"}
可在多个层次上进一步定制重命名重构的处理过程。
[`RenameHandler`](%gh-ic%/platform/refactoring/src/com/intellij/refactoring/rename/RenameHandler.java) 的自定义实现完全替代了重命名重构的 UI 和工作流程，还可以支持对非 [`PsiElement`](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiElement.java) 的元素进行重命名。

**示例：**
用于重命名 Groovy 属性的 [`PropertyRenameHandler`](%gh-ic%/plugins/groovy/src/org/jetbrains/plugins/groovy/refactoring/rename/PropertyRenameHandler.java)

如果标准 UI 足够，但需要扩展重命名的默认逻辑，则提供 [`RenamePsiElementProcessor`](%gh-ic%/platform/lang-impl/src/com/intellij/refactoring/rename/RenamePsiElementProcessor.java) 的实现。
这样的处理器可以：

* 将元素重命名，该元素与操作触发的元素不同（例如，一个超类方法）。
* 一次性重命名多个元素（如果它们的名称根据语言逻辑相关联）
* 检查名称冲突（现有名称等）
* 自定义如何执行代码引用或文本引用的搜索
* etc.

**示例：**
[`RenamePsiElementProcessor`](%gh-ic%/plugins/properties/src/com/intellij/lang/properties/refactoring/rename/RenamePropertyProcessor.java) 用于在 [属性插件语言](%gh-ic%/plugins/properties) 中重命名属性
