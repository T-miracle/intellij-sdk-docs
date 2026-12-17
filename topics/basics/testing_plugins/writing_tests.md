<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 编写测试

<link-summary>实现测试的介绍。</link-summary>

<include from="testing_plugins.md" element-id="testSamples"/>

<include from="tests_and_fixtures.md" element-id="testFrameworkDependencies"/>

在大多数情况下，一旦必要的文件被复制到测试项目并加载到内存编辑器中，编写测试本身通常涉及调用插件代码，且对测试框架的依赖较少。

然而，对于许多常见情况，框架提供了辅助方法，可以简化测试过程：
* `type()` 模拟在内存编辑器中输入单个字符或字符串。
* `performEditorAction()` 模拟在内存编辑器上下文中执行某个操作。
* `complete()` 模拟代码补全的调用，并返回补全列表中显示的查找元素列表（或 `null` 如果补全没有建议或仅有一个被自动插入的建议）。
* `findUsages()` 模拟调用“查找使用”操作，并返回找到的使用情况。
* `findSingleIntention()` 与 `launchAction()` 结合，模拟具有指定名称的意图操作或检查快速修复的调用。
* `renameElementAtCaret()` 或 `rename()` 可模拟重命名重构的执行。

通过使用 `checkResultByFile()` 方法来比较执行操作的实际结果与预期结果。
包含预期结果的文件也可包含 [标记](test_project_and_testdata_directories.md#special-markup) 以指定预期光标位置或选中文本范围。
假设被测试的操作会修改多个文件（例如项目范围的重构）。
此情况下，使用 `PlatformTestUtil.assertDirectoriesEqual()` 比较测试项目下整个目录与预期输出。

参阅 [有用类](testing_faq.md#useful-classes) 以了解其他常见的测试功能。
