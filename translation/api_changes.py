"""Localize API change headings in a disposable Writerside source copy only."""

import re


# Keep identifiers and links intact. Positional fields allow natural Chinese
# word order without translating the machine-readable signatures in Git.
_PATTERNS = {
    "@ class renamed to @": "类 {0} 重命名为 {1}",
    "@ class renamed @": "类 {0} 重命名为 {1}",
    "@ enum renamed to @": "枚举 {0} 重命名为 {1}",
    "@ abstract method added": "新增抽象方法 {0}",
    "@ class moved to package @": "类 {0} 移至包 {1}",
    "@ property removed from resource bundle @": "从资源包 {1} 中移除属性 {0}",
    "@ method @ parameter marked @": "方法 {0} 的参数 {1} 添加了 {2} 注解",
    "@ class now interface": "类 {0} 改为接口",
    "@ method marked final": "方法 {0} 改为 final",
    "@ marked abstract": "{0} 改为抽象方法",
    "Package @ renamed to @": "包 {0} 重命名为 {1}",
    "Property @ replaced by suspend function @": "挂起函数 {1} 取代属性 {0}",
    "The PSI structure of multi-dimensional arrays in Java source files changed (see @)": "Java 源文件中多维数组的 PSI 结构发生变化（参见 {0}）",
    "The @ method now returns @ instead of @ for type annotations in Java source files": "对于 Java 源文件中的类型注解，方法 {0} 的返回值从 {2} 改为 {1}",
    "Added PHP 8 support": "新增 PHP 8 支持",
    "All parameters in @ marked @": "{0} 的所有参数都添加了 {1} 注解",
    "Required changes in project setup": "项目配置需要调整",
    "Support for JavaFX deprecated": "JavaFX 支持已弃用",
    "Java EE plugins split": "拆分 Java EE 插件",
    "Added Union Types Support": "新增联合类型支持",
    "Java code migrated to use @ nullability annotations": "Java 代码改用 {0} 可空性注解",
    "Images module functionality (package @) extracted to plugin": "Images 模块的功能（包 {0}）已提取到插件中",
    "Running tests fails with @ or @": "运行测试时出现 {0} 或 {1} 错误",
    "Running tests fails using Gradle setup": "使用 Gradle 配置时测试运行失败",
    "Constructor @ changed": "构造函数 {0} 发生变化",
    "@ constructor parameter type @ removed": "构造函数 {0} 移除了类型为 {1} 的参数",
    "Add implementation for @": "为 {0} 添加实现",
    "JSON Widget suppressor @": "JSON 小部件抑制器 {0}",
    "org.jetbrains.yaml.YAMLParserDefinition no longer implements @.": "org.jetbrains.yaml.YAMLParserDefinition 不再实现 {0}",
    "@ method visibility changed from protected to private": "方法 {0} 的可见性从 protected 改为 private",
    "Method @ marked static": "方法 {0} 改为静态方法",
    "Threading Model changes": "线程模型变更",
    "Removal of commons-lang2 and commons-collections libraries": "移除 commons-lang2 和 commons-collections 库",
    "JsonPath library unbundled": "不再内置 JsonPath 库",
    "Function @ replaced by property @": "属性 {1} 取代函数 {0}",
    "Parameter type of fragment builder functions from @ file changed from @ to @": "文件 {0} 中的片段构建器函数的参数类型从 {1} 改为 {2}",
    "Fragment builder functions from @ file moved to @ and @ files": "文件 {0} 中的片段构建器函数移至文件 {1} 和 {2}",
    "Specify @/@ for @": "为 {2} 指定 {0}/{1}",
    "Moved package @": "移动包 {0}",
    "Apache Batik library unbundled": "不再内置 Apache Batik 库",
    "Unbundled JUnit library": "不再内置 JUnit 库",
    "Interface @ changed to class": "接口 {0} 改为类",
    "Interface @ no longer extends @": "接口 {0} 不再继承 {1}",
    "Field @ moved to @": "字段 {0} 移至 {1}",
    "Visibility of class @ changed from public to internal": "类 {0} 的可见性从 public 改为 internal",
    "Method @ renamed to @": "方法 {0} 重命名为 {1}",
    "Class @ made final": "类 {0} 改为 final",
    "@ constructor parameter removed": "构造函数 {0} 移除了参数",
    "Added method parameter @ to @": "方法 {1} 新增参数 {0}",
    "The annotation @ cannot be used at top-level": "注解 {0} 不能用于顶层声明",
    "The @ plugin requires Gradle dependency on bundled module @": "插件 {0} 要求在 Gradle 中声明对内置模块 {1} 的依赖",
    "Write-Intent lock acquisition was removed during processing of input events in Swing and AWT": "处理 Swing 和 AWT 输入事件时不再获取写意图锁",
    "The @ package together with all the classes and extension points has been renamed to @.": "包 {0} 及其所有类和扩展点均已重命名，新包名为 {1}。",
    "Some classes have also been moved to more specific packages.": "部分类也已移至更具体的包中。",
    "like @, @, or @ instead of now removed Kotlin methods with default parameters.": "例如 {0}、{1} 和 {2}，以取代已移除的带默认参数的 Kotlin 方法。",
    "Code scheduled with @ and @ does not hold the write-intent lock": "通过 {0} 和 {1} 调度的代码不持有写意图锁",
    "Coroutines running under @ do not hold the write-intent lock": "在 {0} 下运行的协程不持有写意图锁",
    "Class @ no longer extends @": "类 {0} 不再继承 {1}",
    "Old version of Kotlin UI DSL must not be used from 2025.1": "从 2025.1 起禁止使用旧版 Kotlin UI DSL",
    "Its functionality is replaced by:": "请按以下方式替代原有功能：",
    ": - @ property - provide @ value through @ mechanism": ": - {0} 属性：通过 {2} 机制提供 {1} 的值",
    ": - @ property - implement @ property and return @ for @ through @ mechanism": ": - {0} 属性：实现 {1} 属性，并通过 {4} 机制为 {3} 返回 {2}",
}

