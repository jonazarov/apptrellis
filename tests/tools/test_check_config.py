# spec: TOL-01
"""Tests für plugin/tools/check_config.py (Abnahmefaelle 1 bis 25 aus TOL-01).

Lauf: ``python -m unittest discover -s tests``
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[2] / "plugin" / "tools"
sys.path.insert(0, str(TOOLS))

import check_config  # noqa: E402

try:
    import yaml  # noqa: E402
except ImportError:  # pragma: no cover
    yaml = None

needs_yaml = unittest.skipUnless(yaml is not None, "PyYAML nicht installiert")

COMPONENTS = {
    "table": """
        component: table
        settings:
          columns:
            type: list
            required: true
            min: 1
            items:
              type: map
              keys:
                field: {type: string, required: true}
                formatting:
                  type: map
                  keys:
                    bold: {type: bool}
                    align: {type: enum, values: [left, right]}
          labels:
            type: map-of
            values:
              type: map
              keys:
                text: {type: string, required: true}
          row_actions:
            type: list
            items:
              type: map
              requires-rule: true
              keys:
                label: {type: string, required: true}
          toolbar:
            type: list
            items: {type: component, allowed: [filter]}
          page_size: {type: number}
    """,
    "form": """
        component: form
        settings:
          fields:
            type: list
            required: true
            items:
              type: map
              keys:
                name: {type: string, required: true}
                kind: {type: enum, values: [text, number, date]}
          buttons:
            type: list
            items:
              type: map
              requires-rule: true
              keys:
                label: {type: string, required: true}
          dialog: {type: component, allowed: [modal]}
    """,
    "modal": """
        component: modal
        settings:
          title: {type: string, required: true}
          body:
            type: list
            items: {type: component, allowed: [form]}
    """,
    "filter": """
        component: filter
        settings:
          field: {type: string, required: true}
          operator: {type: enum, values: [eq, like]}
    """,
}

PERMISSIONS = """
roles: [admin, clerk]
operations: [view, edit]
scopes:
  all: Alle Datensaetze
  own: Eigene Datensaetze
objects: [customer]
rules:
  r_view: {role: [admin, clerk], operation: view, object: customer, scope: all}
  r_edit: {role: admin, operation: edit, object: customer, scope: own}
"""

MODULE_OK = """
module: customers
views:
  - id: list
    use: table
    rule: r_view
    settings:
      columns:
        - field: name
          formatting: {bold: true, align: left}
      labels:
        name: {text: Name}
      row_actions:
        - label: Edit
          rule: r_edit
      toolbar:
        - use: filter
          field: name
  - id: edit
    use: form
    rule: r_edit
    settings:
      fields:
        - {name: name, kind: text}
      buttons:
        - {label: Save, rule: r_edit}
      dialog:
        use: modal
        title: Sicher?
        body:
          - use: form
            fields:
              - {name: reason}
            buttons:
              - {label: Ok, rule: r_edit}
