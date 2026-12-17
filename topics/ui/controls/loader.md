<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 加载器

<link-summary>使用加载器的 UI 指南。</link-summary>

<tldr>

**实现**：[`AnimatedIcon.Default`](%gh-ic%/platform/ide-core/src/com/intellij/ui/AnimatedIcon.java)

**相关**: [](icons.md#animated-icons)

</tldr>

加载器用于向用户告知正在执行长时间操作。

![](loader.png){width=330}

## 何时使用 {id="when-to-use"}

遵循 [进度指示器](progress_indicators.md) 的规则。

## 使用方法 {id="how-to-use"}

加载器的界面和尺寸在所有主题中保持一致。
所有情况下均使用默认的 16&times;16 加载器。
<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
JLabel(
    "Loading...",
    AnimatedIcon.Default(),
    SwingConstants.LEFT
)
```

</tab>
<tab title="Java" group-key="java">

```java
new JLabel(
    "Loading...",
    new AnimatedIcon.Default(),
    SwingConstants.LEFT
);
```

</tab>
</tabs>



如果操作时间较长且加载器显示在空白区域，则加载器可带有标签。
在这种情况下，使用一个 [进度文本](progress_text.md) 作为标签：

![](loader_with_progress_text.png){width=597}

进程完成后立即移除加载器。

## 位置 {id="placement"}

<table style="none">

<tr>
    <td> 在一个字段内 </td>
    <td> <img src="placement_field.png" width="161"/> </td>
</tr>

<tr>
    <td colspan="2">
        <code-block lang="java">
            ExpandableTextField textField = new ExpandableTextField();
            textField.addExtension(
              Extension.create(new AnimatedIcon.Default(), null, null)
            );
        </code-block>
    </td>
</tr>

<tr>
    <td>在角落处</td>
    <td> <img src="placement_corner.png" width="32" />
    </td>
</tr>

<tr>
    <td>  在一项内容旁边 </td>
    <td> <img src="placement_item.png" width="55" /> </td>
</tr>

<tr>
    <td> 在进度文本之前 </td>
    <td> <img src="placement_progress_text.png" width="110" />
    </td>
</tr>

</table>
