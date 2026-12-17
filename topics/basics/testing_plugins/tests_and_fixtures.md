<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 测试与测试夹具（Fixture）

<link-summary>实现测试的主要方法。</link-summary>

<include from="testing_plugins.md" element-id="testSamples"/>

IntelliJ 平台测试基础设施不依赖于任何特定的测试框架。
实际上，IntelliJ IDEA 团队使用 [JUnit](https://junit.org)、[TestNG](https://testng.org) 和 [Cucumber](https://cucumber.io/) 来测试项目的不同部分。
然而，大多数测试是使用 JUnit 3 编写的。

编写测试时，你可以选择使用一个标准的基类来执行测试设置，或者使用一个测试夹具 类，将设置工作交给测试本身，并不将其绑定到特定的测试框架。

<snippet id="testFrameworkDependencies">

> 对于使用 IntelliJ Platform Gradle Plugin 的平台夹具测试，需显式声明所有必需的 [测试框架依赖项](tools_intellij_platform_gradle_plugin_dependencies_extension.md#testing)。
> 这不适用于内置 `testUi` 源集合中的 Starter/Driver UI 测试，其测试框架依赖项会自动配置。
>
{title="配置测试框架（2024.2 及更高版本）"}

</snippet>

采用前一种方法时，使用诸如 [`BasePlatformTestCase`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/BasePlatformTestCase.java) 这样的类。

采用后一种方法时，使用 [`IdeaTestFixtureFactory`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/IdeaTestFixtureFactory.java) 来为测试环境创建夹具实例。
从测试框架使用的测试设置方法中调用夹具创建和设置方法。
