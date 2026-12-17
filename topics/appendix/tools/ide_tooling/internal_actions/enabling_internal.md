<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 启用内部模式

<link-summary>启用内部模式会启用在插件开发和问题诊断中非常有用的各类操作和工具。</link-summary>

存在一些仅在 IDE 中启用内部模式时才可见的有用工具，例如 <control>Internal Actions</control> 菜单。

<procedure title="配置内部模式">

1. 启动 IDE。
2. 从主菜单中选择 <ui-path>Help | Edit Custom Properties...</ui-path>。
   该选择会打开 <path>idea.properties</path> 文件。
   如果不存在，IDE 将提示创建一个。
3. 将以下行添加到 <path>idea.properties</path> 文件中：
   ```properties
   idea.is.internal=true
   ```

4. 保存 <path>idea.properties</path> 文件并重启 IDE。

5. 内部操作菜单现在可在 <ui-path>Tools | Internal Actions</ui-path> 中访问。

</procedure>
