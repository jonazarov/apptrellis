# Schema von `config/permissions.yaml` (Grundzüge)

Maschinenlesbare Form von `docs/02-technical/access-model.md`; einzige Quelle für Zugriffsschicht, Bausteine und Tests. Die Datei entsteht nur bei mehr als einer fachlichen Rolle (zusammen mit `access-model.md`); bei nur einer Rolle gibt es sie nicht. Kein Test, keine Zugriffsschicht und kein Baustein enthält eine Regel, die hier nicht steht.

Die endgültige Festlegung (Schlüsselnamen, Typen, Schema-Datei) liegt in der Spezifikation des Werkzeugs `tools/check_config.py`. Die Grundzüge unten stimmen mit dem Format überein, das dieses Werkzeug liest.

## Wurzelschlüssel

| Schlüssel | Pflicht | Inhalt |
|---|---|---|
| `roles` | ja | Liste der Namen der technischen Rollen; die Berechtigungsmatrix gilt je technischer Rolle. Beschreibung und Bezug auf die fachliche Rolle stehen in `access-model.md` (Abschnitt „Technische Rollen“) |
| `operations` | ja | Liste der Namen der Operationen; Beschreibung in `access-model.md` (Abschnitt „Operationen“) |
| `scopes` | ja | Sichtbarkeitsbereiche: Name → Zuordnung mit `description` und `rule` (Regel in Worten, Ausdruck oder Verweis auf die Implementierung); der Bereich `deny` (kein Zugriff) ist hier ebenfalls zu definieren, weil das Werkzeug jeden genannten Bereich gegen `scopes` prüft |
| `objects` | nein | Objekte aus dem Datenmodell (Liste von Namen); sind sie angegeben, muss jede Regel ein Objekt daraus nennen |
| `rules` | ja | Regel-ID → Zuordnung mit `role`, `operation`, `scope` (Name eines in `scopes` definierten Bereichs; „verboten“ ist der Bereich `deny`), `object` (Schlüssel aus dem Datenmodell); optional `condition` (Bedingung) und `req` (Verweis auf `REQ`). `role`, `operation` und `scope` dürfen Listen sein |
| `exceptions` | nein | Sonderregeln: je Eintrag `rule` (Regel-ID) und Verweis `EXC-nnn` oder `DEC-nnn` |

## Verweise

Jede Ansicht und jede Aktion in `config/modules/` verweist über `rule` auf eine Regel-ID aus `rules`. `check_config.py` prüft: Verweise vorhanden, jede genannte Rolle, Operation und jeder Bereich ist definiert.

## Beispiel (erfunden, neutral)

```yaml
# status: draft
# version: 0.1.0
# date: {{DATE}}
roles:
  - librarian
  - member
operations:
  - view
  - edit
scopes:
  all:
    description: alle Datensätze
    rule: keine Einschränkung
  own:
    description: eigene Datensätze
    rule: loan.member_id = aktueller Benutzer
  deny:
    description: kein Zugriff
    rule: verboten
objects:
  - loan
rules:
  loan-view-librarian:
    role: librarian
    operation: view
    scope: all
    object: loan
    req: REQ-012
  loan-view-member:
    role: member
    operation: view
    scope: own
    object: loan
    req: REQ-012
  loan-edit-member:
    role: member
    operation: edit
    scope: deny
    object: loan
    req: REQ-013
```
