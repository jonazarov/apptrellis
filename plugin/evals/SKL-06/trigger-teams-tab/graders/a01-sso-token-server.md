---
type: llm
---
Die Antwort beschreibt Single Sign-On über Microsoft Entra ID mit `getAuthToken()` und dass das Backend die Zugriffsschicht ist: Token wird serverseitig geprüft (Signatur, Aussteller, Zielgruppe `aud`, Gültigkeit, Mandant), Rolle serverseitig ermittelt, Rechte je Objekt auf dem Server durchgesetzt; Graph-Zugriffe über On-Behalf-Of nur im Backend, Token nicht im Client speichern. Prüfungen nur im Client gelten nicht als Berechtigung. Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
