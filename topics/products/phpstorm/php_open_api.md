<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PHP Open API

<link-summary>PHP Open API 简介。</link-summary>

## 在 plugin.xml 中的依赖 {id="dependency-in-pluginxml"}

```xml
<depends>com.jetbrains.php</depends>
```

## PHP PSI

`com.jetbrains.php.lang.psi.elements.*;`

## 工具类 {id="utility-classes"}

### `PhpFilePathUtils`

`com.jetbrains.php.lang.psi.elements.impl.PhpFilePathUtils` 包含用于从 PSI 元素处理路径的辅助方法。

- `getFileName()` 从 PSI 元素返回路径的常量字符串表示。

    例如，对于表达式：

    ```php
    // in file: /bin/folder/file.php
    __DIR__ . "/file2.php";
    ```

    它返回 `"/bin/folder/file2.php"`。

    注意，作为参数传递的元素可以包含任何可以静态求值为常量的表达式。

- `getReferences()` 从 PSI 元素返回所有路径引用。

    结合使用此方法与
    [PsiReferenceContributor](%gh-ic%/platform/core-api/src/com/intellij/psi/PsiReferenceContributor.java)
    你可以在特定上下文中为字符串字面量添加自动补全。
    例如，如果某些 PHP 函数接受路径参数，插件可以在用户编写参数时提供路径补全。

    注意，PhpStorm 会自动为包含 `__DIR__` 或 `dirname(__FILE__)` 函数调用的连接表达式添加引用。

## PHP 扩展点 {id="php-extension-points"}

> 请参阅 [](php_extension_point_list.md) 以获取完整列表。
>
{style="note"}
