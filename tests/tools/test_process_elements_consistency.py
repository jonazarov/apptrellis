# spec: RUL-05
"""Prozesselemente in plugin/rules/process-elements.yaml und plugin/tools/project_config.py stimmen überein."""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None


def _load_project_config():
    spec = importlib.util.spec_from_file_location("project_config", PLUGIN / "tools" / "project_config.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["project_config"] = module
    spec.loader.exec_module(module)
    return module


@unittest.skipUnless(yaml is not None, "PyYAML nicht installiert")
class ProcessElementsConsistencyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.data = yaml.safe_load((PLUGIN / "rules" / "process-elements.yaml").read_text(encoding="utf-8"))
        self.pc = _load_project_config()

    def test_elements(self) -> None:
        self.assertEqual(list(self.data["elements"].keys()), list(self.pc.ELEMENTS))

    def test_classes_and_protection(self) -> None:
        self.assertEqual(tuple(self.data["classes"].keys()), self.pc.CLASSES)
        self.assertEqual(tuple(self.data["protection"].keys()), self.pc.PROTECTIONS)

    def test_extra_values(self) -> None:
        yaml_extra = {
            name: tuple(element.get("extra-values", {}).keys())
            for name, element in self.data["elements"].items()
            if element.get("extra-values")
        }
        self.assertEqual(yaml_extra, self.pc.EXTRA_VALUES)


if __name__ == "__main__":
    unittest.main()