"""


class Project:
    """Temporaeres Projekt mit config/-Ordner."""

    def __init__(self, name: str = "projekt") -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / name
        self.root.mkdir()

    def close(self) -> None:
        self._tmp.cleanup()

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(text).lstrip("\n"), encoding="utf-8")
        return p

    def standard(self, module: str = MODULE_OK, permissions: str | None = PERMISSIONS) -> None:
        for name, text in COMPONENTS.items():
            self.write(f"config/components/{name}.yaml", text)
        self.write("config/modules/customers.yaml", module)
        if permissions is not None:
            self.write("config/permissions.yaml", permissions)


def run(root: Path, *args: str, validator_cls=None) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    kwargs = {} if validator_cls is None else {"validator_cls": validator_cls}
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = check_config.main(["--root", str(root), *args], **kwargs)
    return code, out.getvalue(), err.getvalue()


def findings(root: Path, *args: str) -> tuple[int, dict]:
    code, out, _ = run(root, "--format", "json", *args)
    return code, json.loads(out)


def codes(data: dict) -> list[str]:
    return [f["code"] for f in data["findings"]]


@needs_yaml
class CheckConfigTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def module(self, text: str) -> None:
        self.p.standard(module=text)

    def test_01_valid_configuration(self) -> None:
        self.p.standard()
        code, data = findings(self.p.root)
        self.assertEqual(code, 0, data)
        self.assertEqual(data["findings"], [])
        self.assertEqual(data["warnings"], [])
        cov = data["coverage"]
        self.assertEqual(cov["visited"], cov["checked"])
        self.assertGreater(cov["visited"], 30)

    def test_01b_text_report_names_coverage(self) -> None:
        self.p.standard()
        code, out, _ = run(self.p.root)
        self.assertEqual(code, 0)
        self.assertIn("Knoten besucht:", out)
        self.assertIn("davon Befunde: 0", out)

    def test_02_unknown_key_top_level_of_view(self) -> None:
        self.module(MODULE_OK.replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        hits = [f for f in data["findings"] if f["code"] == "UNKNOWN_KEY"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["path"], "views[0].colour")
        self.assertEqual(hits[0]["file"], "config/modules/customers.yaml")
        self.assertEqual(hits[0]["line"], 5)

    def test_03_unknown_key_depth_five(self) -> None:
        self.module(MODULE_OK.replace("formatting: {bold: true, align: left}",
                                      "formatting: {bold: true, option: 1}"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["UNKNOWN_KEY"])
        self.assertEqual(data["findings"][0]["path"], "views[0].settings.columns[0].formatting.option")

    def test_04_thirty_unknown_keys(self) -> None:
        columns = []
        labels = {}
        for i in range(10):
            columns.append({"field": f"f{i}", f"unk_col_{i}": 1,
                            "formatting": {"bold": True, f"unk_fmt_{i}": {"deep": [1, {"x": 2}]}}})
            labels[f"label_{i}"] = {"text": "T", f"unk_lbl_{i}": 1}
        mod = {"module": "m", "views": [{"id": "v", "use": "table", "rule": "r_view",
                                          "settings": {"columns": columns, "labels": labels}}]}
        self.p.standard(module=yaml.safe_dump(mod, sort_keys=False))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data).count("UNKNOWN_KEY"), 30, data["findings"])
        self.assertEqual(len(data["findings"]), 30)
        self.assertEqual(len({f["path"] for f in data["findings"]}), 30)
        self.assertEqual(data["coverage"]["visited"], data["coverage"]["checked"])

    def test_05_component_not_allowed_here(self) -> None:
        self.module(MODULE_OK.replace("        - use: filter\n          field: name",
                                      "        - use: modal\n          title: X"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        hits = [f for f in data["findings"] if f["code"] == "UNKNOWN_COMPONENT"]
        self.assertEqual(len(hits), 1)
        self.assertIn("nicht zugelassen", hits[0]["message"])
        self.assertEqual(hits[0]["path"], "views[0].settings.toolbar[0].use")

    def test_06_component_without_definition(self) -> None:
        self.module(MODULE_OK.replace("    use: table\n", "    use: carousel\n", 1))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertIn("UNKNOWN_COMPONENT", codes(data))
        self.assertEqual(data["coverage"]["visited"], data["coverage"]["checked"])

    def test_07_missing_required(self) -> None:
        self.module(MODULE_OK.replace("      columns:\n        - field: name\n          formatting: {bold: true, align: left}\n", ""))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        hits = [f for f in data["findings"] if f["code"] == "MISSING_REQUIRED"]
        self.assertEqual([h["path"] for h in hits], ["views[0].settings.columns"])

    def test_08_type_mismatch(self) -> None:
        self.module(MODULE_OK.replace("      columns:\n        - field: name\n          formatting: {bold: true, align: left}\n",
                                      "      columns: 5\n"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["TYPE_MISMATCH"])

    def test_09_invalid_enum_value(self) -> None:
        self.module(MODULE_OK.replace("align: left", "align: middle"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["INVALID_VALUE"])
        self.assertEqual(data["findings"][0]["path"], "views[0].settings.columns[0].formatting.align")

    def test_09b_list_bounds(self) -> None:
        self.module(MODULE_OK.replace("      columns:\n        - field: name\n          formatting: {bold: true, align: left}\n",
                                      "      columns: []\n"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["INVALID_VALUE"])

    def test_10_duplicate_key(self) -> None:
        self.module(MODULE_OK.replace("        - field: name\n", "        - field: name\n          field: other\n"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["DUPLICATE_KEY"])
        self.assertEqual(data["findings"][0]["path"], "views[0].settings.columns[0].field")

    def test_11_yaml_error_does_not_stop_other_files(self) -> None:
        self.p.standard()
        self.p.write("config/modules/broken.yaml", "module: [unclosed\nviews: {\n")
        self.p.write("config/modules/other.yaml", MODULE_OK.replace("module: customers", "module: other")
                     .replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        by_file = {(f["file"], f["code"]) for f in data["findings"]}
        self.assertIn(("config/modules/broken.yaml", "YAML_ERROR"), by_file)
        self.assertIn(("config/modules/other.yaml", "UNKNOWN_KEY"), by_file)
        yerr = next(f for f in data["findings"] if f["code"] == "YAML_ERROR")
        self.assertGreaterEqual(yerr["line"], 1)

    def test_12_map_of_arbitrary_keys(self) -> None:
        mod = MODULE_OK.replace("        name: {text: Name}",
                                "        any_key_1: {text: A}\n        any_key_2: {text: B, extra: 1}")
        self.module(mod)
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["UNKNOWN_KEY"])
        self.assertEqual(data["findings"][0]["path"], "views[0].settings.labels.any_key_2.extra")

    def test_13_view_without_rule(self) -> None:
        self.module(MODULE_OK.replace("    rule: r_view\n", "", 1))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["MISSING_RULE"])
        self.assertEqual(data["findings"][0]["path"], "views[0]")

    def test_14_row_action_without_rule(self) -> None:
        self.module(MODULE_OK.replace("          rule: r_edit\n", "", 1))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["MISSING_RULE"])
        self.assertEqual(data["findings"][0]["path"], "views[0].settings.row_actions[0]")

    def test_14b_action_in_embedded_component_without_rule(self) -> None:
        self.module(MODULE_OK.replace("              - {label: Ok, rule: r_edit}", "              - {label: Ok}"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["MISSING_RULE"])
        self.assertIn("dialog.body[0].buttons[0]", data["findings"][0]["path"])

    def test_15_unknown_rule(self) -> None:
        self.module(MODULE_OK.replace("rule: r_view", "rule: r_ghost"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertIn("UNKNOWN_RULE", codes(data))

    def test_16_undefined_role_operation_scope(self) -> None:
        perm = PERMISSIONS.replace("role: admin, operation: edit", "role: boss, operation: erase") \
                          .replace("scope: own}", "scope: nowhere}")
        self.p.standard(permissions=perm)
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        got = set(codes(data))
        self.assertTrue({"UNDEFINED_ROLE", "UNDEFINED_OPERATION", "UNDEFINED_SCOPE"} <= got, got)

    def test_16b_undefined_object(self) -> None:
        self.p.standard(permissions=PERMISSIONS.replace("object: customer, scope: own", "object: ghost, scope: own"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertIn("UNDEFINED_OBJECT", codes(data))

    def test_17_unused_rule_is_warning(self) -> None:
        perm = PERMISSIONS + "  r_spare: {role: admin, operation: view, object: customer, scope: all}\n"
        self.p.standard(permissions=perm)
        code, data = findings(self.p.root)
        self.assertEqual(code, 0)
        self.assertEqual([w["code"] for w in data["warnings"]], ["UNUSED_RULE"])
        code, _ = findings(self.p.root, "--strict")
        self.assertEqual(code, 1)

    def test_17b_unused_role_scope_operation_are_warnings(self) -> None:
        perm = PERMISSIONS.replace("roles: [admin, clerk]", "roles: [admin, clerk, guest]") \
                          .replace("operations: [view, edit]", "operations: [view, edit, purge]") \
                          .replace("  own: Eigene Datensaetze", "  own: Eigene Datensaetze\n  none: Nichts")
        self.p.standard(permissions=perm)
        code, data = findings(self.p.root)
        self.assertEqual(code, 0)
        self.assertEqual(sorted(w["code"] for w in data["warnings"]),
                         ["UNUSED_OPERATION", "UNUSED_ROLE", "UNUSED_SCOPE"])

    def test_18_only_catalog_without_permissions(self) -> None:
        self.p.standard(permissions=None)
        code, data = findings(self.p.root, "--only", "catalog")
        self.assertEqual(code, 0)
        self.p.standard(module=MODULE_OK.replace("    use: table\n", "    use: table\n    colour: red\n", 1), permissions=None)
        code, data = findings(self.p.root, "--only", "catalog")
        self.assertEqual(code, 1)

    def test_18b_without_permissions_rights_skipped_with_note(self) -> None:
        self.p.standard(permissions=None)
        code, out, _ = run(self.p.root)
        self.assertEqual(code, 0)
        self.assertIn("Hinweis:", out)
        self.assertIn("übersprungen", out)

    def test_18c_only_rights_ignores_catalog_findings(self) -> None:
        self.p.standard(module=MODULE_OK.replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        code, data = findings(self.p.root, "--only", "rights")
        self.assertEqual(code, 0, data)

    def test_19_require_rights_without_permissions(self) -> None:
        self.p.standard(permissions=None)
        code, _, err = run(self.p.root, "--require-rights")
        self.assertEqual(code, 2)
        self.assertIn("permissions.yaml", err)

    def test_20_no_component_definitions(self) -> None:
        self.p.write("config/modules/customers.yaml", MODULE_OK)
        (self.p.root / "config" / "components").mkdir(parents=True)
        code, _, err = run(self.p.root)
        self.assertEqual(code, 2)
        self.assertIn("components", err)

    def test_20b_no_module_files(self) -> None:
        for name, text in COMPONENTS.items():
            self.p.write(f"config/components/{name}.yaml", text)
        code, _, _ = run(self.p.root)
        self.assertEqual(code, 2)

    def test_22_schema_unknown_type(self) -> None:
        self.p.standard()
        self.p.write("config/components/filter.yaml", """
            component: filter
            settings:
              field: {type: string, required: true}
              operator: {type: dropdown}
              nested:
                type: list
                items: {type: map, keys: {a: {type: gizmo}}}
              broken_list: {type: list}
        """)
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        schema = [f for f in data["findings"] if f["code"] == "SCHEMA_ERROR"]
        self.assertGreaterEqual(len(schema), 3)
        self.assertTrue(all(f["file"] == "config/components/filter.yaml" for f in schema))

    def test_22b_allowed_points_to_missing_component(self) -> None:
        self.p.standard()
        self.p.write("config/components/modal.yaml", """
            component: modal
            settings:
              body:
                type: list
                items: {type: component, allowed: [form, ghost]}
        """)
        code, data = findings(self.p.root)
        self.assertIn("SCHEMA_ERROR", codes(data))

    def test_23_coverage_gap_with_defective_walker(self) -> None:
        self.p.standard()

        class Gappy(check_config.Validator):
            def __init__(self, *a, **kw) -> None:
                super().__init__(*a, **kw)
                self.handlers.pop("list")  # Knotentyp wird nicht erreicht

        code, out, _ = run(self.p.root, "--format", "json", validator_cls=Gappy)
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertIn("COVERAGE_GAP", codes(data))
        gap = next(f for f in data["findings"] if f["code"] == "COVERAGE_GAP")
        self.assertTrue(gap["path"])
        self.assertLess(data["coverage"]["checked"], data["coverage"]["visited"])

    def test_24_json_format_contains_cases_2_to_10(self) -> None:
        # Fall 2 bis 10 in einer Datei; je Fall ein eigener View
        mod = {
            "module": "m",
            "views": [
                {"id": "a", "use": "table", "rule": "r_view", "colour": "red",
                 "settings": {"columns": [{"field": "x", "formatting": {"option": 1, "align": "middle"}}]}},
                {"id": "b", "use": "carousel", "rule": "r_view"},
                {"id": "c", "use": "table", "rule": "r_view", "settings": {}},
                {"id": "d", "use": "table", "rule": "r_view", "settings": {"columns": 7}},
                {"id": "e", "use": "table", "rule": "r_view",
                 "settings": {"columns": [{"field": "x"}], "toolbar": [{"use": "modal", "title": "t"}]}},
            ],
        }
        text = yaml.safe_dump(mod, sort_keys=False).replace("- id: c\n", "- id: c\n  id: c2\n", 1)
        self.p.standard(module=text)
        code, out, _ = run(self.p.root, "--format", "json")
        self.assertEqual(code, 1)
        data = json.loads(out)  # gültiges JSON
        for key in ("findings", "warnings", "coverage", "summary"):
            self.assertIn(key, data)
        self.assertEqual(set(data["coverage"]) >= {"visited", "checked"}, True)
        for f in data["findings"]:
            self.assertEqual(set(f), {"file", "line", "code", "path", "message"})
        got = set(codes(data))
        expected = {"UNKNOWN_KEY", "UNKNOWN_COMPONENT", "MISSING_REQUIRED", "TYPE_MISMATCH", "INVALID_VALUE",
                    "DUPLICATE_KEY"}
        self.assertTrue(expected <= got, expected - got)
        self.assertEqual(data["summary"]["findings"], len(data["findings"]))

    def test_24b_findings_sorted_by_file_and_line(self) -> None:
        self.p.standard(module=MODULE_OK.replace("align: left", "align: middle")
                        .replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        _, data = findings(self.p.root)
        keys = [(f["file"], f["line"]) for f in data["findings"]]
        self.assertEqual(keys, sorted(keys))

    def test_25_paths_with_spaces_and_umlauts(self) -> None:
        q = Project("Projekt Müller äöü")
        self.addCleanup(q.close)
        q.standard(module=MODULE_OK.replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        code, data = findings(q.root)
        self.assertEqual(code, 1)
        self.assertEqual(codes(data), ["UNKNOWN_KEY"])
        self.p.standard(module=MODULE_OK.replace("    use: table\n", "    use: table\n    colour: red\n", 1))
        _, ref = findings(self.p.root)
        self.assertEqual(data["findings"], ref["findings"])

    def test_nested_modules_directory_is_walked(self) -> None:
        self.p.standard()
        self.p.write("config/modules/sub/deeper/more.yml",
                     MODULE_OK.replace("module: customers", "module: more").replace("align: left", "align: middle"))
        code, data = findings(self.p.root)
        self.assertEqual(code, 1)
        self.assertEqual(data["findings"][0]["file"], "config/modules/sub/deeper/more.yml")

    def test_tool_writes_no_files(self) -> None:
        self.p.standard()
        before = sorted(str(p) for p in self.p.root.rglob("*"))
        run(self.p.root)
        self.assertEqual(before, sorted(str(p) for p in self.p.root.rglob("*")))


class MissingDependencyTests(unittest.TestCase):
    def test_21_pyyaml_missing(self) -> None:
        p = Project()
        self.addCleanup(p.close)
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(sys.modules, {"yaml": None}), contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(err):
            code = check_config.main(["--root", str(p.root)])
        self.assertEqual(code, 2)
        self.assertIn("PyYAML", err.getvalue())
        self.assertIn("setup", err.getvalue())


if __name__ == "__main__":
    unittest.main()
