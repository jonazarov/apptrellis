<!-- spec: RUL-01 -->
# Mindestregeln

Lies diese Regeln vollständig, bevor du arbeitest. Sie gelten für jeden Auftrag und für jede Sitzung.

## Die zehn Mindestregeln

Sie gelten für jede Anwendung, unabhängig von Projektklasse, Projektkonfiguration und Regelwerk:

1. Dokumentation und Konfiguration vor Code.
2. Jeder Phasenschritt trägt einen Freigabestand; Fachexperten setzen nur auf freigegebenen Ständen auf.
3. Wesentliche Entscheidungen werden protokolliert.
4. Verantwortlich ist immer der Mensch, der den Agenten beauftragt.
5. Merge und Release erfolgen nur nach ausdrücklicher Bestätigung eines Menschen. Ein Agent ohne Mensch in der Schleife führt beides nie aus. Agenten haben keinen Zugriff auf den Produktionsserver.
6. Secrets gehören nie in Repo, Image, Chat oder Log. Gerät eines hinein, wird es sofort erneuert.
7. Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests. Im Gespräch und bei der Vorführung eines Altsystems darf das Modell sie sehen, sofern kein Regelwerk das verbietet; festgehalten werden nur Struktur und anonymisierte Fassungen.
8. Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?); Versionen sind festgeschrieben.
9. Bekannte Lücken und befristete Ausnahmen werden in einer Liste geführt: was, warum, wer hat entschieden, bis wann.
10. Verletzt eine Aufgabe eine dieser Regeln, hält der Agent an und sagt, was und warum. Keine Umwege.

---

## Anwendung (Zusatz, nicht Teil der Mindestregeln)

* Berührt eine Aufgabe eine der Regeln, halte an, nenne die Regel und den Grund und warte auf die Entscheidung. Suche keinen Umweg.
* Die Mindestregeln stehen über Projektkonfiguration, Regelwerk, Regelentscheidungen und Erkenntnissen zur Arbeitsweise (`ways-of-working.md`). Keine davon schwächt sie ab. Eine Abweichung ist nur als dokumentierte Ausnahme nach Regel 9 möglich, soweit die Regel selbst das vorsieht.
* Fehlt diese Datei, melde das und arbeite nicht weiter. Der Auftrag geht an den Koordinator zurück.
