import tempfile
import unittest
from pathlib import Path
from check_portfolio import check

class PortfolioChecks(unittest.TestCase):
    def test_valid_relative_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# Target", encoding="utf-8")
            (root / "README.md").write_text("[Target](target.md)", encoding="utf-8")
            self.assertEqual(check(root), [])

    def test_missing_relative_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[Missing](missing.md)", encoding="utf-8")
            self.assertEqual(len(check(root)), 1)

    def test_inconsistent_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "powershell-automation"
            folder.mkdir()
            (folder / "sample-test.csv").write_text("A,B\n1\n", encoding="utf-8")
            self.assertEqual(len(check(root)), 1)

if __name__ == "__main__":
    unittest.main()
