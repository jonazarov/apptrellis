"""Abnahmefaelle PKG-05 (scripts/check_budget.py)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from apptrellis_testlib import REPO, TempCase, write

sys.path.insert(0, str(REPO / "scripts"))
import check_budget  # noqa: E402

BUDGETS = (
    "command_skill:\n  default: 600\nstart_reading:\n  default: 1500\nagent:\n  default: 600\nrule:\n  default: 900\n"
    "tech_skill:\n  default: 900\ntech_section:\n  default: 300\n"
    "description:\n  command: 60\n  tech_skill: 60\n  agent: 60\n"
    "duplicates:\n  min_chars: 50\n  allowed:\n    - agent-contract.md + coordination.md\n"
)
READING = "demo:\n  read: [core-rules.md]\n  delegate: [delegation.md]\nother:\n  read: [core-rules.md]\n"
SENTENCE = "Dieser Satz steht in einer Regeldatei und darf nirgends sonst wiederholt werden."
CONTRACT = "Dieser gemeinsame Wortlaut steht nach der Spezifikation in beiden Dateien zugleich."


def command(body: str = "Ablauf.\n", description: str = "Kurz") -> str:
    return f"---\nname: demo\ndescription: {description}\ndisable-model-invocation: true\n---\n# Befehl\n\n{body}"


class Budget(TempCase):
    def setUp(self) -> None:
        super().setUp()
        root = self.tmp
        write(root / "scripts/budgets.yaml", BUDGETS)
        write(root / "plugin/rules/reading.yaml", READING)
        write(root / "plugin/rules/core-rules.md", "# Regeln\n\nKurz.\n")
        write(root / "plugin/rules/delegation.md", f"# Aufträge\n\n{SENTENCE}\n")
        write(root / "plugin/rules/agent-contract.md", f"# Vertrag\n\n{CONTRACT}\n")
        write(root / "plugin/rules/coordination.md", f"# Koordination\n\n{CONTRACT}\n")
        write(root / "plugin/skills/demo/SKILL.md", command())
        write(root / "plugin/skills/other/SKILL.md", command())
        write(root / "plugin/skills/tech-x/SKILL.md",
              "---\nname: tech-x\ndescription: Kurz\n---\n# X\n\n## 1. Eins\n\nText.\n\n## 2. Zwei\n\nText.\n")
        write(root / "plugin/agents/worker.md", "---\nname: worker\ndescription: Kurz\n---\n# Fachexperte\n\nAblauf.\n")

    def kinds(self) -> list[str]:
        return sorted({line.split(" ", 1)[0] for line in check_budget.check(self.tmp).findings})

    def test_repo_is_within_budget(self) -> None:
        report = check_budget.check(REPO)
        self.assertEqual(report.findings, [])

    def test_clean_fixture(self) -> None:
        self.assertEqual(self.kinds(), [])
        self.assertEqual(check_budget.main(["--root", str(self.tmp)]), 0)

    def test_command_over_budget(self) -> None:
        write(self.tmp / "plugin/skills/demo/SKILL.md", command("Wort " * 400))
        self.assertEqual(self.kinds(), ["COMMAND", "START"])
        self.assertEqual(check_budget.main(["--root", str(self.tmp)]), 1)

    def test_other_budgets(self) -> None:
        write(self.tmp / "plugin/agents/worker.md", "---\nname: worker\ndescription: " + "lang " * 20 + "\n---\n" + "Wort " * 200)
        write(self.tmp / "plugin/rules/core-rules.md", "Regel " * 200)
        write(self.tmp / "plugin/skills/tech-x/SKILL.md",
              "---\nname: tech-x\ndescription: Kurz\n---\n# X\n\n## 1. Eins\n\n" + "Wort " * 80 + "\n")
        self.assertEqual(self.kinds(), ["AGENT", "DESCRIPTION", "RULE", "TECH_SECTION"])

    def test_duplicate_in_files_read_together(self) -> None:
        write(self.tmp / "plugin/skills/demo/SKILL.md", command(f"1. {SENTENCE}\n"))
        self.assertEqual(self.kinds(), ["DUPLICATE"])
        write(self.tmp / "plugin/skills/demo/SKILL.md", command())
        write(self.tmp / "plugin/agents/worker.md",
              f"---\nname: worker\ndescription: Kurz\n---\nLies `rules/delegation.md`.\n\n* {SENTENCE}\n")
        self.assertEqual(self.kinds(), ["DUPLICATE"])

    def test_no_duplicate_when_not_read_together_or_allowed(self) -> None:
        write(self.tmp / "plugin/skills/other/SKILL.md", command(f"{SENTENCE}\n"))
        self.assertEqual(self.kinds(), [])

    def test_forbidden(self) -> None:
        write(self.tmp / "plugin/agents/worker.md",
              "---\nname: worker\ndescription: Kurz\n---\nLies `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`.\n")
        write(self.tmp / "plugin/skills/demo/SKILL.md", command("## Gemeinsame Startschritte\n\nText.\n"))
        self.assertEqual(self.kinds(), ["FORBIDDEN"])
        self.assertEqual(len(check_budget.check(self.tmp).findings), 2)

    def test_missing_budgets(self) -> None:
        (self.tmp / "scripts/budgets.yaml").unlink()
        self.assertEqual(check_budget.main(["--root", str(self.tmp)]), 2)


if __name__ == "__main__":
    unittest.main()
