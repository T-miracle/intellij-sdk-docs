<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 自定义插件仓库

<link-summary>创建除 JetBrains Marketplace 之外的自定义插件仓库。</link-summary>

<tldr>

**产品帮助**：[仓库设置](https://www.jetbrains.com/help/idea/managing-plugins.html#repos)

</tldr>

> [IDE 配置器](https://www.jetbrains.com/ide-services/ide-provisioner/) 内置了一个本地插件仓库，允许在组织内部选择特定插件进行审批。
> 它还支持在组织内部上传和分发私有插件，以及从互联网上获取任何公开可用的插件。
>
{title="JetBrains IDE Services: IDE Provisioner"}

要使用除 [JetBrains Marketplace](https://plugins.jetbrains.com) 之外的插件仓库，请执行以下步骤：

<procedure title="配置自定义插件仓库">

1. 在用于自定义仓库的 HTTPS Web 服务器上创建并维护一个 <path>updatePlugins.xml</path><sup>1</sup> 文件。
   该文件描述了自定义仓库中所有可用插件及其下载 URL。
2. 将插件分发的 JAR/ZIP 文件上传到 HTTPS Web 服务器。
   该服务器可以是用于自定义仓库的同一服务器，也可以是另一台 HTTPS Web 服务器。
3. 将自定义仓库的 URL 添加到 JetBrainsIDE [仓库设置](https://www.jetbrains.com/help/idea/managing-plugins.html#repos) 中。

<sup>1</sup> <path>updatePlugin.xml</path> 的文件名并不固定，可以使用其他名称。

</procedure>

> Gradle 插件 [IntelliJ 插件上传器](https://github.com/brian-mcnamara/plugin_uploader) 可用于自动化部署。
>
{title="自动部署"}

为了避免私有插件与托管在 JetBrains Marketplace 上的插件发生冲突，组织可以 [预留插件 ID](https://plugins.jetbrains.com/docs/marketplace/reserved-plugin-ids.html)。

为了提供自定义认证，需实现 [`PluginRepositoryAuthProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/plugins/auth/PluginRepositoryAuthProvider.java)
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.pluginRepositoryAuthProvider"/></include> 中注册。

## 在 `updatePlugins.xml` 文件中描述插件 {id="describing-plugins-in-updatepluginsxml-file"}

每个自定义插件仓库必须至少有一个 <path>updatePlugins.xml</path> 文件，用于描述每个托管插件的最新可用版本。
<path>updatePlugins.xml</path> 文件中的描述信息被 JetBrains IDE 用于根据标识符、IDE 版本和插件版本等属性定位插件。
这些属性由 JetBrains IDE 显示，以帮助用户选择或升级插件。
描述文件还告知 JetBrains IDE 如何下载插件本身。

自定义插件仓库的 <path>updatePlugins.xml</path> 文件由仓库管理员构建并维护。
如果自定义仓库的消费者使用了多个版本的 JetBrainsIDE，则可能需要多个 <path>updatePlugins.xml</path> 文件。
例如，<path>updatePlugins-182.xml</path>、<path>updatePlugins-183.xml</path> 分别对应 IntelliJ IDEA2018.2和2018.3版本。
每个 <path>updatePlugins-*.xml</path> 文件将有一个唯一的URL，该URL会被添加到 JetBrainsIDE 的 [仓库设置](https://www.jetbrains.com/help/idea/managing-plugins.html#repos) 中。

### `updatePlugins.xml` 文件格式 {id="format-of-updatepluginsxml-file"}

<path>updatePlugins.xml</path> 文件的格式只是一个描述每个插件的顺序元素列表：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
The <plugins> element (required) contains the description of the plugins
available at this repository.
-->
<plugins>
  <!--
  Each <plugin> element (required) describes one plugin in the repository.
  Attributes:
   - "id" (required) - used by JetBrains IDEs to uniquely identify
     a plugin. Must match <id> in the plugin.xml file.
   - "url" (required) - URL to download the plugin JAR/ZIP file.
     Must be HTTPS.
   - "version" (required) - version of this plugin. Must match <version>
     in the plugin.xml file.
  -->
  <plugin
          id="fully.qualified.id.of.this.plugin"
          url="https://mycompany.example.com/my_repo/my_plugin.jar"
          version="major.minor.update">
    <!--
    The <idea-version> element (required) must match the same element
    in the plugin.xml file.
    -->
    <idea-version since-build="181.3" until-build="191.*"/>
  </plugin>
  <plugin
          id="id.of.different.plugin"
          url="https://othercompany.example.com/other_repo/other_plugin.jar"
          version="major.minor">
    <idea-version since-build="181.3" until-build="191.*"/>
  </plugin>
  <!-- And so on for other plugins... -->
</plugins>
```

**注意：**

* <path>updatePlugins.xml</path> 文件必须包含至少一个 `<plugin>` 元素。
* 一个插件 `id` 在 <path>updatePlugins.xml</path> 文件中只能出现一次。
* 具有相同 `id` 但不同 `idea-version` 属性的多个插件必须拆分为不同的 <path>updatePlugins-*.xml</path> 文件。
  请求的IDE版本作为 `build` 参数传递，可用于服务器端过滤。

### 可选 `updatePlugin.xml` 元素 {id="optional-updatepluginxml-elements"}

<tldr>

**引用**: [](plugin_configuration_file.md)

</tldr>

在插件安装期间，IDE 会读取插件 JAR/ZIP 文件，并随后显示有关插件的更多信息。
在某些情况下，<path>updatePlugins.xml</path> 中包含的额外信息可能有助于用户在 [浏览自定义插件仓库](https://www.jetbrains.com/help/idea/managing-plugins.html#repos) 时选择插件。
决定哪些元素应包含在文件中的决策取决于插件和仓库消费者。
建议避免添加不必要的元素，因为它们需要与每个插件的 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件同步。

额外的候选元素：

<table>
    <tr>
        <td>
            元素
        </td>
        <td>
            影响 &amp; 要求
        </td>
    </tr>
    <tr>
        <td>
            <code-block lang="XML">
                &lt;name>
                  My Plugin Name
                &lt;/name>
            </code-block>
        </td>
        <td>
            <p>默认情况下，插件 JAR/ZIP 文件的名称在安装前会显示。</p>
            <p>使用 <code>&lt;name></code> 元素显示插件的名称。</p>
            <p>内容应与插件的 <a href="plugin_configuration_file.md#idea-plugin__name"><code>&lt;name></code></a> 元素内容在 <path>plugin.xml</path> 文件中一致，以避免混淆。</p>
        </td>
    </tr>
    <tr>
        <td>
            <code-block lang="XML">
                &lt;description>
                  My plugin is awesome
                &lt;/description>
            </code-block>
        </td>
        <td>
            <p>默认情况下，安装前不会显示插件的描述。</p>
            <p>使用 <code>&lt;description></code> 元素将导致在安装前显示描述。</p>
            <p>内容应与插件的 <a href="plugin_configuration_file.md#idea-plugin__description"><code>&lt;description></code></a> 元素内容在 <path>plugin.xml</path> 文件中一致，以避免混淆。</p>
            <p>可选地，如果描述需要包含 HTML 标签，可以使用包裹的 <code>&lt;![CDATA[ ]]></code> 元素。</p>
        </td>
    </tr>
    <tr>
        <td>
            <code-block lang="XML">
                &lt;change-notes>
                  Added cool feature
                &lt;/change-notes>
            </code-block>
        </td>
        <td>
            <p>默认情况下，安装前不会显示插件的变更说明。</p>
            <p>使用 <code>&lt;change-notes></code> 元素将导致在安装前显示变更说明。</p>
            <p>内容应与插件的 <a href="plugin_configuration_file.md#idea-plugin__change-notes"><code>&lt;change-notes></code></a> 元素内容在 <path>plugin.xml</path> 文件中一致，以避免混淆。</p>
            <p>可选地，如果变更说明需要包含 HTML 标签，可以使用包裹的 <code>&lt;![CDATA[ ]]></code> 元素。</p>
        </td>
    </tr>
    <tr>
        <td>
            <code-block lang="XML">
                &lt;depends>
                  dependency.plugin.id
                &lt;/depends>
            </code-block>
        </td>
        <td>
            <p>在 <code>&lt;depends></code> 元素中添加插件依赖，如果该依赖插件在 IDE 中已安装但被禁用，则会提示用户是否启用该依赖插件。
            一个插件可以指定多个 <code>&lt;depends></code> 元素。</p>
            <p>插件条目只应列出插件的 <path>plugin.xml</path> 文件中通过 <a href="plugin_configuration_file.md#idea-plugin__depends"><code>&lt;depends></code></a> 元素声明的其他插件依赖项。
            <code>optional</code> 和 <code>config-file</code> 属性会被忽略，不应指定。</p>
        </td>
    </tr>
</table>
