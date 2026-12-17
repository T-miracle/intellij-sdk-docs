<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle Grammar-Kit 插件

<link-summary>Gradle Grammar-Kit 插件可自动化生成自定义语言的词法分析器和语法分析器，当使用 Grammar-Kit 时。</link-summary>

<tldr>

**当前版本**：%gradle-grammar-kit-plugin-version%

**GitHub**: [发布版本与变更日志](https://github.com/JetBrains/gradle-grammar-kit-plugin/releases), [问题跟踪器](https://github.com/JetBrains/gradle-grammar-kit-plugin/issues)

</tldr>

[Gradle Grammar-Kit 插件](https://github.com/JetBrains/gradle-grammar-kit-plugin) 可自动化生成词法分析器和语法分析器，以支持为基于 IntelliJ 的 IDE 开发 [自定义语言](custom_language_support.md) 插件，当使用 [语法工具包](https://github.com/JetBrains/Grammar-Kit) 时。

> 该插件不支持两阶段生成。
> 因此，它不支持方法混入。
>
{style="note" title="已知限制"}

> 请参阅 [CONTRIBUTING](https://github.com/JetBrains/gradle-grammar-kit-plugin/blob/master/CONTRIBUTING.md) 了解如何提交反馈并为该项目做出贡献。
>
> 在访问 [问题跟踪器](https://github.com/JetBrains/gradle-grammar-kit-plugin/issues) 之前，请确保同时更新插件和 Gradle 至最新版本。

## 用法 {id="usage"}
要在基于 Gradle 的项目中启用此插件，请在 Gradle 构建脚本的 `plugins` 部分注册插件：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
  id("org.jetbrains.grammarkit") version "%gradle-grammar-kit-plugin-version%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
  id "org.jetbrains.grammarkit" version "%gradle-grammar-kit-plugin-version%"
}
```

</tab>
</tabs>

> 该项目需要 Gradle 7.4 或更高版本。
> 然而，建议使用最新版本的 Gradle。
> 参阅 [Gradle 安装](https://gradle.org/install/) 指南。
>
{title="最低 Gradle 版本"}

## 配置 {id="configuration"}

参阅下方的 [](#usage-examples)。

### Grammar-Kit 扩展 {id="grammar-kit-extension"}
在应用 Gradle Grammar-Kit 插件后，可以使用 `grammarKit` 扩展来配置插件及所提供的任务的通用设置。

> 在大多数情况下，显式配置可以省略。
>
{style="tip"}

**示例：**

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
grammarKit {
  jflexRelease.set("1.7.0-1")
  grammarKitRelease.set("2021.1.2")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
grammarKit {
  jflexRelease = "1.7.0-1"
  grammarKitRelease = "2021.1.2"
}
```

</tab>
</tabs>


#### grammarKitRelease
{#grammar-kit-extension-grammarkitrelease}

要使用的 [语法工具包](https://github.com/JetBrains/Grammar-Kit) 的发布版本。

{type="narrow"}
类型
: `String`

默认值
: `2022.3.2`


#### jflexRelease
{#grammar-kit-extension-jflexrelease}

IntelliJ 平台 API 的一个已修补的 JFlex 版本，用于生成 [JFlex 的分支](https://github.com/JetBrains/intellij-deps-jflex) 词法分析器。

{type="narrow"}
类型
: `String`

默认值
: `1.9.2`


#### intellijRelease
{#grammar-kit-extension-intellijrelease}

一个可选的 IntelliJ IDEA 版本，用于构建 [`GenerateParser`](#generateparser-task) 和 [`GenerateLexer`](#generatelexer-task) 任务的类路径。

如果提供了，[`grammarKitRelease`](#grammar-kit-extension-grammarkitrelease) 和 [`jflexRelease`](#grammar-kit-extension-jflexrelease) 属性将被忽略，因为两个依赖项都将从给定的 IntelliJ IDEA 发布中提供。

{type="narrow"}
类型
: `String`

默认值
: `null`


## 任务 {id="tasks"}

### generateLexer
{#generatelexer-task}

`generateLexer` 任务会为给定的语法生成一个词法分析器。

以下部分描述了任务配置选项。
参阅 [](#grammar-kit-extension) 以了解常见的配置。

#### sourceFile
{#tasks-generatelexer-source}

用于生成词法分析器的源 <path>.*flex</path> 文件。

{type="narrow"}
必填
: 是

类型
: `String`


#### targetOutputDir
{#tasks-generatelexer-targetOutputDir}

生成词法分析器的目标目录路径。

{type="narrow"}
必填
: 是

类型
: `String`



#### 框架 {id="tasks-generatelexer-skeleton"}
{#tasks-generatelexer-skeleton}

一个可选的路径，用于指定生成词法分析器时使用的骨架文件。
该路径将作为 `--skel` 选项提供。
默认情况下，使用 <path>[idea-flex.skeleton](https://raw.github.com/JetBrains/intellij-community/master/tools/lexer/idea-flex.skeleton)</path> 骨架文件。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### purgeOldFiles
{#tasks-generatelexer-purgeoldfiles}

在生成词法分析器之前，从目标目录中清除旧文件。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


### generateParser
{#generateparser-task}

`generateParser` 任务为给定的语法生成解析器。

以下部分描述了任务配置选项。
参阅 [](#grammar-kit-extension) 以了解常见的配置。

#### sourceFile
{#tasks-generateparser-source}

用于生成解析器的源 <path>.bnf</path> 文件。

{type="narrow"}
必填
: 是

类型
: `String`


#### targetRootOutputDir
{#tasks-generateparser-targetrootOutputDir}

生成解析器的目标目录路径。

{type="narrow"}
类型
: `String`

默认值
: `null`


#### pathToParser
{#tasks-generateparser-pathtoparser}

生成的解析器类相对于 [`targetRootOutputDir`](#tasks-generateparser-targetrootOutputDir) 的路径。

{type="narrow"}
必填
: 是

类型
: `String`


#### pathToPsiRoot
{#tasks-generateparser-pathtopsiroot}

生成的 PSI 文件相对于 [`targetRootOutputDir`](#tasks-generateparser-targetrootOutputDir) 的路径。

{type="narrow"}
必填
: 是

类型
: `String`


#### purgeOldFiles
{#tasks-generateparser-purgeoldfiles}

在生成解析器之前，从目标目录中清除旧文件。

{type="narrow"}
类型
: `Boolean`

默认值
: `false`


## 使用示例 {id="usage-examples"}

* [CSV 编辑器](https://github.com/SeeSharpSoft/intellij-csv-validator/blob/main/build.gradle.kts)
* [Perl5 插件](https://github.com/Camelcade/Perl5-IDEA/blob/master/plugin/core/build.gradle.kts)
* [GitHub 上的 OSS 插件](https://github.com/search?q=+org.jetbrains.grammarkit+language%3AGradle++NOT+is%3Aarchived+&type=code)

## 链接 {id="links"}

* [语法工具包](https://github.com/JetBrains/Grammar-Kit)
* [IntelliJ 修补的 JFlex 源码](https://github.com/JetBrains/intellij-deps-jflex)
* [IntelliJ 修补的 JFlex](https://cache-redirector.jetbrains.com/intellij-dependencies/org/jetbrains/intellij/deps/jflex/jflex/)
