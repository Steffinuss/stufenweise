# Backlog

Geplante Entwicklungsaufgaben für Stufenweise. Begonnenes steht in `IN_PROGRESS.md`, Erledigtes in `CHANGELOG.md`.

Regeln (Stand 17.11.2026): Der Funktionsumfang von `main` ist eingefroren, weil die App an Schulen genutzt wird. Neues entsteht nur im Zweig `entwicklung`, wird in der Testversion gezeigt und erst nach Stefans OK freigegeben (`docs/entwicklung.md`). Didaktische Entscheidungen trifft Stefan.

**Eindeutige Fehler direkt beheben (Stefan 22.12.2026, 15:44):** „bitte in Zukunft immer Fehlerbehebungen die eindeutig sind direkt machen“. Neue Funktionen, Gestaltung und didaktische Fragen weiter erst klären.

Stand: 24.12.2026 – **0.54.2 freigegeben** (Komplettcheck, nur Fehlerbehebungen). Davor: **0.54.0** (Üben in Blöcken, KC-F1). Davor: **0.53.0** (neuer Bereich „Daten“, KC-F12). Davor: **0.52.0** (Vormachen mit Material, Anleitung an der passenden Stelle, D1–D4). Davor: **0.51.3** (Rückmeldungen: Schreibweise, Auswahl, Runde, Bilder). Davor: **0.51.2** („Welches Wort fehlt?“ eindeutig), **0.51.1** (drei kleine Fehler), **0.51.0** (Vorschläge aus der Durchsicht, DS2–DS10). Davor: **0.50.1** (Fehler, DS1). Davor: 21.12.2026 – **0.50.0 freigegeben** (Vormachen überspringen außer Basis; Wortarten-Test mit Satz in GROSS, WA6). Davor: **0.49.0 freigegeben** (Arbeitspaket WA: Wortarten mit Montessori-Zeichen; L11 korrigiert). Davor: 21.12.2026 – **0.48.4 freigegeben** (Aktualisieren lädt frisch, Versionsprüfung nie aus dem Zwischenspeicher, Zeiger und Finger mit Zoom, Tafel-Zahlenstrahl wie Üben). Davor: 18.12.2026 – **0.48.3 freigegeben** (Fokus-Rahmen nur mit Tastatur, „Rückmeldung geben“ ohne Rand, Abstand oben in der Home-Bildschirm-App). Davor: 17.12.2026 – **0.48.2 freigegeben** (Anleitung und Texte abgeglichen, Durchsicht). Davor: 17.12.2026 – **0.48.1 freigegeben** (Test-Begrüßung ohne „Es gibt keine Noten“). Davor: 17.12.2026 – **0.48.0 freigegeben** (Arbeitspaket AN). Davor: 16.12.2026 – **0.47.1 freigegeben** (Fehler-Chat 16.12.: Geld nur per Ziehen zurücklegen, Schulbeginn im Fahrplan auf 0/5, Datum je Einzeltest und abgebrochene Tests fortsetzen; dazu Vormachen mit Hand und Uhr-Start vom 15.12.). Davor: 15.12.2026, 10:2x – **0.47.0 freigegeben** (Komplettcheck KC ohne F1/F12, Optimierungen aus der Testversion, Arbeitspaket ME mit neuer Uhr-Stufe U4b). Davor: 07.12.2026, 17:3x – **1.0.0-beta.10 freigegeben** (Fehler: Handy-Fläche ohne Leiste nur halb hoch); davor 07.12.2026, 16:4x – **1.0.0-beta.9 freigegeben** mit dem Arbeitspaket PS (Plus und Minus in Schritten, Ausnahme vom Cut) und der Fehlerbehebung an der Karte „Für dich“; davor 07.12.2026, 15:05 – Arbeitspaket PS als Ausnahme vom Cut geplant; davor 07.12.2026, 11:44 – **1.0.0-beta.8 freigegeben** mit dem Arbeitspaket Prüfung (PR) und der Rückmeldung 07.12. (Ausnahme vom Cut, siehe unten); davor 04.12.2026, 18:01 – **1.0.0-beta.6 freigegeben** mit den Arbeitspaketen **Themenwelten TW1–TW9** (OK 08:29) und **Anzeigegröße/Fächer-Überschriften AG1/AG2** (Ausnahme vom Cut, OK 16:16), dem **Tauschen im Mathe-Test wie beim Üben** (Ausnahme, ca. 17:40) und der Fehlerrunde vom 04.12. abends (`CHANGELOG.md`). **AG3 Fachfarben überall: verworfen** (Stefan 16:56: „zu bunt“). Alle Punkte A–Z sind gebaut und getestet. **1.0.0-beta.1 freigegeben am 30.11.2026, beta.4 am 03.12. (Startassistent, Projektseite, „Unterstützen“), beta.5 und beta.6 am 04.12.2026**; jetzt Beta-Phase mit Cut bis Weihnachten (siehe unten). Die erledigten Punkte mit allen Entscheidungen stehen in `docs/backlog-archiv.md`.

## Vorschläge aus dem Komplettcheck 24.12.2026 (KD) – nicht gebaut, Stefan entscheidet

Auftrag Stefan 24.12.2026, 13:43: ganze App prüfen, Eindeutiges direkt beheben und freigeben. Behoben mit 0.54.1 und 0.54.2 (siehe `CHANGELOG.md`). Offen sind:

- **KD1 Gegenlesen:** Vorschläge für zu Hause in der Elterninfo (`HOME_TIP`, je Stufe ein Satz). Neu geschrieben, weil dort bisher Vorschläge aus der Schule standen. Alle Sätze mit Antwortspalte: Claude Doc „Elterninfo – Vorschläge für zu Hause zum Gegenlesen“ (claude.ai/artifact/Pi9s4DgqQage5DtDzko8X6).
- **KD2 Wortarten A4 und A5 in Blöcken:** Beide Stufen mischen noch mehrere Aufgabenarten, wie die Stufen aus KC-F1 vor 0.54.0.
- **KD3 Schwierige Wörter (L10) für die Grundstufe:** Die Wörter sind für alle Schulstufen gleich (Miete, Vertrag, Kündigung). Für die Grundstufe fehlen eigene, zum Beispiel Ausflug, Erlaubnis, Fundbüro.
- **KD4 Aufräumen im Code:** nicht mehr verwendete Listen und Funktionen entfernen (`SENT_YN`, `SENTS`, `SENT_ICON`, `waDer`, `zsVal`). Ohne Wirkung für Nutzer*innen.

## Rückmeldungen zu 0.51 (Stefan 22.12.2026, 15:47 bis 18:46) – freigegeben mit 0.51.3

- [x] Hinweis auf die richtige Schreibweise (`spellSoll`, `spellHtml`, `spellMsg`; Test `schreibweise`): klein geschriebene Nomen und lautgetreue Wörter gelten, danach steht das richtige Wort da. Kinderansicht wartet auf „Weiter“ (`fkManual`).
- [x] Zahlenstrahl hüpft beim ersten Zoomen nicht mehr: Höhe hängt nicht vom Ausschnitt ab (`NL_OV`, `nlOverview`, `zsH`; Test `zahlenstrahl_ruhig`).
- [x] Zwanzigerfeld-Bild neu (`CT_ILL.tfield`), Nest neu (`ICON.Nest`, ohne Eier), Dinge stehen auf dem Tisch (`SCENE_U`: Unterkante je Ding, Drehung für Stift und Lupe).
- [x] Auswahl hellblau mit Innenrahmen statt schwarz; richtig = bleibt blau, dazu Haken; falsch = rot. Basis (`.bz-c`) unverändert.
- [x] Wechsel der Aufgabenart beginnt eine neue Runde (`roundNew`): Leiste, Stufen oben, „Für dich“. Hebt die frühere Regel auf, dass die Runde beim Stufenwechsel weiterläuft.

