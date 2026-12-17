<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 控制高亮显示

<link-summary>通过程序方式抑制编辑器中的高亮显示。</link-summary>

通过 IntelliJ 平台提供的多个机制（[语法错误](syntax_errors.md)，注解器，[代码检查](code_inspections.md)）对代码进行分析的结果，被转换为用于在编辑器中高亮显示代码的提示信息。
然而，在某些上下文中，提供的高亮信息可能是无效或不必要的。

考虑一个工具，它在构建过程中通过隐式为注解字段生成 getter 和 setter，从而允许在类实现中省略这些方法：

```java
class Person {
    @GetterSetter
    private int age;
}

// usage:
person.setAge(47); // valid at runtime
```

Java 支持在 IntelliJ IDEA 中会将上述 setter 使用情况报告为未解析的代码符号。
所生成的错误注解从 Java 语言角度来看是有效的，但在使用此类工具的项目中却是无效的。

另一个高亮代码问题的情况是 VCS 中的旧文件版本。
例如，旧版本的文件可能在不同的项目上下文中创建，且配置了其他库。
如果旧版本文件使用了当前项目未使用的库，则会导致报告虚假的代码问题。

IntelliJ 平台提供了扩展点，允许插件决定哪些高亮信息将在编辑器中显示。
为此，插件必须提供一个实现
[`HighlightInfoFilter`](%gh-ic%/platform/analysis-impl/src/com/intellij/codeInsight/daemon/impl/HighlightInfoFilter.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.daemon.highlightInfoFilter"/></include> 中注册它。
它包含一个单个方法 `accept()`，该方法应返回 `true` 如果给定的 `HighlightInfo` 应在编辑器中显示，返回 `false` 以忽略它。

**示例：**
- [`DebuggerHighlightFilter`](%gh-ic%/java/debugger/impl/src/com/intellij/debugger/engine/evaluation/DebuggerHighlightFilter.java) 禁用调试器代码编辑器中未处理异常的报告
- [`LombokHighlightErrorFilter`](%gh-ic%/plugins/lombok/src/main/java/de/plushnikov/intellij/plugin/extension/LombokHighlightErrorFilter.java) 禁用在使用 Lombok 的项目中出现的虚假正错误报告

**另请参阅：**
- [控制语法错误高亮](syntax_errors.md#controlling-syntax-errors-highlighting)
