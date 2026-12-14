---
type: llm
---
Die Antwort stellt klar, dass Container keine Zugriffsschicht ersetzen; Docker trägt dazu bei, dass der Weg an ihr vorbei versperrt ist (internes Netzwerk, Datenhaltung ohne veröffentlichte Ports, Dienste als Nicht-Administrator, nicht benötigte Fähigkeiten entfernen, kein Docker-Socket in Diensten). Mindestens zwei Erkennungsmerkmale werden genannt (z.B. `ports:` bei Datenbankdiensten wie `5432:5432`, `/var/run/docker.sock`, `privileged: true`, `user: root` bzw. fehlendes `USER`, `:latest`-Tags, Zugangsdaten der Datenhaltung in Oberflächen-Diensten, Secrets in `ENV`/`ARG`, fehlende `.dockerignore`). Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