## Durchsicht 22.12.2026 (DS) – DS1 mit 0.50.1, DS2–DS10 mit 0.51.0 freigegeben (Stefan 22.12.2026, 12:11)

Auftrag Stefan 22.12.2026, 11:17: ganze App mit höherwertigem Modell (Opus 5.6) prüfen, Verbesserungsvorschläge zu Funktion, Design, Icons und Illustrationen. Bericht mit Bildern und Antwortspalte: Claude Doc „Prüfung Stufenweise 0.50.0 – Test, Hefte, Design, Zeichen“ (claude.ai/artifact/QrLWot43st9GpbSyc7b7YZ). Voller Lauf `lang` auf 0.50.0: 87 ok.

- [x] **DS1 Fehler (freigegeben mit 0.50.1, Stefan 22.12.2026, 11:43):** Kästen mit `box(w, v)`/`abV(v)` (Inhalt in `data-v`), Uhr `data-uhr`, `bspFill` rät nicht mehr; Test `heft_beispiele`. Neue Aufgaben mit Kästen: `v` immer mitgeben.
  - Heft-Beispiele falsch ausgefüllt (`bspFill` rät den Kasteninhalt aus dem Lösungstext): U2#0 „halb [halb]“, U1#3/U2#3 Tagesablauf, W2#0 „[Zug:]“, H1#1 „A = [A = 12]“, M:rechner#4. Leer trotz „schon gelöst“: U4, U4b, U5, M:stellenwert#1/#3, M:rechner#2/#3, H7#0; „Zeichne die Zeiger“ ohne Zeiger. Lösung: `data-fill` je Generator, Test über alle Blätter.
  - Leiste Unterricht/Materialkiste: Bild des gewählten Werkzeugs dunkel auf dunkel (`.ct-sym` bei `aria-pressed=true`).
  - Kachel „Zehnerpartner“ fehlt in `homeAreasMath`; zwei Kacheln „Wörter“ (L4, L10).
  - L6 `TOOL_ALSO` unvollständig (Messer: essen; Uhr: telefonieren, Musik hören; Hammer: einen Nagel ziehen …). L11 `G_ZEIT`: „Heute ging ich …“ ist richtig → „Jetzt“. W11 „Danach“ passt auch zum letzten Satz. G4 `docBon`: Rückgeld 0,00 € in 10 % (`sum <= 10`); `docTag` Brezeln nur 2 Antworten.
  - Handy: Z3-Zerlegung links/rechts abgeschnitten.
- [x] **DS2 Test, Regel bei Auswahlaufgaben:** 3 von 3 oder (bei genau einem Fehler zwei weitere Aufgaben) 4 von 5. Simulation mit echtem Ablauf, 90 % richtige Aufgaben, je 150 Läufe: L10 genau 21 % → 72 %, L8 25 → 64, L6 35 → 72, L4 67 → 85, U3 43 → 81. Rateschutz greift bei U1/U4/U4b nicht (12 % statt 4 %), weil `cellDecision` nur auf die ersten zwei Aufgaben schaut.
- [x] **DS3 Nicht ableiten:** W5 (aus W6) und U5 (aus U6) gelten heute ungeprüft als erreicht.
- [x] **DS4 Sprünge:** `binary` höchstens +2 Stufen (heute L7 → L12); `readPlan`/`writePlan` beginnen bei nicht erreichter erster Stufe wieder bei L4/W3 (`z > 0 ? z : 3`).
- [x] **DS5 Fläche nutzen:** `itFit` darf auch vergrößern (bis 1,7).
- [x] **DS6 Kachel-Bilder beim Üben** statt Schriftzeichen (Entwurf im Doc). **DS7** „tippe an“, Hilfe, Abwählen; Rabe, Limo, Löffel, Schal, Nudel.
- [x] **DS8** „viertel vier / dreiviertel vier“ als Schalter. **DS9** `lautNorm`: ai/ei, eu/oi, ts/z, Doppelvokale. **DS10** `sw.js`: nach 3 s ohne Antwort die gespeicherte App.
- Tests: `kinder_sim`/`simlib` lesen „L12“ als Stufe 1 (`p[1][1]`).
- [x] **Beim Beheben von DS1 aufgefallen (freigegeben mit 0.51.1, Stefan 22.12.2026, 13:59):** Sachaufgaben „Es sind noch 1 Fotos“ (Ergebnis jetzt ab 2); Handy: Kopfzeile überlappte „Pause“; „Welcher Satz kommt als Nächstes?“ (`TXW_FEST`, `TXW_FREMD`). Neue Texte in `TXW`: prüfen, ob ein Satz aus `TXW_FREMD` passen könnte.
- [x] **„Welches Wort fehlt?“ (freigegeben mit 0.51.2, Stefan 22.12.2026, 15:44):** `TXW_AUCH` hält Wörter fern, die auch passen (17/18 Uhr, pünktlich/zuverlässig, malen/rechnen …). Neue Lückenwörter dort prüfen.

## Arbeitspaket Wortarten mit Montessori-Zeichen (WA) (Stefan, 21.12.2026, 17:29) – **freigegeben mit 0.49.0** (21.12.2026)

Wunsch: „Gibt es in Deutsch schon etwas zum Thema Wortarten? Falls nein, ich würde da gerne hier was bauen. Wir verwenden die Montessori-Symbole an der Schule. Gleiche das mit dem Bildungsplan GENT ab und mach Vorschläge.“ Vorlage: Smartboard-Foto vom 21.12.: Satz-Baukasten, von Hand schwarze Dreiecke über Morgen, Bus, Schule und ein roter Punkt über fahre.

**Was es schon gibt:** nur in L11 „Sätze untersuchen“ je eine Aufgabenart „Verb finden“ (10 Sätze) und „Nomen finden“ (8 Sätze), zum Üben, im Lesetest und als Blatt. Keine Artikel, keine Adjektive, keine Zeichen, nichts für die Tafel. L11 kommt im Test erst, wenn L10 oder L12 erreicht ist.

**Bildungsplan GENT 2022, Deutsch 2.1.4.3 „Wortarten und Satzstrukturen kennenlernen“:** nennt genau vier Wortarten, jeweils mit zwei Begriffen: Nomen/Namenwort, Artikel/Begleiter, Verb/Tunwort, Adjektiv/Wiewort. Pronomen, Präposition, Konjunktion, Adverb stehen dort nicht. Montessori-Zeichen kommen nicht vor (eigene Entscheidung der Schule, kein Widerspruch).

**Zeichen (flach, über dem Wort):** Nomen großes schwarzes Dreieck · Artikel kleines hellblaues Dreieck · Adjektiv mittleres dunkelblaues Dreieck · Verb roter Kreis. Größe unterscheidet mit, damit es nicht nur an der Farbe hängt; für Schwarz-Weiß-Druck Artikel leer, Adjektiv schraffiert, Nomen schwarz, Verb als Kreis.

