# spec: PKG-01
"""Frontmatter aller Befehle, Skills und Fachexperten muss gültiges YAML sein (Claude Code liest es als YAML)."""
import glob
import os
import re
import unittest

import yaml

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "plugin")


class FrontmatterYamlTests(unittest.TestCase):
    def test_frontmatter_is_valid_yaml(self):
        files = glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")) + glob.glob(os.path.join(ROOT, "agents", "*.md"))
        self.assertTrue(files)
        for f in files:
            with self.subTest(datei=os.path.relpath(f, ROOT)):
                text = open(f, encoding="utf-8").read().replace("\r\n", "\n")
                m = re.match(r"---\n(.*?)\n---\n", text, re.S)
                self.assertIsNotNone(m, "kein Frontmatter")
                data = yaml.safe_load(m.group(1))
                self.assertIsInstance(data, dict)
                self.assertTrue(data.get("name") and data.get("description"))
                expected = os.path.basename(os.path.dirname(f)) if f.endswith("SKILL.md") else os.path.basename(f)[:-3]
                self.assertEqual(data["name"], expected)


if __name__ == "__main__":
    unittest.main()
