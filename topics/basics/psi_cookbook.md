<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PSI 常用操作示例

<link-summary>了解如何读取、查找和修改现有语言的 PSI 元素。</link-summary>
<p id="excerpt">
本页提供了使用 PSI（程序结构接口）进行常见操作的示例。
</p>

与 [开发自定义语言插件](custom_language_support.md) 不同，它涉及对现有语言（如 Java）的 PSI 进行操作。

> 参阅 [](psi_performance.md) 部分。
>

## 通用 {id="general"}

### 如果我知道文件名但不知道路径，该如何查找该文件？ {id="how-do-i-find-a-file-if-i-know-its-name-but-don-t-know-the-path"}

[`FilenameIndex.getFilesByName()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/FilenameIndex.java)

### 如何查找某个特定 PSI 元素的使用位置？ {id="how-do-i-find-where-a-particular-psi-element-is-used"}

[`ReferencesSearch.search()`](%gh-ic%/platform/indexing-api/src/com/intellij/psi/search/searches/ReferencesSearch.java)

### 如何重命名一个 PSI 元素？ {id="how-do-i-rename-a-psi-element"}

[`RefactoringFactory.createRename()`](%gh-ic%/platform/lang-api/src/com/intellij/refactoring/RefactoringFactory.java)

### 如何触发虚拟文件的 PSI 重建？ {id="how-can-i-cause-the-psi-for-a-virtual-file-to-be-rebuilt"}

[`FileContentUtil.reparseFiles()`](%gh-ic%/platform/analysis-api/src/com/intellij/util/FileContentUtil.java)

## Java 特定 {id="java-specific"}

> 如果插件依赖 Java 功能，请参阅 [](plugin_compatibility.md#java)。
> 如果插件支持其他 JVM 语言，也请考虑使用 [UAST](uast.md)。
>
{style="note"}

### 如何查找一个类的所有继承者？ {id="how-do-i-find-all-inheritors-of-a-class"}

[`ClassInheritorsSearch.search()`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/ClassInheritorsSearch.java)

### 如何通过全限定名查找一个类？ {id="how-do-i-find-a-class-by-qualified-name"}

[`JavaPsiFacade.findClass()`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaPsiFacade.java)

### 如何通过简短名称查找一个类？ {id="how-do-i-find-a-class-by-short-name"}

[`PsiShortNamesCache.getClassesByName()`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/PsiShortNamesCache.java)

### 如何查找一个 Java 类的父类？ {id="how-do-i-find-a-superclass-of-a-java-class"}

[`PsiClass.getSuperClass()`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiClass.java)

### 如何获取 Java 类所在包的引用？ {id="how-do-i-get-a-reference-to-the-containing-package-of-a-java-class"}

[`PsiUtil.getPackageName()`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/util/PsiUtil.java)

### 如何查找重写特定方法的方法？ {id="how-do-i-find-the-methods-overriding-a-specific-method"}

[`OverridingMethodsSearch.search()`](%gh-ic%/java/java-indexing-api/src/com/intellij/psi/search/searches/OverridingMethodsSearch.java)

### 如何在指定目录中创建新的类/接口/枚举/记录？ {id="how-do-i-create-a-new-classinterfaceenumrecord-in-a-given-directory"}

[`JavaDirectoryService`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaDirectoryService.java)

### 如何在类或方法中定位特定的 Java PSI 元素？ {id="how-can-i-locate-specific-java-psi-elements-within-a-classmethod"}

扩展 [`JavaElementVisitor`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaElementVisitor.java)
或扩展 [`JavaRecursiveElementVisitor`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaRecursiveElementVisitor.java) 并重写相关方法。
传递给父 PSI 元素的 `PsiElement.accept()`（例如，[`PsiClass`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiClass.java)
或 [`PsiMethod`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/PsiMethod.java)）。

### 如何检查 JVM 库的存在？ {id="how-do-i-check-the-presence-of-a-jvm-library"}

<primary-label ref="2023.2"/>

使用来自 [`JavaLibraryUtil`](%gh-ic%/java/openapi/src/com/intellij/java/library/JavaLibraryUtil.java) 的专用（且高度缓存）方法：

- `hasLibraryClass()` 通过已知的库类 FQN 检查存在性
- `hasLibraryJar()` 使用 Maven 坐标（例如，`io.micronaut:micronaut-core`）。
