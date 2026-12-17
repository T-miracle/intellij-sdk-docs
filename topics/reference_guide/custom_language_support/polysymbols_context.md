<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Poly Symbols 上下文
<primary-label ref="2025.2"/>

<link-summary>如何使用 Poly Symbols 上下文检测来管理插件功能的启用。</link-summary>

一个良好编写插件的重要特性是，仅在需要时才启用其功能。
例如，如果用户项目中没有特定的 Web 框架，
HTML 文件中不应包含该框架相关的辅助功能。

Poly Symbols 框架提供了多种方式来检测当前上下文
并通过 `PolyContext.get(kind, ...)` 方法获取它。

对于特定的 `kind` Poly Symbol 上下文，仅检测到一个 `name`，
如果上下文 `kind` 在该位置不存在，则可以 `null`。

## 位置 - `PsiElement` 与 `VirtualFile` {id="location-psielement-vs-virtualfile"}

位置可以是 `PsiElement`，或是一个带有 `Project` 的 `VirtualFile`。
如果位置是 `PsiElement`，则可能会由 `PolyContextProvider` 检查包含文件的 PSI 树，例如用于某些导入。
如果位置是 `VirtualFile`，则不会获取 PSI 树，因此得到的上下文可能与在 `PsiElement` 位置获取的上下文不同。
这是预期的行为。
`VirtualFile` 位置用于确定解析文件的语言，因此不能使用 PSI 树。
它还必须快速，因为该位置在索引阶段被使用。

通常，编码辅助逻辑是与 `PsiElement` 协同工作的，因此应提供作为检查上下文的位置。
但请注意，文件的语言仅在检测到 `VirtualFile` 层级的上下文时才会被替换。

上下文检测的一个良好示例是 Web 框架，因为在特定位置只能使用其中一个框架。
各种 `PolyContextProvider` 扩展和上下文规则被用来确定在特定位置应启用哪个框架（Vue、Angular、React、Astro 等）。
并且每个插件都会调用 `PolyContext.get("framework", ...)` 来检查是否为其框架启用。
该框架是否已启用。

## `PolyContextProvider`

