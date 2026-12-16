"""Run from the repository root with Python 3.10+."""
import argparse
import difflib
import os
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

from checks import check, glossary
from inventory import (DATA, STATES, base_check, documents, finish, git, load, merging,
                       plan, resolve, sync, update, write_manifest)


def progress(data, state=None, report=False):
    groups = defaultdict(Counter)
    rows = []
    for path, entry in data["pages"].items():
        group = Path(path).parent.as_posix()
        module = "/".join(group.split("/")[:2])
        groups[module][entry["state"]] += 1
        if not state or entry["state"] == state:
            rows.append(f"| {STATES[entry['state']]} | {path} |")
    totals = sum(groups.values(), Counter())
    tracked = totals.total() - totals["generated"] - totals["local-only"]
    done = totals["reviewed"] + totals["translated"]
    print(f"基线 {data['upstream'][:12]}，已确认完成 {done}/{tracked} 个上游非生成文件")
    print("  ".join(f"{name} {totals[k]}" for k, name in STATES.items()))
    if state:
        print("\n".join(rows))
    if report:
        dest = DATA / "reports/progress.md"
        dest.parent.mkdir(exist_ok=True)
        lines = ["# 中文文档翻译进度", "", f"上游基线 `{data['upstream']}`", "",
                 f"人工确认完成 {done}/{tracked} 个上游非生成文件。统计含共享片段。", "",
                 "| 目录 | " + " | ".join(STATES.values()) + " |",
                 "|---" + "|---:" * len(STATES) + "|"]
        for name, counts in [*sorted(groups.items()), ("合计", totals)]:
            lines.append(f"| {name} | " + " | ".join(str(counts[k]) for k in STATES) + " |")
        lines.extend(["", "## 文件清单", "", "| 状态 | 文件 |", "|---|---|", *rows])
        dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(dest)


def upstream(args):
    if args.fetch:
        git("fetch", "--no-tags", "https://github.com/JetBrains/intellij-sdk-docs.git",
            "refs/heads/main:refs/remotes/upstream/main")
    return resolve(args.target or "upstream/main")


def review_diff(data, path):
    entry = data["pages"][path]
    if entry["state"] != "needs-review":
        raise ValueError("该文档没有待复核的上游差异")
    old, src = entry["reviewFrom"]
    if not entry["source"]:
        raise ValueError("找不到对应的原文")
    start = f"{old}:{src}"
    end = f"{data['upstream']}:{path}"
    diff = difflib.unified_diff(git("show", start).splitlines(),
                                git("show", end).splitlines(),
                                fromfile=start, tofile=end, lineterm="")
    print("\n".join(diff) or "原文相同，仅路径变化")


def main():
    parser = argparse.ArgumentParser(description="IntelliJ SDK 中文文档维护")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("progress", help="按文件统计翻译进度")
    p.add_argument("--state", choices=STATES)
    p.add_argument("--report", action="store_true")
    sub.add_parser("refresh", help="更新当前工作区的翻译清单")
    p = sub.add_parser("mark", help="人工确认一个或多个页面")
    p.add_argument("state", choices=("untranslated", "partial", "translated", "reviewed"))
    p.add_argument("paths", nargs="+")
    p = sub.add_parser("terms", help="中英文术语查询")
    p.add_argument("query", nargs="?", default="")
    for name, description in [("plan", "查看上游增量"), ("sync", "创建新分支并进行三方合并")]:
        p = sub.add_parser(name, help=description)
        group = p.add_mutually_exclusive_group()
        group.add_argument("--target", help="本地已有的上游提交或引用")
        group.add_argument("--fetch", action="store_true", help="先获取 JetBrains main")
    p = sub.add_parser("finish", help="记录已解决的上游合并，更新清单")
    p.add_argument("--move", nargs=2, action="append", default=[], metavar=("OLD", "NEW"))
    p.add_argument("--retire", action="append", default=[], metavar="OLD")
    sub.add_parser("diff", help="查看待复核的英文原文变更").add_argument("path")
    p = sub.add_parser("check", help="验证源码、清单、术语和可选构建产物")
    p.add_argument("--build", type=Path, help="Writerside 构建产物目录")
    p.add_argument("--strict", action="store_true", help="术语不一致也视为失败")
    args = parser.parse_args()
    cmd = args.command
    if cmd == "terms":
        for term in glossary():
            if args.query.casefold() in str(list(term.values())).casefold():
                print(f"{term['en']} → {term['zh']}", *term.get("avoid", []), sep="  避免 ")
        return 0
    data = load()
    base_check(data)
    if cmd in ("plan", "sync"):
        (plan if cmd == "plan" else sync)(data, upstream(args))
    elif cmd == "diff":
        review_diff(data, Path(args.path).as_posix())
    elif cmd == "finish":
        finish(data, documents(), args.move, args.retire)
    else:
        docs = documents()
        if cmd == "check":
            if merging() and data["upstream"] != resolve("MERGE_HEAD"):
                raise ValueError("上游合并尚未运行 finish")
            return int(check(data, docs, args.build, args.strict))
        if cmd == "progress":
            progress(update(data, docs, data["upstream"]), args.state, args.report)
        else:
            if merging() and data["upstream"] != resolve("MERGE_HEAD"):
                raise ValueError("请先解决冲突并运行 finish")
            marks = {Path(p).as_posix(): args.state for p in args.paths} if cmd == "mark" else {}
            updated = update(data, docs, data["upstream"], marks=marks)
            write_manifest(updated)
            progress(updated)
    return 0


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parents[1])
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, ET.ParseError, zipfile.BadZipFile,
            subprocess.CalledProcessError) as exc:
        sys.exit(f"失败：{exc}")
