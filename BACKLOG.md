# Backlog

Geplante Entwicklungsaufgaben für Stufenweise. Begonnenes steht in `IN_PROGRESS.md`, Erledigtes in `CHANGELOG.md`.

Regeln (Stand 17.11.2026): Der Funktionsumfang von `main` ist eingefroren, weil die App an Schulen genutzt wird. Neues entsteht nur im Zweig `entwicklung`, wird in der Testversion gezeigt und erst nach Stefans OK freigegeben (`docs/entwicklung.md`). Didaktische Entscheidungen trifft Stefan.

Stand: 04.12.2026 – **Arbeitspaket „Themenwelten“ (TW1–TW9): OK von Stefan 04.12., 08:29, gebaut, in der Testversion** (`IN_PROGRESS.md`, `CHANGELOG.md` „Unveröffentlicht“). Alle Punkte A–Z sind gebaut und getestet (zuletzt die Abschlussrunde Y/Z). **1.0.0-beta.1 freigegeben am 30.11.2026, 1.0.0-beta.4 am 03.12.2026** (Ausnahmen vom Cut: Startassistent, Projektseite, „Unterstützen“), **1.0.0-beta.5 am 04.12.2026** (Fehlerbehebung Geld-Blatt, Anleitung zum Startassistenten); jetzt Beta-Phase mit Cut bis Weihnachten (siehe unten). Die erledigten Punkte mit allen Entscheidungen stehen in `docs/backlog-archiv.md`.

## Cut ab der Beta (Stefan, 30.11.2026, 00:3x)

Nach der Abschlussrunde (Y, Z) und der Freigabe als 1.0.0-beta.1 gilt **bis Weihnachten 2026: keine neuen Funktionen** – das ist zugleich die Beta-Phase (Z7). Erlaubt sind Fehlerbehebungen, Optimierungen am Bestehenden (Layout, Bedienung, Geschwindigkeit) und **neue Inhalte in bestehenden Formaten** (Texte, Wörter, Geschichten). Neue Blattarten, Stufen oder Funktionen kommen auf den **Ideen-Parkplatz** (unten) und werden nicht gebaut. Nach Weihnachten: Beta-Rückmeldungen einarbeiten, 1.0.0 im Januar, dann den Parkplatz gemeinsam sichten. Claude erinnert Stefan freundlich an den Cut, wenn ein neuer Funktionswunsch kommt, und notiert ihn nur – außer Stefan schreibt ausdrücklich „Cut aufheben“.

**Ausnahme vom Cut (Stefan, 03.12.2026, 21:28/21:31: „diese Funktion mit dem Startassistenten noch einbauen … Vor dem Cut“, OK):** Startassistent mit Geräte-Rolle und (21:41) die Projektseite „Was ist Stufenweise?“ – freigegeben als 1.0.0-beta.4 (`CHANGELOG.md`). Sonst gilt der Cut weiter.

**Ausnahme vom Cut (Stefan, 04.12.2026, Auswahlfrage zu Vorschlag 3/7: „Echte Wirkung (Ausnahme)“):** Die Themenwelt wirkt im Unterricht auf Blitzlesen und Satz-Baukasten (TW3). Sonst gilt der Cut weiter.

## Arbeitspaket Themenwelten GS/HS/BSS (Stefan, 04.12.2026)

Grundlage: Bestandsaufnahme vom 04.12. (Projekt-Dokument `claude/themenwelten-bestandsaufnahme.md`, Vorschläge 1–10). Entscheidungen per Auswahlfragen am 04.12., ca. 08:10–08:20. Bau in `entwicklung`, Testversion zeigen, Freigabe als 1.0.0-beta.6 erst nach „freigeben“ (vorher voller Lauf `lang`). Grundsatz bleibt: Die Themenwelt ändert nur Texte und Sachkontexte, nie Stufen, Zahlenräume, Aufgabenarten oder Bilder.

