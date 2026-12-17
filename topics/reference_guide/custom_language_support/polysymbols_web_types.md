<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Web Types
<primary-label ref="2025.2"/>

<link-summary>通过 Web Types JSON 文件提供静态定义的 Poly Symbol。</link-summary>

Web Types 是一种 JSON 元数据格式，可方便地贡献静态定义的 Poly Symbol。
JSON Web Types 详细模式可访问
[请参阅此链接](https://github.com/JetBrains/web-types/blob/master/schema/web-types.json).
该格式本身是开源且与 IDE 无关的。
然而，目前它主要被 JetBrains IDEs 积极使用。

原本它是为了便于为静态定义的符号进行贡献而创建的
[Vue](https://vuejs.org/) 框架，这可能解释了模式中某些已弃用属性的存在。

一个简单的 Web Types 文件如下所示，其中该文件定义了一个 `my-element` HTML 元素及其 `foo` 属性：

```JSON
{
  "$schema": "https://raw.githubusercontent.com/JetBrains/web-types/master/schema/web-types.json",
  "name": "example",
  "version": "0.0.1",
  "description-markup": "markdown",
  "contributions": {
    "html": {
      "elements": [
        {
          "name": "my-element",
          "description": "A custom HTML element",
          "doc-url": "https://example.com/docs/my-element",
          "attributes": [
            {
              "name": "foo",
              "description": "A custom attribute of `my-element`"
            }
          ]
        }
      ]
    }
  }
}
```

## 文件结构 {id="file-structure"}

Web Types 文件至少应包含 `name`、`version` 和 `contributions` 属性。
它还应包含 `$schema` 属性，该属性可以是
`https://raw.githubusercontent.com/JetBrains/web-types/master/schema/web-types.json`
或
`http://json.schemastore.org/web-types`.
模式中包含了所有 JSON 实体的详细文档。

在 `contributions` 属性直接下列出命名空间及其贡献内容。
目前仅允许 `html`、`css` 或 `js` 命名空间。
然而，未来将取消这一限制，以支持其他技术的 Web Types。

`namespace` 对象包含作为属性列出的符号类型名称。
一些符号类型是预定义的，并由 IDE 直接支持（参阅 [](#direct-support) 获取参考）。
符号的类型应与其作用相关联。
例如，Vue 指令的类型应为 `vue-directives`。
每个框架在需要时应定义一组自定义符号类型。
下面列出了 IDE 所支持的框架中定义的最重要的符号类型参考。

命名空间对象的每个符号类型名称属性是一个符号贡献数组。
一个符号贡献至少应包含一个名称。
除了标准属性外，贡献还可以定义子贡献和自定义属性。
自定义属性是一个 JSON 属性，其值为简单类型（字符串、数字或布尔值），
或是简单类型的数组。
如果一个贡献的 JSON 属性值是对象值或对象数组，则被视为子贡献的列表。
这样的贡献将被分配到与父贡献相同的命名空间中。
若要为子贡献使用不同的命名空间，请在 `js`、`css` 或 `html` 属性下嵌套符号类型 JSON 属性名称，例如：

```JSON
{
  "contributions": {
    "html": {
      "elements": [
        {
          "name": "my-element",
          "description": "A custom HTML element",
          "attributes": [
            {
              "name": "foo",
              "description": "A custom HTML attribute of `my-element`"
            }
          ],
          "css": {
            "properties": [
              {
                "name": "--bg-color",
                "description": "Background color of my-element"
              }
            ]
          }
        }
      ]
    }
  }
}
```

在下面的例子中，Web Types 提供了信息，即 `my-element` HTML 元素支持一个自定义的 CSS 属性 `--bg-color`。
`attributes` 默认隐式位于 `html` 命名空间下。
要贡献一个 `foo` 属性，也可以以更长的形式编写：

```JSON
{
  "name": "my-element",
  "description": "A custom HTML element",
  "html": {
    "attributes": [
      {
        "name": "foo",
        "description": "A custom attribute of `my-element`"
      }
    ]
  }
}
```

每个 Web Types 贡献在 Poly Symbols 框架中由一个
[`PsiLinkedPolySymbolProvider`](%gh-ic%/platform/polySymbols/backend/src/com/intellij/polySymbols/search/PsiLinkedPolySymbolProvider.kt)
对象表示。
所有 Web Types 贡献都是一对一映射的，自定义属性可通过 `properties` 属性访问。

## 包含 Web Types {id="including-web-types"}

Web Types 目前可以通过以下方式被 IDE 发现：

{style="full"}
NPM
: IDE 会自动发现 NPM 库中包含的 Web Types 以及在
`web-types` 属性中指定的 `package.json`。
该属性接受一个字符串或字符串数组，包含相对于 Web Types 文件的路径。

本地项目
: 在 JavaScript 项目中，类似 NPM 包的方式，在 `package.json` 文件中指定 `web-types` 属性。
该属性接受一个字符串或包含项目内 Web Types 文件相对路径的字符串数组。

IDE 插件
: Web Types JSON 可以随 IDE 插件一起分发。
为了使 IDE 指向其位置，使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.polySymbols.webTypes"/></include> 并把文件路径传递到 `source` 属性值中。
`enableByDefault` 属性指定 Web Types 文件是否默认贡献到 Poly Symbols 作用域，
或仅当项目中存在同名的 NPM 包时才贡献。

## 特殊属性 {id="special-properties"}

{style="full"}
`inject-language`
: 被 `html/elements` 和 `html/attributes` 支持，允许将指定的语言注入 HTML 元素的文本或 HTML 属性值中。

`doc-hide-pattern`
: 如果一个符号使用了 RegEx 模式，通常它会显示在文档弹出窗口的“pattern”部分。
将此属性设置为 `true` 会隐藏该部分。

`hide-from-completion`
: 默认情况下，所有符号都会出现在代码补全中。
将此属性设置为 `true` 会阻止符号出现在代码补全中。

## 符号类型 {id="symbol-kinds"}

Web Types 文件由 IDE 和工具内部使用，用于为框架定义规则。
以下为框架支持所使用的符号类型的参考。

### 直接支持 {id="direct-support"}

IDE 为以下符号类型提供直接支持：
- `html/elements`
- `html/attributes`
- `css/properties`
- `css/pseudo-classes`
- `css/pseudo-elements`
- `css/functions`
- `css/classes`
- `css/parts` (*自 2023.2 版本起*)

在 2023.1 版本之前，IDE 必须安装 JavaScript 插件才能使支持生效。

### Angular

Angular 插件的 Web Types 可供参考。
[此处](%gh-ij-plugins%/Angular/angular-backend/resources/web-types)
用于参考。
任何仅针对 Angular 支持的 Web Types 文件都应将 `framework` 属性设置为 `angular`。
亮点：`js/ng-custom-events` 为 Angular 支持的任何自定义事件贡献符号模式 `EventManager`，e.g：

```JSON
{
  "ng-custom-events": [
    {
      "name": "Custom modifiers for declarative events handling",
      "priority": "normal",
      "pattern": {
        "template": [
          {
            "items": {
              "path": "/js/events",
              "includeVirtual": false
            }
          },
          {
            "items": "ng-event-plugins-modifiers",
            "template": [
              ".",
              "#...",
              "#item:modifiers"
            ],
            "priority": "high",
            "repeat": true,
            "unique": true,
            "required": false
          }
        ]
      },
      "ng-event-plugins-modifiers": [
        {
          "name": "prevent"
        },
        {
          "name": "stop"
        }
      ]
    }
  ]
}
```

### Vue

Vue 插件 Web 类型已可用
[此处](%gh-ij-plugins%/vuejs/vuejs-backend/resources/web-types)
用于参考。
任何仅针对 Vue 支持的 Web 类型文件应将 `framework` 属性设置为 `vue`。
亮点：

{style="full"}
`/html/vue-components`
: 使用 `/html/vue-components` 来贡献 Vue 组件。

`/html/vue-directives`
: 使用 `/html/vue-directives` 来贡献 Vue 指令。
使用 `attribute-value` 属性来指定值表达式的类型。
E.g.:

```JSON
{
    "attribute-value": {
      "type": "boolean",
      "required": true
    }
}
```

`/html/vue-file-top-elements`
: 使用 `/html/vue-file-top-elements` 来贡献 Vue 单文件中可用的任何自定义顶层元素。

Vue `/html/vue-components` 贡献支持：

{style="full"}
`/html/props`
: 使用 `/html/props` 来贡献 Vue 组件的 props，例如：
```JSON
{
    "props": [{
      "name": "appear",
      "description": "Whether to apply transition on initial render.",
      "type": "boolean",
      "default": "false"
    }]
}
```

`/html/slots`
: 使用 `/html/slots` 来贡献 Vue 组件的 slots。
对于作用域 slots，使用 `vue-properties` 来提供作用域 slot 属性的列表。
示例：

```JSON
{
    "slots": [{
      "name": "img",
      "description": "Expects the [v-img](/components/images) component.",
      "doc-url": "https://vuetifyjs.com/en/api/v-app-bar/#slots",
      "vue-properties": [
        {
          "name": "props",
          "type": "{ height: string, src: string | srcObject }"
        }
      ]
    }]
}
```

`/js/events`
: 使用 `/js/events` 来贡献 Vue 组件的事件，例如：
```JSON
{
    "js": {
      "events": [
        {
          "name": "input",
          "description": "The updated bound model"
        }
      ]
    }
}
```

`html/vue-model`
: 使用 `html/vue-model` 来贡献 Vue model 指令的设置。
E.g.:

```JSON
{
    "vue-model": {
      "prop": "show",
      "event": "input"
    }
}
```


Vue `/html/vue-directives` 贡献支持：

{style="full"}
`/html/argument`
: 将 `/html/argument` 作为 Vue 指令的参数使用。
E.g.:

```JSON
{
    "argument": {
      "name": "attribute or property name",
      "description": "Optional attribute or property name",
      "pattern": {
        "items": [
          {
            "path": "/html/attributes",
            "includeVirtual": false
          }
        ]
      }
    }
}
```

`/html/modifiers`
: 将 `/html/modifiers` 作为 Vue 指令的修饰符使用。
E.g.:

```JSON
{
    "modifiers": [
      {
        "name": "body",
        "description": "Make the mask append to the body element",
        "type": "boolean"
      },
      {
        "name": "fullscreen",
        "type": "boolean"
      }
    ]
}
```


### Web 组件 {id="web-components"}

为了支持 Lit，需在 Node 项目中将其安装为 `devDependency` `@web-types/lit`。
Web 类型已可用
[此处](https://github.com/JetBrains/web-types/blob/master/packages/lit/lit%402.0.0/lit.web-types.json)
用于参考。

Web 组件应使用：

- `/html/attributes`：用于 HTML 中可用的属性
- `/js/properties`：用于 Web 组件 DOM 类属性
- `/js/events`：用于 Web 组件事件

示例 Web 组件：

```JSON
{
  "$schema": "https://raw.githubusercontent.com/JetBrains/web-types/master/schema/web-types.json",
  "name": "Cool library",
  "version": "1.0.0",
  "js-types-syntax": "typescript",
  "description-markup": "markdown",
  "contributions": {
    "html": {
      "elements": [
        {
          "name": "cool-component",
          "description": "Use the cool component to make your website more attractive.",
          "doc-url": "https://example.com/docs/cool-component",
          "attributes": [
            {
              "name": "color",
              "description": "Choose color for coolness",
              "default": "blue",
              "required": false,
              "doc-url": "https://example.com/docs/cool-component#attrs",
              "value": {
                "type": "string"
              }
            }
          ],
          "slots": [
            {
              "name": "container"
            }
          ],
          "events": [
            {
              "name": "color:changed",
              "description": "Emitted when color changes"
            }
          ],
          "js": {
            "properties": [
              {
                "name": "color",
                "type": "string",
                "default": "blue"
              }
            ]
          },
          "css": {
            "properties": [
              {
                "name": "--cool-degree"
              }
            ]
          }
        }
      ]
    }
  }
}
```
