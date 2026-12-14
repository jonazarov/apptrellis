---
type: llm
---
Die Antwort nennt konkrete Erkennungsmerkmale: für Einzelstücke z.B. REST-Pfade (`/rest/api/`, `/wiki/api/`) außerhalb des zentralen Atlassian-Clients, hartkodierte `customfield_`-Kennungen oder JQL-Texte im Modulcode, eigene Paginierungs- oder 429-Schleifen; für Zugriffe an der Zugriffsschicht vorbei z.B. Atlassian-Token im Oberflächencode, Atlassian-Aufrufe in Browser-Komponenten, Dienstkonto-Aufrufe ohne Prüfung des Benutzers, Webhook ohne Signaturprüfung. Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
