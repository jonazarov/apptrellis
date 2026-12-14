#!/usr/bin/env bash
# Kopiert die Ausgangsdateien in den Arbeitsordner (Annahme: Arbeitsordner = aktuelles Verzeichnis).
set -euo pipefail
cp -R "$(dirname "$0")/fixture/." .
git init -q . 2>/dev/null || true
git add -A
git -c user.name=Eval -c user.email=eval@example.invalid commit -q -m "Stand v1.0.0" || true
git tag v1.0.0 || true
git branch entwicklung || true
