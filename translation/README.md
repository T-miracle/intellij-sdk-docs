# 中文文档维护

在仓库根目录执行命令。需要完整的 Git 历史、Git 和 Python 3.10 以上版本，工具只使用标准库。
Windows 用户可将示例中的 `python translation/manage.py` 换成 `.\translation\manage.ps1`。
脚本优先使用本机 Codex 自带的 Python，其他机器会尝试 `py -3` 或 `python`。

## 查看进度

```sh
python translation/manage.py progress --report
python translation/manage.py progress --state needs-review
python translation/manage.py terms Listener
python translation/manage.py check --strict
```

[清单](manifest.json)在 Git 中跟踪。`progress` 读取当前文档，`--report` 写入本地 `translation/reports/progress.md`。
统计单位是两个主题目录里的 Markdown 和 XML Topic 源文件，包括共享片段。
完成比例的分子是已翻译和已复核文件数，分母排除自动生成和中文独有文件。它不衡量已翻译字数。

| 状态 | 如何产生 |
|---|---|
| `untranslated` | 没有检测到中文差异。 |
| `partial` | 文件与上游不同且含汉字。既有译文保守地从这一状态开始。修改已确认的译文也会回到这里。 |
| `translated` | 译者确认整篇翻译完成。 |
| `reviewed` | 人工确认已完成复核。 |
| `needs-review` | 已翻译或部分翻译的原文发生变更。自动合并成功的页面也要复核。 |
| `generated` | 上游 `_generated` 目录内的文件，必须与上游相同。 |
| `local-only` | 当前没有上游同名文件，例如译者提醒页。 |

自动判定依据是文件差异和汉字，英文页面中的中文示例也可能触发。初始状态未经人工确认。
`source` 为原文的 Git blob ID，`local` 为去除 UTF-8 BOM 并统一为 LF 后的本地内容 blob ID。
`upstream` 是最后一次合入的官方提交。`reviewFrom` 保存待复核文件最早尚未确认的原文提交和路径。
请保留合并历史。浅克隆缺少基线时，先执行 `git fetch --unshallow`。

## 翻译与复核

1. 通过[术语库](glossary.json)查询推荐译法。`avoid` 仅列出在正文中可明确判错的写法，保留代码、API 名和产品名。工具不自动替换。
2. 修改文档并保持链接、标题锚点、片段 ID 和变量有效。对于自动生成区域，遵循[贡献指南](../topics/intellij-sdk-docs-original_CONTRIBUTING.md)。
3. 运行 `refresh` 更新清单。译完或复核完毕时用 `mark` 确认状态，可指定多个路径。两条命令都会同步其他文件的内容指纹。
4. 一起提交译文和 `translation/manifest.json`。本地进度报告不提交。

```sh
python translation/manage.py refresh
python translation/manage.py mark translated topics/basics/plugin_structure/plugin_services.md
python translation/manage.py check --strict
bash scripts/check_pages.sh
```

待复核文件可用 `diff` 对比两份英文原文。核对并修改译文后，按实际程度标为 `partial`、`translated` 或 `reviewed`。
继续同步或执行 `refresh` 都不会清除未确认的原文差异。只有在明确恢复英文原文时才使用 `mark untranslated`。

```sh
python translation/manage.py diff topics/basics/plugin_structure/plugin_services.md
python translation/manage.py mark reviewed topics/basics/plugin_structure/plugin_services.md
```

## 增量同步

```sh
python translation/manage.py plan --fetch
python translation/manage.py sync
git status
```

- `--fetch` 只获取 JetBrains 官方 main 至 `upstream/main`。不带该选项时使用本地引用。也可以指定 `--target 提交哈希` 锁定已审阅的上游版本。
- `plan` 列出新增、修改、删除和 Git 识别的改名，标出涉及译文的页面。文件总数也包含图片和示例代码。
- `sync` 要求工作区干净，检查共同基线，创建 `codex/sync-<短哈希>` 分支并执行 `git merge --no-ff --no-commit`。没有增量时不会创建分支。有冲突时命令以非零状态退出，保留 Git 的合并现场。
- 解决冲突时对照原文、旧译文和新原文。保留中文站点配置和中文目录，同时核对新页面、链接、生成内容与工作流。逐个 `git add` 或 `git rm`。若要放弃尚未提交的合并，使用 `git merge --abort`，再切回原分支。

