"""Abnahmefaelle HOK-06 (hook_dependency_notice.py)."""
from __future__ import annotations

import json
import unittest

from apptrellis_testlib import ProjectCase, write

S = "hook_dependency_notice.py"


class DependencyNoticeTests(ProjectCase):
    def message(self, r) -> str:
        self.assertEqual(r.code, 0, r.err)
        if not r.out:
            return ""
        return json.loads(r.out)["hookSpecificOutput"]["additionalContext"]

    def pkg(self, deps: dict, scripts: dict | None = None) -> str:
        return json.dumps({"name": "x", "scripts": scripts or {}, "dependencies": deps}, indent=2)

    def test_01_new_pinned_npm_dependency(self):
        r = self.write_event(S, "package.json", self.pkg({"lodash": "4.17.21"}))
        m = self.message(r)
        self.assertIn("lodash", m)
        self.assertIn("Neu", m)
        self.assertNotIn("nicht festgeschrieben", m)
        self.assertIn("Neue Abhängigkeiten prüft ein Mensch", m)
        self.assertIn("/apptrellis:approve", m)

    def test_02_unpinned(self):
        m = self.message(self.write_event(S, "package.json", self.pkg({"lodash": "^4.17.0"})))
        self.assertIn("lodash", m)
        self.assertIn("nicht festgeschrieben", m)

    def test_03_only_scripts_changed(self):
        write(self.root / "package.json", self.pkg({"lodash": "4.17.21"}))
        r = self.write_event(S, "package.json", self.pkg({"lodash": "4.17.21"}, {"test": "x"}))
        self.assertEqual((r.code, r.out), (0, ""))

    def test_04_requirements_pinned(self):
        write(self.root / "requirements.txt", "flask==3.0.0\n")
        m = self.message(self.write_event(S, "requirements.txt", "flask==3.0.0\nrequests==2.32.0\n"))
        self.assertIn("requests 2.32.0", m)
        self.assertNotIn("nicht festgeschrieben", m)

    def test_05_requirements_unpinned(self):
        write(self.root / "requirements.txt", "flask==3.0.0\n")
        m = self.message(self.write_event(S, "requirements.txt", "flask==3.0.0\nrequests\n"))
        self.assertIn("requests", m)
        self.assertIn("nicht festgeschrieben", m)

    def test_06_pyproject_removed(self):
        write(self.root / "pyproject.toml", '[project]\nname = "x"\ndependencies = ["flask==3.0.0", "requests==2.32.0"]\n')
        m = self.message(self.write_event(S, "pyproject.toml", '[project]\nname = "x"\ndependencies = ["flask==3.0.0"]\n'))
        self.assertIn("Entfernt", m)
        self.assertIn("requests", m)

    def test_07_lockfile(self):
        write(self.root / "package-lock.json", '{"a": 1}')
        m = self.message(self.write_event(S, "package-lock.json", '{"a": 2}'))
        self.assertIn("geändert", m)
        self.assertNotIn("Neu:", m)

    def test_08_name_does_not_match(self):
        r = self.write_event(S, "src/requirements.py", "x = 1\n")
        self.assertEqual((r.code, r.out), (0, ""))

    def test_09_dockerfile_edit(self):
        write(self.root / "Dockerfile", "FROM python:3.11-slim\nCOPY . .\n")
        r = self.hook(S, "Edit", {"file_path": str(self.root / "Dockerfile"), "old_string": "python:3.11-slim", "new_string": "python:3.12-slim"})
        m = self.message(r)
        self.assertIn("geändert", m)
        self.assertIn("python", m)

    def test_10_pip_install(self):
        m = self.message(self.shell(S, "pip install requests"))
        self.assertIn("requests", m)
        self.assertIn("Neue Abhängigkeiten prüft ein Mensch", m)
        m = self.message(self.shell(S, "python -m pip install requests==2.32.0"))
        self.assertIn("requests 2.32.0", m)
        self.assertNotIn("nicht festgeschrieben", m)

    def test_11_powershell_install_module(self):
        m = self.message(self.shell(S, "Install-Module Foo", "PowerShell"))
        self.assertIn("Foo", m)

    def test_12_npm_install_without_package(self):
        for cmd in ("npm install", "pip install -r requirements.txt", "npm ci", "pip install .", "ls"):
            r = self.shell(S, cmd)
            self.assertEqual((r.code, r.out), (0, ""), cmd)

    def test_other_install_commands(self):
        for cmd in ("npm i lodash", "yarn add react", "pnpm add vite", "uv add httpx", "poetry add rich",
                    "go get github.com/x/y", "cargo add serde", "dotnet add package Foo", "composer require a/b",
                    "gem install rails", "winget install Foo.Bar", "uv pip install x", "Install-Package Foo"):
            self.assertIn("Paketinstallation", self.message(self.shell(S, cmd, "PowerShell" if "Install-P" in cmd else "Bash")), cmd)

    def test_13_invalid_file(self):
        m = self.message(self.write_event(S, "package.json", "{ das ist kein json"))
        self.assertIn("Namen nicht ermittelbar", m)

    def test_14_ignored_dirs(self):
        for rel in ("node_modules/x/package.json", ".venv/requirements.txt", "vendor/composer.json", "raw/package.json"):
            r = self.write_event(S, rel, self.pkg({"a": "^1"}))
            self.assertEqual((r.code, r.out), (0, ""), rel)

    def test_15_no_project(self):
        (self.root / "apptrellis.yaml").unlink()
        r = self.write_event(S, "package.json", self.pkg({"lodash": "^4"}))
        self.assertEqual((r.code, r.out), (0, ""))
        self.assertEqual(self.shell(S, "pip install requests").out, "")

    def test_never_blocks_on_error(self):
        from apptrellis_testlib import run_hook
        r = run_hook(S, "Write", {}, self.root, raw_stdin="kaputt")
        self.assertEqual(r.code, 0)
        self.assertIn("nicht geprüft", json.loads(r.out)["hookSpecificOutput"]["additionalContext"])

    def test_other_formats(self):
        cases = {
            "go.mod": ("module x\n\nrequire github.com/a/b v1.2.3\n", "github.com/a/b"),
            "Gemfile": ("gem 'rails', '~> 7.0'\n", "rails"),
            "pom.xml": ("<project><dependencies><dependency><groupId>g</groupId><artifactId>a</artifactId><version>1.0</version></dependency></dependencies></project>", "g:a"),
            "App.csproj": ('<Project><ItemGroup><PackageReference Include="Foo" Version="1.2.3" /></ItemGroup></Project>', "Foo"),
            "Cargo.toml": ('[dependencies]\nserde = "1.0"\n', "serde"),
            "composer.json": ('{"require": {"a/b": "^1.0"}}', "a/b"),
            "Pipfile": ('[packages]\nrequests = "*"\n', "requests"),
            "build.gradle": ("dependencies {\n    implementation 'org.x:lib:1.0'\n}\n", "org.x:lib"),
            "setup.cfg": ("[options]\ninstall_requires =\n    flask>=2\n", "flask"),
        }
        for name, (content, needle) in cases.items():
            m = self.message(self.write_event(S, name, content))
            self.assertIn(needle, m, name)


if __name__ == "__main__":
    unittest.main()
