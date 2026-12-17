<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 文件和代码模板

<link-summary>文件模板允许生成包含重复文本和模式的文件及代码片段。</link-summary>

<tldr>

**产品帮助**：[文件和代码模板](https://www.jetbrains.com/help/idea/settings-file-and-code-templates.html)，[文件模板](https://www.jetbrains.com/help/idea/using-file-and-code-templates.html)，[包含多个文件的模板](https://www.jetbrains.com/help/idea/templates-with-multiple-files.html)

</tldr>

_文件模板_ 机制允许生成包含重复文本和模式的文件及代码片段。
其主要目的是通过自动生成样板代码，减轻用户不必要的手动工作。

文件模板可用于创建包含预定义内容的新项目文件，例如特定文件类型和上下文下的代码骨架或许可证头。
例如，当在 IntelliJ IDEA 中创建一个新的 Java 类时，文件中已包含一个带有指定名称且空体的类声明。
文件模板不仅限于创建单个文件。
可以一次性创建用于一组相关文件的 [包含子文件/多个文件的模板](https://www.jetbrains.com/help/idea/templates-with-multiple-files.html)，包括 例如、模型、视图和控制器类，在 MVC 框架中。

另一个使用场景是根据代码意图和修复生成代码片段，例如在现有测试类中添加测试方法，或为缺少的接口方法实现提供快速修复。

由于文件模板基于 [Apache Velocity](https://velocity.apache.org/)，其内容并非静态。
模板可以包含基于上下文的动态部分，例如项目或包名，创建实体的名称，作者数据等。
也可以创建自定义属性，并用所需的值填充它们。

所有列出的文件模板内容都可以在 IDE 设置中编辑，以便用户根据自身需求进行调整。

这些部分描述了如何在插件中添加文件和代码模板及其相关构建模块：
* [](providing_file_templates.md)
* [](using_file_templates.md)