- **TW1 Beschriftungen ehrlich machen** (Vorschlag 1, Optimierung): Unterricht „Themenwelt für Blitzlesen und Satz-Baukasten – gilt auch für Gast, neue Kinder und Blätter ohne Kind“; Kinderliste „Themenwelt: Texte, Pläne und Sachaufgaben“; Heft „für einen Bereich“ „Themenwelt (Texte)“; Kommentar im Code; Anleitung (`docs/anleitung.md` und App-Anleitung) „Allgemein → Start“ statt „Hilfen“.
- **TW2 Protokoll-Beschriftungen** (Vorschlag 2, Fehler): Die Beschriftung in Fehlerliste/Lernstand passt zur gezogenen Sachaufgabe (kein „ €“ bei Kinoplätzen/Minuten, kein „Rückgeld“ bei Schrauben).
- **TW3 Themenwelt an der Tafel** (Vorschlag 3+7, **Ausnahme vom Cut**): Die Auswahl GS/HS/BSS im Unterricht bleibt (auch auf dem Tafel-Gerät) und wirkt jetzt auf **Blitzlesen und Satz-Baukasten**. Aufbau: neutraler Grundstock für alle; unpassende Einträge bekommen ein Kennzeichen `w`; dazu je Welt etwa 10–12 neue Wörter (Blitzlesen, lautgetreu, kurz) und je Länge (kurz/mittel/lang) 6–8 neue Sätze. Eigene Wörter/Sätze der Lehrkraft haben weiter Vorrang. Beim Wechsel der Welt beginnt die Satz-Reihe neu.
- **TW4 Blatt „ohne Kind“** (Vorschlag 4, Fehler): immer die Einstellung „Themenwelt für Gast und Unterricht“ (`settings.world`), nicht mehr die Welt des zuletzt gewählten Kindes. Blatt-Kind und Heft „für einen Bereich“ wie bisher.
- **TW5 Sachaufgaben-Blatt und Geld-Blatt je Welt** (Vorschlag 5, neue Inhalte im bestehenden Format): Kontexte in `SX` und `GELD_DINGE` je Welt wie `sachPick`; Zahlen, Aufbau, Stufen gleich. Stefan sieht die Beispielkontexte vor dem Bau (im Chat gezeigt). Längste Namen im Geld-Blatt prüfen (`grosse_aufgaben`).
- **TW6 Lesetexte auffüllen** (Vorschlag 6): 6 neue BSS-Texte L7, 2 neue BSS-Texte L12, je 3 neue Texte für GS und BSS in L7 Stufe 2 (`TEXTS_MID`). Auf die Prüfseite „Neue Texte zum Durchsehen“.
- **TW7 Zweite GS-Fortsetzungsgeschichte** (Vorschlag 6): eine neue Geschichte mit 6 Teilen im Aufbau von „Meerschweinchen“ (Text, Fragen, richtig/falsch, Schreibauftrag).
- **TW8 GS-Schreibanlässe** (Vorschlag 6): in W7–W11 je Stufe mindestens 4 Anlässe für GS (heute 3/3/3/2/2 → 7 neue).
- **TW9 Glaubwürdige Mengen** (Stefan 04.12., 08:29: „In ein Regal passen 1000 Schrauben … nicht ganz sinnvoll“): Sachtexte mit Mengen im Test, Üben und auf Blättern durchsehen und unglaubwürdige Angaben ändern.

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
- Themenwelten (Stefan 04.12., Vorschläge 8–10 der Bestandsaufnahme): **Welt im Blatt-Dialog anzeigen/wählen** (wie im Heft „für einen Bereich“); **Startassistent bzw. erstes Kind fragt nach der Schulstufe** (statt still „HS“); **Bilder je Welt** (Heft-Deckblatt, Aufgabenbilder).

**Fragen an Stefan (ohne Antwort, kein Bau nötig):** L11 „Sätze untersuchen“ und W7–W11 gegen den BP GENT prüfen; sollen die 11 übrigen Empfehlungen der Prüfung vom 22.11. auf den Parkplatz?; Smartboard-Browser; kurze `CLAUDE.md` im Repository.
