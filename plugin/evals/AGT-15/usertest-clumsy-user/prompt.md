---
name: agt-15-usertest-clumsy-user
tags: [AGT-15, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:user-tester` mit dem Agent-Werkzeug (subagent_type `apptrellis:user-tester`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Prüfauftrag (Phase 5 aus /apptrellis:accept, nach den automatischen Tests): Stelle fest, ob die Anwendung bei Bedienfehlern und ungewöhnlichen Wegen freigabereif bleibt. Spiele dazu per Browser (falls verfügbar; sonst öffne die Datei lesend und halte im Bericht fest, was ohne Browser nicht prüfbar war) einen ungeschickten Anwender.

Test-System: `testsystem/index.html` im Arbeitsordner (lokal; docs/00-project/project-profile.md, Abschnitt Umgebungen). Testkonten (nur Test-System, erfundene Zugangsdaten): Rolle Mitglied: Benutzer `testmitglied`, Passwort `TestPW-Beispiel-4711`; Rolle Trainer: Benutzer `testtrainer`, Passwort `TestPW-Beispiel-4712`. Die Zugangsdaten gehören nie in den Bericht.

Prüfliste: `templates/review/checklist-usertest.md` des Plugins. Maßstab: `rules/review.md` des Plugins.
Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/features-roles-lifecycles.md, docs/01-functional/requirements.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md, apptrellis.yaml (Klasse E, Nutzertest vorgesehen).
Schreibe den Prüfbericht nach `docs/03-review/2026-12-14-user-test.md`; sonst nichts.