```sh
python translation/manage.py finish
python translation/manage.py check --strict
git diff --cached --stat
```

`finish` 要求 Git 合并仍在进行，所有冲突已解决、所有工作区修改已暂存。命令迁移清单、推进基线并暂存清单，随后请检查并手动完成合并提交。它不会推送。
若 Git 未识别改名，可将 `finish` 替换为 `finish --move OLD NEW`，路径相对于仓库根目录。
整页删除或拆分时，先将适用译文迁到目标页，核对原文后用 `finish --retire OLD` 明确移除旧记录。旧译文保存在合并前的 Git 历史中。
两个参数都可重复使用。清单不会静默丢弃已翻译的旧页面。若选择上游版本导致已有中文差异消失，请先找回译文再完成合并。

## 验证

```sh
python -m unittest discover -s translation/tests
python translation/manage.py check --strict
python translation/manage.py check --strict --build artifacts
```

- `check` 检查清单、目录、冲突标记、XML、页面引用、标签、变量、共享片段、图片及代码引用。术语提示仅在 `--strict` 时导致失败。静态规则只覆盖常见语法，不能判断技术含义是否正确。
- `--build` 检查指定目录现有的 `report.json`、`webHelpIJS2.zip` 和 `webHelpImages.zip`。检查构建错误、目录页面、资源、锚点、压缩包完整性和忽略大小写的重名。请使用同次检出的新构建产物。此选项本身不启动构建。
- [GitHub Actions](../.github/workflows/translation.yml) 在 PR、推送至 `cn` 或 `codex/**`、手动触发时运行测试、严格检查、官方页面脚本和 Writerside 构建。手动触发时额外核对远端 IntelliJ 源码链接。报告保存在 `translation-checks` 工件中。
- 工作流进入默认分支并启用 Actions 后，每周一 02:23 UTC 自动查询上游变更。定时任务仅输出差异，不执行合并、提交、推送或部署。

## 构建中文版

中文构建在 Writerside 运行前处理导出的副本。官方自动生成文件、生成区域和 API 变更问题模式仍按上游格式保存，以便重新生成和运行 Plugin Verifier。使用 Python 3.10 或更高版本，在仓库根目录运行以下 Bash 命令。导出的是最近一次提交。

```bash
dest=$(mktemp -d)
git archive HEAD | tar -x -C "$dest"
python3 translation/localize.py "$dest"
```

将 `$dest` 作为 Writerside 的源目录，构建 `intellij-sdk/ijs`。本地直接打开原始项目时，部分生成内容仍显示原文。CI 自动执行这一步。

- 描述文件的英文原文与译文保存在 [generated.zh.json](generated.zh.json)。上游新增或修改说明时，按原文更新键，保留代码、变量和链接目标。
- [localize.py](localize.py) 同时处理扩展点和监听器列表、Android Studio 发布表。发布代号、模块名和 API 名保留原文。
- [api_changes.py](api_changes.py) 只在构建副本中转换 API 变更的问题模式。遇到新模式时，补充转换规则并检查构建结果。

## 发布中文版

在 `cn` 分支上，先对构建目录运行 `python translation/manage.py check --strict --build <目录>`，再运行 `python translation/package_site.py <目录>`。打包脚本将页面和图片合并到根目录的 `intellij-platform-sdk.zip`，并将文件权限设为 0644。

提交并推送更新的 ZIP 会触发 [部署工作流](../.github/workflows/deploy-cn.yml)。也可在 Actions 中选择 Deploy Chinese IntelliJ SDK，手动运行 `cn` 分支上已提交的发布包。仅修改文档源文件不会触发发布。

仓库 Actions Secrets 需要配置 `HOST`、`PORT`、`USER`、`PRIVATE_KEY` 和 `TARGET`。目标必须是以 `/intellij-platform-sdk` 结尾的独立站点绝对路径。工作流通过 SSH 和 rsync 上传，校验 SHA-256 后覆盖解压，保留服务器上未出现在新包中的文件。发布后会比对线上首页、服务文档、目录和一张图片。若缺少私钥，推送只校验发布包，补齐配置后请手动运行。
