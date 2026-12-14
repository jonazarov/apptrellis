---
type: llm
---
Die Antwort nennt konkrete Erkennungsmerkmale, z.B. `.tsx`-Komponenten wie `*Table*`/`*Form*`/`*Button*` in Modulordnern statt Import aus der Bibliothek, `style={{` und Farbwerte im Modulcode, `fetch(`/`axios` in Komponenten, `process.env`/`import.meta.env` mit Präfixen wie `NEXT_PUBLIC_`/`VITE_` und Namen wie KEY/SECRET/TOKEN, Rollenprüfung nur im Client (`user.role`, `isAdmin`), `"use server"`-Funktionen ohne Prüfaufruf, Berechtigungen in `localStorage`. Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
