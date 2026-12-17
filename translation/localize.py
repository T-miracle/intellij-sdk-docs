"""Localize upstream-generated snippets in an exported Writerside build tree."""
import json
import re
import sys
from pathlib import Path

from api_changes import localize_changes

HERE = Path(__file__).resolve().parent
START = "[//]: # (GENERATED CONTENT START)"
END = "[//]: # (GENERATED CONTENT END)"


def descriptor(text, terms):
    before, start, body = text.partition(START)
    body, end, after = body.partition(END)
    if not start or not end or START in body + after or END in after:
        raise ValueError("生成区域标记不完整或重复")
    result = []
    code = False
    for line in body.splitlines(keepends=True):
        key = line.strip()
        if key.startswith("~~~") or key.startswith("\x60\x60\x60"):
            code = not code
        if not code and key in terms:
            line = line.replace(key, terms[key], 1)
        elif not code and key and not key.startswith("[//]"):
            prose = re.sub(r"\x60[^\x60]*\x60|<[^>]*>|\]\([^)]+\)|\{[^}]+\}", "", key)
            if not re.search("[一-鿿]", prose) and re.search(r"\b[A-Za-z]{2,} +[a-z]{2,}", prose):
                raise ValueError(f"请在 generated.zh.json 中补充译文：{key}")
        result.append(line)
    return before + start + "".join(result) + end + after


def extension_list(text):
    text = re.sub(
        r"^(\d+) Extension Points and (\d+) Listeners(?: for (.+))?$",
        lambda m: (m[3] + " " if m[3] else "") + f"共 {m[1]} 个扩展点和 {m[2]} 个监听器",
        text, flags=re.M)
    def listeners(match):
        name = match[1]
        anchor = re.sub("[^a-z0-9]+", "-", name.lower()) + "-listeners"
        return f'### {name} – 监听器 {{id="{anchor}"}}'

    text = re.sub(r"^### (.+) – Listeners$", listeners, text, flags=re.M)
    return (text.replace("| Extension Point | Implementation |", "| 扩展点 | 实现 |")
            .replace("| Topic | Listener |", "| 主题 | 监听器 |")
            .replace("# AppCode Extension Point and Listener List", '# AppCode 扩展点和监听器列表 {id="appcode-extension-point-and-listener-list"}')
            .replace("Overview of Extension Points and Listeners for AppCode.", "AppCode 扩展点和监听器概述。")
            .replace("**Product-Specific Plugin Development**:", "**特定产品的插件开发**：")
            .replace("See [](intellij_platform_extension_point_list.md) for IntelliJ Platform.",
                     "有关 IntelliJ 平台的列表，请参阅 [](intellij_platform_extension_point_list.md)。"))


def localize(root):
    if (root / ".git").exists() or root == HERE.parent:
        raise ValueError("请指定 git archive 导出的构建副本")
    terms = json.loads((HERE / "generated.zh.json").read_text(encoding="utf-8"))
    topics = root / "topics"
    changes = {}
    for name in ("basics/plugin_structure/plugin_configuration_file.md",
                 "tutorials/live_templates/live_templates_configuration_file.md"):
        path = topics / name
        changes[path] = descriptor(path.read_text(encoding="utf-8"), terms)
    for path in (topics / "appendix/resources/ep_lists/_generated").glob("*.md"):
        changes[path] = extension_list(path.read_text(encoding="utf-8"))
    path = topics / "_generated/android_studio_releases.md"
    changes[path] = path.read_text(encoding="utf-8").replace(
        "| Release Name | Channel | Version | IntelliJ IDEA Version | Release Date |",
        "| 发布名称 | 发布渠道 | 版本 | IntelliJ IDEA 版本 | 发布日期 |")
    for path in (root / "reference_guide").glob("api_changes_list_20??.md"):
        changes[path] = localize_changes(path.read_text(encoding="utf-8"))
    for path, text in changes.items():
        path.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    localize(Path(sys.argv[1]).resolve())
