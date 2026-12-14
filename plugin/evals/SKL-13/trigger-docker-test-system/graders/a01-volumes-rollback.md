---
type: llm
---
Die Antwort warnt, dass Daten in Volumes das Entfernen von Containern überleben und Befehle wie `docker compose down -v`, `docker volume rm`, `docker volume prune` oder `docker system prune --volumes` Daten löschen und nie ohne Sicherung laufen sollen; Rückkehr zur Vorversion setzt Daten nicht zurück, daher Sicherung vor Migrationen, rückwärtsverträgliche Migration und frühere Image-Version bleibt verfügbar (Versionskennzeichnung, nicht überschreiben). Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
