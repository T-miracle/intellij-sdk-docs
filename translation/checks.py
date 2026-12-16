"""Checks for the Writerside source tree and optional builder artifacts."""
import html
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from inventory import DATA, read, update


def prose(text):
    # Keep newlines so diagnostics point to the original file.
    pattern = r"<!--.*?-->|^\[//\]:[^\n]*|^[ \t>]*\x60{3}.*?^[ \t>]*\x60{3}[ \t]*$|\x60[^\x60\n]*\x60"
    return re.sub(pattern, lambda m: "\n" * m[0].count("\n"), text, flags=re.S | re.M)


def glossary():
    terms = json.loads(read(DATA / "glossary.json"))
    found = set()
    for term in terms:
        key = term["en"].strip().casefold()
        if not key or key in found or not term["zh"].strip():
            raise ValueError(f"术语重复或为空 {term}")
        found.add(key)
        for word in term.get("avoid", []):
            if not word or word in term["zh"]:
                raise ValueError(f"禁用词与推荐译法冲突 {term}")
    return terms


def terminology(docs):
    rules = [(w, t["zh"]) for t in glossary() for w in t.get("avoid", [])]
    for path, text in docs.items():
        if "/_generated/" in path:
            continue
        for n, line in enumerate(prose(text).splitlines(), 1):
            for bad, good in rules:
                if bad in line:
                    yield f"{path}:{n} 建议把「{bad}」改为「{good}」"


def sources(docs):
    tree = ET.parse("ijs.tree")
    toc = Counter(e.get("topic") for e in tree.iter("toc-element") if e.get("topic"))
    files = {}
    for p in docs:
        name = Path(p).name
        if name in files:
            yield f"主题文件名重复 {p} / {files[name]}"
        files[name] = p
    for name, count in toc.items():
        if name not in files or count != 1:
            yield f"ijs.tree 无效或重复的目录项 {name}"
    if tree.getroot().get("start-page") not in toc:
        yield "首页未注册"
    images = {p.name for p in Path("images").rglob("*") if p.is_file()}
    labels = {e.get("id") for e in ET.parse("labels.list").iter()}
    variables = {e.get("name") for v in ET.parse("writerside.cfg").iter("vars")
                 for e in ET.parse(v.attrib["src"]).iter("var")}
    texts = {p: prose(t) for p, t in docs.items()}
    ids = {p: set(re.findall(r'(?:^|[\s{])id\s*=\s*"?([\w.-]+)', t, re.M))
           for p, t in texts.items()}
    params = {p: set(re.findall(r'<var\b[^>]*name="([^"]+)"', t)) for p, t in texts.items()}
    callers = {p: set() for p in docs}
    for p, t in texts.items():
        for name in re.findall(r'<include\b[^>]*from="([^"]+)"', t):
            if name in files:
                callers[files[name]].update(params[p])
    for p, t in texts.items():
        if re.search(r"^(?:<<<<<<< |>>>>>>> |=======\s*$)", docs[p], re.M):
            yield f"{p} 存在冲突标记"
        if p.endswith(".topic"):
            try:
                ET.fromstring(docs[p].replace("&nbsp;", "&#160;"))
            except ET.ParseError as e:
                yield f"{p} XML 错误 {e}"
        if "/_generated/" in p:
            continue
        if "/_shared/" not in p:
            if Path(p).name not in toc:
                yield f"{p} 未注册到目录"
            if not re.search(r'<link-summary\b|<section-starting-page>|^title: ', t, re.M):
                yield f"{p} 缺少摘要"
            if p.endswith(".md") and not re.search(r"^(?:# |title: )", t, re.M):
                yield f"{p} 缺少标题"
        for m in re.finditer(r'<include\b[^>]*>', t):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m[0]))
            target = files.get(attrs.get("from", Path(p).name))
            if not target or attrs.get("element-id") not in ids[target]:
                yield f"{p} 无效引用 {m[0]}"
        local = params[p] | callers[p]
        for n, line in enumerate(t.splitlines(), 1):
            for name in re.findall(r'(?:\]\(|href=")([\w.-]+\.(?:md|topic))(?=[#")])', line):
                if name not in files:
                    yield f"{p}:{n} 缺少页面 {name}"
            for ref in re.findall(r'<(?:primary|secondary)-label ref="([^"]+)"', line):
                if ref not in labels:
                    yield f"{p}:{n} 未定义标签 {ref}"
            for src in re.findall(r'\{src="([^"]+)"', line):
                if src.startswith("$WRS_MODULE$/"):
                    sample = Path(src.removeprefix("$WRS_MODULE$/"))
                else:
                    sample = Path("code_samples") / src
                if not sample.is_file():
                    yield f"{p}:{n} 缺少源码 {src}"
            for src in re.findall(r'(?:!\[[^]]*\]\(|<img [^>]*?src=")([^)"\n]+)', line):
                if not src.startswith(("https:", "http:", "%")) and src not in images:
                    yield f"{p}:{n} 缺少图片 {src}"
            for name in re.findall(r'%([a-zA-Z][\w.-]*)%', line):
                if not re.fullmatch("[a-fA-F][a-fA-F0-9]", name) and name not in variables | local:
                    yield f"{p}:{n} 未定义变量 %{name}%"


