# Backlog

Geplante Entwicklungsaufgaben für Stufenweise. Begonnenes steht in `IN_PROGRESS.md`, Erledigtes in `CHANGELOG.md`.

Regeln (Stand 17.11.2026): Der Funktionsumfang von `main` ist eingefroren, weil die App an Schulen genutzt wird. Neues entsteht nur im Zweig `entwicklung`, wird in der Testversion gezeigt und erst nach Stefans OK freigegeben (`docs/entwicklung.md`). Didaktische Entscheidungen trifft Stefan.

Stand: 04.12.2026 – **Backlog leer.** Alle Punkte A–Z sind gebaut und getestet (zuletzt die Abschlussrunde Y/Z). **1.0.0-beta.1 freigegeben am 30.11.2026, 1.0.0-beta.4 am 03.12.2026** (Ausnahmen vom Cut: Startassistent, Projektseite, „Unterstützen“), **1.0.0-beta.5 am 04.12.2026** (Fehlerbehebung Geld-Blatt, Anleitung zum Startassistenten); jetzt Beta-Phase mit Cut bis Weihnachten (siehe unten). Die erledigten Punkte mit allen Entscheidungen stehen in `docs/backlog-archiv.md`.

## Cut ab der Beta (Stefan, 30.11.2026, 00:3x)

Nach der Abschlussrunde (Y, Z) und der Freigabe als 1.0.0-beta.1 gilt **bis Weihnachten 2026: keine neuen Funktionen** – das ist zugleich die Beta-Phase (Z7). Erlaubt sind Fehlerbehebungen, Optimierungen am Bestehenden (Layout, Bedienung, Geschwindigkeit) und **neue Inhalte in bestehenden Formaten** (Texte, Wörter, Geschichten). Neue Blattarten, Stufen oder Funktionen kommen auf den **Ideen-Parkplatz** (unten) und werden nicht gebaut. Nach Weihnachten: Beta-Rückmeldungen einarbeiten, 1.0.0 im Januar, dann den Parkplatz gemeinsam sichten. Claude erinnert Stefan freundlich an den Cut, wenn ein neuer Funktionswunsch kommt, und notiert ihn nur – außer Stefan schreibt ausdrücklich „Cut aufheben“.

**Ausnahme vom Cut (Stefan, 03.12.2026, 21:28/21:31: „diese Funktion mit dem Startassistenten noch einbauen … Vor dem Cut“, OK):** Startassistent mit Geräte-Rolle und (21:41) die Projektseite „Was ist Stufenweise?“ – freigegeben als 1.0.0-beta.4 (`CHANGELOG.md`). Sonst gilt der Cut weiter.

### Ideen-Parkplatz (nach Weihnachten sichten)

Bewusst nicht gebaut oder zurückgestellt (Einzelheiten im Archiv):
- **Folgeheft** (J): ein Heft, das an das vorige anschließt.
- **Basis Schritt 5** und das **Sachunterricht-Modul** eines Kollegen (`docs/neues-fach.md`).
- Datensicherheit aus der Prüfung vom 22.11.: **O2** Platz machen, **O3** früh warnen, **O4** Protokoll verdichten; **P2** im Safari-Tab öfter an die Sicherung erinnern, **P3** Hinweis in leerer Home-Bildschirm-App; **Q2** vier Antworten, **Q3** nichts aus Auswahl-Stufen ableiten, **Q4** Zeichen „durch Auswahl“ im Lernstand.
- QR-Umzug nimmt Fehlerliste und Materialkiste nicht mit; der Lernstandsbericht zeigt die Materialkiste nicht.
- Arbeitsheft, Blattsammlung und Blatt-Einstellungen werden zwischen offenen Fenstern nicht abgeglichen.
- Uhr U1/U4: durch Raten je Stufe etwa 11 % „erreicht“ (Q1 greift dort nicht).
- Im Lese- und Schreib-Test nur eindeutige Bilder (`CLEAR`)?
- Weitere Schreibanlässe und Texte (neue Inhalte in bestehenden Formaten sind auch während des Cuts erlaubt).

**Fragen an Stefan (ohne Antwort, kein Bau nötig):** L11 „Sätze untersuchen“ und W7–W11 gegen den BP GENT prüfen; sollen die 11 übrigen Empfehlungen der Prüfung vom 22.11. auf den Parkplatz?; Smartboard-Browser; kurze `CLAUDE.md` im Repository.
