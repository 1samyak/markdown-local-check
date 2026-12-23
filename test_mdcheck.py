import tempfile
import unittest
from pathlib import Path
from mdcheck import check_file

class LinkTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "docs" / "readme.md"
        self.source.parent.mkdir()
        (self.root / "notes.txt").write_text("sample")
        (self.source.parent / "a b.png").write_text("synthetic")

    def tearDown(self):
        self.temp.cleanup()

    def check(self, text):
        self.source.write_text(text)
        return check_file(self.source, self.root)

    def test_valid_paths(self):
        self.assertEqual(self.check("[note](../notes.txt) ![image](a%20b.png) [root](/notes.txt)"), [])

    def test_missing_and_lines(self):
        self.assertEqual(self.check("hello\n[bad](missing.txt)"),
                         [(2, "missing target: missing.txt")])

    def test_outside(self):
        self.assertEqual(self.check("[escape](../../outside.txt)"),
                         [(1, "outside root: ../../outside.txt")])

    def test_external_and_fragment(self):
        self.assertEqual(self.check("[x](https://example.org) [y](#intro) [z](mailto:foo@example.org)"), [])

    def test_fenced_code(self):
        self.assertEqual(self.check("```markdown\n[x](bad)\n```"), [])

    def test_symlink_escape(self):
        (self.root / "escape").symlink_to(Path(self.temp.name).parent)
        self.assertIn("outside root", self.check("[x](/escape)")[0][1])

if __name__ == "__main__":
    unittest.main()