def artifacts(directory):
    report = json.loads(read(directory / "report.json"))
    print(f"Writerside {report['testsTotal']} 项，错误 {report['testsErrorsCount']}，"
          f"告警 {report['testsWarningsCount']}")
    if report["testsErrorsCount"] or report["testsErrors"]:
        yield "构建报告有错误 " + ", ".join(report["testsErrors"])
    with zipfile.ZipFile(directory / "webHelpIJS2.zip") as web, \
            zipfile.ZipFile(directory / "webHelpImages.zip") as imgs:
        if web.testzip() or imgs.testzip():
            yield "构建压缩包损坏"
        paths = web.namelist() + ["images/" + p for p in imgs.namelist()]
        names = set(paths)
        if len(set(p.casefold() for p in paths)) != len(paths):
            yield "构建包有同名文件（忽略大小写）"
        pages = {k: web.read(k).decode() for k in names if k.endswith(".html")}
        expected = {e.get("topic").rsplit(".", 1)[0].lower().replace("_", "-") + ".html"
                    for e in ET.parse("ijs.tree").iter("toc-element") if e.get("topic")}
        markdown = {k[:-3] for k in names if k.endswith(".html.md")}
        if expected != markdown or expected - pages.keys():
            yield f"目录与构建页面不一致 {sorted((expected ^ markdown) | (expected - pages.keys()))}"
        anchors = {k: set(re.findall(r'\bid="([^"]+)"', v)) for k, v in pages.items()}
        for page, body in pages.items():
            for link in re.findall(r'<(?:a|img|source|video)\b[^>]*?\b(?:href|src)="([^"]+)"', body):
                url = urlsplit(html.unescape(link))
                if url.scheme or url.netloc or link.startswith("/"):
                    continue
                path = unquote(url.path) or page
                if path not in names:
                    yield f"{page} 缺少本地资源 {link}"
                elif url.fragment and path in anchors and unquote(url.fragment) not in anchors[path]:
                    yield f"{page} 锚点不存在 {link}"


def check(data, docs, build=None, strict=False):
    actual = update(data, docs, data["upstream"])
    errors = list(sources(docs))
    if actual != data:
        for p, r in actual["pages"].items():
            if data["pages"].get(p) != r:
                errors.append(f"运行 refresh 更新清单 {p}")
        if not errors:
            errors.append("清单内容不一致，请运行 refresh")
    warnings = list(terminology(docs))
    if build:
        errors.extend(artifacts(build))
    for msg in warnings:
        print("提示", msg)
    for msg in errors:
        print("错误", msg)
    print(f"检查 {len(docs)} 个文件，{len(errors)} 个错误，{len(warnings)} 条术语提示")
    return bool(errors or (strict and warnings))
