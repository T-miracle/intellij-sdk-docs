<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 部署主题

<link-summary>在 IDE 中构建并部署主题。</link-summary>

在自定义主题插件能够 [上载至 JetBrains Marketplace](publishing_plugin.md#uploading-a-plugin-to-jetbrains-marketplace) 并被用户使用之前，应将其打包并在实际 IDE 中进行验证。

部署过程会准备一个可安装到 IDE 的插件构件。

<procedure title="部署主题插件">

1. 通过调用 <ui-path>Build | Build Project</ui-path> 或 <ui-path>Build | Build Module \$MODULE_NAME\$</ui-path> 来构建主题。
2. 通过调用 <ui-path>Build | Prepare Plugin Module \$MODULE_NAME\$ for Deployment</ui-path> 创建部署构件。

   最终生成的主题 JAR 文件将被创建在项目或模块目录中。

   在开发常规插件且指定额外依赖时，会创建一个 &nbsp;ZIP 归档文件，包含所有插件库。
3. 从磁盘 [安装](https://www.jetbrains.com/help/idea/managing-plugins.html#installing-plugins-from-disk) 新创建的 JAR 或 ZIP 文件。
4. 点击 <control>Apply</control> 按钮。
5. 在 <ui-path>Settings | Appearance & Behavior | Appearance</ui-path> 中选择主题并应用更改。

</procedure>
