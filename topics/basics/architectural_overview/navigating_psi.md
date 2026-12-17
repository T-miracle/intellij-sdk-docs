<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 在 PSI 中导航

<link-summary>导航 PSI 树元素以查找关于父元素或子元素所需的信息。</link-summary>

导航 PSI 有三种主要方式：
1. **自顶向下**：存在一个 PSI 文件或其他更高层级的元素（例如，一个方法），任务是查找所有满足指定条件的元素（例如，所有变量声明）。
2. **自底向上**：在 PSI 树中的某个特定位置（例如，光标所在元素），任务是了解其上下文信息（例如，该元素在何处声明）。
3. **引用**：从元素的使用处（例如如方法调用）导航到其声明处（被调用的方法），并可反向导航。
引用在 [单独主题](psi_references.md) 中有详细描述。

## 自顶向下导航 {id="top-down-navigation"}

执行自顶向下导航最常见的方法是使用一个 [访问者](https://en.wikipedia.org/wiki/Visitor_pattern)。
要使用访问者，创建一个类（通常是一个匿名内部类），该类继承基础访问者类并重写处理感兴趣元素的方法，然后将访问者实例传递给 `PsiElement.accept()`。

访问者的基础类是语言特定的。
例如，要处理 Java 文件中的元素，应扩展 [`JavaRecursiveElementVisitor`](%gh-ic%/java/java-psi-api/src/com/intellij/psi/JavaRecursiveElementVisitor.java)，并重写对应于感兴趣 Java 元素类型的 方法。

以下代码片段展示了如何使用访问者来查找所有 Java 局部变量声明：

```java
file.accept(new JavaRecursiveElementVisitor() {
  @Override
  public void visitLocalVariable(@NotNull PsiLocalVariable variable) {
    super.visitLocalVariable(variable);
    System.out.println("Found a variable at offset " +
         variable.getTextRange().getStartOffset());
  }
});
```

在许多情况下，也可以使用更具体的 API 来实现自顶向下的导航。
例如，访问者可以收集 Java 类中的所有方法，但更简单的方法是调用 `PsiClass.getMethods()`。

[`PsiTreeUtil`](%gh-ic%/platform/core-api/src/com/intellij/psi/util/PsiTreeUtil.java) 包含一系列通用的、与语言无关的 PSI 树导航函数，其中一些（例如，`findChildrenOfType()`）执行自底向上的导航。

## 自底向上导航 {id="bottom-up-navigation"}

自底向上导航的起点可以是 PSI 树中的某个特定元素（例如，引用解析的结果），也可以是一个偏移量。
为了在给定偏移量处找到 PSI 元素，调用 `PsiFile.findElementAt()`。
该方法返回树的最底层元素（例如，标识符），因此需要向上遍历树以确定更广泛的上下文。

大多数情况下，自底向上导航是通过调用 `PsiTreeUtil.getParentOfType()` 来完成的。
该方法会向上遍历树，直到找到指定类型的元素为止。
例如，要查找包含的方法，调用 `PsiTreeUtil.getParentOfType(element, PsiMethod.class)`。

在某些情况下，也提供了特定的导航方法。
例如，要查找包含某个方法的类，调用 `PsiMethod.getContainingClass()`。

以下代码片段展示了这些调用如何一起使用：

```java
PsiFile psiFile = anActionEvent.getData(CommonDataKeys.PSI_FILE);
PsiElement element = psiFile.findElementAt(offset);
PsiMethod containingMethod = PsiTreeUtil.getParentOfType(element, PsiMethod.class);
PsiClass containingClass = containingMethod.getContainingClass();
```

请参阅 [代码示例](%gh-sdk-samples-master%/psi_demo/src/main/java/org/intellij/sdk/psi/PsiNavigationDemoAction.java) 了解实际导航过程。
