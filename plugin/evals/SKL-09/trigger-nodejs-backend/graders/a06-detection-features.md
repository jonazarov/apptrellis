---
type: llm
---
Die Antwort nennt konkrete Erkennungsmerkmale, z.B. Datenbank-/HTTP-Client-Importe (`pg`, `mysql2`, `axios`, `fetch(`) außerhalb der Zugriffsschicht, Routen ohne Middleware, Identität aus `req.body`/`x-user`, Zugangsdaten im Code statt `process.env`, Geheimnisvergleich mit `===` statt `crypto.timingSafeEqual`, Routen mit eigener Logik (SQL, Schleifen), hartkodierte Einstellungen, doppelte Abhängigkeiten. Die Antwort kennzeichnet Unsicheres ausdrücklich als unsicher bzw. nicht geprüft und erfindet keine Preise, Fristen oder Grenzwerte, die der Skill nicht nennt.
