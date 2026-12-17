<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

<link-summary>配置并获取项目 SDK 信息。</link-summary>

# SDK

<tldr>

**产品帮助**：[SDKs](https://www.jetbrains.com/help/idea/working-with-sdks.html)

</tldr>

每个项目都使用一个软件开发工具包（SDK）。
对于 Java 项目，SDK 称为 JDK（Java 开发工具包）。
SDK 决定项目使用哪个 API 库进行构建。
如果项目是多模块项目，项目 SDK 默认对项目内所有模块通用。
可选地，可以为每个模块单独配置 SDK。

## 工作与 SDK {id="working-with-sdks"}

<include from="project.md" element-id="useWorkspaceModelAPI"/>

### 获取项目 SDK 信息 {id="getting-project-sdk-information"}

项目 SDK 的信息通过 [`ProjectRootManager`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/roots/ProjectRootManager.java) 获取，如下示例所示

```java
Sdk projectSdk = ProjectRootManager.getInstance(project).getProjectSdk();
```

### 获取和设置项目 SDK 属性 {id="getting-and-setting-project-sdk-attributes"}

* 获取项目级别的 SDK：

  ```java
  Sdk projectSdk = ProjectRootManager.getInstance(project).getProjectSdk();
  ```

* 获取项目级别的 SDK 名称：

  ```java
  String projectSdkName = ProjectRootManager.getInstance(project).getProjectSdkName();
  ```

* 设置项目级别的 SDK：

  ```java
  ProjectRootManager.getInstance(project).setProjectSdk(sdk);
  ```

* 设置项目级别的 SDK 名称：

  ```java
  ProjectRootManager.getInstance(project).setProjectSdkName(name, sdk.getSdkType().getName());
  ```

参阅 [项目模型](%gh-sdk-samples-master%/project_model/src/main/java/org/intellij/sdk/project/model/ProjectSdkAction.java) 代码示例以更熟悉 SDK 操作工具集。

### 可用的 SDK {id="available-sdks"}

[`ProjectJdkTable`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/projectRoots/ProjectJdkTable.java) 可用于查询和修改已配置的 SDK。

### 工作与自定义 SDK {id="working-with-a-custom-sdk"}

要创建一个自定义 SDK，需提供一个继承自 [`SdkType`](%gh-ic%/platform/lang-core/src/com/intellij/openapi/projectRoots/SdkType.java) 的类，并留空 `saveAdditionalData()`
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.sdkType"/></include> 中注册它。

为使 SDK 设置持久化，需重写 `setupSdkPaths()` 并通过 `modificator.commitChanges()` 保存设置：

```java

@Override
public boolean setupSdkPaths(@NotNull Sdk sdk, @NotNull SdkModel sdkModel) {
  SdkModificator modificator = sdk.getSdkModificator();
  modificator.setVersionString(getVersionString(sdk));
  modificator.commitChanges(); // save
  return true;
}
```

为了让用户选择一个 SDK，请参阅 [`ProjectJdksEditor`](%gh-ic%/java/idea-ui/src/com/intellij/openapi/projectRoots/ui/ProjectJdksEditor.java)。

然而，在非 IntelliJ IDEA 的 IDE 中使用 "SDK" 并不被推荐。
尽管 "SDK" 在大多数 JetBrains 产品中可用，但 `ProjectJdksEditor` 仅适用于 Java，使得围绕 "SDK" 的操作变得困难。
管理 "SDK" 设置的推荐方式是创建一个 [`CustomStepProjectGenerator`](%gh-ic%/platform/lang-impl/src/com/intellij/ide/util/projectWizard/CustomStepProjectGenerator.java) 实现，并将设置保存到 [`PersistentStateComponent`](persisting_state_of_components.md) 中。

## 协助设置 SDK {id="assisting-in-setting-up-an-sdk"}

通过通知用户设置 SDK 可帮助他们更快地使用插件。
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectSdkSetupValidator"/></include> 注册一个实现
[`ProjectSdkSetupValidator`](%gh-ic%/platform/lang-impl/src/com/intellij/codeInsight/daemon/ProjectSdkSetupValidator.java)
以在用户缺少 SDK 时通知他们。

以下是一个简化示例，当用户打开一个 "DemoFileType" 时，检查项目中是否已配置了 "DemoSdk" 的实例：

```kotlin
internal class DemoProjectSdkSetupValidator : ProjectSdkSetupValidator {
  override fun isApplicableFor(project: Project, file: VirtualFile): Boolean {
    return file.fileType == DemoFileType
  }

  override fun getErrorMessage(project: Project, file: VirtualFile): String? {
    if (ProjectJdkTable.getInstance().getSdksOfType(DemoSdkType.getInstance()).isEmpty()) {
      return "No DemoSdks are configured for this project!"
    }
    return null
  }

  override fun getFixHandler(project: Project, file: VirtualFile):
        EditorNotificationPanel.ActionHandler {
    return SdkPopupFactory.newBuilder()
        .withProject(project)
        .withSdkTypeFilter { it is DemoSdkType }
        .updateSdkForFile(file)
        .buildEditorNotificationPanelHandler()
  }
}
```

在 `DemoProjectSdkSetupValidator` 内部：

* `isApplicableFor()` 检查在运行验证时应满足的条件。
* `getErrorMessage()` 执行验证，并在验证失败时返回适当错误信息。
* 如果验证成功，则应返回 null。
* `getFixHandler()` 返回一个 `EditorNotificationPanel.ActionHandler`，使用户能够执行快速修复以解决验证问题。

> `ProjectSdkSetupValidator` 在基于 IntelliJ 平台的 IDE（如 PyCharm）中将无法使用。
> 在此类情况下，注册 [`EditorNotificationProvider`](%gh-ic%/platform/platform-api/src/com/intellij/ui/EditorNotificationProvider.java) 的实现。
> 通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorNotificationProvider"/></include> 注册，并重写 `createNotificationPanel()` 方法以包含所需的条件和面板设置。
>
{style="warning"}
