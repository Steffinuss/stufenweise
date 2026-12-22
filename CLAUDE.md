# Regeln für die Arbeit an Stufenweise

Kurzfassung für neue Chats. Ausführlich: `docs/entwicklung.md`, Tests: `tests/README.md`, Geplantes: `BACKLOG.md`, Begonnenes: `IN_PROGRESS.md`.

## Sprache und Inhalt
- Deutsch, im Team Du-Form, Gendersternchen. Kindertexte kurz, sachlich, altersgerecht, ohne Kindchenschema.
- Keine Sprachausgabe (Ausnahme „Anhören“), keine Spielmechanik, Noten nie erwähnen, keine andere Lern-App nennen.
- Alle Daten bleiben auf dem Gerät: kein Server, kein Konto, kein Tracking, nichts aus dem Internet nachladen.
- Keine Schülernamen, privaten E-Mail-Adressen, Zugangsdaten, Beträge oder Konten ins Repository. Testprofile heißen „Kind A“.

## Zweige und Freigabe
- `main` = richtige App (stufenweise.app), `entwicklung` = nächste Fassung. Gebaut wird in `entwicklung`.
- Eindeutige Fehler direkt beheben. Neue Funktionen und didaktische Fragen erst in `BACKLOG.md`, gebaut wird nach Stefans OK, freigegeben nach seinem „freigeben“.
- Vor jeder Freigabe: `sh tests/run_all.sh lang` ohne Fehler. `APP_VERSION` in `index.html` und `version.json` erhöhen (`version.json` immer neu schreiben, nie lesen und im selben Ausdruck überschreiben), `CHANGELOG.md`, `IN_PROGRESS.md`, `BACKLOG.md`.
- `main` vorspulen (`--ff-only`), danach die Testversion mit `tests/testversion.sh` aktualisieren. Das Release legt GitHub selbst an.
- Git-Historie nicht umschreiben. Commits deutsch, beginnen mit der Version oder „Entwicklung:“.

## Code
- Die App ist eine Datei: `index.html` (JavaScript ohne Baukasten). `sw.js` macht sie offline nutzbar.
- Anleitung: einzige Quelle ist `docs/anleitung.md`. Danach immer `python3 tests/anleitung_seite.py --bauen`; `anleitung/` nie von Hand ändern.
- Neue Stufe oder neuer Bereich: Bild in `TILE_ILL`, Handlungsweg in `MW`, Blätter, Test.
- Nichts darf beim Prüfen, Zoomen oder Weiterschalten springen. Kinder-Flächen mindestens 44 px, Kinder-Schrift mindestens 14 px.
- Nur einzelne Tests: `sh tests/run_all.sh nur NAME …`. Während ein Testlauf läuft, `index.html` nicht ändern.
