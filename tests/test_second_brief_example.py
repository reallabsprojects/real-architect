"""Offline regression for the documented second synthetic brief, not a CLI feature."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills/real-architect/scripts/architect.py"
BASE = ROOT / "docs/examples/mini-brief"
EXAMPLE = BASE / "second-brief"
TOKENS = BASE / "inputs/tokens.light.json"


class TestSecondBriefExample(unittest.TestCase):
    def cli(self, *args):
        result = subprocess.run([sys.executable, str(CLI), *map(str, args)],
                                capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_reproduce_bilingual_exports(self):
        with tempfile.TemporaryDirectory() as loc:
            project = Path(loc) / "seed-journal-example"
            self.cli("init", project, "--name", "Example Seed Journal", "--lang", "fa", "--mode", "quick")
            self.assertEqual(json.loads((project / "project.json").read_text(encoding="utf-8"))["direction"], "rtl")
            exports = {}
            for lang, direction, title, pending in (
                ("en", "ltr", "Brand book", "pending"),
                ("fa", "rtl", "راهنمای هویت برند", "در انتظار تأیید"),
            ):
                out = project / f"book.{lang}.html"
                self.cli("brandbook", EXAMPLE / "inputs/brand-dna.json", TOKENS, out, "--lang", lang)
                html = out.read_text(encoding="utf-8")
                exports[lang] = html
                self.assertEqual(html, (EXAMPLE / "outputs" / f"brandbook.{lang}.html").read_text(encoding="utf-8"))
                self.assertIn(f'<html lang="{lang}" dir="{direction}">', html)
                self.assertIn(f"· {title}</title>", html)
                self.assertIn(f"<td>{pending}</td>", html)
                self.assertIn('<bdi dir="ltr">v0.0.1</bdi>', html)
                self.assertIn("دفتر بذر نمونه", html)
                self.assertIn("0 issues", self.cli("rtl-lint", out))
            swatches = lambda content: re.findall(r'<div class="sw" style="[^"]+">.*?</div>', content)
            self.assertEqual(len(swatches(exports["en"])), 7)
            self.assertEqual(swatches(exports["en"]), swatches(exports["fa"]))

    def test_documented_contrast_pair(self):
        result = json.loads(self.cli("contrast", TOKENS, EXAMPLE / "inputs/contrast-pairs.json", "--json"))
        expected = json.loads((EXAMPLE / "outputs/contrast.json").read_text(encoding="utf-8"))
        self.assertTrue(result["passed"])
        self.assertEqual(len(result["pairs"]), 1)
        # Python 3.12 changed float summation precision. Compare metadata
        # exactly, but allow insignificant numerical differences in ratios.
        expected_ratio = expected["pairs"][0]["ratio"]
        self.assertAlmostEqual(result["pairs"][0]["ratio"], expected_ratio, places=8)
        normalized = {**result, "pairs": [{**result["pairs"][0], "ratio": expected_ratio}]}
        self.assertEqual(normalized, expected)
        pair = result["pairs"][0]
        self.assertEqual((pair["foreground"], pair["background"], pair["minimum"]),
                         ("color.text", "color.surface", 4.5))
        self.assertTrue(pair["passed"])
        self.assertAlmostEqual(pair["ratio"], 17.16548075243439, places=8)