为上下文贡献最直接的方式是注册一个 [`PolyContextProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContextProvider.kt)
通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.polySymbols.context"/></include>，并重写其中一个 `isEnabled()` 方法以检测特定名称和类型的上下文，例如：

```xml
<idea-plugin>
  <extensions defaultExtensionNs="com.intellij">
    <polySymbols.context
        kind="stimulus-context" name="true"
        implementation="com.intellij.stimulus.context.StimulusContextProvider"/>
  </extensions>
</idea-plugin>
```

例如，`StimulusContextProvider` 可以检查文件中的 JavaScript 导入，以判断文件中是否需要额外的 Stimulus 支持。
结果应被缓存，因为 `PolyContextProvider` 方法被频繁调用。

```kotlin
class StimulusContextProvider : PolyContextProvider {
  override fun isEnabled(file: PsiFile): Boolean {
    if (file is HtmlCompatibleFile) {
      return CachedValuesManager.getCachedValue(file) {
        CachedValueProvider.Result.create(hasStimulusImport(file), file)
      }
    }
    return super.isEnabled(file)
  }
}
```

可以通过以下方式检查上下文的存在：

```kotlin
PolyContext.get("stimulus-context", psiElement) == "true"
```

`PolyContextProvider` 也可以阻止上下文被检测到。
在这种情况下，应重写 `isForbidden` 方法。
为了防止某种特定类型的上下文，使用 `any` 作为名称，例如：

```xml
<idea-plugin>
  <extensions defaultExtensionNs="com.intellij">
    <polySymbols.context
        kind="framework" name="any"
        implementation="com.intellij.python.js.PyTemplatesWebContextBlocker"/>
  </extensions>
</idea-plugin>
```

在这个示例中，`PyTemplatesWebContextBlocker` 可以检查项目是否在位置中启用了任何 Python 模板引擎
并禁止 `framework` 上下文禁用与 例如 冲突的 Web 框架支持，例如 Angular 或 Vue，这些与 Blade 支持冲突。

## 上下文规则 {id="context-rules"}

`PolyContextProvider` 使用起来简单直接，但效率不高。
当多个提供者查找相似信息时，会重复大量计算，影响 IDE 整体性能。
一个典型例子是多个提供者查找某个包管理器依赖（如 Node 包、Ruby Gem、Maven 或 Gradle 依赖等）。
为了优化这种查找，可以提供上下文规则。

### 具有上下文规则的 Web 类型 {id="web-types-with-context-rules"}

通过一个 [Web 类型](polysymbols_web_types.md) 文件可以提供上下文规则。
应指定一个顶层属性 `context-config`，e.g：

```json
{
  "$schema": "https://json.schemastore.org/web-types",
  "name": "vue-store-contexts",
  "version": "0.0.0",
  "contexts-config": {
    "vue-store": {
      "vuex": {
        "enable-when": {
          "node-packages": [
            "vuex"
          ],
          "ide-libraries": [
            "vuex"
          ]
        }
      },
      "pinia": {
        "enable-when": {
          "node-packages": [
            "pinia"
          ]
        }
      }
    }
  }
}
```

在 `contexts-config` 下的第一级属性是上下文 `kind` 的名称。
下一级属性是提供 `enable-when` 和 `disable-when` 规则的上下文 `name`。

在 2024.2 版本之前的 IDE 中，仅支持已弃用的语法，其中在 `contexts-config` 下的第一级属性是上下文 `name`。
且上下文类型需要通过 `kind` 属性指定，例如：

```json
{
  "$schema": "https://json.schemastore.org/web-types",
  "name": "vue-store-contexts",
  "version": "0.0.0",
  "contexts-config": {
    "vuex": {
      "kind": "vue-store",
      "enable-when": {
        "node-packages": [
          "vuex"
        ],
        "ide-libraries": [
          "vuex"
        ]
      }
    },
    "pinia": {
      "kind": "vue-store",
      "enable-when": {
        "node-packages": [
          "pinia"
        ]
      }
    }
  }
}
```

支持的 `enabled-when` 规则包括：
- `file-extensions`- 文件扩展名，不包含前导 `.`
- `file-name-patterns`- 文件名正则表达式模式
- `ide-libraries`- IDE 中预配置的 JavaScript 库用户名称
- `project-tool-executables`- 项目中存在的工具可执行文件名称，即在 `node_modules/.bin` 中
- `node-packages`- Node.js 包依赖的名称
- `ruby-gems`- Ruby gem 的名称

对于 `disable-when` 支持的规则是：
- `file-extensions`- 文件扩展名，不包含前导 `.`
- `file-name-patterns`- 文件名正则表达式模式

#### 上下文接近性 {id="context-proximity"}

在处理规则时，对于每个规则匹配，都会计算一个接近度分数。
分数越低，表示匹配位置越接近。
例如，`file-extensions` 和 `file-name-patterns` 的匹配具有接近度 `0.0`，这意味着是完全匹配。
`ide-libraries` 或 `ruby-gems` 的匹配值为 `Double.MAX_VALUE`，
因为它们在项目或模块级别上匹配。

而 `node-packages` 规则会考虑文件系统的布局以及依赖关系的重要性，
因为它在 `VirtualFile` 位置的目录层次结构中查找 `package.json` 文件。
如果 `package.json` 文件与 `VirtualFile` 位置在同一目录中，则其基础接近度得分为 `0.0`，
如果在父目录中，则基础得分为 `1.0`，等等。
接下来，会将依赖关系的重要性加到基础得分上：
- `peerDependecies` - `0.1`
- `bundledDependencies` - `0.2`
- `dependencies` - `0.3`
- `optionalDependencies` - `0.4`
- `devDependencies` - `0.5`
- 在 `node_modules` - `0.6` 中发现间接依赖

在所有规则处理完成后，上下文 `kind` 会被分配具有最低匹配亲和度的 `name`。

#### 发布 Web 类型 {id="shipping-web-types"}

插件可通过扩展点指向文件来嵌入 Web 类型：

```xml
<idea-plugin>
  <extensions defaultExtensionNs="com.intellij">
    <polySymbols.webTypes
        source="web-types/vue-store-contexts@0.0.0.web-types.json"
        enableByDefault="true"/>
  </extensions>
</idea-plugin>
```

Web 类型旨在与包管理器依赖相关联，因此其名称应与包依赖相匹配。
然而，在这种情况下，文件仅贡献一些上下文规则，这些规则与任何依赖无关，因此文件可以具有任意名称。
目前仅支持 Node Package Manager，且必须加载 JavaScript 插件，扩展点才能生效。
未来应增加对其他包管理器的支持，使得扩展点在无需加载 JavaScript 插件的情况下也能正常工作。

如果上下文规则与某些 NPM 依赖项的存在相关联，请使用依赖项名称，并选择 Web Types 被加载所需的最低版本。

如果上下文规则应始终加载，则可为依赖项使用任意名称（最好不被任何依赖项使用），并将 `enableByDefault` 属性设置为 `true`。

### `PolyContextRulesProvider`

上下文规则也可以通过 [`PolyContextRulesProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContextRulesProvider.kt) 动态提供。