- [x] **WA1 Tafel (Satz-Baukasten):** Stimmt der Satz, erscheint „Wortarten“. Zeichen antippen, dann die passenden Wörter antippen (oder ziehen). „Lösung“ zeigt alle. Die Lehrkraft wählt, welche Zeichen dabei sind (z. B. nur Nomen und Verb). Eigener Satz: Zeichen frei setzen, ohne Prüfung.
- [x] **WA2 Üben, sechs Stufen:** 1 Nomen · 2 Verb · 3 Nomen und Verb im Satz · 4 Artikel · 5 Adjektiv · 6 alle vier im Satz. In 1, 2, 4, 5 erst Bild und Einzelwort (ab L4), dann im Satz (ab L6). Eigene Zeile wie L11, keine Vorstufe von anderen Stufen. Kürzel A1–A6 (Achse `A`).
- [x] **WA3 Arbeitsblätter:** Zeichen über die Wörter malen; Wörter in Spalten unter die Zeichen sortieren; Zeichenkarten zum Ausschneiden.
- [x] **WA4 Test, Lernstand, ILEB, Heft-Kapitel:** gleich mitgebaut (Stefan: „alles“); eigener Test mit Einstieg bei A3.
- [x] **WA5 Rückmeldung aus der Testversion (Stefan 21.12.2026, 18:41):** Tafel: Wortkarten werden nicht mehr kleiner; „Wortarten“ oben ganz ein- und ausschalten (statt „Nur Satz“). Üben: Schrift normal → alles GROSS → alles klein als Steigerung, von der Lehrkraft je Kind festlegbar; neue Übung „Sortieren“ mit eindeutigen Wörtern (2 → 3 → 4 Kisten).
- [x] **WA6 Satz in GROSS im Test (Stefan 21.12.2026, 22:36: „ja bau das und gib es dann frei“):** A1 und A3 je ein zusätzlicher Satz ganz in GROSS, zählt nicht; Beobachtung in Lernstand und ILEB, Üben startet in GROSS. Freigegeben mit 0.50.0.

**Sätze:** Der Satz-Baukasten hat 168 Sätze. Bei etwa 35 ist die Zuordnung nicht eindeutig: Verb in zwei Teilen (räume … auf, zieht … an), mein/sein/ihr/jeder, Wiewort beim Verb (lacht laut), „Morgen früh“. Diese Sätze im Wortarten-Teil weglassen. Nur 22 Sätze haben ein Adjektiv → für Stufe 5 und 6 neue Sätze je Themenwelt. Wörter ohne Zeichen (ich, mit, am, zur) bleiben frei und zählen nicht als Fehler. Namen (Tom, Lea) sind Nomen.

**Antworten (Stefan, 21.12.2026, 17:36):** F1 „Symbole passen“ · F2 beide Wörter, Fachbegriff groß · F3 alles gleich in `entwicklung`.

**Dabei aufgefallen (L11, auch in 0.48.4) – **behoben in `entwicklung`**:**
- **Fehler im Blatt:** „Kreise das Nomen ein“ – in 7 von 8 Sätzen stehen zwei Nomen (z. B. „Der Bus hält an der Ampel“), das Lösungsblatt nennt nur eines. Vorschlag: „Kreise alle Nomen ein“ mit vollständiger Lösung.
- „Tuwort“ → „Tunwort“ wie im Bildungsplan (App und Blatt).
- Bezug von L11: statt „D Sprache und Sprachgebrauch untersuchen“ richtig „D 2.1.4.3 Wortarten und Satzstrukturen kennenlernen“. Damit ist der L11-Teil der offenen Frage „L11 … gegen den BP GENT prüfen“ beantwortet: Satzarten, Satzzeichen, Wortarten, Zeitformen, Mehrzahl und Umstellen stehen dort.

## Vorschläge aus der Durchsicht 17.12.2026 (nicht gebaut – Stefan entscheidet)

Geprüft auf 0.48.1: voller Lauf `lang`, Konsole/Fehlermeldungen/404 auf App, Anleitung, Projektseite, Impressum, Unterstützen (Mac, iPad, Handy), Links, Bedienelemente ohne Namen, Begriffe Anleitung ↔ App. Eindeutige Text-Korrekturen sind in `entwicklung` (CHANGELOG „Unveröffentlicht“).

- **(erledigt mit 0.52.0)** **D1 Zwischenspeicher aufräumen (Technik, klein):** `sw.js` leert `stufenweise-v1` nie. Alte Anleitungsbilder (bei jeder Bildänderung neuer Name) bleiben auf jedem Gerät liegen; Schrift, Symbole und `vendor/` werden „Zwischenspeicher zuerst“ nie erneuert. Vorschlag: beim Laden der Anleitung nicht mehr verwendete `anleitung/bilder/*` löschen; Schrift/Symbole/`vendor/` „Zwischenspeicher zuerst, im Hintergrund erneuern“. Kein sichtbarer Unterschied für Kinder.
- **(erledigt mit 0.52.0)** **D2 Anleitung an der richtigen Stelle öffnen (neue Funktion, klein):** ⋯ → Anleitung springt zum passenden Abschnitt (im Lernstand zu „Schritt 4“, bei Arbeitsblättern zu „Schritt 6“, im Heft-Assistenten zu „Arbeitsheft“). Die Sprungmarken gibt es schon.
- **(erledigt mit 0.52.0)** **D3 `CLAUDE.md` im Repository (steht schon unter Plan bis 1.0.0):** kurze feste Regeln (Zweige, Commit-Form, Tests, `anleitung_seite.py --bauen`, keine Schülernamen). Jeder neue Chat hätte sie sofort; die Übergabe würde kürzer.
- **(erledigt mit 0.52.0)** **D4 README „Jugendliche“ → alle Schulstufen** (Entscheidung 03.12.: öffentliche Texte sprechen alle Schulstufen an). Vorschlag: „Kinder und Jugendliche mit Förderschwerpunkt geistige Entwicklung arbeiten dort oft an Aufgaben für die 1. bis 3. Klasse, auch wenn sie längst älter sind.“ und „Aufgaben aus ihrer Lebenswelt wie Geld, Einkaufen, Uhr, Kalender und Maße“.
- **(erledigt mit 0.50.1: falsche Antworten im Test waren manchmal zufällig richtig)** **D5 Test `bild_bleibt` wackelt unter Last** (15.12., 17.12.: `#guess` fehlt bei „sub board/line Kopf falsch“, allein immer ok). Vorschlag: im Test auf das Feld warten statt feste Zeit. Nur Test, App unverändert.

## Arbeitspaket AN – Anleitung in der App, eine Quelle (Stefan, 17.12.2026, 00:30/00:33) – **freigegeben mit 0.48.0** (17.12.2026)

Anlass: Aus der App kam man nicht zur ausführlichen Anleitung mit Bildern (`docs/anleitung.md`, nur auf GitHub). Die Hilfe in der App (⋯ → Anleitung) war eine eigene, kürzere Textsammlung, die parallel gepflegt wurde und auseinanderlief. Stefan 00:30: „Wäre es nicht gut die ausführliche Anleitung in der App einzubinden?“ – 00:33: „Ja eintragen und dann direkt bauen … Es soll wirklich nur eine Quelle geben. Das finde ich gut! So läuft nichts mehr auseinander.“

