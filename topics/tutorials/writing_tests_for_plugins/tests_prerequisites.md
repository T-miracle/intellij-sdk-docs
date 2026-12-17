<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 1. 测试前提条件

<link-summary>设置测试文件夹结构并模拟项目的 SDK。</link-summary>

<snippet id="custom_language_testing_tutorial_header">

> 本页面是多步骤 [](writing_tests_for_plugins.md) 教程的一部分。

</snippet>

本页面讨论如何为创建测试配置插件项目。

## 创建测试文件夹 {id="create-a-folder-for-tests"}

打开插件项目，在 <path>src</path> 目录下创建一个名为 <path>test</path> 的独立文件夹。
在 <path>test</path> 下，为测试源代码创建 <path>java</path> 文件夹，为 [测试数据文件](test_project_and_testdata_directories.md) 创建 <path>testData</path> 文件夹，并重新导入 Gradle 项目。

```plantuml
@startuml

skinparam TitleFontName JetBrains Sans
skinparam TitleFontStyle plain
skinparam TitleFontSize 16
skinparam DefaultTextAlignment left

title
  src
  |_ main
    |_ java
    |_ resources
  |_ test
    |_ java
    |_ testData
end title
@enduml
```

## 设置运行配置参数 {id="set-the-run-configuration-parameters"}

由于某些测试使用 Java 文件作为测试数据，测试需要模拟项目的 SDK。
请参阅 [](testing_faq.md#how-to-test-a-jvm-language) 部分以获取详细信息。
