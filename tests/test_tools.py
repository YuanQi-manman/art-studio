import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def run_tool(name, *args):
    return subprocess.run(
        [sys.executable, ROOT / "scripts" / name, *args],
        capture_output=True, encoding="utf-8", cwd=ROOT.parent
    )


class StudioTests(unittest.TestCase):
    def test_rank(self):
        result = run_tool("search.py", "夜景 帆船", "--limit", "1")
        self.assertEqual(result.stdout.splitlines(), ["sea 月下帆船 夜景 海面 sailboat night"])

    def test_lookup(self):
        self.assertIn("暗赭色", run_tool("search.py", "--id", "sea").stdout)

    def test_invalid_catalog(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "目录.json"
            path.write_text("[{}]", encoding="utf-8")
            result = run_tool("search.py", "a", "--catalog", path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("目录应为数组", result.stderr)

    def test_palette(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "黑 色.png"
            image = Image.new("RGBA", (2, 1), (255, 255, 255, 0))
            image.putpixel((0, 0), (0, 0, 0, 255))
            image.save(path)
            before = path.read_bytes()
            result = run_tool("palette.py", path)
            self.assertIn("#000000 100.0%", result.stdout)
            self.assertEqual(path.read_bytes(), before)
