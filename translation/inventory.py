"""Translation inventory and Git operations. All paths are relative to the checkout."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

DATA = Path("translation")
MANIFEST = DATA / "manifest.json"
ROOTS = ("topics", "reference_guide")
STATES = {
    "untranslated": "未翻译", "partial": "部分翻译", "translated": "已翻译",
    "reviewed": "已复核", "needs-review": "待复核", "generated": "自动生成",
    "local-only": "中文独有",
}
ACTIVE = {"partial", "translated", "reviewed", "needs-review"}


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8").rstrip("\n")


def resolve(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")


def merging():
    return Path(git("rev-parse", "--git-path", "MERGE_HEAD")).exists()


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def load():
    data = json.loads(read(MANIFEST))
    for path, row in data["pages"].items():
        if row["state"] not in STATES:
            raise ValueError(f"{path} 翻译状态无效")
        if row["state"] == "needs-review":
            start, original = row["reviewFrom"]
            if not re.fullmatch("[a-f0-9]{40}", start) or not is_doc(original):
                raise ValueError(f"{path} 复核基线无效")
    return data


def write_manifest(data):
    temp = MANIFEST.with_suffix(".json.tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8", newline="\n")
    temp.replace(MANIFEST)


def is_doc(p):
    return p.startswith(("topics/", "reference_guide/")) and p.endswith((".md", ".topic"))


def documents():
    paths = git("ls-files", "-z", "--cached", "--others", "--exclude-standard",
                "--", *ROOTS).split("\0")
    return {p: read(p) for p in sorted(set(paths)) if is_doc(p) and Path(p).is_file()}


def source_files(commit):
    result = {}
    for entry in git("ls-tree", "-rz", commit, "--", *ROOTS).split("\0"):
        if entry:
            attrs, path = entry.split("\t", 1)
            if is_doc(path):
                result[path] = attrs.split()[2]
    return result


def blob(text):
    raw = text.encode("utf-8")
    return hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def changes(base, target):
    items = iter(git("diff", "--name-status", "-z", "-M", base, target, "--").split("\0"))
    for op in items:
        if op:
            old = next(items)
            yield op[0], old, next(items) if op.startswith("R") else old


def renames(base, target):
    return {new: old for op, old, new in changes(base, target)
            if op == "R" and is_doc(new) and is_doc(old)} if base != target else {}


def update(data, docs, target, *, moves=None, retired=(), marks=None):
    """Never acknowledge changed English or delete translation history implicitly."""
    prior = data["pages"]
    source = source_files(target)
    moves = moves or {}
    marks = marks or {}
    if len(set(moves.values())) != len(moves):
        raise ValueError("迁移映射重复")
    for new, old in moves.items():
        if new not in docs or old not in prior or old in docs or new in prior:
            raise ValueError(f"无效的迁移映射 {old} -> {new}")
    missing = set(source) - set(docs)
    if missing:
        raise ValueError("缺少上游文档 " + ", ".join(sorted(missing)))
    removed = prior.keys() - docs.keys() - set(moves.values())
    lost = {p for p in removed if prior[p]["state"] in ACTIVE | {"local-only"}}
    if lost != set(retired):
        raise ValueError("请用 --move OLD NEW 迁移，或用 --retire OLD 明确归档：" +
                         ", ".join(sorted(lost ^ set(retired))))
    if marks.keys() - docs.keys():
        raise ValueError("未找到页面 " + ", ".join(sorted(marks.keys() - docs.keys())))
    pages = {}
    for path, text in sorted(docs.items()):
        old_path = moves.get(path, path)
        old = prior.get(old_path, {})
        src, local = source.get(path), blob(text)
        previous = old.get("state")
        changed = old.get("source") != src
        localized = local != src and bool(re.search(r"[\u4e00-\u9fff]", text))
        record = {"source": src, "local": local}
        if previous in ACTIVE and not localized and path not in marks:
            raise ValueError(f"{path} 的中文差异消失，请恢复译文或明确标记 untranslated")
        if not src:
            if old.get("source"):
                raise ValueError(f"{path} 已被上游删除，请迁移或归档")
            state = "local-only"
        elif "/_generated/" in path:
            if src != local:
                raise ValueError(f"{path} 为自动生成文件，请使用上游版本")
            state = "generated"
        elif path in marks:
            state = marks[path]
            if (state == "untranslated") == localized:
                raise ValueError(f"{path} 的状态与中文差异不符")
        elif previous == "needs-review" or (changed and previous in ACTIVE):
            state = "needs-review"
            record["reviewFrom"] = old.get("reviewFrom", [data["upstream"], old_path])
        elif previous in {"translated", "reviewed"} and local == old.get("local"):
            state = previous
        else:
            state = "partial" if localized else "untranslated"
        if path in marks and state != marks[path]:
            raise ValueError(f"不能手动标记 {path}")
        record["state"] = state
        pages[path] = record
    return {"version": 1, "upstream": target, "pages": pages}


def base_check(data):
    if data["version"] != 1 or resolve(data["upstream"]) != data["upstream"]:
        raise ValueError("清单格式或基线无效")
    head = "MERGE_HEAD" if merging() else "HEAD"
    git("merge-base", "--is-ancestor", data["upstream"], head)


def plan(data, target):
    git("merge-base", "--is-ancestor", data["upstream"], target)
    diff = list(changes(data["upstream"], target))
    print(f"{data['upstream'][:12]} → {target[:12]}，共 {len(diff)} 个文件")
    for op, old, new in diff:
        if not (is_doc(old) or is_doc(new)):
            continue
        state = data["pages"].get(old, {}).get("state")
        flag = "复核" if state in ACTIVE | {"local-only"} else "同步"
        print(flag, op, old, "→ " + new if old != new else "")
    return diff


def sync(data, target):
    plan(data, target)
    if target == data["upstream"]:
        return
    if merging() or git("status", "--porcelain"):
        raise ValueError("同步前请先保存工作区修改并完成现有合并")
    if git("merge-base", "HEAD", target) != data["upstream"]:
        raise ValueError("实际合并基线与清单不一致，请先核对历史")
    if update(data, documents(), data["upstream"]) != data:
        raise ValueError("清单过期，请先运行 refresh")
    stem = "codex/sync-" + target[:12]
    existing = set(git("for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines())
    branch = stem
    suffix = 2
    while branch in existing:
        branch = f"{stem}-{suffix}"
        suffix += 1
    git("switch", "-c", branch)
    print("可用 git merge --abort 中止；解决冲突后运行 finish。", flush=True)
    result = subprocess.run(["git", "merge", "--no-ff", "--no-commit", target])
    if result.returncode:
        raise ValueError("Git 未完成合并，请检查 git status 和冲突列表")
    print("已暂存合并结果，请检查差异后运行 finish。")


def finish(data, docs, moves, retired):
    if not merging() or git("ls-files", "-u") or git("diff", "--name-only"):
        raise ValueError("需要待提交的合并，且冲突已解决，文档修改已暂存")
    if git("ls-files", "--others", "--exclude-standard", "--", *ROOTS):
        raise ValueError("请先暂存新增文档")
    target = resolve("MERGE_HEAD")
    git("merge-base", "--is-ancestor", data["upstream"], target)
    mapping = renames(data["upstream"], target)
    for old, new in moves:
        mapping[new] = old
    updated = update(data, docs, target, moves=mapping, retired=retired)
    write_manifest(updated)
    git("add", "--", str(MANIFEST))
    print("清单已暂存。请运行 check，审阅后再提交合并。")
