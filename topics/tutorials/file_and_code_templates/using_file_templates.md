<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 通过代码使用文件模板

<link-summary>从操作和其他 IDE 功能中通过程序方式使用文件模板。</link-summary>

插件提供的文件模板可在创建新文件、代码意图操作或其他插件功能中使用。
它们可以通过以下方式访问
[`FileTemplateManager`](%gh-ic%/platform/ide-core-impl/src/com/intellij/ide/fileTemplates/FileTemplateManager.java)
提供服务的方法访问，该方法可返回指定类别下的所有或单个文件模板。
例如，要获取来自 <control>[Code](providing_file_templates.md#code)</control> 类别的模板，请将它的名称传递给 `getCodeTemplate()` 方法（注意缺少 <path>.ft</path> 扩展）：

```java
FileTemplate template = FileTemplateManager.getInstance(project)
    .getCodeTemplate("Test Class.java");
```

为了渲染模板内容，需准备并传递 `Properties` 对象给 `getText()` 方法：

```java
Properties properties = new Properties();
properties.setProperty("PROP1", value1);
properties.setProperty("PROP2", value2);
String renderedText = template.getText(properties);
```

## 从模板创建新文件 {id="creating-new-files-from-template"}

文件模板的常见用例是创建具有特定语言或框架初始内容的新文件，这些语言或框架由插件支持。
被分配到 <control>[Files](providing_file_templates.md#files)</control> 类别的文件模板将自动出现在 <ui-path>File | New</ui-path> 操作组中。
有时，在特定项目位置从给定模板创建文件并无意义，或者模板需要一些额外属性来定义其内容。
可以通过以下方式控制文件模板的可见性及其可用属性：
[`CreateFromTemplateHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/fileTemplates/CreateFromTemplateHandler.java)
实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.createFromTemplateHandler"/></include> 中。

**示例：**
[`JavaCreateFromTemplateHandler`](%gh-ic%/java/java-impl/src/com/intellij/ide/fileTemplates/JavaCreateFromTemplateHandler.java)

### 从其他类别暴露文件模板 {id="exposing-file-templates-from-the-other-category"}

<control>[Other](providing_file_templates.md#other)</control> 类别中的文件模板默认不会被暴露。
要使其在 UI 中可用，插件必须实现并注册一个操作。
最简单的方式是通过扩展
[`CreateFileFromTemplateAction`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/CreateFileFromTemplateAction.java)
基类，该基类包含必要的方法的标准实现。
这允许通过提供操作名称、图标、覆盖创建对话框的方法等来定制操作。
示例操作：

```java
public class CreateMyClassAction extends CreateFileFromTemplateAction {

  @Override
  protected void buildDialog(Project project, PsiDirectory directory,
      CreateFileFromTemplateDialog.Builder builder) {
    builder
    .setTitle("New My File")
    .addKind("Class", MyIcons.CLASS_ICON, "My Class");
  }

  @Override
  protected String getActionName(PsiDirectory directory,
      @NotNull String newName, String templateName) {
    return "Create My Class: " + newName;
  }
}
```

新的操作应注册在 `NewGroup` 组下，例如：

```xml
<actions>
  <action id="Create.MyClass" class="com.example.CreateMyClassAction" icon="MyIcons.CLASS_ICON">
    <add-to-group group-id="NewGroup"/>
  </action>
</actions>
```

操作的显示文本应根据 [](action_system.md#localizing-actions-and-groups) 中描述的规则添加到 [plugin.xml 中定义的资源包](plugin_configuration_file.md#idea-plugin__resource-bundle) 中：

```properties
action.Create.MyClass.text=My Class
action.Create.MyClass.description=Creates new class
```

### 自定义“从模板创建文件”操作 {id="custom-create-file-from-template-actions"}

在某些情况下，从模板创建文件的默认机制是不够的。
考虑一种语言，它定义了多种核心实体类型，例如在 Java 语言中，可以创建以下实体：类（Class）、接口（Interface）、记录（Record）、枚举（Enum）和注解（Annotation）。

将所有这些项目都放在 <ui-path>File | New</ui-path> 操作组中，可能会让用户因选项过多而感到困惑。
提供一个单一的 <ui-path>File | New | Java Class</ui-path> 操作，并允许用户在创建对话框中选择特定的实体类型，会更符合用户使用习惯：

![创建 Java 类](new_java_class_popup.png){width="296" border-effect="line"}

可以通过将模板放置在 <control>[Internal](providing_file_templates.md#internal)</control> 类别中实现，从而不被默认机制捕获，然后注册一个自定义
[`CreateFileFromTemplateAction`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/CreateFileFromTemplateAction.java)
实现方式请参阅 [](#exposing-file-templates-from-the-other-category) 节。
为了提供可选择的实体类型列表，该操作应提供一个包含多种文件类型的自定义对话框，针对每个模板类型，例如：

```java
@Override
protected void buildDialog(Project project, PsiDirectory directory,
    CreateFileFromTemplateDialog.Builder builder) {
  builder
    .setTitle("My File")
    .addKind("Class", MyIcons.CLASS_ICON, "My Class")
    .addKind("Record", MyIcons.RECORD_ICON, "My Record")
    .addKind("Enum", MyIcons.ENUM_ICON, "My Enum");
}
```

由于文件模板被放置在 <path>fileTemplates/internal</path> 目录中，因此不会出现在 <ui-path>Settings | Editor | File and Code Templates</ui-path> 设置页面中，用户无法根据自身需求进行调整。
内部模板可以通过额外注册到 <control>Files</control> 类别中，使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.internalFileTemplate"/></include>，例如 实现暴露：

```xml
<internalFileTemplate name="My Record"/>
```

**示例：**
Kotlin 文件创建操作的 [`NewKotlinFileAction`](%gh-ic%/plugins/kotlin/kotlin.ide/src/org/jetbrains/kotlin/idea/actions/NewKotlinFileAction.kt)。

## 改进“保存文件为模板…”操作 {id="improving-save-file-as-template-action"}

某些语言或框架可能需要在 IDE 中直接创建大量自定义文件模板，使用 <ui-path>File | Save File as Template…</ui-path> 操作，包括插件开发者创建模板，例如例如为 Java 语言支持特定框架。
通过手动替换动态部分为属性来调整生成的模板过程较为繁琐。
可通过将已知元素（如包名或类名）替换为模板属性占位符来加快此过程。
可以通过实现该功能来实现
[`SaveFileAsTemplateHandler`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/actions/SaveFileAsTemplateHandler.java)
并通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.saveFileAsTemplateHandler"/></include> 注册它。

**示例：**
[`SaveJavaAsTemplateHandler`](%gh-ic%/java/java-impl/src/com/intellij/ide/fileTemplates/SaveJavaAsTemplateHandler.java) 中将现有的类和包名替换为 `${NAME}` 和 `${PACKAGE_NAME}` 属性占位符。
