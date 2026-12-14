#!/usr/bin/env bash
# Kopiert die Ausgangsdateien in den Arbeitsordner (Annahme: Arbeitsordner = aktuelles Verzeichnis).
set -euo pipefail
cp -R "$(dirname "$0")/fixture/." .
git init -q -b main . 2>/dev/null || git init -q .
git config user.email "eval@example.invalid"
git config user.name "Eval"
git add -A
git commit -q -m "Ausgangsstand"
git checkout -q -b develop
echo "Beispiel" > CHANGES.txt
git add -A
git commit -q -m "Stand develop"