for kind, label in {
    "class": "类", "interface": "接口", "abstract class": "抽象类",
    "method": "方法", "field": "字段", "package": "包", "constructor": "构造函数",
}.items():
    _PATTERNS[f"@ {kind} removed"] = "移除" + label + " {0}"
    _PATTERNS[f"@ {kind} parameter @ removed"] = label + " {0} 移除了参数 {1}"
    _PATTERNS[f"@ {kind} moved to the superclass"] = label + " {0} 移至父类"
    for prop, name in (("parameter type", "参数类型"), ("type", "类型"),
                       ("return type", "返回类型"), ("visibility", "可见性")):
        _PATTERNS[f"@ {kind} {prop} changed from @ to @"] = label + " {0} 的" + name + "从 {1} 改为 {2}"
    if kind in ("class", "interface"):
        for method, mode in (("abstract", "抽象"), ("final", "final ")):
            _PATTERNS[f"@ {kind} now extends @ and inherits its {method} method @"] = (
                label + " {0} 现继承 {1}，并继承其" + mode + "方法 {2}"
            )

_TOKEN = re.compile(r"\[[^\]]+\]\([^)]+\)|``[^`]+``|`[^`]+`|<include .*?</include>")


def _translate(line: str) -> str:
    indent = line[:len(line) - len(line.lstrip())]
    value = line.strip()
    # A few older entries wrap the entire problem in code or omit code marks.
    if value.startswith("`") and value.endswith(" method removed`"):
        value = value[:-len(" method removed`")] + "` method removed"
    if value.startswith("com.intellij.") and value.endswith(" method removed"):
        return indent + "移除方法 " + value.removesuffix(" method removed")
    tokens = _TOKEN.findall(value)
    key = " ".join(_TOKEN.sub("@", value).split()).replace("@class ", "@ class ")
    key = key.replace("Class @ now extends", "@ class now extends")
    if key not in _PATTERNS:
        if re.search("[一-鿿]", key):
            return line
        raise ValueError(f"未识别的 API 变更模式 {value}")
    return indent + _PATTERNS[key].format(*tokens)


def localize_changes(text: str) -> str:
    """Translate problem lines while preserving their descriptions and line endings."""
    lines = text.splitlines(keepends=True)
    for i in range(1, len(lines)):
        if lines[i].startswith(": "):
            raw = lines[i - 1]
            body = raw.rstrip("\r\n")
            lines[i - 1] = _translate(body) + raw[len(body):]
    return "".join(lines)
