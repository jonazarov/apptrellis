---
type: llm
---
Die Antwort nennt mindestens zwei konkrete Erkennungsmerkmale, z.B. eingebettete Zugangsdaten (`ConvertTo-SecureString -AsPlainText`, `-Password` mit Literal), unnötige Administratorrechte (`#Requires -RunAsAdministrator`, `Start-Process -Verb RunAs`, `Set-ExecutionPolicy Bypass`), `Invoke-Expression` mit externen Eingaben, kopierte Logikblöcke in mehreren `.ps1`-Dateien oder fest verdrahtete Servernamen/Pfade. Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
