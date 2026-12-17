"""Tests for generating the Chinese Writerside export."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api_changes import localize_changes
from localize import END, START, descriptor, extension_list, localize


class LocalizationTests(unittest.TestCase):
    def test_descriptor_scope_and_code(self):
        source = f"Title\n{START}\n  Title\n~~~\nTitle\n~~~\n{END}\nTitle"
        self.assertEqual(descriptor(source, {"Title": "标题"}),
                         source.replace("  Title", "  标题"))

    def test_new_prose_and_incomplete_region(self):
        for text in (f"{START}\nMissing new text\n{END}", START, END):
            with self.assertRaises(ValueError):
                descriptor(text, {})

    def test_listener_anchor(self):
        result = extension_list("### Android Plugin – Listeners\n| Topic | Listener |\n")
        self.assertIn('监听器 {id="android-plugin-listeners"}', result)
        self.assertIn("| 主题 | 监听器 |", result)

    def test_change_pattern(self):
        original = "\x60p.SomeClass\x60 class removed\n: 请迁移。\n"
        result = localize_changes(original)
        self.assertNotIn("class removed", result)
        self.assertIn("\x60p.SomeClass\x60", result)
        self.assertTrue(result.endswith("\n: 请迁移。\n"))
        self.assertEqual(localize_changes(result), result)

    def test_repository_is_protected(self):
        with self.assertRaises(ValueError):
            localize(Path(__file__).resolve().parents[2])
