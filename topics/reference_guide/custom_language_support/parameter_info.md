<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 参数信息

<link-summary>实现参数信息处理器可使在提供实际值之前显示方法/函数的参数名称和类型。</link-summary>

<tldr>

**产品帮助**：[参数信息](https://www.jetbrains.com/help/idea/viewing-reference-information.html#view-parameter-info)

</tldr>

自定义语言可以使用
[`ParameterInfoHandler`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoHandler.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.codeInsight.parameterInfo"/></include> 中注册，以显示方法和函数调用中参数的信息。
这是一种方便的方式，在编辑器中直接以弹出窗口的形式显示类型签名，而无需查阅文档。
如果可用，IDE 可以在短延迟后自动显示此弹出窗口，或者通过显式方式调用它。
<ui-path>View | Parameter Info</ui-path>.

参数信息是动态的，当光标移动或输入额外代码时，可以更新显示的信息。
这使得能够高亮显示条目或标记当前光标位置的参数。
因此，接口的
[`ParameterInfoHandler`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoHandler.java)
扩展点包含用于最初收集显示光标位置参数信息所需信息的方法，以及在编辑过程中更新应显示内容的方法。

## 实现 {id="implementation"}

语言作者实现
[`ParameterInfoHandler`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoHandler.java)
哪里接受两个类型参数：`ParameterOwner` 和 `ParameterType`。
以下说明假设 `ParameterOwner` 是一个 PSI 元素，表示某种语言中的函数调用
并且 `ParameterType` 表示（可能多个）函数定义。

此外，`ParameterInfoHandler` 使用了多个可变的上下文类型，用于调整参数信息的显示内容。
这些上下文包括，例如
[`CreateParameterInfoContext`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/CreateParameterInfoContext.java),
[`UpdateParameterInfoContext`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/UpdateParameterInfoContext.java)
以及
[`ParameterInfoUIContext`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoUIContext.java)
并且它们都继承自
[`ParameterInfoContext`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoContext.java).

### 初始阶段 {id="initial-phase"}

初始阶段描述了在当前未显示参数信息时发生的情况，该阶段可由系统自动触发或由用户手动触发。

1. 调用 `findElementForParameterInfo()` 方法。
   重写该方法时，语言作者使用提供的 `CreateParameterInfoContext` 来访问，例如当前编辑器的文件和偏移量。
   目标是识别 `ParameterOwner`即即当前偏移位置处是否存在函数调用。
   建议将实际的函数调用搜索逻辑提取到一个独立的方法中，以便后续复用。
   `findElementForParameterInfo()` 的实现应查找所有匹配的函数定义，并使用 `setItemsToShow()` 存储到上下文参数中。
2. 如果返回的函数调用元素是有效的，则调用 `showParameterInfo()` 方法。
   该方法的实现通常只需调用 `showHint()` 的 `CreateParameterInfoContext`，并提供弹出窗口应出现的偏移位置。
3. 对于步骤1中每个需要显示的项，调用 `updateUI()` 方法。
   此方法中不允许进行大量工作，因为它在 [EDT](threading_model.md) 上运行，仅应使用 例如 更新 UI 表示。
   调用提供的 `ParameterInfoUIContext` 的 `setUIComponentEnabled()` 或 `setupUIComponentPresentation()`。
4. 之后会调用以下方法，将在下一阶段中详细解释：`findElementForUpdatingParameterInfo()`
   `updateParameterInfo()`, `updateUI()`.

### 更新阶段 {id="update-phase"}

当参数信息弹窗显示时，如果用户输入内容或移动光标，显示的信息将被更新。
这使得能够实现，例如突出显示使用不同参数的函数调用，或者简单地将参数信息框移近光标位置。
因此，当用户移动光标或输入内容时，会发生以下情况：

1. 调用 `syncUpdateOnCaretMove()` 方法。
2. 调用 `findElementForUpdatingParameterInfo()` 方法，该方法应根据光标位置的变化找到正确的函数调用（`ParameterOwner`）。
   实现返回 `null`，如果未能找到合适的元素，或者元素与提供的 `UpdateParameterInfoContext` 中的 `getParameterOwner()` 不一致。
   如果返回 `null`，则调用 `dispose()` 方法。
3. 调用 `processFoundElementForUpdatingParameterInfo()` 方法，允许对 `UpdateParameterInfoContext` 进行额外调整。
   默认情况下，该方法不执行任何操作，通常无需实现它。
4. 调用 `updateParameterInfo()`。
   许多实现仅在此处调用 `UpdateParameterInfoContext` 的 `setParameterOwner()`。
5. `updateUI()` 方法为上下文 `getItemsToShow()` 数组中的每一项调用，该数组在初始阶段收集得到。

## 进一步提示 {id="further-tips"}

语言作者可以实现
[`ParameterInfoHandlerWithTabActionSupport`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoHandlerWithTabActionSupport.java)
以扩展参数信息功能，通过按 Tab 键在参数位置之间跳转。
对于重复性的任务，例如查找函数调用中当前参数的索引，
[`ParameterInfoUtils`](%gh-ic%/platform/lang-api/src/com/intellij/lang/parameterInfo/ParameterInfoUtils.java) 提供了一组有用的函数。

进一步查看所有继承自 `ParameterInfoContext` 的上下文接口，并在 `com.intellij.lang.parameterInfo` 包中找到它们，有助于了解在不同阶段可以访问和修改参数信息的哪些数据。

具有默认实现的 `ParameterInfoHandler` 方法通常可以忽略。
`syncUpdateOnCaretMove()` 和 `supportsOverloadSwitching()` 是 IntelliJ 平台内部使用的，插件无需实现。
当当前显示的参数信息被作废并销毁时，会调用 `dispose()` 方法。
只有 `isWhitespaceSensitive()`，它用于 `getCurrentOffset()` 方法中
[`ParameterInfoControllerBase`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/hint/ParameterInfoControllerBase.java)
在语言中当空格重要时应实现该方法。

注意，参数信息在索引期间（使用不完整数据）工作时，如果实现被标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。
建议为 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 调整测试，因为结果可能会令人惊讶，
并且可能需要对处理器进行更多修改以获得更好的结果。

最后，语言作者应了解可以用来使结果与默认 IDE 行为一致的全局
[`CodeInsightSettings#SHOW_FULL_SIGNATURES_IN_PARAMETER_INFO`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/CodeInsightSettings.java)
可用于呈现与默认 IDE 行为一致的结果的设置。
以 Java 为例，如果启用了该设置，IDE 会在参数信息中显示方法/函数的完整签名。

## 示例 {id="examples"}

IntelliJ 平台中已有的、中等复杂度的 `ParameterInfoHandler` 实现，可作为参考：

* [`XPathParameterInfoHandler`](%gh-ic%/plugins/xpath/xpath-lang/src/org/intellij/lang/xpath/XPathParameterInfoHandler.java)
* [`XmlParameterInfoHandler`](%gh-ic%/xml/impl/src/com/intellij/codeInsight/hint/api/impls/XmlParameterInfoHandler.java)

第三方插件的实现可以通过以下方式发现
[IntelliJ Platform Explorer](https://jb.gg/ipe?extensions=com.intellij.codeInsight.parameterInfo).
