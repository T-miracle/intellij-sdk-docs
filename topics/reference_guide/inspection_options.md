<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 检查选项

<link-summary>实现检查选项，以根据用户配置改变检查行为。</link-summary>

一些代码检查提供影响其行为的配置选项。
例如，<ui-path>Java | Code style issues | 'size() == 0' can be replaced with isEmpty()</ui-path> 允许忽略定义列表中的类或表达式，这些表达式将被替换为 `!isEmpty()`。

目前，提供检查选项有两种方式：
* [声明式](#declarative-inspection-options)
* [UI-based](#ui-based-inspection-options)

## 声明式检查选项 {id="declarative-inspection-options"}
<primary-label ref="2023.1"/>

声明式 API 可以：
* 将组件渲染委托给平台，并确保所有检查选项的 UI 一致且符合 [用户界面指南](ui_guidelines_welcome.topic)
* 优化对检查项是否包含选项的判断
* 在除检查面板之外的其他位置操作选项（例如在快速修复中）
* 在非基于 IntelliJ 平台的 IDE 环境中渲染选项

提供检查选项是通过实现
[`InspectionProfileEntry.getOptionsPane()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/InspectionProfileEntry.java),
返回一个
[`OptPane`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/options/OptPane.java)
描述可用配置选项的对象。
注意 `InspectionProfileEntry` 是像
[`LocalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/LocalInspectionTool.java)
以及
[`GlobalInspectionTool`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/GlobalInspectionTool.java).

构建检查选项是通过使用类似 DSL 的封装接口，该接口包含用于创建选项控件并将其绑定到检查类中声明字段的方法。

构建 <ui-path>Java | Code style issues | 'size() == 0' can be replaced with 'isEmpty()'</ui-path> 的选项是通过以下方式实现的：

```java
public OrderedSet<String> ignoredTypes = new OrderedSet<>();
public boolean ignoreNegations = false;

@Override
public @NotNull OptPane getOptionsPane() {
  return pane(
    stringList(
      "ignoredTypes",
      message("options.label.ignored.classes"),
      new JavaClassValidator()),
    checkbox(
      "ignoreNegations",
      message("size.replaceable.by.isempty.negation.ignore"))
  );
}
```

上述示例构建了一个包含两个选项的表单（参阅
[`SizeReplaceableByIsEmptyInspection`](%gh-ic%/java/java-impl-inspections/src/com/siyeh/ig/style/SizeReplaceableByIsEmptyInspection.java)
获取完整实现上下文）：
* 字符串列表，这些字符串会被验证为 Java 类。
  提供的列表与检查类中的 `ignoredTypes` 字段绑定。
* 一个复选框，其值与检查类中的布尔型 `ignoreNegations` 字段绑定。

`OptPane` 提供了构建其他类型字段的方法，如 例如、数字或下拉字段。

请注意，用于创建表单控件的方法的第一个字符串参数中传递的绑定标识符包含注入的引用，这些引用会解析为绑定的字段。
它启用了解析以及与解析相关的功能，便于重命名字段，并最小化因拼写错误导致的bug风险，未解析的引用将被高亮显示为错误。

### 自定义选项绑定协议 {id="custom-options-binding-protocol"}

在更复杂的情况下，默认的将选项表单值绑定到字段的方式可能不够用。
可通过提供自定义方式来定制选项的绑定方法
[`OptionController`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/options/OptionController.java)
从 `InspectionProfileEntry.getOptionController()` 开始。

考虑来自 IntelliJ IDEA 中内置 **Properties** 插件的 <ui-path>Properties files | Inconsistent resource bundle</ui-path> 全局检查，该检查会报告 <path>.properties</path> 文件中的多种不一致问题。
该检查允许启用或禁用报告特定问题类型，这些问题类型由实现专用接口的提供者报告。
已启用提供者的相关信息存储在一个映射中，其中键是提供者的 ID。
选项面板和值绑定的实现方式如下（参阅
[`InconsistentResourceBundleInspection`](%gh-ic%/plugins/java-i18n/src/com/intellij/codeInspection/i18n/inconsistentResourceBundle/InconsistentResourceBundleInspection.java)
获取完整实现上下文）：

```java
private NotNullLazyValue<InconsistentResourceBundleInspectionProvider[]> myProviders = ...;
private Map<String, Boolean> mySettings = new LinkedHashMap<>();

@Override
public @NotNull OptPane getOptionsPane() {
  return new OptPane(ContainerUtil.map(
    myProviders.getValue(),
    provider -> checkbox(provider.getName(), provider.getPresentableName())));
}

@Override
public @NotNull OptionController getOptionController() {
  return OptionController.of(
    (bindId) -> ContainerUtil.getOrElse(mySettings, bindId, true),
    (bindId, value) -> {
      boolean boolValue = (Boolean)value;
      if (boolValue) {
        mySettings.remove(bindId);
      } else {
        mySettings.put(bindId, false);
      }
    });
}
```

选项控件面板基于提供者的 ID 和可显示名称构建。
无论将来是否移除或新增提供者，该实现均无需更改。

通过向 `OptionController.of()` 方法注册一个自定义控制器来实现映射中的读写操作，该控制器提供获取和设置逻辑。

可以基于 `bindId` 前缀将多个选项控制器组合到层次结构中。
当某些检查具有共同的配置选项并将其存储在专用对象中时，这可能很有用。
参阅
[`OptComponent.prefix()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/options/OptComponent.java)
以及 `OptionController.onPrefix()` 方法以获取更多细节和示例实现：
[`MissingJavadocInspection`](%gh-ic%/java/java-impl/src/com/intellij/codeInspection/javaDoc/MissingJavadocInspection.java).

### 非配置文件检查选项 {id="non-profile-inspection-options"}

有时，检查会使用以非标准方式呈现或与其他检查或其他 IDE 功能共享的选项。
这样的共享配置可以实现为 [持久化组件](persisting_state_of_components.md)，而无需单一所有者。
仍然方便从检查面板中配置这些选项。

一个此类情况的例子是 <ui-path>Java | Probable bugs | Nullability problems | @NotNull/@Nullable problems</ui-path> 检查，其中包含 <control>Configure Annotations…</control> 按钮，用于打开 <control>Nullable/NotNull Configuration</control> 对话框。

可自定义的 Swing 控件可通过实现提供
[`CustomComponentExtensionWithSwingRenderer`](%gh-ic%/platform/lang-api/src/com/intellij/codeInspection/ui/CustomComponentExtensionWithSwingRenderer.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.inspectionCustomComponent"/></include> 中注册其实现。
请注意，该 API 仍处于实验阶段，可能会在不保持向后兼容性的前提下进行变更。

**示例：**
[`JavaInspectionButtons`](%gh-ic%/java/idea-ui/src/com/intellij/java/ui/inspections/JavaInspectionButtons.java)
提供按钮以在自定义对话框中配置选项

## 基于 UI 的检查选项 {id="ui-based-inspection-options"}

> 如果插件仅针对 2023.1 及更高版本，强烈建议实现 [](#declarative-inspection-options)。

基于 UI 的检查选项是通过使用 Swing 组件实现配置面板，并从 [`InspectionProfileEntry.createOptionsPanel()`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/InspectionProfileEntry.java) 返回该面板实现的。
它返回包含选项组件的面板，这些组件将提供的值绑定到检查类字段或其他属性上，与 [声明式](#declarative-inspection-options) 方法中的实现方式类似。
请注意，自 2023.1 版本起，如果 `InspectionProfileEntry.getOptionPane()` 返回非空面板，则该方法将被忽略。

**示例：**
[`SizeReplaceableByIsEmptyInspection`](%gh-ic-223-master%/plugins/InspectionGadgets/src/com/siyeh/ig/style/SizeReplaceableByIsEmptyInspection.java)
在 2022.3 版本中，是使用基于 UI 的方法实现的

对于简单的自定义需求，请参阅：
* [`SingleCheckboxOptionsPanel`](%gh-ic%/platform/lang-api/src/com/intellij/codeInspection/ui/SingleCheckboxOptionsPanel.java) 用于单个复选框
* [`MultipleCheckboxOptionsPanel`](%gh-ic%/platform/lang-api/src/com/intellij/codeInspection/ui/MultipleCheckboxOptionsPanel.java) 用于多个复选框
* [`SingleIntegerFieldOptionsPanel`](%gh-ic%/platform/lang-api/src/com/intellij/codeInspection/ui/SingleIntegerFieldOptionsPanel.java) 用于单个整数（文本框）

> 在检查类的层级结构中需谨慎处理。
> 例如，如果一个检查类的父类被转换为声明式方法，那么子类中的所有 `createOptionsPanel()` 方法将被忽略。
> 如果无法一次性全部转换，请暂时在子类中添加返回 `OptPane.EMPTY` 的 `getOptionsPane()` 方法，其中 `createOptionsPanel()` 仍被使用。
>
{style="warning"}
