<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 代码片段
{is-library="true"}

<!-- Copyright 2000-2022 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

<snippet id="runTests">

运行测试并确保其成功。

<procedure title="运行测试" collapsible="true" default-state="collapsed">

1. 打开 <control>Gradle</control> 工具窗口。
2. 选择 <control>simple_language_plugin</control> 节点。
  可能需要将其重新导入为 Gradle 项目。
3. 在 <control>simple_language_plugin</control> 下钻取到 <control>Tasks</control>、<control>verification</control>、<control>test</control> 任务。
4. 运行 <control>test</control> 任务。

结果在 <control>Run</control> 工具窗口中显示，同时也写入到 <path>simple_language_plugin/build/test-results/test</path> 目录。

如果 <control>Run</control> 工具窗口显示错误 *Test events were not received*，请执行以下操作：
1. 在 <control>Gradle</control> 工具窗口中，钻取到 <control>simple_language_plugin</control> 下的 <control>Tasks</control>、<control>build</control>、<control>clean</control> 任务。
2. 运行 <control>clean</control> 任务，该任务会删除 <path>simple_language_plugin/build</path> 目录。
3. 重新启动测试。

</procedure>

</snippet>
