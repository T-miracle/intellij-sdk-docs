import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import inventory as inv
from checks import artifacts, check, sources, terminology
from manage import review_diff

PAGE = "topics/sample.md"
EN = "# Sample\n<link-summary>Example</link-summary>\n\n" + "Some example text.\n" * 9
ZH = EN.replace("# Sample", "# 示例")


def write(name, text):
    path = Path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


class Checkout(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        inv.git("init", "-q", "-b", "main")
        for key, value in [("user.name", "Test"), ("user.email", "test@example.invalid"),
                           ("commit.gpgsign", "false"), ("core.autocrlf", "false"),
                           ("core.hooksPath", ".git/no-hooks")]:
            inv.git("config", key, value)
        write("writerside.cfg", '<ihp><vars src="v.list"/></ihp>')
        write("v.list", '<vars><var name="version" value="1"/></vars>')
        write("labels.list", "<labels/>")
        write("ijs.tree", '<tree start-page="sample.md"><toc-element topic="sample.md"/></tree>')
        write(PAGE, EN)
        self.base = self.commit()
        inv.git("switch", "-qc", "cn")
        write(PAGE, ZH)
        write("translation/glossary.json", '[{"en":"Listener","zh":"监听器","avoid":["侦听器"]}]')
        self.data = inv.update({"pages": {}, "upstream": self.base}, inv.documents(), self.base)
        inv.write_manifest(self.data)
        self.commit()

    def commit(self):
        inv.git("add", ".")
        inv.git("commit", "-qm", "fixture")
        return inv.resolve("HEAD")

    def upstream(self, text):
        current = inv.git("branch", "--show-current")
        inv.git("switch", "-q", "main")
        write(PAGE, text)
        rev = self.commit()
        inv.git("switch", "-q", current)
        return rev

    def test_edit_invalidates_review(self):
        data = inv.update(self.data, inv.documents(), self.base, marks={PAGE: "reviewed"})
        self.assertEqual(data["pages"][PAGE]["state"], "reviewed")
        write(PAGE, ZH + "补充")
        self.assertEqual(inv.update(data, inv.documents(), self.base)["pages"][PAGE]["state"], "partial")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(check(data, inv.documents()))

    def test_noop_and_local_only_preservation(self):
        inv.sync(self.data, self.base)
        self.assertEqual(inv.git("branch", "--show-current"), "cn")
        docs = {PAGE: ZH, "topics/local.md": "# 译者提醒\n"}
        data = inv.update(self.data, docs, self.base)
        self.assertEqual(data["pages"]["topics/local.md"]["state"], "local-only")
        with self.assertRaisesRegex(ValueError, "retire"):
            inv.update(data, {PAGE: ZH}, self.base)

    def test_generated_files_follow_upstream(self):
        path = "topics/_generated/table.md"
        inv.git("switch", "-q", "main")
        write(path, "# Generated\n")
        target = self.commit()
        docs = inv.documents()
        data = inv.update({"pages": {}, "upstream": target}, docs, target)
        self.assertEqual(data["pages"][path]["state"], "generated")
        docs[path] += "手动修改"
        with self.assertRaisesRegex(ValueError, "自动生成"):
            inv.update(data, docs, target)

    def test_sync_review_across_multiple_merges(self):
        for addition in ("One", "Two"):
            target = self.upstream(EN + addition + "\n")
            inv.sync(inv.load(), target)
            self.assertTrue(inv.merging())
            inv.finish(inv.load(), inv.documents(), [], [])
            self.assertIn("示例", inv.read(PAGE))
            entry = inv.load()["pages"][PAGE]
            self.assertEqual(entry["state"], "needs-review")
            self.assertEqual(entry["reviewFrom"], [self.base, PAGE])
            self.commit()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            review_diff(inv.load(), PAGE)
        self.assertIn("+Two", out.getvalue())
        reviewed = inv.update(inv.load(), inv.documents(), target, marks={PAGE: "reviewed"})
        self.assertNotIn("reviewFrom", reviewed["pages"][PAGE])

    def test_dirty_and_conflicted_worktree(self):
        target = self.upstream(EN.replace("# Sample", "# New heading"))
        write(PAGE, ZH + "编辑中")
        with self.assertRaises(ValueError):
            inv.sync(self.data, target)
        self.assertIn("编辑中", inv.read(PAGE))
        write(PAGE, ZH)
        with self.assertRaises(ValueError):
            inv.sync(self.data, target)
        self.assertTrue(inv.git("ls-files", "-u"))
        with self.assertRaises(ValueError):
            inv.finish(self.data, inv.documents(), [], [])
        write(PAGE, inv.git("show", target + ":" + PAGE) + "\n")
        inv.git("add", PAGE)
        with self.assertRaisesRegex(ValueError, "中文差异消失"):
            inv.finish(self.data, inv.documents(), [], [])
        inv.git("merge", "--abort")
        self.assertEqual(inv.read(PAGE), ZH)
        # Aborting leaves the temporary branch behind. Retry must not reset it.
        branch = inv.git("branch", "--show-current")
        with self.assertRaises(ValueError):
            inv.sync(self.data, target)
        self.assertNotEqual(branch, inv.git("branch", "--show-current"))
        inv.git("merge", "--abort")

    def test_rename_and_new_page(self):
        new = "topics/moved.md"
        inv.git("switch", "-q", "main")
        inv.git("mv", PAGE, new)
        write("topics/another.md", "# Another\n")
        target = self.commit()
        inv.git("switch", "-q", "cn")
        inv.sync(self.data, target)
        inv.finish(self.data, inv.documents(), [], [])
        pages = inv.load()["pages"]
        self.assertNotIn(PAGE, pages)
        self.assertEqual(pages[new]["state"], "partial")
        self.assertEqual(pages["topics/another.md"]["state"], "untranslated")
        self.assertEqual(inv.read(new), ZH)

    def test_retire_requires_explicit_path(self):
        inv.git("switch", "-q", "main")
        inv.git("rm", PAGE)
        target = self.commit()
        with self.assertRaisesRegex(ValueError, "retire"):
            inv.update(self.data, {}, target)
        self.assertFalse(inv.update(self.data, {}, target, retired=[PAGE])["pages"])

    def test_rewritten_page_manual_mapping(self):
        new = "topics/new.topic"
        inv.git("switch", "-q", "main")
        inv.git("rm", PAGE)
        write(new, '<topic title="Rewritten"/>')
        target = self.commit()
        data = inv.update(self.data, {new: '<topic title="新页面"/>'}, target, moves={new: PAGE})
        self.assertEqual(data["pages"][new]["reviewFrom"], [self.base, PAGE])

    def test_markup_and_glossary(self):
        text = ZH + "\n%version% 侦听器\n```md\n侦听器 [](absent.md)\n```\n"
        self.assertEqual(len(list(terminology({PAGE: text}))), 1)
        self.assertFalse(list(sources({PAGE: text})))
        current = inv.update(self.data, {PAGE: text}, self.base)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(check(current, {PAGE: text}))
            self.assertTrue(check(current, {PAGE: text}, strict=True))
        for broken in ["%unknown%", "[](missing.md)", "![alt](missing.png)",
                       '<include from="sample.md" element-id="bad"/>',
                       '{src="unknown.java"}', '<primary-label ref="bad"/>', "<<<<<<< ours"]:
            with self.subTest(broken=broken):
                self.assertTrue(list(sources({PAGE: text + broken})))

    def test_builder_report_and_rendered_links(self):
        report = {"testsTotal": 1, "testsErrorsCount": 0, "testsWarningsCount": 0, "testsErrors": {}}
        write("report.json", json.dumps(report))
        with zipfile.ZipFile("webHelpImages.zip", "w") as z:
            z.writestr("example.png", b"png")
        with zipfile.ZipFile("webHelpIJS2.zip", "w") as z:
            z.writestr("sample.html.md", "sample")
            z.writestr("sample.html", '<img src="images/example.png"><a href="#not-found">x</a>')
        self.assertIn("锚点不存在", next(artifacts(Path("."))))
        report["testsErrorsCount"] = 1
        write("report.json", json.dumps(report))
        self.assertIn("构建报告", next(artifacts(Path("."))))


if __name__ == "__main__":
    unittest.main()