为此，需注册一个 [`PolySymbolQueryConfigurator`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/query/PolySymbolQueryConfigurator.kt)
通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.polySymbols.queryConfigurator"/></include> 并实现 `getContextRulesProviders()`。
重要的是结果必须稳定，
因为规则中的任何意外变更都将导致项目重新扫描、所有缓存被清除以及代码分析重启。

## `.ws-context` 文件 {id="ws-context-file"}
<primary-label ref="2024.1"/>

> `.ws-context` 文件的支持自 2024.1.2 版本起可用。

用户可通过一个 `.ws-context` JSON 文件强制设置上下文，例如：

```json
{
  "framework": "vue",
  "angular-template-syntax": "V_2",
  "src/**/app/**": {
    "framework": null,
    "app.component.html" : {
      "framework": "angular",
      "angular-template-syntax": "V_17"
    }
  },
  "src/**/p*-editor/*.html" : {
    "framework" : "angular"
  }
}
```

文件中支持两种类型的属性：
- `<context kind>` -> `<context name>`
- `<GLOB path>` → 上下文详情对象

路径可以嵌套以简化表达。
GLOB 路径的最后一个段是文件名模式，仅支持 `*` 通配符。
如果最后一个段是 `**`，则匹配所有嵌套的目录和文件。
顶层上下文属性默认具有 `/**` 模式。

当多个模式匹配同一文件名时，采用以下选择策略：

1. 选择路径段数最多（排除 `**` 段）的模式。
2. 选择具有文件名模式（即不以 `**` 或 `/` 结尾）的模式。
3. 选择定义顺序更早的模式。

## `PolyContextSourceProximityProvider`

[`PolyContextSourceProximityProvider`](%gh-ic%/platform/polySymbols/src/com/intellij/polySymbols/context/PolyContextSourceProximityProvider.kt) 允许为上下文规则提供评估逻辑。
在集成包管理器或具有定义全局库能力的语言时应使用它。
提供者应通过 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.polySymbols.contextSourceProximityProvider"/></include> 注册。

提供者需要重写一个单一方法 — `calculateProximity()`。
当 `sourceKind` 参数满足提供者的要求时，应计算由 `sourceNames` 提供的每个源的 [接近性](#context-proximity)。
例如，在支持包管理器时，若该方法被调用且 `sourceKind` 为一个具有适当名称的 `PackageManagerDependency`，
提供者应计算通过 `sourceNames` 参数提供的每个依赖项的 [接近性](#context-proximity)。
`Result` 对象还包含一个 `modificationTrackers` 字段集，用于跟踪缓存结果何时应重新计算。
尽可能减少追踪器数量，并尽可能少地刷新缓存，因为结果会用于每次调用 `PolyContext.get()` 方法。

