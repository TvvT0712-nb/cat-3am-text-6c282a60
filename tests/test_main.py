import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
entry_main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(entry_main)


class CatTextTests(unittest.TestCase):
    def test_line_passes_gate(self):
        line = entry_main.CAT_TEXT
        self.assertEqual(line, line.strip())
        self.assertNotIn("\n", line)
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 120)
        self.assertTrue(line.strip())

    def test_line_is_specific_3am_cat_text(self):
        line = entry_main.CAT_TEXT.lower()
        self.assertIn("3:", line)
        self.assertIn("moth", line)
        self.assertIn("shoe", line)

    def test_write_entry_creates_parent_and_one_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = pathlib.Path(tmp) / "nested" / "entry.txt"
            entry_main.write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), entry_main.CAT_TEXT + "\n")

    def test_validate_rejects_multiline_and_overlong(self):
        with self.assertRaises(ValueError):
            entry_main.validate_line("one\ntwo")
        with self.assertRaises(ValueError):
            entry_main.validate_line("x" * 121)
        with self.assertRaises(ValueError):
            entry_main.validate_line("   ")


if __name__ == "__main__":
    unittest.main()