Entscheidungen (Claude, weil Stefan danach nicht mehr erreichbar war; Vorschlag 00:30, Stefan hat „nur eine Quelle“ ausdrücklich gewählt):
- **Eine Quelle:** `docs/anleitung.md` ist der einzige Text. Daraus entsteht die Seite **stufenweise.app/anleitung/** (statisch, Design der App, Inhaltsverzeichnis, Suche) mit `python3 tests/anleitung_seite.py --bauen`. Der Test `anleitung_seite` schlägt fehl, wenn die Seite nicht zum Text oder zu den Bildern passt.
- **Hilfe-Texte in `index.html` entfallen** (`#help-content`, `thanksHtml`, `THANKS`). Was nur dort stand (Überblick mit Kreislauf und Stufen, „Meine Wörter“, Zahlenstrahl vergrößern, Geld frei legen mit Raster, Die Idee, Lernort, Schrift, Impressum, Mitmachen, Danke), steht jetzt in `docs/anleitung.md`. „Silben färben“ aus der alten Hilfe gibt es in der App nicht (mehr) – nicht übernommen.
- **⋯ → Anleitung** öffnet ein großes Fenster mit der Seite (iframe, gleiche Adresse), dazu „Im Browser öffnen“ (zum Drucken oder Weitergeben). Nur für Lehrkräfte wie bisher (auf Schülergeräten für Kinder ausgeblendet).
- **Offline:** Die Seite und ihre Bilder werden beim ersten Öffnen gespeichert (wie die Projektseite) und gehen danach ohne Internet. Ohne Netz und noch nie geöffnet: kurzer Hinweis statt der App im Fenster. Bilder als WebP mit Prüfsumme im Namen (rund 0,8 MB statt 4,2 MB PNG), damit neue Bilder nach einer Freigabe sicher ankommen.
- Nicht in `index.html` eingebettet: 14 000 Wörter und 18 Bilder hätten die App-Datei mehr als verdoppelt (auch für Schülergeräte).

- [x] Generator `tests/anleitung_seite.py --bauen` (Markdown → `anleitung/index.html`, Bilder → `anleitung/bilder/*.webp`), Prüfmodus als Test
- [x] Fehlende Inhalte der alten Hilfe in `docs/anleitung.md` übernommen
- [x] App: Fenster „Anleitung“ mit der Seite, alte Hilfe-Texte entfernt
- [x] `sw.js`: Anleitung ohne Netz (gespeichert oder Hinweis), nie die App im Fenster
- [x] Projektseite und README verlinken die Anleitung
- [x] Test `anleitung_seite` (im schnellen Lauf), Anleitungsbild 15 neu
- Beobachten: Bei jeder Änderung an `docs/anleitung.md` oder `docs/bilder/` danach `python3 tests/anleitung_seite.py --bauen` (sonst meldet der Test einen Fehler). Nach einer Freigabe: QR-Code „Anleitung“ in der Kurzanleitung (PDF) auf stufenweise.app/anleitung umstellen.

## Cut aufgehoben, zurück zu 0.x (Stefan, 10.12.2026, 13:05)

„Ja Cut aufheben. nächste Version 0.46.0!“ – Der Test ist das Herzstück und noch nicht gut genug; 1.0.0 kommt erst, wenn der Test trägt (kein fester Termin mehr). Neue Funktionen sind wieder möglich, aber weiter: erst dokumentieren, Entscheidungen klären, „Gebaut wird erst nach meinem OK“. **0.46.0 freigegeben am 10.12.2026, 0.46.1 am 11.12.2026 (Auftrag im Test deutlich, Frage hervorgehoben, Ware auf der Waage), 0.46.2 am 11.12.2026 (Auftrag ohne Band, Texte ohne weißen Kasten); nächste Freigabe 0.47.0** (Fehlerbehebungen 0.46.3 …). Die zehn Vorab-Versionen 1.0.0-beta.1 bis beta.10 bleiben auf GitHub stehen. Hinweis: Geräte mit 1.0.0-beta.10 zeigen bei 0.46.0 einmal keinen Hinweis „Neue Version“ (0.46 wirkt älter), laden die neue Fassung aber beim nächsten Öffnen (Seite kommt immer zuerst aus dem Netz). Die Testversion zählt nach der Freigabe von 0.46.0 als 0.47.0.x weiter.

## Arbeitspaket Komplettcheck (KC) (Stefan, 14.12.2026, 10:14/10:16; Antworten im Doc „Komplettcheck Stufenweise 0.46.2 – sonderpädagogisch“, Rev. 320) – freigegeben in 0.47.0 (15.12.2026); F12 in 0.53.0, F1 in 0.54.0

Anlass: Komplettcheck vom 14.12.2026 (claude.ai/artifact/HAzNi2xK8988qQ8jGnMvMx, Kurzfassung `claude/pruefung-2026-12-14.md`). Stefan hat F1–F14 im Doc beantwortet; wo nichts steht, braucht er noch Zeit (nicht bauen). Rückfragen 14.12. (Auswahl): F12 erst nur „Daten lesen“, F2 Schalter anfangs an, F4 Grenze „L7 erreicht“. Freigabe als 0.47.0 erst nach Stefans „freigeben“.

**Bauen (OK, in `entwicklung`):**
- [x] **KC-F2 Vormachen „Schau zu“ in Mathe und Deutsch:** vor der ersten Aufgabe jeder neuen Aufgabenart einmal vormachen (je Kind und Sitzung, wie Basis), dann „Jetzt du“. Einstellung „Vormachen“ (Kinder & Daten) für alle und je Kind, **anfangs an** (Stefan: „in den Einstellungen an-/abschaltbar“). Gebaut 14.12. für alle Stufen der Aufgaben-Ansicht (Lesen, Schreiben, Hören, Uhr, Größen, Hundertertafel, Zehnerpartner; Art = Baustein der Aufgabe). Material-Übungen (Zahlen, Plus/Minus, Schriftlich, Einmaleins, Geld, Blitzblick) mit 0.52.0 (Stefans OK 22.12.2026, 19:18): eine Hand bedient die echten Knöpfe.
- [x] **KC-F4 Hinweiszeile:** bis Lesestufe L7 (nicht erreicht) immer dieselbe Zeile „Lies genau. Dann wähle.“; ab „L7 erreicht“ darf sie je Aufgabe passen (gekoppelt an den Lernstand Deutsch des Kindes; ohne Lernstand einheitlich). Nur in der App; Arbeitsblätter unverändert.
- [x] **KC-F5 Auftrag im Mathe-Üben groß und fett** wie im Test (statt kleiner Hinweiszeile unter der Rechnung).
- [x] **KC-F6 „Frei legen“ aus dem Üben** (Leiste und Bereichskacheln); bleibt in Materialkiste und Unterricht.
- [x] **KC-F7 „Tafel“ → „Hundertertafel“** in der Üben-Leiste (Tafel-Ansicht bei Plus/Minus und „Unterricht an der Tafel“ bleiben).
- [x] **KC-F8 Startseite des Kindes:** eine Hauptkarte „Weiter mit …“ (Basis zuerst, sonst zuletzt geübtes Fach), der Rest klein darunter.
- [x] **KC-F9 Größen nur für Kinder-Flächen** (Stefan: Lehrkraft-Ansichten „Nein, das passt! so hat man einen guten Überblick“): Übertragsfelder in „Schriftlich“ mindestens 44 px, Leiste in Materialkiste und Unterricht mindestens 14 px. Lernstand-Matrix und Testen-Start bleiben.
- [x] **KC-F10 Lange Sätze teilen:** die 6 Sätze mit 18–28 Wörtern in Lesetexten auf höchstens 15 Wörter.
- [x] **KC-F13 Toter Code weg:** `speak()` (leer, 31 Aufrufe), `toSpeech`, ungenutzte Funktionen, Einstellungen ohne Wirkung (`zones`, `speech`, `lock`). `ownLike`/`umstBad` werden doch gebraucht; `heftFromZones`/`subjOfMode` bleiben für die Tests.
- [x] **KC-F14 Profil-Symbole ergänzen** (altersneutral, z. B. Kopfhörer, Fußball, Gitarre); die bisherigen bleiben.

**Erst zeigen, dann bauen:**
- [x] **KC-F3 Auftrags-Symbole** (Stefan 14.12., 17:04: „Variante B“; gebaut: `OP_GLYPH`, `opOf`, `opOfMath`, `opSet`, `#prompt[data-op]`) (schau, tippe, lege, schreibe … vor dem Auftrag, überall): Entwürfe zeigen, Stefan prüft, erst dann einbauen.

**Im Doc (Vorschlag/Konzept, gebaut wird erst nach OK):**
- [x] **KC-F11 Begriffe für kurze Prüfungen** (Stefan 14.12., 17:04: „A“ – Nachtest, Aufwärmen, Nächste Stufe probieren; gebaut) (Startrunde, Kurztest, Wiederholung, Re-Diagnose): Vorschlag im Doc.
- [x] **(0.53.0, Stefans OK 22.12.2026, 19:18; offen gelassen: Aufgabe „Daten“ in der Fortsetzungsgeschichte, denn die gibt es nur in Deutsch-Heften, und „Zufall“ im Ideen-Parkplatz)** **KC-F12 Bildungsplan-Lücke Mathe „Daten lesen“** (Strichliste, Tabelle, Säulendiagramm; BP GENT 2.1.4): Konzept im Doc wie Basis/PS – Stufen, Arbeitsblätter, Material fürs Arbeitsheft, eigener Test. Körper, Temperatur, Volumen später (Ideen-Parkplatz).

- [x] **KC-Geld Beobachtung „mehr Teile als nötig“** (Stefan 14.12., 15:15: „aber nur wenn nur mit 100ern, 10ern und 1ern Scheinen/Münzen gearbeitet wird“): im Test (`evalItem` money, `moneyMin`), Lernstand-Kasten, ILEB (`zoneReport` → `out.geld`). Wertung bleibt.

- [x] **(0.54.0) KC-F1 Üben in Blöcken** (Stefan 22.12.2026, 20:55: „F1 A“, alle 15 gemischten Stufen; dazu U4b und T1, T3–T5): Tabelle `BLK`, Test `bloecke.py`.
- [ ] **Frage an Stefan:** Wortarten A4 und A5 haben je drei Aufgabenarten und mischen noch (nicht Teil der 15). Auch in Blöcken?

Redundanz-Tabelle: keine Änderungen.

**Optimierungen aus der Testversion (Stefan 15.12.2026, 07:35: „Folgendes bitte in Entwicklung optimieren“) – gebaut in `entwicklung`, kommt mit 0.47.0:**
- [x] 1. Wenige Übungs-Kacheln mittig. – [x] 2. Förderzone auf den Kacheln markiert („Alles sichtbar“, auch „Förderzone und Geschafftes“). – [x] 3. Montessori: Dazugelegtes heller. – [x] 4. Kein Springen (Test `bild_bleibt`). – [x] 5. Im Kopf rechnen geht immer, nach falscher Antwort „Nutze das Material …“. – [x] 6. Frage beantwortet: „Zusammenlegen“ gibt es nur noch in der Rechenhilfe der Materialkiste. – [x] 7. Auswahlrahmen einheitlich. – [x] 8. Zeichen „lege“ = Hand.
- Offen: Handy (390 px) – lange Aufträge/Hinweise brechen dort um, das Bild kann dabei noch springen (Unterricht ohne Handys, nicht behoben).

**Arbeitspaket ME – freigegeben in 0.47.0 (15.12.2026) – Mathe-Einstellungen überarbeiten (Stefan 15.12.2026, 09:08: „Ob bei Plus und Minus mit oder ohne Zehnerübergang gerechnet wird, kann man nach wie vor nur global … einstellen … das gesamte Mathe-Einstellungsmenü müssen wir überarbeiten“).** Vorschläge V1–V8 und Fragen F1–F8 im Claude Doc „Mathe-Einstellungen überarbeiten – Vorschläge“ (claude.ai/artifact/CBiMY4emjixgKe8v9pJXvw). Gebaut wird erst nach Stefans Antworten und OK.
- Befund (Fehler): `settings.ten` und `settings.timesRows` werden von `autoConf`, `applyOffer` („Für dich“) und `applyRec` global überschrieben – ein Kind verstellt sie für Gast und andere Kinder. `settings.ten` wirkt auf PS-Schritte (`psTen`), Zufallsaufgaben der Rechenhilfe und den Übertrag beim schriftlichen Rechnen (`wrRandom`).
- Vorschlag: drei Ebenen (Schule/Gerät im Reiter „Mathe“, je Kind aus dem Lernstand, im Werkzeug). Übergang und Einmaleins-Reihen je Kind; Rot–Blau/Grün–Blau, „Minus auf Knopfdruck“, „Uhr auf die Minute“ entfallen; „Ergebnisse anzeigen“ in den Mathe-Reiter, nur Rechenhilfe/Unterricht; Tausch-Knöpfe je Kind.
- **Stefans Antworten (Doc Rev. 200, 15.12.2026):** F1 B (Stellenwertfarben + „einfarbig wie Holzmaterial“), F2 ja, F3 A (erst ohne, dann mit Übertrag), F4 A (Tausch-Knöpfe je Kind), F5 ja, F7 ja, F8 nein („Es braucht kein Zwischenrelease. Es kann alles später in 0.47.0“). F6 im Chat 15.12., 09:26: Zeiger in Minuten ziehen, beim Üben/Test einrasten beim Loslassen; **eigene Stufe „auf die Minute genau“ jetzt mit 0.47.0** (U4b). Chat 09:23: „Das ist mein OK, baue es in `entwicklung`.“
- [x] V1/F2 Übergang je Kind (Lernstand, Lehrkraft über „Schritt“ bis zum nächsten Test; kein Schalter in der Rechenhilfe, weil sie keine Zufallsaufgaben hat). – [x] V2 Einmaleins-Reihen je Kind. – [x] F3 Schriftlich ohne/mit Übertrag als Stufen. – [x] F1 Farben. – [x] F4 Tausch-Knöpfe je Kind (Kinder & Daten). – [x] F5 Minus ohne Knopfdruck. – [x] F7/V8 Ergebnis-Knopf nur Materialkiste/Unterricht. – [x] V4 Wortwahl bleibt. – [x] F6 Uhr: Ziehen in Minuten, Einrasten, Stufe U4b. – [x] Test `einstellungen_je_kind`.
- Offen/beobachten: U4b im Test und in Heften an Kindern prüfen. Der Mathe-Reiter verweist auf „Lernstand“ – dort gibt es (noch) keinen eigenen Schalter für Übergang/Reihen, geändert wird oben in der Übung.

## Arbeitspaket Test robust (TR) (Stefan, 10.12.2026, 13:05: „TR1-5 ja“) – freigegeben in 0.46.0 (10.12.2026)

Anlass (Stefan 10.12., 11:27): Ein Schüler rechnet 73 − 31 sicher, schreibt bei „10 = 4 + ?“ aber 14 (liest „=“ als „rechne aus“). Er fiel im Test in R1, Z1, Z2 und „Ergänzen bis 10“ durch; sein Heft hieß „Rechnen bis 10“ (ab 1 + 1). Analyse und Vorschläge: Claude Doc „Testlogik Stufenweise“ (claude.ai/artifact/1yXfeknUGXbfAYTrzGwPDF), Abschnitt „Schwachstelle“.

- **TR1 Formatfehler erkennen:** Antwort = Summe der sichtbaren Zahlen bei „a + ? = b“, „? + a = b“, „b = a + ?“, „b = ? + a“ (`fmtEq`, `fmtCheck`, `phEqs`). Stimmen die anderen Felder der Aufgabe, zählt die Antwort nicht (`nc`); gleich danach kommt ein Zwilling ohne Platzhalter („Wie viele fehlen bis b?“, bis 10/20 mit Feld; `fmtTwin`), der an ihrer Stelle zählt (Kernaufgabe bleibt Kernaufgabe). Höchstens 2 Zwillinge je Stufe. Beobachtung im Protokoll.
- **TR2 Widerspruch nachprüfen:** Ist eine Stufe „nicht“, obwohl eine schwerere erreicht oder teilweise erreicht ist (bzw. „teilweise“, obwohl eine schwerere erreicht ist; `harderOf`, `widerOf`), kommt sie einmal mit denselben Aufgabenarten in anderer Reihenfolge (Kernaufgabe zuletzt, `rkDecision` ohne Vorrang der Kernaufgabe). Das bessere Ergebnis zählt. Schwerer = höhere Stufe derselben Leiter; Mathe auch dasselbe Niveau in größeren Zahlenräumen; Zehnerpartner auch R3–R6. Abgeleitete Zellen zählen nicht als schwerere.
- **TR3 Förderzone an der Grenze:** `zoneCells` nimmt je Leiter die erste offene Stufe ohne Widerspruch. Lücken darunter stehen im Lernstand unter „Widersprüche – bitte prüfen“ (Matrix-Zelle gestrichelt) und kommen nicht ins Heft, nicht in „Für dich“ und nicht in den ILEB-Vorschlag. Re-Diagnose beginnt weiter an der ersten offenen Stufe (prüft die Lücken also nach).
- **TR4 Befund Gleichheitszeichen:** ab 2 Formatfehlern oder 1 Formatfehler mit gelöstem Zwilling: `p.befund.gz = {date, n, tw, twOk, bsp}`. Lernstand (Kasten mit Beispielen, Knopf „Arbeitsblatt: Zerlegen“ und „Befund erledigt“), ILEB-Vorschlag (Lernstand, Ziel vorne, Maßnahmen), Lernstandsbericht. Fällt weg, wenn ein späterer Test ≥ 2 Platzhalteraufgaben ohne Formatfehler zeigt. Eigenes Heft-Kapitel: noch nicht (Arbeitsblatt „Zerlegen“ mit Zahlenhaus, Schüttelbox, n = a + ☐).
- **TR5 Prüfen mit gedachten Kindern:** Test `tests/test_robust.py` (im schnellen Lauf): Bausteine, Matrix des Schülers vom 10.12. (Zonen jetzt Ergänzen bis 1000, R3, Z3), Kind „rechnet gut, liest Platzhalter falsch“ im Mathe-Test Teil 1 (Zonen an der Grenze, Befund), Widerspruch R1/R4 mit Nachprüfung, folgerichtige Kinder ohne Nachprüfung und ohne Zwillinge.
- Offen: „Teilweise“ zählt bei der Suche weiter wie „nicht erreicht“ (Ursache 2 im Doc) – nicht geändert.

## Cut ab der Beta (Stefan, 30.11.2026, 00:3x)

Nach der Abschlussrunde (Y, Z) und der Freigabe als 1.0.0-beta.1 gilt **bis Weihnachten 2026: keine neuen Funktionen** – das ist zugleich die Beta-Phase (Z7). Erlaubt sind Fehlerbehebungen, Optimierungen am Bestehenden (Layout, Bedienung, Geschwindigkeit) und **neue Inhalte in bestehenden Formaten** (Texte, Wörter, Geschichten). Neue Blattarten, Stufen oder Funktionen kommen auf den **Ideen-Parkplatz** (unten) und werden nicht gebaut. Nach Weihnachten: Beta-Rückmeldungen einarbeiten, 1.0.0 im Januar, dann den Parkplatz gemeinsam sichten. Claude erinnert Stefan freundlich an den Cut, wenn ein neuer Funktionswunsch kommt, und notiert ihn nur – außer Stefan schreibt ausdrücklich „Cut aufheben“.

**Ausnahme vom Cut (Stefan, 03.12.2026, 21:28/21:31: „diese Funktion mit dem Startassistenten noch einbauen … Vor dem Cut“, OK):** Startassistent mit Geräte-Rolle und (21:41) die Projektseite „Was ist Stufenweise?“ – freigegeben als 1.0.0-beta.4 (`CHANGELOG.md`). Sonst gilt der Cut weiter.

**Ausnahme vom Cut (Stefan, 04.12.2026, Auswahlfrage zu Vorschlag 3/7: „Echte Wirkung (Ausnahme)“):** Die Themenwelt wirkt im Unterricht auf Blitzlesen und Satz-Baukasten (TW3). Sonst gilt der Cut weiter.

**Ausnahme vom Cut (Stefan, 04.12.2026, 16:09: „Ich würde gerne folgende Funktionen trotz Cut noch einbauen“):** Anzeigegröße/Zoom (AG1) und Trennung Mathe/Deutsch in Unterricht und Materialkiste (AG2). Sonst gilt der Cut weiter.

**Ausnahme vom Cut (Stefan, 04.12.2026, ca. 17:40, Auswahlfrage „Jetzt beheben (Ausnahme)“):** Im Mathe-Test (Stellenwert „Tausche so, dass …“ und Rechnen mit Material) wird getauscht wie beim Üben: Teile antippen, dann ein Tausch-Knopf mit Bild; mit der Einstellung „Umtauschen: Mit Tausch-Knöpfen“ zwei feste Knöpfe mit Bild. Erledigt in 1.0.0-beta.6. Sonst gilt der Cut weiter.

**Ausnahme vom Cut (Stefan, 06.12.2026, 20:41/20:44: „Bitte bau alle Punkte sofort in Entwicklung“, „Alles vor dem Cut bzw. als Ausnahme zulassen“):** alle Vorschläge aus der Prüfung vom 05.12.2026 (Arbeitspaket PR unten).

**Ausnahme vom Cut (Stefan, 07.12.2026, 14:54: „Ich möchte dass das Resultat vor dem Cut noch eingefügt wird, da es essentiell für ein gutes didaktisch sauberes Lernen in diesem Bereich ist“):** Plus und Minus in Schritten (Arbeitspaket PS unten).

## Wünsche zum Test (Stefan, 10.12.2026, 10:43/10:46) (TL) – Stefan 14:41: „Ja, setze TL1-3 um und gib frei als 0.46.0“ → gebaut nach den Empfehlungen (TL1 A, TL2 B, TL3 A), freigegeben in 0.46.0

Dokument mit Testlogik, Diagrammen und Entscheidungsfragen: Claude Doc „Testlogik Stufenweise“ (claude.ai/artifact/1yXfeknUGXbfAYTrzGwPDF). Stefan entscheidet dort; gebaut wird erst nach Ausnahme vom Cut und OK.

- **TL1 Zahlenhaus statt Rechnung im Abschnitt „Zahlen“:** Stufe III beginnt mit einer Rechnung (bis 20: „10 + 6 = ?“, „17 = 10 + ?“). Vorschlag: Kernaufgabe als Zahlenhaus wie auf den Arbeitsblättern (A: bis 10/20, B: alle Zahlenräume, C: so lassen).
- **TL2 Rechnen erst mit Material, dann im Kopf:** heute erst im Kopf, Material nur als Nachtest an der Grenze (`matHere`). Optionen A: jede Rechen-Stufe erst mit Material; B: nur die erste Rechen-Stufe im Test; C: so lassen.
- **TL3 Immer nur eine Rechnung auf dem Bildschirm:** `calc2` (R1–R6, Aufgabe 1 und 2) und III bis 20/100/1000 zeigen zwei Rechnungen. Optionen A: nacheinander auf demselben Bild, Wertung gleich; B: getrennte Aufgaben, Entscheidungsregeln anpassen; C: so lassen.
- **Umsetzung:** TL1 `MATH.III(10|20)[0]` mit `house:{n, a}` (Darstellung `.it-house` in `itemStage`, ein Feld, Kernaufgabe). TL2 `diagNextCell`: erste R-Stufe des Tests (`d.rMatDone`) mit `R_MAT`-Aufgaben (`d.matFirst`); gelingt Material → dieselbe Stufe im Kopf (`d.matPre`, Ergebnis wie beim Material-Nachtest: im Kopf nicht sicher → „teilweise – mit Material“); gelingt Material nicht → „nicht“, „im Kopf noch nicht geprüft“ (`d.matFail`). TL3 `stepItem(it)`: Teile `.it-part`, im Test nur der aktuelle sichtbar (`d.resp.step`), `diagAnswer` zeigt erst den nächsten Teil; `dgEnter` überspringt versteckte Felder (sonst sprang der Haken der Tastatur ins versteckte Feld).

## Arbeitspaket Plus und Minus in Schritten (PS) (Stefan, 07.12.2026, Ausnahme vom Cut) – erledigt in 1.0.0-beta.9 (07.12.2026)

Wunsch (Stefan 07.12., 14:54): Am Zahlenstrahl sind die Pfeile schon da, das Kind liest nur ab; mit Material ist es deutlich schwerer. Das Kind soll die Sprünge selbst machen (Knöpfe mit gebogenen Pfeilen: rot ±100, blau ±10, grün ±1), und Plus/Minus soll insgesamt kleinschrittiger werden – nach Stellenwerten, ohne und mit Übergang, mit und ohne Material, auch in den Heften. Konzept: Projekt-Dokument `claude/konzept-plusminus-schritte.md`. Entscheidungen per Auswahlfragen 07.12., ca. 15:02.

- [x] **PS1 Schritte (Feinstufen nach Stellenwerten)**, R1–R7, Test und Matrix bleiben unverändert:
  - bis 20: ① mit dem Zehner (10 + 7, 17 − 7) · ② Zahl ± Einer ohne Übergang (13 + 4) · ③ mit Zehnerübergang (8 + 5, 13 − 6)
  - bis 100: ① Zehner ± Zehner (80 + 10) · ② Zahl ± Zehner (67 + 30) · ③ Zahl ± Einer (43 + 5; mit Ü. 47 + 5) · ④ Zahl ± Zahl (45 + 32; mit Ü. 47 + 35)
  - bis 1000: ① Hunderter ± Hunderter · ② Zahl ± Hunderter (675 − 200) · ③ Zahl ± Zehner (567 + 30; mit Ü. 587 + 40) · ④ Zahl ± Einer (563 + 4; mit Ü. 567 + 8) · ⑤ Zahl ± Hunderter und Zehner (567 − 240) · ⑥ Zahl ± dreistellig (567 + 238)
  - erst alle Schritte ohne Übergang, dann mit; Start passend zur Stufe (R4 → ①, R5 → ③ mit Ü.); erreichter Schritt je Kind gespeichert (`p.ladder`); Lehrkraft wählt oben Schritt und Darstellung.
- [x] **PS2 Darstellungen je Schritt (Stefan: „wie heute mit Tafel“; 15:42 „nach je 5 richtigen in einer weiteren Runde mischen“; 15:49 „die Mischrunde muss vor ‚im Kopf' kommen“):** jeder Schritt durchläuft Material → Hundertertafel → Strahl (bis 20: Feld → Strahl, bis 1000 ohne Tafel) → **Gemischt** → Kopf, je 5 richtige, eine Darstellung je Runde (außer in der Mischrunde); nach „Kopf“ der nächste Schritt.
- [x] **PS3 Zahlenstrahl: das Kind springt selbst** – nur die erste Zahl steht da; Knöpfe rot ±100 (bis 1000), blau ±10, grün ±1 mit gebogenem Pfeil; jeder Tipp ein Bogen; „Zurück“; zu weit → Hinweis; Ausschnitt stellt sich selbst ein (Lupe springt bei Einer-Sprüngen mit), kein Zoomen nötig. **Zwischenstand selbst** (Stefan): bei mehreren Stellen schreibt das Kind nach den Sprüngen einer Stelle die Zahl an die Landestelle, dann weiter. **Reihenfolge frei**, Hinweis groß → klein.
- [x] **PS4 Material mit denselben Knöpfen:** nur die erste Zahl liegt; +100/+10/+1 legt Platte/Stange/Einer dazu, Minus nimmt weg; Tauschen beim Übergang wie bisher. Hundertertafel-Knöpfe in denselben Farben.
- [x] **PS5 Arbeitsblätter:** Auswahl „Schritt“ in den Plus/Minus-Blättern; Aufgabenart „Schrittweise rechnen“ (567 − 200 = ☐, ☐ − 40 = ☐; 47 + 3 = 50, 50 + 2 = ☐); Rechenstrich auf Papier (Bögen vorgegeben, Zahlen eintragen).
- [x] **PS6 Arbeitshefte:** Kapitel R2–R6 laufen Seite für Seite durch die Schritte; jede neue Art mit vollständigem Beispiel (H1).
- [x] **PS7** Anleitung, Hilfe, Anleitungsbilder, Tests.

## Arbeitspaket Prüfung Tests, Üben, Arbeitshefte (Stefan, 06.12.2026, Ausnahme vom Cut) – erledigt in 1.0.0-beta.8

Grundlage: Prüfbericht (Claude Doc „Stufenweise – Prüfung Tests, Üben, Arbeitshefte“, claude.ai/artifact/BDbiJF4JJSwJ7hoq5AWRM2) und `claude/pruefung-2026-12-05.md`. Ziel (Stefan): Tests mit Lehrkraft, Üben in App und Heften möglichst selbstständig. Stefans Antworten: T1/T2 vor 1.0.0 optimieren; T3 App schlägt vor, Lehrkraft kann ändern; T8 kennzeichnen („selbst geprüft“); H7 Kontrollstation (nur Text).

- [x] **F** Schreiblinien der Fortsetzungsgeschichte fehlten im Druck (`round` → `repeat`).
- [x] **T1** Suche nach oben in kleinen Schritten (+1, +2, +4), Material-Nachtest nur an der Grenze (`matHere`).
- [x] **T2** Rechnen/Zehnerpartner erst ab ZR 10 Niveau II; Mathe Teil 2 erst ab ZR 20 Niveau III (Knopf gesperrt).
- [x] **T3** Höchstens drei vorrangige Förderzonen (`PRIO_MAX`, `p.prio[subj]`, Häkchen „vorrangig“ im Lernstand); ILEB, „Heute für dich“, Heft-Assistent.
- [x] **T4** Niveau IV → „Ergänzen“ (`ME10/ME20/ME100`), S3 → eigene Übung „Zehner und Einer ohne Material“ (`PRACT_ITEMS`).
- [x] **T5** Lange Bearbeitungszeit richtiger Aufgaben als Beobachtung.
- [x] **T6** Durchführungsregeln (Seite „Welcher Test?“, Anleitung, Hilfe).
- [x] **T7** L11 eigene Zeile (`L_LINE`), nicht abgeleitet, getestet ab L10/L12.
- [x] **T8** Kurztest des Kindes: Quelle `selbst`, ˢ in der Matrix.
- [x] **Ü1** Rückmeldung zur Antwort unter der Rechnung (`fbTop`). **Ü2** Rechenweg nach dem 2. Fehlversuch (`wayText`, `showWay`; Geld: Stückelung). **Ü3** ein Hinweis beim Tauschen. **Ü4** Kindertitel + Zeichen (`KID_TITLES`, `kidOffer`). **Ü5** Schriftlich/Einmaleins nur passend zu R6/R7. **Ü6** Startseite passt aufs iPad, Namenswechsel oben.
- [x] **H1** Beispiel für jede neue Aufgabenart im Kapitel (`bspFill`, `newArts`, `data-gi`). **H2** Zeichenlegende Ergänzen. **H3** echte Zehnerübergänge (`abPair`). **H4** S3-Kapitel ohne Material, Zählen bis 1000 ohne Abzählbilder. **H5** Geschichte ab L7. **H7** Kontrollstation (Text). **H8** Wörterleiste W3/W4 (`wbank`).
- Beim Bauen gefunden und behoben: Feinstufen im Heft verloren „im Kopf“, sobald ein Plus/Minus-Kapitel mit Päckchen und Sachaufgaben endete.
- [x] **Rückmeldung 07.12.2026 (Testversion, Stefan „OK, alles bauen“ 07.12., ca. 08:00):** (1) Zahlen bis 10/20 im Zehner- bzw. Zwanzigerfeld statt Zehner/Einer (`nfOn`, `nfHtml`); (2) gelöst → nächste Aufgabe nach 1,5 s von selbst (`fkAuto`), „Weiter“ nur noch zum Überspringen und links bei den Punkten; (3) Platz für Zahl, Zahlwort und Ziffern von Anfang an reserviert, Rückmeldung tauscht den Platz mit dem Auftrag (kein Springen); (4) Knopf „Kinderansicht“ nach dem Zahnrad; (5) Plus/Minus bis 20: Zehner-/Zwanzigerfeld → Zahlenstrahl → im Kopf (ohne Material), Wechsel erst mit der nächsten Runde (`pmGo`, `M.next`), oben steht, was geübt wird (`fkTitle`).

## Arbeitspaket Anzeigegröße und Fächer-Trennung (Stefan, 04.12.2026, Ausnahme vom Cut) – AG1/AG2 erledigt in 1.0.0-beta.6, AG3 verworfen

Entscheidungen per Auswahlfragen am 04.12., ca. 16:15. Bau in `entwicklung` erst nach Stefans OK; Testversion zeigen; Freigabe zusammen mit den Themenwelten als 1.0.0-beta.6 erst nach „freigeben“.

- **AG1 Anzeigegröße je Gerät** (Stefan: „Wenn ich am Mac bin kann ich mit Cmd-Plus/Cmd-Minus … skalieren … Überleg, wie das auch am iPad geht. Ich denke die Standardgröße könnte einen Ticken kleiner sein.“):
  - Einstellung **Einstellungen → Allgemein → Dieses Gerät → „Anzeigegröße“** in Stufen (80, 90, 100, 110, 125 %), dazu **A− / A+ im Menü ⋯** (auf dem Schülergerät für Kinder ausgeblendet, `roleMenuSync`). Gilt je Gerät wie die Rolle: nicht in Sicherung und QR-Umzug.
  - **Vorgabe 90 % auf Lehrer- und Schülergeräten, Tafel 100 %** (dort bleibt auch die automatische Vergrößerung auf großen Bildschirmen).
  - **Rückmeldung Stefan 16:36 (umgesetzt):** „besser wäre das neue 100 % wäre das alte 90 %“, „überall auf 90 %“ (auch Tafel), „zwei Schritte kleiner und zwei größer“ → Stufen 80/90/100/110/120 %, „100 %“ = Faktor 0,9 auf allen Geräten. Mathe-Werkzeuge in einer Reihe; Trennstellen für lange Namen (Hunderter-tafel) auf Kacheln und in der Leiste; Symbol (Lupe) bei „Anzeigegröße“ im Menü. Mess- und PDF-Rahmen rechnen ohne Anzeigegröße (sonst passten Heftseiten im Druck nicht).
  - Technik: auf iPad/Tablet über die Breite im Viewport (echtes Neu-Anordnen wie Cmd +/− am Mac, auch in der App vom Home-Bildschirm); am Computer über CSS-`zoom`. Cmd +/− am Mac bleibt zusätzlich. Ziehen/Schieben (Basis, Zahlenstrahl, Frei legen) mit verkleinerter Anzeige prüfen; am iPad/Mac-Safari prüft Stefan in der Testversion.
  - Drucken, PDF und Arbeitsblätter bleiben unverändert (eigene Dokumente).
- **AG2 Mathe und Deutsch getrennt** (Stefan: „bei ‚Unterricht‘ und ‚Materialkiste‘ eine Trennung von Mathe und Deutsch … dezent separiert“): **farbige Fläche je Fach** (Mathe leicht blau, Deutsch leicht rot, sehr hell) mit kleiner Überschrift – in der Übersicht „Unterricht“, in der Übersicht „Materialkiste“ (dort statt der bisherigen Überschriften) und in der linken Leiste beider Bereiche. „Wörter“ steht im Unterricht bei Deutsch (bisher zwischen Uhr und Anlauttabelle). **Rückmeldung Stefan 16:56 (umgesetzt):** „Ich glaub es ist mir doch zu bunt … Es reicht mir, wenn du in Materialkiste und Unterricht eine Überschrift Deutsch/Mathe machst. Aber bewahre die Ideen zur Skalierung sowie dass möglichst alle Mathe-Tools in eine Zeile passen.“ → Farbflächen entfernt, Überschriften „Mathe“/„Deutsch“ (grau) in Übersicht und Leiste; Mathe in einer Reihe und Anzeigegröße bleiben.
- **AG3 Fachfarben in der ganzen App – verworfen** (Stefan 04.12., 16:56, nach Bildschirmfotos des Baus: „zu bunt … bau das nicht weiter“; der Bau wurde nicht übernommen, nur eine Fehlerbehebung daraus: Fach-Kacheln auf dem Handy). Ursprünglicher Plan (Stefan 16:36: „schön, dass es farbig hinterlegt ist, könnte aber in der gesamten Menüstruktur der App so sein“; Auswahlfrage „Überall jetzt (Ausnahme)“). Gleiche hellen Farben wie AG2: **Mathe hellblau, Deutsch hellrot, Basis hellgrün** (neu). Weiße Kacheln/Knöpfe auf der Fläche, gedrückter Knopf bleibt dunkel. **OK von Stefan 04.12., 16:47:**
  - **Üben:** Fachwahl in der Leiste (Basis/Mathe/Deutsch) je in Fachfarbe; die Bereiche darunter auf der Fläche des gewählten Fachs. Startseite „Was möchtest du üben?“: Fach-Kacheln in Fachfarbe.
  - **Testen:** Auswahl „Welcher Test?“ je Fach als Fläche.
  - **Material drucken:** Fach-Knöpfe in Fachfarbe, „Bereich“ und „Blatt“ auf der Fläche des gewählten Fachs; Heft-Assistent: Fach-Auswahl ebenso.
  - **Lernstand:** Abschnitte je Fach (Kompetenzmatrix, Förderzone …) mit farbiger Überschrift-Fläche.
  - **Nicht:** Ausdrucke und PDF (Arbeitsblätter, Hefte, ILEB, Elterninfo, Berichte) bleiben unverändert; Lernlandkarte und Übungsflächen selbst bleiben, wie sie sind.


## Arbeitspaket Themenwelten GS/HS/BSS (Stefan, 04.12.2026) – erledigt in 1.0.0-beta.6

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
- **Uhr: Digitaluhr** (Stefan 04.12., Notiz im Arbeitsheft „Uhr: volle Stunden“, Aufgabe „Verbinde Uhr und Uhrzeit“: „evtl. Digitaluhr 6:00, 10:00, 2:00 – Punkte können dann weg“). Wie genau, ist noch offen (z. B. statt „6 Uhr“ ein Kasten „6:00“, Verbindungspunkte entfallen).
- Themenwelten (Stefan 04.12., Vorschläge 8–10 der Bestandsaufnahme): **Welt im Blatt-Dialog anzeigen/wählen** (wie im Heft „für einen Bereich“); **Startassistent bzw. erstes Kind fragt nach der Schulstufe** (statt still „HS“); **Bilder je Welt** (Heft-Deckblatt, Aufgabenbilder).

**Fragen an Stefan (ohne Antwort, kein Bau nötig):** L11 „Sätze untersuchen“ und W7–W11 gegen den BP GENT prüfen; sollen die 11 übrigen Empfehlungen der Prüfung vom 22.11. auf den Parkplatz?; Smartboard-Browser; kurze `CLAUDE.md` im Repository.
