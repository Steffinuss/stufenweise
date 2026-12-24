# Änderungen

Abgeschlossene Änderungen, neueste oben. Geplantes steht in `BACKLOG.md`, Begonnenes in `IN_PROGRESS.md`.
Versionen: Hauptversion.Nebenversion.Korrektur (Korrektur = Fehlerbehebung, Nebenversion = neue Funktion). Ältere Versionen: siehe Git-Historie und GitHub-Releases.

## Unveröffentlicht

Nichts.

## 0.54.2 – 24.12.2026

**Nachtrag zum Komplettcheck** (zweiter Durchgang: Anzeigegröße 120 %, lange Namen, Plus und Minus mit 1).

- **Basis bei Anzeigegröße 120 %:** Beim Sortieren (V3) und bei „Wie viele waren es?“ (V8) lag die Aufgabe unter den Knöpfen. Jetzt passt sie sich an.
- **Einzahl:** „Lege einen orangen Punkt dazu“ statt „Lege 1 orange Punkte dazu“, ebenso beim Wegstreichen.
- **Lernstand:** Häkchen stehen genau unter der Überschrift, lange Namen in der Klassenübersicht linksbündig.

## 0.54.1 – 24.12.2026

**Komplettcheck der ganzen App**, Stefan: „Alles was du eindeutig korrigieren möchtest kannst du direkt machen und freigeben“ (24.12.2026, 13:43). Nur Fehlerbehebungen, keine neuen Funktionen.

**Für die Kinder**

- **Stundenplan (L8):** Auf iPad und Mac lag die letzte Spalte unter den Antworten. Jetzt ist die Tabelle immer ganz zu sehen.
- **Lernlandkarte:** Am Handy lagen die Sätze übereinander, jetzt stehen die Stufen untereinander. Hochkant und bei langen Wegen gibt es zwei oder mehr Reihen. „Das kommt noch“ ist besser lesbar.
- **Aufgaben mit zwei richtigen oder falschen Angaben:** Öffnungszeiten („Samstag“ war auch geschlossen), Uhr („24:05“), „Was ist länger?“ (Tipp zu km), Rezept („Wie viele Orange“), „Ruf bei Herrn Blum an“.
- **Texte:** glaubwürdige Preise, kein Praktikum in der Grundstufe, Paul ist 10; „Handschuhe beim Sägen“ ersetzt (Unfallgefahr an Maschinen).
- **Größer:** Nummern der Absätze und Textsorten in Lesetexten; am Smartboard Uhr und Anlauttabelle; am Handy steht die Zeit unter der Uhr und das gewählte Werkzeug ist in der Leiste zu sehen.

**Für die Lehrkräfte**

- **Elterninfo:** „So können Sie zu Hause helfen“ hat zu jeder Stufe einen eigenen Vorschlag für zu Hause (`HOME_TIP`), vorher standen dort Vorschläge aus der Schule. Leere Punkte bei Hundertertafel, Zehnerpartner und Hören sind gefüllt.
- **Lernstand und Berichte:** Das Übungsprotokoll zeigt auch Wortarten, Daten, Stellenwert und Ergänzen (vorher ohne Überschrift); Bündeln und Ergänzen zählen als Mathe. Klassenübersicht breiter, „bisher alles erreicht“, solange Stufen ungeprüft sind. Wochenübersicht stimmt auch nach der Zeitumstellung. ILEB-Texte ohne doppelte Satzzeichen, überall „BP GENT 2022“.
- **Drucken und PDF:** Überschriften stehen nicht mehr allein am Seitenende, die Tabelle „Lesen“ passt auf das Blatt. Lösungen zu „Bilder und Schilder“ lesbar, „Beispiel“ steht nur einmal im Kasten.
- **Nachtest:** prüft auch das Einmaleins (R7). „Nächste Stufe probieren“ gibt es bei jeder Stufe, die ein Test prüft.
- **Sicherung:** Zusammenführen übernimmt auch Aufwärmen, Materialkiste und Fehlerzähler. Ältere Sicherungen werden beim Laden umgestellt.
- **Speicher voll:** Nach etwa einem Schuljahr können die Protokolle einer Klasse den Speicher füllen. Die App kürzt dann zuerst die ältesten Zeilen langer Protokolle (mindestens 500 je Kind bleiben) und speichert weiter. Lernstand und Tests bleiben vollständig.

**Tests:** neu `berichte`, `nachtest`, `ueberlappung`; `speicher_voll` und `themenwelt` erweitert.

## 0.54.0 – 22.12.2026

**Üben in Blöcken (KC-F1)**, Stefan: „F1 A / bauen, und wenn alles passt direkt freigeben“ (22.12.2026, 20:55).

- **Eine Aufgabenart je Runde statt gemischt:** L3, L11, W6, U1–U6, G2, G3, H2, H5, Z2, Z3. Nach 5 gleich richtigen Aufgaben kommt mit der nächsten Runde die nächste Art, vorher wird sie vorgemacht. Der Rückblick nennt sie. „Schwerer“ gibt es erst, wenn alle Arten dran waren. Der Stand wird je Kind gemerkt.
- **Auch in U4b (auf die Minute) und Daten T1, T3, T4, T5:** Diese Stufen kamen nach dem Komplettcheck dazu und mischten ebenfalls. Bei „Daten“ standen Blöcke schon im Konzept und fehlten in 0.53.0.
- **Auswahl „Aufgabe“** oben in der Einstellleiste. Test, Aufwärmen, Blätter und Hefte sind unverändert.
- **Mehr verschiedene Aufgaben** bei Satz umstellen, Nomen, Längen und Gewichte; die letzten sechs Aufgaben wiederholen sich nicht.

## 0.53.0 – 22.12.2026

**Neuer Bereich „Daten“ (KC-F12)**, freigegeben auf Stefans „Du hast für alles mein OK … gib direkt frei“ (22.12.2026, 19:18). Schließt die Lücke zum Bildungsplan GENT, Mathematik 2.1.4 „Daten erfassen und darstellen“.

- **Üben in fünf Stufen:** T1 Strichliste lesen, T2 Strichliste führen (Bild antippen, Strich machen), T3 Tabelle lesen, T4 Säulen lesen und vergleichen, T5 Diagramm mit Skala. Neun Themen, je drei für Grund-, Haupt- und Berufsschulstufe; überall Bilder neben den Wörtern.
- **Test „Daten“:** eigener kurzer Test mit Vormachen auf jeder Stufe; Lernstand, Förderzone, ILEB, Lernlandkarte und Klassenübersicht. Typische Fehler stehen im Protokoll (Querstrich nicht mitgezählt, Linien statt Zahlen gelesen, falsche Spalte).
- **Arbeitsblätter:** zu jeder Stufe, dazu „Säulendiagramm malen“ und „Umfrage in der Klasse“.
- **Arbeitsheft:** Kapitel „Daten“ mit Beispiel, Übungsseiten, „Das kann ich schon“ und der Nachguckseite „So lese ich ein Säulendiagramm“.

## 0.52.0 – 22.12.2026

Offene Vorschläge, freigegeben auf Stefans „Du hast für alles mein OK … gib direkt frei“ (22.12.2026, 19:18).

- **Neu (KC-F2, zweiter Teil): Vormachen in den Material-Übungen.** Zahlen, Plus, Minus, Schriftlich, Einmaleins, Geld und Blitzblick: Bei der ersten Aufgabe jeder Art zeigt eine Hand, wie es geht – sie zählt, legt, springt, tauscht um und trägt das Ergebnis ein. Dann „Jetzt du“ mit einer neuen Aufgabe. Gewertet wird dabei nichts. Der Knopf „Vormachen“ zeigt es jederzeit noch einmal. Abschalten wie bisher unter Einstellungen → Kinder & Daten.
- **Neu (D2): Anleitung an der passenden Stelle.** Einstellungen, Lernstand, Material drucken und Rückmeldung haben oben den Knopf „Anleitung“; ⋯ → Anleitung springt zum Bereich, in dem du gerade bist.
- **Technik (D1):** Nicht mehr verwendete Anleitungsbilder werden aus dem Zwischenspeicher gelöscht; Schrift und Symbole erneuern sich im Hintergrund.
- **Texte (D4):** README spricht alle Schulstufen an. Neu `CLAUDE.md` mit den Arbeitsregeln (D3).

## 0.51.3 – 22.12.2026

Rückmeldungen von Stefan zu 0.51 (22.12.2026, 15:47 bis 18:46), freigegeben auf „Kannst du dann freigeben!“ (18:41).

- **Neu (Schreiben): Hinweis auf die richtige Schreibweise.** Klein geschriebene Nomen und lautgetreue Wörter gelten weiter. Danach steht da, wie man das Wort schreibt, die anderen Stellen sind markiert („Salat“, „Nomen schreibt man groß.“). In der Kinderansicht geht es dann erst mit „Weiter“ weiter. Im Test gibt es keinen Hinweis.
- **Fehler behoben (Zahlenstrahl in Unterricht, Materialkiste und beim Üben):** Er hüpfte beim ersten Vergrößern, weil der Überblick dazukam. Der Platz dafür ist jetzt immer frei, der Strahl bleibt an derselben Stelle und gleich breit.
- „Bilder vorher ansehen“ hat jetzt das Zeichen „schau“ statt „schreibe“.
- **Fehler behoben (Auswahl):** Der Rahmen um die gewählte Antwort war auf großen Flächen unten abgeschnitten.
- **Auswahl ruhiger:** Die gewählte Antwort ist hellblau mit blauem Rahmen statt schwarz. Ist sie richtig, bleibt sie blau und bekommt einen Haken.
- **Fehler behoben (Übungsrunde):** Wechselt man links in der Leiste oder bei den Stufen oben zu einer anderen Aufgabenart, beginnt die Runde neu. Vorher lief die Leiter weiter.
- **Fehler behoben (Lesen L6):** Glas, Tasse und die anderen Dinge stehen wirklich auf dem Tisch oder auf dem Boden. Stift und Lupe liegen.
- **Neue Bilder:** Nest (leer auf einem Ast, vorher konnte es auch „Eier“ heißen) und Zwanzigerfeld im Unterricht (Punkte mit Abstand zum Rand).
- Leiste in Deutsch etwas breiter, „Schüttelsätze“ lief über den Rand.

## 0.51.2 – 22.12.2026

Freigegeben auf Stefans „Doppelte Uhrzeit korrigieren, als 0.51.2 freigeben“ (22.12.2026, 15:44).

- **Fehler behoben (Texte schreiben W7–W10, „Welches Wort fehlt?“):** Es passt immer nur ein Wort. Vorher standen manchmal 17 Uhr und 18 Uhr zur Auswahl; dasselbe gab es bei „Ich bin pünktlich/zuverlässig“, „Ich kann gut malen/rechnen“ und „Es ist warm/spannend“.

## 0.51.1 – 22.12.2026

Drei kleine Fehler, freigegeben auf Stefans „Ja mach das bitte“ (22.12.2026, 13:59).

- **Fehler behoben (Sachaufgaben, Arbeitsblätter und Hefte):** Das Ergebnis ist immer mindestens 2. Vorher gab es Sätze wie „Es sind noch 1 Fotos auf dem Handy“.
- **Fehler behoben (Handy, Üben):** „Aufgabe 1 von 10“ und die Punkte lagen über „Pause“. Jetzt stehen sie untereinander.
- **Fehler behoben (Texte schreiben W7–W10, „Welcher Satz kommt als Nächstes?“):** Es passt immer nur eine Antwort. Spätere Sätze des Textes stehen nur noch zur Auswahl, wo die Reihenfolge fest ist, sonst Sätze, die nicht zum Text gehören. Der Gruß am Ende wird nicht mehr gefragt.

## 0.51.0 – 22.12.2026

Vorschläge aus der Durchsicht vom 22.12.2026 (DS2–DS10), gebaut und freigegeben auf Stefans „Bau bitte DS2 - DS10 direkt und gib es frei“ (22.12.2026, 12:11).

- **Test: ein Flüchtigkeitsfehler kostet nicht mehr mehrere Stufen (DS2).** Bei Aufgaben zum Antippen gilt eine Stufe bei 3 von 3 als erreicht. Bei genau einem Fehler kommen zwei weitere Aufgaben (zuerst dieselbe Art noch einmal), 4 von 5 gilt auch.
- **Test: Merkstellen (W5) und Zeitspannen (U5) werden immer selbst geprüft (DS3),** nie mehr aus W6 oder U6 abgeleitet. Bisher abgeleitetes „erreicht“ bei diesen beiden Stufen wird beim ersten Öffnen zurückgenommen („nicht getestet“); selbst getestete Ergebnisse bleiben.
- **Test: kleinere Sprünge (DS4).** Höchstens zwei Stufen auf einmal nach oben. Der nächste Test beginnt dort, wo das Kind steht.
- **Aufgaben nutzen die Fläche (DS5):** Auf iPad und Computer werden Aufgaben beim Üben und im Test bis 1,7-fach größer, Texte bis 1,25-fach. Am Handy bleibt alles wie bisher.
  - Leiste links: Der gewählte Eintrag und das Stufen-Zeichen sind immer zu sehen; geht es unten weiter, wird der Rand blass. Auf der ersten Seite ist die leere Leiste weg.
  - „Schau zu“ steht nur noch einmal da. Auf der Uhr verdeckt der lange Zeiger keine Zahl mehr. Geld, Einmaleins und Schriftlich haben ein eigenes Startbild.
- **Neue Bilder beim Üben (DS6):** 42 gezeichnete Bilder statt Schriftzeichen auf den Kacheln, in der Leiste und auf der Karte „Für dich“.
- **Einzelne Zeichen neu (DS7):** „tippe an“, Hilfe/„Kenne ich nicht“, Abwählen; Wortbilder Rabe, Limo, Löffel, Schal und Nudel.
- **Uhr: „viertel vier“ und „dreiviertel vier“ (DS8)** als Schalter unter Einstellungen → Mathe, anfangs aus.
- **Lautgetreu großzügiger (DS9):** Wo lautgetreu genügt, gelten auch Saife, Naase, Hoose, Pilts, Oile und Schtuhl. Bei Merkstellen bleibt es genau.
- **Schlechtes WLAN (DS10):** Antwortet das Netz nicht, startet nach drei Sekunden die gespeicherte App. Vorher blieb der Bildschirm weiß.
- Kalender: laufendes und nächstes Jahr statt fester Jahre. Neue Tests `test_einstufung` und `flaeche_zeichen`; simulierte Kinder lesen Stufen ab L10 richtig.

## 0.50.1 – 22.12.2026

Fehler aus der Durchsicht vom 22.12.2026 (DS1), freigegeben auf Stefans „DS1 beheben, freigeben“ (22.12.2026, 11:43).

- **Fehler behoben (Arbeitsheft, vorgemachte Beispiele):** Im Beispiel stand bei einigen Aufgabenarten etwas Falsches in den Kästen („halb halb“, „3 Uhr Uhr“, „Zug:“, „A = 12“, ganze Rechnung statt Ergebnis, im Zahlenhaus und bei der Schüttelbox die falsche Zahl). Jetzt kennt jeder Kasten seinen Inhalt. Vorher leere Kästen sind ausgefüllt (Uhr digital, Zeitspannen, Stellenwert, Nachbarzahlen, Rechnen über die 10, Euro und Cent, Taschenrechner, Hundertertafel, Tausenderbuch, Satzzeichen, Sätze ordnen), bei „Zeichne die Zeiger“ sind die Zeiger eingezeichnet, bei „Kreuze an“ ist öfter das richtige Kästchen angekreuzt. **Schon gedruckte Hefte:** Seiten „Einstieg“ und Beispiele prüfen oder das Heft neu erstellen.
- **Fehler behoben (Unterricht und Materialkiste):** Das Bild des gewählten Werkzeugs verschwand in der Leiste (dunkel auf dunkel). Jetzt heller Grund mit dunklem Rahmen.
- **Fehler behoben (Startseite Mathe):** Die Kachel „Zehnerpartner“ fehlte.
- **Fehler behoben (Deutsch, Lesen):** Zwei Kacheln hießen „Wörter“. L10 heißt jetzt „Schwere Wörter“.
- **Fehler behoben (Aufgaben mit zwei richtigen Antworten):** „Stimmt das?“ (L6) ohne Sätze, die doch stimmen (Messer: essen, Uhr: telefonieren, Hammer: Nagel ziehen …). Zeitform (L11) mit „Jetzt“ statt „Heute“ (auch „Heute ging ich …“ ist richtig). Satzanfänge (W11): „Danach“ steht beim letzten Satz nicht mehr zur Wahl.
- **Fehler behoben (Einkaufen, G4):** Beim Kassenbon gibt es immer Rückgeld (vorher manchmal 0,00 €), beim Preisschild immer drei Antworten.
- **Fehler behoben (Handy):** Die Zerlegung bei „über 10“ war links und rechts abgeschnitten.
- Neuer Test `heft_beispiele`: alle Aufgabenarten aller Blätter in allen Einstellungen.
- Test `bild_bleibt` stabil (D5): Die falschen Antworten im Test waren manchmal zufällig richtig; an der App lag es nicht.

## 0.50.0 – 21.12.2026

- **Fehler behoben (22.12.2026):** Die Datei `version.json` war seit 0.49.0 leer. Geräte bekamen deshalb keinen Hinweis „Neue Version“, und das GitHub-Release wurde nicht angelegt. Neuer Test prüft die Datei.
- **Wortarten-Test mit einem Satz in GROSS (Stefan 21.12.2026, 22:36):** Bei Nomen (A1) und Nomen/Verb im Satz (A3) kommt nach der Entscheidung ein Satz ganz in GROSS. Er zählt nicht; gelingt er nicht, zeigen Lernstand und ILEB-Vorschlag „erkennt Nomen bisher an der Großschreibung“, und das Üben dieser Stufe beginnt in GROSS.
- **Vormachen überspringen (Stefan 21.12.2026, 20:06):** Während „Schau zu“ steht unten der Knopf „Überspringen“; danach kommt sofort eine neue Aufgabe derselben Art („Jetzt du“). In Basis bleibt es beim Zuschauen.

## 0.49.0 – 21.12.2026

Wortarten mit Montessori-Zeichen, freigegeben auf Stefans „freigeben“ (21.12.2026, 19:22).

- **Neu: Wortarten mit Montessori-Zeichen (Arbeitspaket WA, Stefan 21.12.2026; Bildungsplan GENT, Deutsch 2.1.4.3):** Nomen/Namenwort (großes schwarzes Dreieck), Verb/Tunwort (roter Kreis), Artikel/Begleiter (kleines hellblaues Dreieck), Adjektiv/Wiewort (mittleres dunkelblaues Dreieck).
  - **Unterricht, Satz-Baukasten:** Oben „Wortarten“ ein- und ausschalten (je Gerät gemerkt). Eingeschaltet setzt die Klasse Zeichen, sobald der Satz stimmt; die Wortkarten bleiben gleich groß. Zeichen antippen oder ziehen, Prüfen, Lösung, Zurück; die Lehrkraft wählt, welche Zeichen dabei sind. Nicht eindeutige und unbekannte Sätze werden nicht geprüft.
  - **Üben:** neue Gruppe „Wortarten“ mit sechs Stufen (A1 Nomen, A2 Verb, A3 Nomen und Verb im Satz, A4 Artikel, A5 Adjektiv, A6 alle vier), mit Vormachen und 42 neuen Sätzen mit Adjektiv, zum Teil je Themenwelt.
  - **Schrift als Steigerung (Stefan 21.12.2026, 18:41):** normal → alles GROSS → alles klein, damit der große Anfangsbuchstabe das Nomen nicht verrät; je Kind und Übung, Lehrkraft kann festlegen. Nach der Lösung steht alles wieder richtig geschrieben da.
  - **Sortieren:** neue Übung, Wörter in zwei bis vier Kisten (Nomen, Verb, Adjektiv, Artikel); nur eindeutige Wörter.
  - **Wortarten-Test** (eigener kurzer Test) mit Matrixzeile, Förderzone, Weg am Material, ILEB-Vorschlag und Lernlandkarte.
  - **Papier:** sechs Arbeitsblätter, Legeblatt „Wortarten-Zeichen zum Ausschneiden“, Heft-Kapitel und Rückseite „Wortarten“; auch für Schwarz-Weiß-Drucker.
- **Fehler behoben (Blatt L11 „Sätze untersuchen“):** Bei „Kreise das Nomen ein“ standen in 7 von 8 Sätzen zwei Nomen, das Lösungsblatt nannte nur eines. Jetzt heißt es „Kreise alle Nomen ein“, und die Lösung nennt alle.
- „Tunwort“ statt „Tuwort“ wie im Bildungsplan; Bildungsplan-Bezug von L10 und L11 richtig benannt.

## 0.48.4 – 21.12.2026

Korrekturen aus iPad, iMac (Firefox) und Smartboard, freigegeben auf Stefans „Freigeben“ (21.12.2026, 09:34).

- **Fehler behoben (Stefan 18.12.2026, iMac/Firefox und Smartboard):** Antippen im Zahlenstrahl und gezogene Wortkarten (Satzbaukasten, Schüttelsätze), Basis-Karten und Geld lagen neben Zeiger oder Finger, je weiter rechts, desto mehr. Ursache: die Vergrößerung (Anzeigegröße, Unterricht auf großen Bildschirmen) wurde dort falsch oder doppelt eingerechnet. Jetzt treffen Zeiger und Finger in allen Browsern. Neuer Test `zoom_zeiger`.
- **Zahlenstrahl an der Tafel (Stefan 18.12.2026, iPad und Board):** Zoomen und Verschieben arbeiten jetzt genau wie beim Üben: zwei Finger zoomen, danach verschiebt ein Finger nur noch (vorher zoomte es weiter), Trackpad und Mausrad wie beim Üben. Ist vergrößert, zeigt darunter der **Überblick mit Lupe** den ganzen Strahl mit dem Ausschnitt in Orange; Antippen dort springt an die Stelle.
- **Aktualisieren von Hand lädt immer frisch (Stefan 18.12.2026):** „Nach neuer Version suchen“ (Einstellungen) und „Aktualisieren“ (Anleitung) laden die App jetzt auch dann neu, wenn keine neue Version gemeldet wird. Vorher stand dann nur „ist aktuell“, und am iPad ohne Tastatur gab es kein Neuladen (Cmd-R).
- **Fehler behoben (Stefan 18.12.2026):** Eine geöffnete App fand eine neue Version teils nicht, obwohl sie schon auf dem Server lag. Scheiterte die Abfrage (oft die erste nach dem Aufwachen des iPads), antwortete der Offline-Baustein mit der alten gespeicherten Versionsdatei – die App meldete „aktuell“. Jetzt wird die Versionsprüfung nie aus dem Zwischenspeicher beantwortet und einmal wiederholt; Seiten fragen immer beim Server nach, statt eine bis zu 10 Minuten alte Kopie des Browsers zu nehmen.

## 0.48.3 – 18.12.2026

Korrekturen am iPad, freigegeben auf Stefans „freigeben“ (18.12.2026, 11:01).

- **Fehler behoben (Stefan 18.12.2026, iPad):** Beim Öffnen der Anleitung war „Aktualisieren“ immer orange umrandet; der Fokus-Rahmen erscheint jetzt nur noch, wenn jemand mit der Tastatur (Tab, Pfeiltasten) bedient. Im Menü ⋯ hat „Rückmeldung geben“ keinen eigenen orangen Rand mehr (war aus der Beta-Zeit).
- **App vom Home-Bildschirm (iPad/iPhone):** Seit iPadOS 26 legt das System oben eine weiche Unschärfe über den Rand. Der Inhalt beginnt dort jetzt 22 px tiefer, damit Logo und Knöpfe nicht mehr verschwimmen; in der Testversion füllt dort eine rote Leiste „Testversion“ diesen freien Streifen, ohne Aufgaben zu verdecken. In Safari unverändert.

## 0.48.2 – 17.12.2026

Textkorrekturen aus der Durchsicht, freigegeben auf Stefans „Freigeben“ (17.12.2026, 15:38).

- **Anleitung und Texte abgeglichen (Durchsicht 17.12.2026):** In der Anleitung fehlte der Knopf **Silben färben** beim Lesen (L1–L6, L10, L11; oben in der Einstellleiste, ohne Konzentrationsmodus) – ergänzt. Der Überblick nennt jetzt Lesen L1–L12 (der Lesetest geht bis L12). Alte Begriffe ersetzt, wie sie seit 0.47.0 in der App heißen: „Re-Diagnose“/„Kurztest“ → „Nachtest“/„Nächste Stufe probieren“; „Heute für dich“ → „Weiter mit …“/„Für dich“ (Anleitung, Hinweis zu vorrangigen Zonen im Lernstand, README, Projektseite). Das Impressum hat ein Seitensymbol (vorher meldete der Browser einen Fehler 404).

## 0.48.1 – 17.12.2026

Textkorrektur, freigegeben auf Stefans „freigeben“ (17.12.2026, 14:56).

- **Begrüßung vor jedem Test ohne „Es gibt keine Noten“** (Stefan 17.12.2026: Im Förderschwerpunkt geistige Entwicklung gibt es ohnehin keine Noten; der Hinweis wirkt, als kenne man den Förderschwerpunkt nicht). Es bleibt: „Wir wollen nur sehen, was du schon kannst.“ Anleitungsbild 5 neu. Im Steckbrief heißt es jetzt „Kurzer Test, der sich anpasst“ statt „Kurzer Test, ohne Noten“.

## 0.48.0 – 17.12.2026

Arbeitspaket AN – Anleitung in der App, eine Quelle (Stefan 17.12.2026, 00:33: „Es soll wirklich nur eine Quelle geben … So läuft nichts mehr auseinander.“):

- **Die ausführliche Anleitung mit Bildern steht jetzt in der App:** Menü **⋯ → Anleitung** öffnet ein großes Fenster mit der ganzen Anleitung – mit Inhaltsverzeichnis (links, am Handy zum Aufklappen), Suche mit markierten Treffern und allen Bildschirmfotos. **Im Browser öffnen** zeigt sie in einem eigenen Fenster, etwa zum Drucken. Auch unter **stufenweise.app/anleitung** zu finden, auf der Projektseite und im README verlinkt.
- **Eine Quelle:** Die bisherigen Hilfe-Texte in der App (eine eigene, kürzere Fassung) sind weg. Einziger Text ist `docs/anleitung.md`; die Seite entsteht daraus mit `python3 tests/anleitung_seite.py --bauen`, der neue Test `anleitung_seite` prüft, dass sie dazu passt. Was nur in der alten Hilfe stand (Überblick mit Kreislauf und Stufen, „Meine Wörter“, Zahlenstrahl vergrößern, Geld frei legen mit Raster, Die Idee, Lernort, Schrift, Impressum, Mitmachen, Danke), steht jetzt in der Anleitung. Veraltete Knopf-Hinweise („Oben auf Einstellungen (7)“ u. a.) zeigen jetzt ins Menü ⋯.
- **Ohne Internet:** Einmal geöffnet, geht die Anleitung auch ohne Internet (Seite und Bilder werden gespeichert). Wurde sie noch nie geöffnet, steht ohne Internet ein kurzer Hinweis da (vorher hätte das Fenster die App selbst gezeigt). Die Bilder sind als WebP rund 0,8 MB groß (statt 4,2 MB PNG); geänderte Bilder bekommen einen neuen Namen und kommen nach einer Freigabe sicher an.
- Anleitungsbild 15 zeigt jetzt das Fenster „Anleitung“ (statt „Über Stufenweise“ in der alten Hilfe).

## 0.47.1 – 16.12.2026

Fehlerbehebungen, freigegeben auf Stefans Auftrag vom 16.12.2026, 12:45 („Ist alles klar, kannst du direkt bauen und freigeben“; Rückfragen per Auswahl 12:48). Enthält auch das Vormachen mit Hand und den Uhr-Start vom 15.12.

Rückmeldung Stefan 15.12.2026, 11:27/11:28 (Bildschirmfotos aus 0.47.0):

- **Vormachen mit Hand (Mathe und Deutsch):** Bisher setzte das Vormachen nach 1,8 s die Lösung auf einmal ein („Der Zeiger springt nur plötzlich, ohne dass man wirklich sieht, was zu tun ist“). Jetzt macht dieselbe Hand wie in Basis jede Handlung einzeln vor und tippt zum Schluss auf „Prüfen“: Antwort antippen, Buchstabe für Buchstabe tippen (auch Großbuchstaben mit ⇧ und Buchstaben-Kärtchen), Zahlen Ziffer für Ziffer eintragen, Felder der Hundertertafel antippen oder Lücken füllen, Wörter zum Satz legen. **Uhr:** Die Hand fasst den kurzen Zeiger und zieht ihn zur Stunde, dann den langen Zeiger langsam zu den Minuten (der kurze wandert mit).
- **Fehler behoben: Uhr stellen begann immer auf 12 Uhr,** und „Prüfen“ ging erst nach einer Bewegung – bei „Stelle die Uhr auf 12 Uhr“ musste man erst sinnlos drehen. Die Uhr beginnt jetzt auf einer anderen vollen Stunde, nie auf der Lösung, und „Prüfen“ geht jederzeit (Üben und Test).

Rückmeldung Stefan 16.12.2026, 12:45 (Fehler-Chat, Bildschirmfotos aus 0.47.0):

- **Fehler behoben: Geld legen – Antippen legte ein Teil zurück.** Kinder tippen beim Nachzählen oft auf schon gelegte Scheine und Münzen; dann verschwanden sie wieder. Jetzt legt Antippen nichts mehr zurück, in Geld üben und im Test („Lege … €“). Zurück geht nur durch Wegziehen vom Tisch oder mit „Zurück“ (letztes Teil). In „Frei legen“ (Materialkiste, Unterricht) wählt Antippen weiter nur aus.
- **Fehler behoben: Fahrplan mit unrealistischem Schulbeginn.** Die Frage „Du musst um 7:28 in der Schule sein …“ nannte minutengenaue Zeiten. Der Schulbeginn endet jetzt immer auf 0 oder 5 (z. B. 7:30); die Buszeiten bleiben minutengenau. Weiterhin ist genau ein Bus der letzte pünktliche (Lese-Werkstatt, Test und Arbeitsblätter).
- **Fehler behoben: Datum beim Testen galt für ganz Mathe.** Nach Mathe Teil 1 stand auch bei Teil 2 „zuletzt heute“. Jetzt hat jeder Einzeltest sein eigenes Datum (Mathe Teil 1, Teil 2, Lese-Test, Schreib-Test, Basis Teil 1–3). Für ältere Daten nimmt Stufenweise das Datum aus dem Verlauf der Testergebnisse dieses Teils; Nachtest und „Nächste Stufe probieren“ zählen dabei nicht.
- **Abgebrochenen Test fortsetzen (Stefan 16.12.2026):** Wird ein Test abgebrochen, steht er auf „Welcher Test?“ als „unvollständig · zuletzt …“ (orange umrandet). Antippen fragt: **Fortsetzen** (es geht nach den schon getesteten Stufen weiter, keine Stufe kommt doppelt; das Kind sieht „Wir machen da weiter, wo wir aufgehört haben.“) oder **Neu beginnen** (alle Stufen dieses Teils von vorn). Der Test sucht beim Fortsetzen vom selben Ausgangsstand aus wie beim Start. Neuer Test `test_fortsetzen`.

## 0.47.0 – 15.12.2026

Freigegeben auf Stefans Auftrag vom 15.12.2026, 10:20 („freigeben“). Enthält alles aus `entwicklung`: Komplettcheck KC, Optimierungen aus der Testversion, Arbeitspaket ME und die Basis-Zeichen. Anleitungsbilder neu.

Arbeitspaket Komplettcheck (KC), Stefan 14.12.2026 (Antworten im Doc „Komplettcheck Stufenweise 0.46.2 – sonderpädagogisch“):

- **Vormachen auch in Mathe und Deutsch (F2):** Kommt beim Üben eine Aufgabenart zum ersten Mal, zeigt Stufenweise sie einmal vor („Schau zu“: erst die Aufgabe, dann die Lösung eingesetzt), dann kommt mit „Jetzt du“ eine neue Aufgabe derselben Art. Einmal je Kind, Stufe, Art und Sitzung; Knopf „Vormachen“ zeigt es noch einmal. Gilt für alle Stufen in Lesen, Schreiben, Hören, Uhr, Größen, Hundertertafel und Zehnerpartner. Einstellung „Vormachen“ (Kinder & Daten): Standard für alle Kinder (an) und je Kind.
- **Eine Hinweiszeile (F4):** Bis Lesestufe L7 steht über Texten, Plänen und Angeboten immer „Lies genau. Dann wähle.“; ab „L7 erreicht“ passt die Zeile zur Aufgabe.
- **Auftrag im Mathe-Üben groß und fett (F5)**, wie im Test (z. B. „Hier liegt 60. Lege 10 dazu …“).
- **„Frei legen“ nicht mehr im Üben (F6):** Es ist keine Übung; es bleibt in der Materialkiste und im Unterricht.
- **„Hundertertafel“ statt „Tafel“ (F7)** in der Üben-Leiste.
- **Startseite des Kindes (F8):** eine große Karte „Weiter mit …“ (Basis zuerst, sonst das zuletzt geübte Fach), darunter klein die Übung im anderen Fach, die Fächer, Startrunde und Lernlandkarte.
- **Größere Flächen für Kinder (F9):** Leisten in Üben, Materialkiste und Unterricht in 14 px (Überschriften nicht mehr in Großbuchstaben, Leiste etwas breiter), Übertragsfelder in „Schriftlich“ 44 × 44 px. Lehrkraft-Ansichten bleiben (Stefan: „so hat man einen guten Überblick“).
- **Kürzere Sätze (F10):** Fünf lange Sätze in Lesetexten (Radweg, Werkstatt, Schlaf, Handyvertrag) sind geteilt; kein Satz hat mehr als 15 Wörter.
- **Aufgeräumt (F13):** leere Vorlese-Funktion mit 25 Aufrufen, unsichtbarer Vorlese-Knopf, 10 ungenutzte Funktionen und 3 Einstellungen ohne Wirkung entfernt (`ownLike` und `umstBad` werden doch gebraucht, `heftFromZones` und `subjOfMode` von den Tests).
- **Klare Begriffe für kurze Prüfungen (F11):** „Wiederholung“ und „Re-Diagnose“ heißen jetzt einheitlich **Nachtest** (Testen-Start, Lernstand, Klassenübersicht „Nachtest fällig“), die „Startrunde“ heißt **Aufwärmen**, der „Kurztest“ des Kindes heißt **Nächste Stufe probieren** (Knopf „Probieren“). Die Abläufe sind gleich geblieben.
- **Auftrags-Symbole (F3, Variante B):** Vor jedem Auftrag in Üben und Test steht ein weißes Zeichen im dunklen Kreis: lies, schreibe, rechne, wähle aus (wie auf den Arbeitsblättern), dazu schau, tippe an, lege und hör zu. Das Zeichen richtet sich nach dem Verb im Auftrag, sonst nach der Bedienung. Basis behält ihre eigenen Zeichen.
- **Schriftliches Rechnen wartet auf „Weiter“ (Stefan 14.12.2026):** Nach einer gelösten schriftlichen Plus- oder Minus-Aufgabe geht es nicht mehr nach 1,5 s von selbst weiter (das Ergebnis war kaum zu sehen). Das Kind tippt auf „Weiter“. Alle anderen Übungen bleiben beim automatischen Weiter.
- **Beobachtung beim Geldlegen im Test (Stefan 14.12.2026):** Legt ein Kind den Betrag richtig, aber nur mit 100ern, 10ern und 1ern und mit mehr Teilen als nötig (19 € = 10 € + 9 × 1 € statt 10 + 5 + 2 + 2), steht das als Beobachtung im Test, im Lernstand („Beobachtung: Geld legen“) und im ILEB-Vorschlag (Lernstand und Maßnahmen). Die Wertung bleibt „richtig“.
- **Fehler behoben (Testversion, Stefan 14.12.2026): Hundertertafel lief über die Knöpfe.** Beim Vormachen und danach war die Tafel zu groß und lag über „Prüfen“/„Jetzt du“; erst nach dem Antippen wurde sie kleiner. Die Fläche bleibt jetzt fest, die Tafel wird nach dem Aufbau der Knöpfe noch einmal eingepasst.
- **Neue Profil-Symbole (F14):** Kopfhörer, Gitarre, Basketball, Skateboard, Controller, Turnschuh, Note, Stern und Kamera; die bisherigen bleiben.

Optimierungen aus der Testversion (Stefan 15.12.2026, 07:35):

- **Übungs-Kacheln mittig:** Bei „Was möchtest du üben?“ stehen wenige Kacheln mittig statt links; lange Namen („Hundertertafel“) werden getrennt statt über den Rand zu laufen.
- **Förderzone auf den Kacheln markiert:** Bei „Alles sichtbar (Förderzone markiert)“ und „Förderzone und Geschafftes“ tragen die Kacheln der Förderzone einen orangefarbenen Rahmen und ★ (bisher nur in der Leiste, die im Konzentrationsmodus fehlt). Rechen-Stufen der Förderzone markieren jetzt auch Plus, Minus bzw. Einmaleins.
- **Montessori-Farben: Dazugelegtes ist heller.** Die Teile der zweiten Zahl haben dieselbe Stellenwertfarbe, aber heller – man sieht, was schon dazugelegt ist (auch nach dem Tauschen).
- **Kein Springen mehr:** Das Bild bleibt stehen, wenn das Ergebnisfeld erscheint, ein Ergebnis geprüft wird oder die Rückmeldung oben steht (Plus/Minus, Einmaleins, Zahlen, Blitzblick; geprüft auch in Uhr, Größen, Hundertertafel, Zehnerpartner und Deutsch). Dass das Stellenwert-Bild mit mehr Material kleiner wird, bleibt. Neuer Test `bild_bleibt` (iPad quer und hoch).
- **Plus/Minus üben: im Kopf rechnen geht immer.** Das Ergebnisfeld ist in jeder Darstellung von Anfang an da (Material, Hundertertafel, Zahlenstrahl, Zwanzigerfeld). Ist die Antwort falsch, kommt „Noch nicht. Nutze das Material: Lege 60 dazu.“ (bzw. Hundertertafel, Zahlenstrahl, Zwanzigerfeld); die nächste Antwort zählt erst, wenn die Darstellung benutzt ist. Nach zwei Fehlversuchen wie bisher der Rechenweg. Rechenhilfe in der Materialkiste unverändert.
- **Auswahl einheitlich:** Ausgewählte Teile (Material, Frei legen, Geld) haben überall denselben orangefarbenen Rahmen, immer 3 px dick. Der dicke Fokusrahmen des Browsers nach dem Antippen ist weg; mit der Tastatur bleibt ein gestrichelter Rahmen.
- **Zeichen „lege“ ist eine Hand,** die einen Würfel ablegt (Auftrags-Symbole in Üben und Test; die Arbeitsblätter behalten ihr Zeichen).

Arbeitspaket ME – Mathe-Einstellungen überarbeitet (Stefan 15.12.2026; Antworten F1–F8 im Doc „Mathe-Einstellungen überarbeiten – Vorschläge“, F6 im Chat):

- **Fehler behoben: Ein Kind verstellte den Zehnerübergang und die Einmaleins-Reihen für alle.** Öffnete ein Kind mit Förderzone R5 „Plus“, stand der Zehnerübergang danach für Gast und alle Kinder auf „mit“; dasselbe bei den Einmaleins-Reihen. Beides gilt jetzt nur noch je Kind.
- **Zehnerübergang je Kind (V1/F2):** kommt aus dem Lernstand (R2/R4 ohne, R3/R5 mit Übergang, sonst alle Schritte der Reihe nach) und wird beim Kind gespeichert. Kein Menüpunkt mehr (auch kein Hunderterübergang). Mit der PIN zeigt „Schritt“ oben alle Schritte, auch die mit Übergang; die Wahl gilt für dieses Kind bis zum nächsten Mathe-Test. Gast: alle Schritte, Wahl nur in der Sitzung. Die Rechenhilfe hat keine Zufallsaufgaben – dort braucht es keinen Schalter.
- **Einmaleins-Reihen je Kind (V2):** beim Kind gespeichert, am Anfang 2, 5 und 10. „Für dich“ setzt eine eigene Wahl nicht mehr zurück.
- **Schriftlich: erst ohne, dann mit Übertrag (F3):** als Stufen je Kind; nach 5 richtigen Aufgaben ohne Übertrag kommt „mit Übertrag“. Mit der PIN oben „Übertrag“ wählen.
- **Farben (F1):** Stellenwertfarben (H rot · Z blau · E grün, Dazugelegtes heller) oder neu **einfarbig wie Holzmaterial**. Rot–Blau und Grün–Blau entfallen.
- **Tausch-Knöpfe je Kind (F4/V5):** unter Kinder & Daten → **Material tauschen**: Standard für alle Kinder und je Kind (antippen oder Tausch-Knöpfe).
- **„Minus auf Knopfdruck abziehen“ entfällt (F5/V6):** Minus geht überall durch Antippen und „Wegnehmen“ (oder −100/−10/−1).
- **Knopf „Ergebnis“ nur in Materialkiste und Unterricht (F7/V8):** Die Einstellung steht jetzt im Reiter Mathe. Beim Üben gibt es den Knopf nie.
- **Reiter „Mathe“ neu:** Material (Farben, Wortwahl, Ziffern, Zahlwort), Materialkiste und Unterricht (Knopf „Ergebnis“) und ein Hinweis, was je Kind gilt. Alte Einstellungen werden beim ersten Start aufgeräumt.
- **Uhr: Zeiger ziehen in Minuten (F6):** Der Minutenzeiger springt beim Ziehen nicht mehr in halben oder Viertelstunden. Im Unterricht bleibt er auf der Minute stehen (1/5/15 min gilt nur für die Knöpfe). Beim Üben und im Test rutscht er erst beim Loslassen auf den Schritt der Stufe, wenn er knapp daneben liegt (U2/U3: 2 Minuten, U4: 1 Minute).
- **Neue Stufe U4b „Auf die Minute genau“ (F6):** nach U4 („Auf 5 Minuten genau“): ablesen, stellen, Uhr zur Digitalzeit; im Mathe-Test, im Lernstand, mit Kann-Satz, ILEB-Zielen, Arbeitsblatt und Heft-Kapitel. Die Einstellung „Uhr Minuten genau“ entfällt. Gespeicherte Lernstände mit U5 und U6 bleiben gültig.
- Test `einstellungen_je_kind` (im schnellen Lauf).

- **Basis-Zeichen wie die Auftrags-Symbole (Stefan 15.12.2026):** Das Zeichen der Aufgabenart vor dem Auftrag in Basis (Üben und Test) ist jetzt auch weiß im dunklen Kreis und genauso groß wie die anderen Auftrags-Symbole.

## 0.46.4 – 14.12.2026

Freigegeben auf Stefans Auftrag vom 14.12.2026, 15:15 („Ja, bitte freigeben“). Fehler aus dem iPad-Test:

- **Fehler behoben: „Hier ist ein Punkt.“** statt „Hier sind 1 Punkte.“ (Test und Zehnerpartner).
- **Fehler behoben: Lücken in der Hundertertafel.** Das Feld, in das gerade getippt wird, ist durchgehend umrandet und hinterlegt – auch, wenn man auf die Zifferntastatur tippt.
- **Fehler behoben: Angebote mit Packung.** Der Zettel nennt die Packung („Saft – 1 Flasche (1 Liter)“), die Fragen fragen danach („Wie viel sparst du bei einer Flasche?“, „Du kaufst 2 Flaschen …“). Auch auf dem Arbeitsblatt „Einkaufen“.

## 0.46.3 – 14.12.2026

Freigegeben auf Stefans Auftrag vom 14.12.2026 (10:16: „Ist alles klar, direkt bauen und als 0.46.3 freigeben“). Eine Fehlerbehebung.

- **Fehler behoben (Arbeitsheft, Stefan 14.12.2026): Schreibzeilen ganz und gleichmäßig.** Bei der Haus-Lineatur (Grundstufe) war auf der Aufgabenseite der Fortsetzungsgeschichte das unterste Haus abgeschnitten (Rand ohne untere Linie, manchmal nur ein halbes Haus). Die Zeilen füllten einfach den Rest der Seite. Jetzt stehen dort nur ganze Häuser bzw. ganze Zeilen; der Rest bleibt frei. Dazu: Im eigenen PDF (iPad, „Drucken (PDF)“) war der Rand der Häuser ein grauer Verlauf, und im Druck wirkten einzelne Linien dicker als andere. Alle Schreiblinien (Haus, zwei Linien, eine Linie) sind jetzt echte Ränder statt Farbverläufe und deshalb überall gleich dick. Gilt auch für die Schreibzeilen bei „Texte schreiben“ (W7–W11).

## 0.46.2 – 11.12.2026

Freigegeben auf Stefans Wahl (11.12.2026, 00:3x: Variante B, „Bauen und freigeben“).

- **Schlichter (Stefan 11.12.2026):** Das gelbe Band aus 0.46.1 ist weg. Auftrag und Frage sind jetzt nur groß und fett, ohne Fläche (Variante B aus sechs Vorschlägen). Weiterhin hat jede Aufgabe genau eine große Zeile: den Auftrag oben oder – bei Bus-Text, Angebot, Kalender – die Frage im Bild; die Zeile oben ist dann ein kleiner grauer Hinweis.
- **Ohne weiße Kästen:** Texte („Der Bus fährt um …“, „3 Zehner und 13 Einer“, Rechnungen mit Feld) und Wörter stehen ohne weißen Kasten direkt auf der Fläche. Weiß sind nur noch Antwortknöpfe, Antwortfelder und „Zettel“ (Angebot, Kalender, Kassenbon, Fahrplan, Programm). Gilt im Test und beim Lesen-Üben.

## 0.46.1 – 11.12.2026

Freigegeben auf Stefans Auftrag vom 10.12.2026 (23:54: „wenn alles klar ist, kannst du direkt bauen und freigeben“). Drei Fehlerbehebungen aus dem Test am iPad.

- **Fehler behoben (Test, Stefan 10.12.2026): Der Auftrag ist deutlich.** Kinder übersahen die Zeile oben (z. B. „990 − 200 = 790. Welche Plus-Aufgabe gehört dazu?“): Sie klebte am Fortschrittsbalken und war kaum größer als der Rest. Jetzt steht sie mit Abstand zum Kopf, größer und in einem ruhigen Band. Je Aufgabe gibt es genau ein Band.
- **Fehler behoben (Test, Stefan 10.12.2026): Die Frage ist das Größte.** Bei Aufgaben mit eigener Frage (Bus-Text, Angebot, Kalender) war die eigentliche Frage („Wann kommt der Bus an?“) kleiner als der Text darüber. Jetzt trägt die Frage das Band und ist so groß wie der Text; die Zeile oben („Lies genau. Dann wähle die Antwort.“) ist nur noch ein schlichter Hinweis. Gilt auch beim Lesen-Üben in Deutsch.
- **Fehler behoben (Test und Arbeitsblatt „Gewichte“, Stefan 10.12.2026):** Bei „Wie schwer sind die Tomaten?“ lag nichts auf der Waage. Jetzt liegt die Ware sichtbar drauf: Tomaten, Äpfel und Kartoffeln lose (mehr Stück bei mehr Gewicht), Mehl, Zucker, Nudeln und Reis als Packung, Käse als Stück. Test `test_passt` prüft Band, Abstand und Waage.

## 0.46.0 – 10.12.2026

Zurück zu 0.x (Stefan 10.12.2026): Der Cut ist aufgehoben, der Test wird zuerst richtig gut; 1.0.0 kommt, wenn der Test trägt. Hinweis: Geräte mit 1.0.0-beta.10 melden diese Version nicht als „neu“, laden sie aber beim nächsten Öffnen.

- **Test robust (TR1–TR5):** Ein Formatfehler zieht ein Kind nicht mehr weit nach unten.
  - Rechnet das Kind bei einer Platzhalteraufgabe die sichtbaren Zahlen zusammen (4 + ? = 10 → 14, 10 = 4 + ? → 14), kommt gleich dieselbe Aufgabe ohne Platzhalter („Wie viele fehlen bis 10?“). Sie zählt an Stelle der ersten Antwort.
  - Gelingt eine leichte Stufe nicht, obwohl eine schwerere erreicht ist, prüft der Test sie einmal nach (dieselben Aufgabenarten, andere Reihenfolge). Das bessere Ergebnis zählt.
  - Die Förderzone liegt an der Grenze über dem sicheren Können. Einzelne Lücken darunter stehen im Lernstand unter „Widersprüche – bitte prüfen“ (Zelle gestrichelt) und kommen nicht ins Arbeitsheft.
  - Neuer Befund „Gleichheitszeichen“ im Lernstand, im ILEB-Vorschlag und im Lernstandsbericht, mit Arbeitsblatt „Zerlegen“ (Zahlenhaus, Schüttelbox, n = a + ☐).
- **Test: klarer und ruhiger (TL1–TL3, Stefan 10.12.2026):**
  - Im Abschnitt „Zahlen“ ist die erste Aufgabe von Stufe III bis 10 und bis 20 ein **Zahlenhaus** wie auf den Arbeitsblättern (Dach 17, unten 10 und ein leeres Zimmer) statt einer Rechnung.
  - Die **erste Rechen-Stufe im Test beginnt mit Material**. Erst wenn das gelingt, kommt dieselbe Stufe im Kopf. Danach geht es wie bisher weiter.
  - **Immer nur eine Rechnung auf dem Bildschirm:** Aufgaben mit zwei Rechnungen zeigen erst die erste, nach der Eingabe die zweite. Gewertet wird wie bisher als eine Aufgabe.
- **Fehler behoben (Arbeitsheft):** „Ergänzen bis 10“ ohne Bild hatte auf jeder Seite dieselben 7 Aufgaben (Karton für 10, 9 … 3 schon drin). Jetzt wechselt die Zielzahl (Karton für 6 bis 10). Seiten mit Zehnerfeld und die Zehnerpartner haben weiter nur 7 bzw. 9 mögliche Aufgaben.
- **Fehler behoben (Test, iPad quer):** Die Zifferntastatur verdeckte bei „Wie viele Schrauben liegen in der Kiste?“ (und bei den Kartons bis 100/1000) einen Teil des Bildes. Im Querformat rückt das Bild jetzt zur Seite und lässt der Tastatur ihren Streifen; im Hochformat und auf dem Handy bleibt alles wie bisher. Test `test_passt` prüft das für alle Mathe-Testaufgaben.

## 1.0.0-beta.10 – 07.12.2026

Freigegeben am 07.12.2026 auf Stefans „Hab es geprüft. Freigeben.“ (17:31). Nur eine Fehlerbehebung am Handy; Anleitungsbilder unverändert (zeigen kein Handy).

- **Fehler behoben (Stefan 07.12.2026):** Am Handy war die Fläche auf der Startseite (z. B. „Wer übt heute?“) nur etwa halb so hoch wie der Bildschirm, darunter blieb ein leerer Rand. Ohne Leiste (Startseite, Konzentrationsmodus) reicht die Fläche jetzt bis unten. Test `handy` prüft das.

## 1.0.0-beta.9 – 07.12.2026

Freigegeben am 07.12.2026 auf Stefans „Beheben und dann direkt freigeben“ (16:37) und „Ja, ich habe alles geprüft und will alles freigeben“ (16:41): Arbeitspaket „Plus und Minus in Schritten“ (PS, Ausnahme vom Cut), der Link zu GitHub Sponsors und die Fehlerbehebung an der Karte „Für dich“. Anleitungsbilder neu aufgenommen (Üben Plus/Minus sieht anders aus).

- **Plus und Minus in Schritten – Üben (Arbeitspaket PS, Stefan 07.12.2026, Ausnahme vom Cut):**
  - **Schritte nach Stellenwerten** (`PS_STEPS`, `psPair`, `psOk`): bis 20 (10 + 7 · 13 + 4 · 8 + 5), bis 100 (80 + 10 · 67 + 30 · 43 + 5 · 45 + 32 · 47 + 5 · 47 + 35), bis 1000 (300 + 400 · 675 − 200 · 567 + 30 · 563 + 4 · 567 − 240 · 567 + 238, dann dieselben mit Übergang). Erst ohne, dann mit Übergang; „Zehnerübergang ohne/mit“ (R4/R5) wählt nur diese Schritte. Test, Matrix und R1–R7 bleiben unverändert.
  - **Leiter je Schritt:** Darstellungen mit Bild (bis 100 Material → Hundertertafel → Zahlenstrahl) → **Gemischt** (jede Aufgabe zufällig in einer dieser Darstellungen) → **im Kopf**, dann der nächste Schritt (Stefan 15:49: Mischrunde vor „im Kopf“). Je Stufe **5 richtige** (bisher 8), Wechsel weiter erst mit der nächsten Runde; 3 Fehler in Folge → eine Stufe zurück. Schritt und Stufe je Kind gespeichert (`p.ladder[…].step`). Lehrkraft wählt oben „Schritt“ und Darstellung.
  - **Zahlenstrahl: Das Kind springt selbst** (`drawJumpLine`, `jumpGo`): nur die erste Zahl steht da; Knöpfe mit gebogenem Pfeil rot ±100, blau ±10, grün ±1; „Zurück“; zu weit → Hinweis. Bei mehreren Stellen schreibt das Kind den **Zwischenstand** selbst (z. B. 367), dann geht es weiter. Antwort erst nach den Sprüngen. Der Ausschnitt stellt sich von selbst ein (Lupe bei Zehner- und Einer-Sprüngen bis 1000). Reihenfolge frei, Hinweis: erst die großen Sprünge.
  - **Material mit denselben Knöpfen** (`matGo`): nur die erste Zahl liegt; +100/+10/+1 legt Platte, Stange, Einer dazu, Minus nimmt weg; fehlt ein Teil → „Tausche zuerst 1 Hunderter“. Hundertertafel-Knöpfe in denselben Farben.
  - **Arbeitsblätter:** Auswahl **Schritt** bei Plus/Minus bis 20, 100, 1000 (`sheetPair`, Titel z. B. „Plus bis 100 · Zahl und Zehner“); neue Aufgabenarten **Schrittweise rechnen** (567 − 200 = ☐, ☐ − 40 = ☐; über den Zehner erst bis zum vollen Zehner; Stufe 1–3) und **Rechenstrich** (Bögen nicht maßstäblich; Stufe 1 Sprünge vorgegeben, 2 Sprünge selbst, 3 selbst zeichnen) mit Erklärkasten (`psWay`, `psSchrittTask`, `psStrichTask`, `psStrichHtml`).
  - **Arbeitshefte:** Plus/Minus-Kapitel laufen Seite für Seite durch die Schritte; im letzten Drittel erst eine Seite „in Schritten“, dann „im Kopf“ (`heftStufe`).
  - Anleitung und Hilfe ergänzt; Test `plusminus_schritte`.
- **Fehler behoben (Stefan 07.12.2026):** Auf der Fach-Seite („Mathe: Was möchtest du üben?“) lag auf der Karte „Für dich“ das Zeichen des Bereichs über „Los geht's“. Das Zeichen steht jetzt in der Reihe vor dem Titel; auf dem Handy steht „Für dich“ in einer eigenen Zeile darüber. Test `oberflaeche_details` prüft die Karte auf iPad- und Handy-Breite.
- **Unterstützen (07.12.2026):** Die Seite „Unterstützen“ verlinkt GitHub Sponsors (github.com/sponsors/Steffinuss) statt „Link folgt“.

## 1.0.0-beta.8 – 07.12.2026

Freigegeben am 07.12.2026 auf Stefans „Freigeben“ (11:44): Arbeitspaket Prüfung (Tests, Üben, Arbeitshefte) und die Rückmeldung vom 07.12. (Üben klarer).

Arbeitspaket aus der Prüfung vom 05.12.2026 (Tests, Üben, Arbeitshefte), alles als Ausnahme vom Cut (Stefan 06.12.2026: „Bitte bau alle Punkte sofort in Entwicklung“). Ziel: Tests mit der Lehrkraft, Üben in App und Heften möglichst selbstständig.

- **Üben klarer (Rückmeldung Stefan, 07.12.2026):** Zahlen bis 10 und bis 20 werden im Zehner- bzw. Zwanzigerfeld gezählt, Zehner und Einer gibt es erst ab 100. Ist eine Aufgabe gelöst, kommt nach 1,5 Sekunden von selbst die nächste – wie im Test; „Weiter“ steht nur noch zum Überspringen links bei den Punkten, nicht mehr neben „Pause“. Oben steht, was geübt wird (z. B. „Plus bis 20 mit dem Zwanzigerfeld“). Plus und Minus bis 20 laufen vom Zehner-/Zwanzigerfeld über den Zahlenstrahl zu „im Kopf“ (ohne Zehner/Einer-Material); die Darstellung wechselt erst mit der nächsten Runde („Nächste Runde: mit dem Zahlenstrahl“). Nach der Antwort springt das Bild nicht mehr (Platz für Zahl und Zahlwort ist von Anfang an frei). Nach dem Zahnrad führt der Knopf „Kinderansicht“ zurück. Die erreichte Darstellung (Plus/Minus, Einmaleins mit Bild oder im Kopf) wird je Kind gespeichert und gilt auch nach dem Schließen der App.

- **Tests – kürzer und weniger Misserfolge:** Nach einer gelösten Stufe geht der Test in kleinen Schritten nach oben (erst eine Stufe, dann zwei, dann vier) statt gleich in die Mitte; der Nachtest mit Material kommt nur noch an der Stufe, die Förderzone wird. Rechnen und Zehnerpartner werden erst getestet, wenn Zahlen bis 10 mindestens Stufe II erreicht sind; Mathe Teil 2 (Uhr, Größen, Hundertertafel) lässt sich erst starten, wenn „Zahlen bis 20, Stufe III“ erreicht ist. In der Simulation: Kind mit Zahlenraum 20 und R2 statt 36 nur 28 Aufgaben, längste Fehlerserie 4 statt 12.
- **Vorrangige Förderzonen:** Höchstens drei Zonen sind vorrangig (Vorschlag der App: Zahlen und Rechnen zuerst; Häkchen „vorrangig“ im Lernstand, „Vorschlag der App nehmen“). Nur sie stehen im ILEB-Vorschlag (die übrigen als „weitere offene Stufen für später“), unter „Heute für dich“ und im Arbeitsheft – dadurch weniger, aber vollere Kapitel.
- **Passende Lernangebote:** Niveau IV (Teil-Ganzes) übt jetzt „Ergänzen: Wie viele fehlen bis 10/20/100?“ statt Wechselgeld; Stellenwert S3 hat eine eigene Übung „Zehner und Einer ohne Material“ (4 Zehner und 13 Einer).
- **Lesestufe L11 (Sätze untersuchen)** ist eine eigene Zeile: Sie wird nicht mehr aus L12 abgeleitet und erst getestet, wenn L10 oder L12 erreicht ist.
- **Kurztest des Kindes** nach einer sehr guten Runde zählt weiter, ist aber als „selbst geprüft“ markiert (ˢ in der Matrix, im Verlauf und im Text für das ILEB).
- **Lernstand:** Lange Bearbeitungszeit bei richtig gelösten Testaufgaben steht als Beobachtung da (Niveau III: „vermutlich einzeln gezählt“). **Durchführungsregeln** für alle Tests auf der Seite „Welcher Test?“, in Anleitung und Hilfe.
- **Üben:** Die Rückmeldung zur Antwort steht direkt unter der Rechnung, größer und mit Zeichen. Nach dem zweiten Fehlversuch zeigt Mathe den Rechenweg (z. B. „24 + 20 = 44, 44 + 6 = 50, 50 + 2 = 52“) und das Ergebnis grau im Feld; beim Geld die Stückelung. Beim Zusammenlegen steht nur noch ein Hinweis (Tauschen ist freiwillig). „Heute für dich“ zeigt kindgerechte Titel mit dem Zeichen des Bereichs. Die geführte Oberfläche zeigt „Schriftlich“ und „Einmaleins“ nur noch passend zu R6/R7. Die Startseite passt aufs iPad, „Nicht …? Namen wechseln“ steht unter „Hallo …!“.
- **Arbeitshefte:** Kommt eine Aufgabenart im Kapitel zum ersten Mal vor, ist ihre erste Aufgabe grau vorgemacht – auch auf Übungsseiten (z. B. „Setze die Reihe fort“, „Setze die Silben zusammen“). „Bild selbst zeichnen“ beim Ergänzen mit Zeichenlegende. Plus/Minus mit Zehnerübergang fast nur mit echten Übergängen (kaum noch Ergebnisse auf volle Zehner). Kapitel S3 nur „Zehner und Einer“ ohne Material; „Zählen bis 1000“ ohne Abzählbilder und mit mehr Zahlenreihen. Die Fortsetzungsgeschichte kommt erst ab Lese-Förderzone L7. Wörterleiste „Diese Wörter kommen vor“ auf den Blättern W3/W4 (abschaltbar) und im Heft. Lösungsheft als „Kontrollstation“ (Hinweis im Heft-Assistenten und in der Anleitung).
- **Fehler behoben:** Auf der Aufgabenseite der Fortsetzungsgeschichte fehlten beim Drucken die Schreiblinien. Im Heft fehlte die Stufe „im Kopf“, wenn ein Plus/Minus-Kapitel mit „Entdecken“ und „Anwenden“ endete.

## 1.0.0-beta.7 – 04.12.2026

Freigegeben von Stefan am 04.12.2026, 18:30 („Bitte freigeben“). Nur die beiden statischen Seiten neben der App geändert; auf Stefans Wunsch ohne vollen Testlauf (gezielt `smoke`, `startassistent` grün).

- **Projektseite und „Unterstützen“ etwas kleiner (Stefan 04.12., 18:25):** Beide Seiten zeigen alles in 90 % der bisherigen Größe, passend zur Standardgröße der App seit beta.6 (Ausdruck unverändert).

## 1.0.0-beta.6 – 04.12.2026

Freigegeben von Stefan am 04.12.2026, 18:01 („freigeben“). Enthält die Themenwelten, die Anzeigegröße, die Überschriften Mathe/Deutsch, das Tauschen im Mathe-Test wie beim Üben (Ausnahmen vom Cut) und alle Fehlerbehebungen vom 04.12. Anleitungsbilder neu aufgenommen (neue Standardgröße; Bild 19 zeigt „Anzeigegröße“). Der vollständige Testlauf ist grün (78 Tests).

Themenwelten GS/HS/BSS (Stefan, 04.12.2026; Grundlage: Bestandsaufnahme vom 04.12., Backlog TW1–TW9). Die Themenwelt ändert weiter nur Texte und Sachkontexte, nie Stufen, Zahlenräume oder Aufgabenarten.

- **Unterricht an der Tafel (Ausnahme vom Cut, TW3):** Die Auswahl GS/HS/BSS wirkt jetzt auf **Blitzlesen** (Grundstock für alle, Tiere nicht in der BSS, dazu je Welt 12 eigene Wörter mit Bild) und den **Satz-Baukasten** (Grundstock, vier Sätze nicht in der GS, dazu je Welt und Länge 7 eigene Sätze). Die Auswahl steht oben rechts und ist ohne Scrollen sichtbar.
- **Arbeitsblatt ohne Kind (TW4):** nimmt immer die Einstellung „Themenwelt für Gast und Unterricht“, nicht mehr die Welt des zuletzt gewählten Kindes – auch die Text-Liste und die Lineatur im Blatt-Dialog.
- **Sachaufgaben-Blatt und Geld-Blatt je Welt (TW5):** eigene Situationen für GS, HS und BSS (z. B. Jugendhaus, Kinoplätze, Lager, Kantine, Waschgang) und eigene Dinge zum Einkaufen. Jede Situation hat glaubwürdige Ober- und Untergrenzen (kein „Der Tisch ist 4 cm lang“); beim Vergleichen stehen immer zwei verschiedene Namen.
- **Glaubwürdige Mengen (TW9, Stefans Hinweis):** im Test „Ergänzen“ „In ein Tütchen passen 10 Muttern“ und „In eine große Kiste passen 1000 Schrauben“ statt Karton bzw. Regal.
- **Beschriftungen (TW1, TW2):** keine Versprechen mehr, die die Themenwelt nicht hält („Wörter“, „Bilder“); Anleitung nennt „Allgemein → Start“. Die Beschriftung im Protokoll passt zur gezogenen Sachaufgabe.
- **Neue Inhalte (TW6–TW8):** 6 Kurztexte und 2 anspruchsvolle Texte (L12) für die Berufsschulstufe, je 3 mittlere Texte (L7, Stufe 2) für GS und BSS, die Fortsetzungsgeschichte „Das Beet der Klasse 3“ (GS, 6 Teile) und 7 Schreibanlässe für die Grundstufe (jetzt mindestens 4 je Stufe W7–W11). Alle auf der Prüfseite „Neue Texte zum Durchsehen“.
- **Anzeigegröße je Gerät (Ausnahme vom Cut, Stefan 04.12., AG1):** im Menü ⋯ **A− / A+** (80–120 %) und unter Einstellungen → Allgemein → Dieses Gerät → „Anzeigegröße“. **Standard „100 %“ ist etwas kleiner als bisher** (90 % der alten Größe), auf allen Geräten einschließlich Tafel. Am iPad (auch als App vom Home-Bildschirm) ordnet sich die Seite neu an wie mit Cmd +/− am Mac. Gehört zum Gerät, nicht in Sicherung und QR-Umzug; Arbeitsblätter und Ausdrucke bleiben gleich.
- **Mathe und Deutsch getrennt (Ausnahme vom Cut, AG2):** Unterricht und Materialkiste zeigen ihre Werkzeuge in zwei Gruppen mit den Überschriften „Mathe“ und „Deutsch“ (ohne Farbe), in der Übersicht und in der Leiste links. „Wörter“ steht im Unterricht jetzt bei Deutsch. Alle sieben Mathe-Werkzeuge stehen in einer Reihe; lange Namen („Hunderter-tafel“) werden auf den Kacheln und in der Leiste getrennt.
- **Fehler behoben:** In der Schritt-Treppe oben (Üben, Testen, Materialkiste) stand ein Block höher als vorgesehen, wenn seine Beschriftung in drei Zeilen umbrach (iPad: „Was brauchst du?“). Jetzt stehen alle Blöcke auf einer Linie.
- **Fehler behoben:** Auf dem Startbildschirm stand links unter „Stufenweise“ eine leere graue Leiste und daneben ein grauer Punkt (leere Auswahlkästen); beide sind weg.
- **Fehler behoben:** Auf dem Handy waren die drei Fach-Kacheln „Basis“, „Mathe“, „Deutsch“ beim Üben links und rechts abgeschnitten; jetzt passen sie nebeneinander.
- **Fehler behoben (Stefan 04.12.):** Im Test stehen manchmal zwei Rechnungen in einer Aufgabe. Trug ein Kind nur eine ein und tippte dann auf „Weiß ich nicht“, ging die richtige Teilantwort verloren. Die Aufgabe zählt weiter als nicht gelöst (die Regeln des Tests bleiben gleich), aber im Lernstand steht jetzt z. B. „teilweise gelöst (1 von 2): 30 + 4 = 34 richtig“. Test: `test_fortschritt`.
- **Fehler behoben (Stefan 04.12.):** Beim Üben mit dem Zahlenstrahl (Plus/Minus) konnte man das Ergebnis direkt ablesen: Unter dem Landepunkt stand die Zahl, besonders mit der Lupe. Jetzt fehlen die Zahl am Landepunkt und die Zwischenstände, bis die Aufgabe gelöst ist. Test: `plusminus_ueben`.
- **Fehler behoben (Stefan 04.12., Arbeitsheft):** „Längen im Alltag“: Im Beispiel auf der Einstiegsseite ist das richtige Kästchen jetzt angekreuzt (vorher stand „Lösung: 2 m“ darunter; gilt für alle Ankreuz-Beispiele). Es gibt 24 statt 7 Dinge mit passendem Fragewort („Tür: Wie hoch?“, „Weg von Ulm nach Stuttgart: Wie weit?“), auch beim Üben. Seiten eines Kapitels wiederholen solche Aufgaben möglichst nicht mehr („Das kann ich schon“ war gleich wie die Übungsseite). „12 km“ bricht nicht mehr zwischen Zahl und Einheit um. „Uhr: volle Stunden“: Im Tagesablauf sind beide Uhren gleich groß (eine wurde bei langem Satz zusammengedrückt) und so groß wie beim Verbinden. Test: `keine_doppelten`.
- **Fehler behoben (beim Testen gefunden):** Arbeitsblatt Geld „Was ist teurer?“: Mit den neuen langen Namen der Themenwelten (z. B. „Die Kinokarte“ und „Der Kopfhörer“) lief eine Aufgabe in etwa 1 von 80 Blättern über den Rand. Die Regel aus beta.5, nach der die beiden Kästchen untereinander rutschen dürfen, wirkte nicht (eine spätere Regel hob sie auf); jetzt wirkt sie. Test: `grosse_aufgaben`.
- **Fehler behoben (Stefan 04.12.):** Sachaufgaben im Mathe-Test (Rechnen) begannen mit einem halben Satz („4 Schachteln. In jeder …“). Jetzt: „Es gibt 4 Schachteln mit Stiften. In jeder Schachtel sind 5 Stifte. Wie viele Stifte sind es zusammen?“, ebenso bei Eiern und Flaschen.
- **Tauschen im Mathe-Test wie beim Üben (Ausnahme vom Cut, Stefan 04.12.):** Bei „Hier liegt 43. Tausche so, dass es 13 Einer sind“ und beim Rechnen mit Material tippt man eine Zehnerstange oder 10 Einer an und tauscht mit dem Tausch-Knopf (mit Bild), wie beim Üben. Wer unter Einstellungen „Umtauschen: Mit Tausch-Knöpfen“ gewählt hat, bekommt zwei feste Knöpfe mit Bild. „+ Zehner“, „− Zehner“, „+ Einer“, „− Einer“ bleiben. Test: `mathe_material`.
- Tests: neu `tests/themenwelt.py`; neu `tests/anzeigegroesse.py`; ergänzt `test_fortschritt`, `plusminus_ueben`, `keine_doppelten`, `mathe_material` (Fehlerrunde 04.12.); `lineatur` und `vorschau_zoom` rechnen mit der Anzeigegröße; `tafel_rueckmeldung`, `grosse_aufgaben` (längste Namen aus allen Welten) und `texte_schreiben` angepasst.

## 1.0.0-beta.5 – 04.12.2026

Auf Stefans Anweisung vom 03.12.2026, 23:45 („mach es in main“) nachts gebaut und veröffentlicht. Fehlerbehebung und Anleitung, keine neue Funktion. Der vollständige Testlauf ist grün (76 Tests).

- **Arbeitsblatt Geld, „Was ist teurer?“:** Bei „Große Aufgaben“ aus lief die Aufgabe in etwa 3 % der Blätter ein paar Millimeter über den Rand der Aufgabenkarte – immer dann, wenn zufällig die beiden längsten Namen zusammenkamen („Der Rucksack“ und „Das Fahrrad“). Nachgewiesen mit 300 Zufallsblättern „Geld bis 1000“ (10 zu breit, auch nach dem Laden der Schrift, also kein Fehler im Test); betroffen war auch „bis 100“. Jetzt etwas weniger Abstand zwischen den beiden Kästchen (7 statt 12 mm) und weniger Innenrand (3,5 statt 5 mm); reicht der Platz trotzdem nicht, rutscht das zweite Kästchen unter das erste. Danach 400 + 400 Blätter ohne Überbreite. Der Test `grosse_aufgaben` prüft diesen Fall jetzt gezielt mit den längsten Namen (vorher fiel er nur zufällig auf, zuletzt im ersten vollen Lauf zu beta.4).
- **Anleitung:** Der Abschnitt „Beim ersten Start: Wofür ist dieses Gerät?“ in `docs/anleitung.md` hat jetzt drei Bilder: die Auswahl Tafel/Lehrergerät/Schülergerät, das Festlegen der PIN beim Schülergerät und „Einstellungen → Allgemein → Dieses Gerät → Rolle ändern“. Der Text ist etwas genauer (Abbrechen beim Ändern, Hinweis fürs Kollegium). Die übrigen Anleitungsbilder sind mit dem aktuellen Stand neu aufgenommen. Die Anleitung in der App (Menü ⋯ → Anleitung) hat unter „Für die Lehrkraft“ einen kurzen Eintrag „Dieses Gerät“.

## 1.0.0-beta.4 – 03.12.2026

Freigegeben von Stefan am 03.12.2026, 23:00 („Freigeben“). Drei Ausnahmen vom Cut: Startassistent mit Geräte-Rolle, Projektseite und der Entwurf „Unterstützen“.

Fehlerbehebung bei der Freigabe: Der Test „Sätze untersuchen“ prüfte die Lineatur mit einer veralteten Klasse und schlug deshalb fehl (Fehler im Test, nicht in der App). Der vollständige Testlauf ist grün (76 Tests).

- **Entwurf Seite „Unterstützen“** (`unterstuetzen.html`, erreichbar als `stufenweise.app/unterstuetzen`; Stefan 03.12.2026): Was Stufenweise kostet (KI-Abo, Domain, Hosting – ohne Beträge), wer die Kosten trägt (Stefan privat; künftige Deckung offen, etwa durch Sponsoring oder eine Kooperation mit einem Träger oder Verein), Wege zu helfen (GitHub Sponsors – Link folgt nach Prüfung; Stiftungen/Fördervereine/Schulträger; ohne Geld), Zusagen (keine Werbung, keine Datenweitergabe, kein Einfluss auf Inhalte, Sponsoren nur auf dieser Seite), Lizenzen. Verlinkt von der Projektseite (Fußzeile und „Mitmachen“), nicht aus der App.

- **Projektseite „Was ist Stufenweise?“** (Stefan 03.12.2026, Ausnahme vom Cut): eigene Seite unter `stufenweise.app/projekt/` (`projekt/index.html`, statisch, ohne Skript, nichts aus dem Internet). Stellt die App, die pädagogische Idee, Open Source/Datenschutz und Stefan vor und lädt drei Gruppen zum Mitmachen ein (Testen im Unterricht, pädagogisch mitgestalten, technisch mitentwickeln). Gestaltung aus der App: Farben, Stufenfibel, Logo, die Bilder der Startkacheln, eine Treppe als Inhaltsverzeichnis mit der Fahne „Mitmachen“, Bildschirmfotos aus `docs/bilder`. Einstieg: dezenter Link „Was ist Stufenweise?“ unten auf dem ersten Bildschirm neben „Impressum und Datenschutz“ (nicht auf Schüler- und Tafelgeräten); „← Zur App“ führt zurück. App und Offline-Baustein unverändert.

- **Startassistent „Wofür ist dieses Gerät?“** (Stefan 03.12.2026, Ausnahme vom Cut): Beim ersten Start fragt Stufenweise einmal je Gerät nach der Rolle – auch auf Geräten, die schon benutzt werden. **Tafel**: startet immer im Unterricht, kein Weg zum Üben, keine Namen, kein Drucken, nichts gespeichert. **Lehrergerät**: alles wie bisher. **Schülergerät**: Startseite nur mit Üben, Testen und Materialkiste; die PIN ist Pflicht (der Assistent legt sie fest, falls es noch keine gibt) und lässt sich nicht entfernen. Im Menü sehen Kinder nur „Vollbild“ und „Lehrkraft“; nach der PIN erscheinen Lernstand, Material drucken, Rückmeldung, Anleitung und Einstellungen für 20 Minuten (Stefan 21:39: „Überleg was der Schüler wirklich braucht“). Ändern unter Einstellungen → Allgemein → Dieses Gerät. Die Rolle gehört zum Gerät und geht nicht mit Sicherung oder QR-Umzug. Test `startassistent.py`; die übrigen Tests starten mit der Rolle „Lehrergerät“ (`common.launch`).

## 1.0.0-beta.3 – 01.12.2026

- **Lineatur Haus und zwei Linien:** Vorgegebene Wörter vor und zwischen den Schreiblinien stehen jetzt in der Lineatur und nutzen sie wie Handschrift (Stefan: „Großbuchstaben gehen bis oben, g p q in den Keller“): Schriftgröße so, dass die x-Höhe der Stufenfibel (0,50 em, gemessen) das Mittelband füllt – im Haus 10,6 mm, bei zwei Linien 10 mm –, Grundlinie auf der Grundlinie; Großbuchstaben und Oberlängen ragen nach oben, Unterlängen in den Keller. Die Platzrechnung nimmt dafür die größere Druckschrift (Haus 6,2 mm, zwei Linien 5,9 mm je Zeichen). Gilt für alle Blätter mit Satzanfängen (Texte schreiben, L11 u. a.); bei einer einzelnen Linie bleibt es wie bisher. Der Schreibplan (Stichworte) steht immer auf einer einfachen Linie; „Satzanfänge abwechseln“ Schritt 1 ohne doppelten Text.

## 1.0.0-beta.2 – 01.12.2026

- **Lineatur Haus und zwei Linien:** Vorgegebene Wörter vor und zwischen den Schreiblinien stehen jetzt in der Lineatur, auf der Grundlinie (vorher stand der Text daneben). Bei einer einzelnen Linie bleibt es wie bisher.
Fehlerbehebungen aus Stefans Durchsicht (01.12.2026):
- **Hören P2 „Silben verbinden“:** Der Auftrag sagt jetzt, was zu tun ist: „Deine Lehrkraft spricht ein Wort in Silben (zum Beispiel: Ba – na – ne). Welches Wort ist das? Kreise das Bild ein.“
- **Texte schreiben, Schritt 2:** Kein Satzanfang beginnt mehr mit einer Lücke (vorher „… spielen …“ – man musste die Geschichte schon kennen). Betroffen: Der Ball im Baum, Unfall in der Werkstatt, Anruf für den Vater.

## 1.0.0-beta.1 – 30.11.2026

Freigegeben von Stefan am 30.11.2026, 13:14 („Freigeben“). Erste Beta: Abschlussrunde (Backlog Y und Z) und die Rückmeldungen vom 29.11. abends. Bis Weihnachten 2026 Beta-Phase mit Cut: nur Fehlerbehebungen, Optimierungen und neue Inhalte in bestehenden Formaten (1.0.0-beta.2 …); 1.0.0 im Januar 2027.

- **Abschlussrunde für 1.0.0-beta.1** (Stefan 30.11.2026: „Überprüfung der App auf Konsistenz und Vollständigkeit … ein leeres Backlog“):
  - **Prüfskript über alle Blätter** (`tests/konsistenz.py`): jedes Auswahlfeld ändert etwas, jedes Blatt passt auf eine Seite (füllen, größte Zahl, groß, jeder Zahlenraum, jeder Schritt), keine doppelten Aufgaben, keine leeren Blöcke. Gefunden und behoben: „Aufgaben“ ohne Wirkung bei Kalender, Einkaufen, Rechne und male, L9, L12; „Materialbilder“ ohne Wirkung bei Zerlegen; „Lineatur“ ohne Wirkung bei Sachaufgaben Stufe 1; L9 mit zwei Texten und L9/Kalender mit „Großen Aufgaben“ passten nie.
  - **Auswahlfelder aufgeräumt:** „Aufgaben“ ist eine Obergrenze – passen weniger auf die Seite, nimmt das Blatt nur so viele und sagt es (L11 mit 10 Aufgaben lief vorher über 3 Seiten). Kein Feld „Aufgaben“ bei Blättern mit einem Text oder Plan je Seite, nur Zahlen bis zur Höchstzahl des Blatts. Neu: **Text** bzw. **Plan** wählen bei L7, L8, L9, L12, **Thema** und **Schritt** bei Texte schreiben.
  - **Texte schreiben W7–W11** (Backlog Y): Nachrichten und Notizen, Formulare/E-Mails/Briefe, Erzählen und Berichten, Steckbrief/Lebenslauf/Bewerbung, Texte überarbeiten – je Themenwelt 2–4 Schreibanlässe (zusammen 33). Blätter in drei Schritten (Lücken, Satzanfänge, frei mit Schreibplan und Checkliste), Schreibzeilen bis zum Ende des Kastens in der gewählten Lineatur. In der App Auswahl-Übungen ohne Test (Anrede, Gruß, fehlendes Wort, nächster Satz, Formularfeld, Fehler finden, Satzanfänge). Heft „für einen Bereich“ → Deutsch → **Texte schreiben**.
  - **Mehr Texte** (Backlog Z4): 8 kurze und 4 längere Texte für die Grundstufe, 5 kurze und 3 längere für die Hauptstufe, je 2 anspruchsvolle (L12) für Grund- und Hauptstufe. **Fortsetzungsgeschichten** je Themenwelt: neu „Zwei Meerschweinchen für die Klasse 2“ (Grundstufe) und „Der Pausenkiosk der Klasse 6“ (Hauptstufe), je 6 Teile; das Heft bietet nur Geschichten der eigenen Welt an.
  - **Rest von X** (Z5): Hören P2 auch mit Silbenbögen (Silben lesen, verbinden, Bild einkreisen); Zahlbegriff-Kapitel im Heft enden mit „Anwenden“ (Sachaufgaben); im Mathe-Test bei 20 Zweierschritte, bei 100 Zehnerschritte.
  - **Kleinigkeiten** (Z6): Im Protokoll von „Pläne und Tabellen“ stand bei Rechenfragen „(undefined)“. „Material drucken“ mit Kind stellt das Fach seiner Förderzone ein. Beim Löschen eines Kindes bleibt nichts Verwaistes zurück; der Stufenverlauf ist begrenzt. Kapitel mit einem Text je Seite haben im Heft statt der Einstiegsseite eine Übungsseite mehr.
  - **Versionsnummern mit Vorab-Versionen:** Der Update-Hinweis vergleicht nach SemVer (1.0.0-beta.1 < 1.0.0-beta.2 < 1.0.0); Releases mit Bindestrich werden auf GitHub als „Pre-release“ angelegt, der Release-Text nimmt nur die Abschnitte seit dem letzten Release (auch Vorab-Release).
  - Neue Tests: `konsistenz.py` (LANG), `texte_schreiben.py`, `versionen.py`.
- **Platz für Handschrift auf den Schreibblättern** (Stefan 30.11.2026 mittags: „Die Antworten aus den Lösungen passen nicht in die Zeilen … Schüler GENT schreiben tendenziell etwas größer“): Platzrechnung mit 5,5 mm je Buchstabe (Lineatur mit einer oder zwei Linien) bzw. 6,5 mm im Haus, dazu 1 cm Puffer – etwa doppelt so breit wie die Druckschrift (2,8 mm, gemessen). Jede Lücke ist so breit wie ihr Wort, jede Zeile im Schreibrahmen so lang wie die Antwort aus der Lösung (reicht sie nicht, kommen ganze Zeilen dazu), Formularfelder und Verbesserungen („Bis dann → Mit freundlichen Grüßen“) bekommen eine zweite Zeile, wenn nötig. Abschreiben und freies Schreiben: so viele Zeilen, wie der Mustertext in Handschrift braucht; Abschreiben in Schritt 1 nur, wenn es noch auf die Seite passt. Dafür sind die Mustertexte kürzer und einfacher (Stefans Wahl), z. B. Bewerbung 4 statt 7 Sätze. Schreibplan in zwei Spalten. Mit der Standard-Lineatur passt jedes Schreibblatt ohne Verkleinern auf eine Seite; mit Haus-Lineatur in Haupt- und Berufsschulstufe wird manches Blatt etwas verkleinert.
- **Vorschau vergrößern** (Stefan 29.11.2026): In der Vorschau (Arbeitsblatt, Blattsammlung, Heft, Bericht) geht Pinch-to-Zoom mit Trackpad und Touchscreen, am Computer auch Strg + Mausrad. Doppeltipp/Doppelklick: zurück. Satz und Druck ändern sich nicht. Test `vorschau_zoom.py`.
- **Schwierige Wörter verstehen (L10)** und **Sätze untersuchen (L11)** in einer Schriftgröße und linksbündig wie die Lesetexte: Satz, Wort und Antworten gleich groß, nur das gesuchte Wort fett; Wörter zur Auswahl in Rähmchen, Lücke als Linie.
- Vorschau: auch **rauszoomen** (bis 20 %, ganze Seite mittig), Doppeltipp zurück.
- Heft: „Das kann ich schon“ mit langem Text (Längere Texte verstehen) lief über den Rand → Selbsteinschätzung dann in einer Zeile; Antworten unter Fragen rücken enger zusammen, wenn sie umbrechen.
- Nie zweimal dieselbe Aufgabe auf einer Seite, auch wenn die Antworten anders gemischt sind (L10 hatte zweimal „Zahnbürste“).
- Uhr „Verbinde Uhr und Uhrzeit“ mit „Große Aufgaben“ passt wieder auf ein Blatt (kleinere Uhren).
- **Schreibplatz** (Stefan 29.11.2026 abends):
  - Wörter schreiben die Kinder jetzt auf die **gewählte Lineatur** statt in einen Kasten, mit mehr Platz (Sätze untersuchen: Mehrzahl, Vergangenheit).
  - **Sachaufgaben:** keine Kästen mehr im Kästchenfeld. Die Kinder schreiben die Rechnung selbst. Im Beispiel (Einstieg im Heft) steht die Rechnung **Ziffer für Ziffer in den Kästchen**, so wie die Kinder es lernen sollen. Die Antwort in Stufe 1 ist ein Lückensatz mit Linie. Gleiches gilt für das Kästchenfeld bei Ergänzen und Unterschiede bis 1000.
  - **Rechne und male:** Die Aufgaben passen in die Felder (Schrift passt sich an die Feldgröße an, Tür und Fenster größer).
- **Backlog X, Rest** (Stefan 29.11.2026 abends: „Bau X weiter“):
  - **X7 neue Aufgabenarten:** Geld (genau so viel Geld einkreisen, „Reicht das Geld?“, „Was ist teurer?“), Zerlegen bis 20 (Zahlenhaus, Schüttelbox), Über 10 („Mach erst die 10 voll“ in Schritten), Uhr (Uhr und Uhrzeit verbinden; Tagesablauf mit Satz).
  - **X6 Deutsch-Blöcke:** Anfangsbuchstaben lesen (Bilder mit gleichem Anfang einkreisen, Bild und Buchstabe verbinden), Anfangsbuchstaben schreiben (Bilder mit gleichem Anfang verbinden), Wörter abschreiben (erst nachspuren, dann abschreiben, dann auswendig mit Knick), Silben (Bilder nach Silbenzahl verbinden), Merkstellen (Merkstelle einkreisen, einsetzen, abschreiben). Fehler behoben: Die Lücke beim Einsetzen war unsichtbar.
  - **X5 Hefte:** Plus- und Minus-Kapitel folgen dem Rhythmus Einstieg → mit Bild → selbst zeichnen → im Kopf → **Entdecken** (Päckchen) → **Anwenden** (Sachaufgaben) → Das kann ich schon. Neues Blatt **Rechne und male** (Haus oder Boot, Farben auch als Wort). Heft-Assistent für ein Kind: **Tipp**, wenn für ein Rechenkapitel die Grundlage aus dem Zahlbegriff noch fehlt (R1 ← M 10 III/IV, R2 ← M 20 II/III, R3 ← Zehnerpartner und M 20 IV, R4/R5 ← Stellenwerte und M 100 II, R7 ← M 100 I).
  - Einzelblätter mit mehreren Arten wählen die Arten in zufälliger Reihenfolge, damit mit „Neue Aufgaben“ alle Arten drankommen.

## 0.45.0 – 29.11.2026

Freigegeben von Stefan am 29.11.2026, 15:37 („freigeben“). Enthält Backlog W (PDF auf iPad und iPhone) und den ersten großen Teil von Backlog X.

- Fehlerbehebung bei der Freigabe: Taschenrechner-Blätter hatten manchmal zwei gleiche Zeilen in einer Aufgabe (Test `doppelte_zeilen`).
- **Blätter abwechslungsreicher, in Stufen** (Backlog X, Stefan 29.11.2026 nachts, „Bau das alles in Entwicklung“):
  - **Blöcke:** Aufgaben gleicher Art stehen zusammen; der Auftrag („Rechne.“) steht einmal als Block-Überschrift statt in jeder Aufgabe. Beim Kürzen werden je Art ganze Reihen gewählt.
  - **Plus und Minus – Auswahl „Aufgaben“:** einzeln (wie bisher) · Zwerg und Riese · Tauschaufgaben · Umkehraufgaben · Nachbaraufgaben · Päckchen · Sachaufgaben. Nie gemischt; oben ein Erklärkasten mit Bild (im Heft nur auf der Einstiegsseite). **Stufe 1–3:** vorgegeben rechnen · zweite Aufgabe fertig schreiben · ganz selbst schreiben bzw. Päckchen fortsetzen (Zwerg/Riese Stufe 3: Riese steht da, Zwerg selbst finden). Materialbild der ersten Aufgabe oder „selbst zeichnen“ (leeres Feld).
  - **Sachaufgaben** im Ablauf Frage – Rechnung (Kästchenfeld) – Antwort (Zeile mit Lineatur), Stufe 1 mit Vorlage und Antwortsatz mit Lücke, Stufe 3 auch die Frage selbst. Neues Blatt „Sachaufgaben“ (dazu, weg, ergänzen, vergleichen, einkaufen, gemischt) und Heft-Bereich „Sachaufgaben“ (7 Kapitel). „Unterschiede bestimmen“ nutzt denselben Ablauf.
  - **Rechnen mit dem Taschenrechner** (neu): Tasten lesen und aufschreiben, Geld und Komma (3.5 = 3,50 €, Einkaufszettel), große Zahlen, „Stimmt das?“ prüfen; Erklärkasten mit Rechner. Heft-Bereich „Taschenrechner“ (4 Kapitel).
  - **Zählen in Schritten** (1, 2, 5, 10, 100, verschiedene) vorwärts und rückwärts, erster Block mit Zahlenstrahl-Ausschnitt und Sprüngen; Zahlenreihen brechen nie um. Zahlenstrahl ab 100 als Ausschnitt, Nachbarzehner/-hunderter. „Wie viele Plättchen?“ mit strukturierter Menge bis 20.
  - **Unterschiede bestimmen:** ohne Materialbilder, Strahl-Ausschnitt um beide Zahlen, wechselnde Sachsätze (Geld, cm, Alter, m).
  - **Deutsch für Fortgeschrittene** (Stefan 02:08: zwei Schüler haben alle Lesestufen): neue Lesestufen **L10 Schwierige Wörter** (Wörter aus Alltag, Ausbildung, Behörde im Satz; zusammengesetzte Wörter), **L11 Sätze untersuchen** (Satzzeichen, Verb, Nomen, Umstellprobe mit Verb an Platz 2, Vergangenheit, Mehrzahl), **L12 Anspruchsvolle Texte** (7 Sachtexte und Berichte: Bewerbung, Radweg, Wahl, Werkstatt, Schlaf, Handyvertrag, Mauerfall). Im Lesetest, beim Üben, als Blätter und Heft-Kapitel.
  - **Einmaleins – Auswahl „Aufgaben“:** gemischt (wie bisher) · Kernaufgaben (1·, 2·, 5·, 10·) · Nachbaraufgaben (von der Kernaufgabe aus) · Tauschaufgaben, mit Erklärkasten; Nachbar- und Tauschaufgaben auch zum Selbstschreiben (Stufe 2).
  - Heft: auch leichtes Verkleinern (0,95–0,99) gilt als zu eng (Layout B).
  - **Schriftlich rechnen in Stufen** (Stefan 29.11.: „Kann man schriftlich rechnen ins Arbeitsheft bekommen? Auch hier wäre eine schrittweise Anleitung hilfreich.“; Minus: Ergänzen mit Erweitern): Erklärkasten mit ausgerechnetem Beispiel und Schritten (Einer zuerst, Übertrag klein unten); Stufe 1 Stellentafel in Farben (H rot, Z blau, E grün), Stufe 2 ohne Farben, Stufe 3 Aufgabe nebeneinander – selbst untereinander schreiben; neue Art „nur untereinander schreiben“. Heft-Bereich **Schriftlich rechnen** mit 6 Kapiteln (untereinander schreiben, plus ohne/mit Übertrag, minus ohne/mit Übertrag, bis 10 000). Beispiel auf der Einstiegsseite ganz ausgerechnet mit Übertrag.
  - **Schriftlich rechnen, zweite Runde** (Stefan 29.11. 10:49): Übertragszeile in jeder Aufgabe mit kleinen Kästchen; auch verschieden lange Zahlen (zwei- und dreistellig); Reihenfolge im Heft „erst rechnen, dann schreiben“: plus ohne/mit Übertrag → **Untereinander schreiben und rechnen** (ein Drittel nur schreiben, sonst schreiben und rechnen) → minus ohne/mit → bis 10 000 → **Expertenaufgaben: Ziffern fehlen** (Ergebnis steht da, Stufe 4). 7 Kapitel.
  - **Rückmeldungen Stefan 29.11. morgens:** Im Heft kommen die Aufgabenarten eines Kapitels nacheinander (erst mehrere Seiten der einen Art, dann der anderen; Stufe je Art von leicht nach schwer). Einstiegsseite: „So geht es: Die erste Aufgabe ist ein Beispiel. Sie ist schon gelöst. Mach die anderen Aufgaben genauso.“ Im Beispiel stehen Rechenweg und Ergebnisse in den Kästen (statt nur „Lösung: …“). Zahlenstrahl-Ausschnitte über die ganze Breite. Eine einzelne Aufgabe mit langem Satz behält ihren Text (keine Frage als Block-Überschrift). Kein „mit Bild“/„Bild selbst zeichnen“, wo es kein Bild gibt (Ergänzen ab 1000, Unterschiede). Sachaufgaben mit glaubwürdigen Zahlen (kein „228 Jahre alt“).
- **PDF auf iPad und iPhone selbst bauen** (Backlog W, Stefan 28.11.2026, Entscheidungen per Auswahl, danach „Ja, so bauen“): Auf iPad/iPhone (Safari und App vom Home-Bildschirm) heißen die Druck-Knöpfe von Einzelblatt, Blattsammlung, Arbeitsheft und Lösungsheft **„Drucken (PDF)“** („Alle drucken (PDF)“, „Heft drucken (PDF)“, „Lösungsheft drucken (PDF)“). Die App macht jede Druckseite (`.page`, bei Broschüren der Bogen `.bk-side`) mit html2canvas zu einem Bild (200 dpi, JPEG) und setzt die Bilder mit einem eigenen kleinen PDF-Schreiber (`pdfWrite`) zu einem PDF im Seitenformat aus `@page` zusammen: A4 hoch, Bogen A4 quer (A5-Broschüre), Bogen A3 quer (A4-Broschüre); ohne Rand, Kopf- und Fußzeile. Fortschritt „PDF wird gebaut – Seite 12 von 48“ mit „Abbrechen“ (`#dlg-pdf`), danach „Teilen und drucken“ (`navigator.share({files:[pdf]})`, nur die Datei; braucht einen eigenen Tipp, weil iOS Teilen nur direkt nach einem Tipp erlaubt), sonst „PDF speichern“ (Download). **Am Computer** bleibt „Drucken“ über den Browser, daneben der Zusatzknopf **„Als PDF“** (lädt das PDF herunter). Der Hinweiskasten auf iPad/iPhone ist auf einen Satz gekürzt (PDF ohne Kopf- und Fußzeile, im Teilen-Menü „Drucken“, Skalierung 100 %). Berichte: siehe unten (seit 29.11. ebenfalls PDF).
  - **Druckansicht nachgestellt:** Das Dokument wird in einem unsichtbaren Rahmen in Seitenbreite geladen, `@media print` gilt dort, `@media screen` nicht; danach `document.fonts.ready` und die Seitenverkleinerung (`__fitPages`, bei Broschüren im Messmodus). Seiten werden einzeln gezeichnet (die anderen sind solange aus dem Dokument genommen) und die Bilder sofort freigegeben; höchstens 16 Mio. Pixel je Bild.
  - **Grenzen von html2canvas ausgeglichen** (in der Kopie, die gezeichnet wird, `pdfFixClone`): CSS-`zoom` (Broschüre, „Große Aufgaben“, verkleinerte Seiten, Treppe, Verbinden) → gleiche Größe mit `transform:scale` (`pdfUnzoom`); SVG → Bild mit den SVG-Daten, samt Mustern/Symbolen aus anderen SVG, Farben aus dem Stylesheet und der Schrift „Stufenfibel“ (sonst fehlten Einer-Würfel, Scheren auf der Bastelseite, Uhrzeiger); Verläufe mit mm-Angaben (Lineatur, Antwortlinien) → px; Listennummern als Text.
  - **Zu lange Seiten** (Hinweis „wird auf 2 Blätter gedruckt“) werden wie beim Drucker auf mehrere Blätter verteilt, Schnitt zwischen Aufgaben, sonst zwischen Zeilen (`pdfCuts`). **Fließtext mit Rand** (Lösungsheft in zwei Spalten) wird auf feste Seiten verteilt, Abschnitte nie geteilt (`pdfFlow`).
  - Bausteine: `vendor/html2canvas.min.js` (html2canvas 1.4.1, MIT, `vendor/LICENSE-html2canvas.txt`, `vendor/README.md`), wird erst beim ersten PDF geladen und vom Offline-Baustein (`sw.js`) vorab gespeichert. jsPDF wird nicht gebraucht (420 KB); der eigene PDF-Schreiber kann nur JPEG-Seiten, mehr braucht es nicht.
  - Größe/Zeit (Chrome am Computer): A4-Seite ca. 0,1–0,25 MB; Heft mit 48 Seiten 7,7 MB, ca. 30 Sekunden (nach dem zweiten Versuch); A5-Broschüre dazu 24 Bögen, 4,9 MB.
  - **Zweiter Versuch nach Stefans Test am iPad (28.11.2026 abends):** In den PDFs vom iPad fehlten viele Bilder (zufällig, auch kleine Symbole; bei „Bilder und Schilder“ alle), und Broschürenseiten waren unten abgeschnitten. Vermutete Ursachen: Safari gibt SVG-Bilder an html2canvas weiter, bevor sie gezeichnet sind; Safari liefert `getBoundingClientRect` bei `zoom` in anderen Einheiten als Chrome. Geändert: (1) Jedes SVG wird vor html2canvas selbst in ein PNG umgewandelt (`pdfRasterSvgs`: laden, `decode()`, zeichnen, warten, neu zeichnen, prüfen ob etwas zu sehen ist, bis zu 4 Versuche); das PDF-Fenster zählt mit („Bilder bisher: alle 214 drin“, am Ende „Alle … Bilder sind drin“ bzw. „Achtung: n von … Bildern fehlen“). (2) Broschüren: Die zwei Heftseiten eines Bogens werden einzeln in A4 ohne `zoom` gezeichnet und erst im Bild verkleinert nebeneinandergesetzt. (3) `zoom`-Umrechnung misst, wie der Browser Rechtecke liefert (`pdfZoomLocal`, `pdfRect`), und rechnet für Safari um – in Chrome mit nachgestelltem Safari-Verhalten geprüft: gleiches Ergebnis. Nebeneffekt: viel schneller (Heft mit 48 Seiten in Chrome 32 s statt 3 Min.).
  - **Nach dem zweiten Test am iPad (Stefan 28.11.2026, 22:51: „viel besser“, alle Bilder da, Größe im PDF gut):** zum Anschauen **300 dpi** gebaut (Seiten etwa doppelt so groß); Stefan 23:30: „200 dpi reichen“ → wieder **200 dpi**. Geblieben: je Dokument höchstens so viele dpi, wie in ein Bild passen (`dpi = min(PDF_DPI, …)`), SVG-Rasterbilder bis 3600 px. **Vorschau der Broschüre auf dem iPad** zeigte die Seiten in Originalgröße statt verkleinert („Zu lang für ein Blatt“, Text abgeschnitten) – auch schon in 0.44.1, also ein Safari-Problem mit CSS-`zoom`. Die Heftseiten im Bogen werden jetzt mit `transform:scale` verkleinert statt mit `zoom` (Vorschau und Druck; im Messmodus `transform:none`); in Chrome gleiches Bild und gleicher Druck wie vorher.
  - **Vorschau auf dem iPad (Stefan 29.11.2026, 00:00):** Die Broschüren-Vorschau war auch nach dem Umbau der Bogen-Seiten in Safari und in der App vom Home-Bildschirm zu groß, in Chrome auf demselben iPad und auf dem iPhone richtig. Vermutete Ursache: Safari auf dem iPad hebt bei stark verkleinerter Darstellung kleine Schrift auf eine Mindestgröße an; die Vorschau war mit `html{zoom:…}` ans Fenster angepasst (Broschüre ≈ 0,55). Jetzt passen alle Vorschauen (Blatt, Blattsammlung, Heft, Bericht) mit `transform:scale` an (`prevScale(z)`: `body` absolut, Breite 100/z %, damit die Bildlaufleiste zum verkleinerten Bild passt); Seiten werden in voller Größe gesetzt und gemessen. Faltlinie in der Bogen-Vorschau 2 px statt 1 px (sonst bei der Verkleinerung kaum zu sehen).
  - **Berichte als PDF** (Stefan 29.11.2026, 00:56: „der Lernstandsbericht kann auch ein PDF bekommen“): Lernstandsbericht (ILEB), Wochenübersicht, Elterninfo und Lernlandkarte – auf iPad/iPhone „Drucken (PDF)“, am Computer zusätzlich „Als PDF“ (`#rp-pdf`). Dokumente mit `@page`-Rand (12 mm) werden wie beim Drucker auf Blätter verteilt: Inhalt 186 mm breit, im Rand gezeichnet, Schnitt zwischen Abschnitten bzw. Zeilen (`pdfCuts` mit Rand `M`); das Lösungsheft (zwei Spalten) geht weiter über `pdfFlow`. Der Bericht teilt keine HTML-Datei mehr (`shareDoc` wird nicht mehr benutzt).
  - Tests: neu `pdf_ios.py` (Seitenzahl wie beim Drucken in Chrome, Format, Größe je A4-Fläche, Seite nicht leer – für Einzelblatt, Basis groß mit Bastelseite, Legeblatt quer, Blattsammlung, Heft A4, Broschüre A5 und A4 aus A3, Lösungsheft; Knöpfe am Computer und auf iPad/iPhone, Teilen nur mit der Datei, Abbrechen); `drucken_ios.py` angepasst. Anleitung: Abschnitt „Drucken auf iPad und iPhone“ neu.

## 0.44.3 – 28.11.2026

Fehlerbehebung (Rückmeldung Stefan 28.11.2026, 23:30, mit Bildschirmfoto).

- **Meldungen über Fenstern wurden abgeschnitten:** 0.44.2 setzte die Meldung ins oberste Fenster; Safari schnitt sie dort am unteren Fensterrand ab. Jetzt ist die Meldung ein Popover (`popover="manual"`, `showPopover`) und liegt selbst in der obersten Ebene, ganz sichtbar über jedem Fenster; geht danach ein Fenster auf, wird sie neu darübergelegt (`toastTop`). Browser ohne Popover zeigen sie wie früher. Test `meldung_fenster.py` prüft jetzt am Bildschirmfoto, dass die Meldung an allen Ecken sichtbar ist, auch eine lange.

## 0.44.2 – 28.11.2026

Fehlerbehebung (Rückmeldung Stefan 28.11.2026, 22:51, mit Bildschirmfotos).

- **Meldungen lagen hinter offenen Fenstern:** Die schwarz hinterlegten Meldungen (Toast) erschienen hinter „Einstellungen“, „Material drucken“ usw., weil diese Fenster in der obersten Ebene des Browsers liegen (`showModal`). Jetzt steht eine Meldung im obersten offenen Fenster; geht ein Fenster nach der Meldung auf, wandert sie hinein, beim Schließen wieder heraus (`modalStack`, `topModal`, Hülle um `showModal`). Test: neu `meldung_fenster.py`.

## 0.44.1 – 28.11.2026

Fehlerbehebung (Rückmeldung Stefan 28.11.2026 abends).

- **Teilen auf iPad/iPhone legte eine zusätzliche „Text.txt“ ab:** `shareDoc` gab dem Teilen-Menü neben der Datei auch einen Titel mit (`navigator.share({files, title})`); iOS speicherte den Titel beim „Als Datei sichern“ als eigene Textdatei. Jetzt wird nur die Datei übergeben (`navigator.share({files})`). Test: `drucken_ios.py` prüft, dass nur `files` übergeben wird.

## 0.44.0 – 28.11.2026

Freigegeben von Stefan am 28.11.2026 nach Prüfung der Testversion („Super. Du kannst erst mal alles freigeben.“): Drucken auf iPad und iPhone (Backlog V). Anleitung ergänzt (Abschnitt „Drucken auf iPad und iPhone“), Anleitungsbilder neu aufgenommen.

- **Drucken auf iPad und iPhone** (Backlog V, Stefan 28.11.2026, Entscheidungen per Auswahl, danach „Ja, so bauen“): Nur auf iPad/iPhone steht unter den Druck-Knöpfen (Einzelblatt, Blattsammlung, Heft, Bericht) ein Hinweiskasten (`printHint`, `.note.print-ios`): in Safari beim ersten Mal „Erlauben“, Kopf- und Fußzeile lassen sich nicht abschalten → im Druckdialog die Skalierung verkleinern, Legeblätter nicht, am saubersten am Computer. Keine automatische Verkleinerung (Stefans Wahl). In der **App vom Home-Bildschirm** heißen die Knöpfe „Teilen und drucken“ (`prLabel`) und geben das Dokument als HTML-Datei ans Teilen-Menü (`shareDoc`, `navigator.share`); geht Teilen nicht, Hinweis auf „Als Datei speichern“. Erkennung `iosDevice`/`iosApp` (für Tests `window.STUFENWEISE_IOS`). Der Satz „Auf dem iPad lässt sich die Fußzeile nicht abschalten …“ in den Notizen entfällt (steht jetzt im Kasten). Anleitung: Abschnitt „Drucken auf iPad und iPhone“. Test `drucken_ios.py`.
## 0.43.0 – 28.11.2026

Freigegeben von Stefan am 28.11.2026 nach Durchsicht der Testversion („Super gib alles frei“): Basis-Arbeitsblätter mit einer Aufgabenart je Blatt (Backlog T) und aufklappbare Seitenliste im Heft-Assistenten. Anleitung ergänzt (Basis-Blätter: Aufgabe, Bastelseite; Basis im Arbeitsheft), Anleitungsbilder neu aufgenommen.

- **Seitenliste im Heft-Assistenten ausblendbar** (Stefan 27.11.2026, 17:54: „Detailauswahl im Heftassistenten ausblendbar machen und standardmäßig ausgeblendet“; danach „Ja, so bauen“): Die Liste der Kapitel und Seiten mit „Austauschen“ steht jetzt in der aufklappbaren Zeile „Seiten im Heft (n) – zum Austauschen aufklappen“ (`details.hf-pages`), anfangs zu. Auf/zu gilt, solange der Dialog offen ist (`app.heftListOpen`, z. B. nach einem Austausch); beim nächsten Öffnen (`openSheets`, `openHeftZone`) ist sie wieder zu. Test: `heft_stringent.py`.
- **Basis-Arbeitsblätter: eine Aufgabenart je Blatt** (Backlog T, Stefan 27.11.2026, alle Entscheidungen per Auswahl, danach „Ja, so bauen“; Konzept im Claude-Doc „Konzept: Basis-Arbeitsblätter überarbeiten (Backlog T)“):
  - Neue Auswahl **„Aufgabe“** im Blatt-Dialog bei allen zehn Basis-Blättern, Arten von leicht nach schwer wie in der App (V1 einkreisen vor verbinden, V3 erst Farbe bei gleichen Dingen). Je Blatt gemerkt (`app.sheet.bart`, in `SHEET_KEEP`). Keine Mischung mehr: auf dem ganzen Blatt ein Auftragssatz. Die Art steht im Titel („Der Größe nach ordnen: Das größte“). „Ähnlichkeit“ erscheint nur bei Arten, die sie nutzen.
  - **Erste Aufgabe ganz vorgemacht** (alle Linien, alle Kreise; ersetzt „nur der erste Schritt“ vom 19.11.). Nichts zum Lesen ankreuzen (kein „ja/nein“, kein „☐ gleich viele“).
  - **V2** eine Bildreihe je Kasten, zwei Kästen nebeneinander, bis 12 Aufgaben; „Andere Farbe“ und „Andere Größe“ getrennt (vorher zufällig gemischt). **V4** Gabeln stehen zusammengeschoben (links, mittig oder rechts) statt schon unter den Tellern, je Blatt dasselbe Paar; „Reicht es?“ = verbinden und den Teller ohne Gabel einkreisen (es fehlt immer genau eine). **V5** drei Arten; „Gleich viele“ mit drei Kästen, die zwei gleichen (anders verteilt) einkreisen. **V6 „Ordnen“** zum Ausschneiden und Aufkleben auf eine Treppe (klein unten, groß oben); die Teile stehen auf einer **Bastelseite mit leerer Rückseite**: Blatt, Leerseite, Bastelseite, Leerseite (Stefans Wahl). Treppe und Teile in echter Größe, auch bei „Große Aufgaben“. Auf der Bastelseite (Stefan, 28.11.): jedes Teil mit eigener gestrichelter Schnittlinie und Scheren-Symbol, kleine Aufgabennummer auf jedem Teil, die Teile einer Aufgabe in einem Rahmen mit großer Nummer.
  - **O2, O3, V3 „Nach Art“**: gesuchte Form, Richtung bzw. Gruppe je Blatt fest (zufällig) und groß oben auf dem Blatt (`bb-ziel`, `B_FIX`).
  - **Heft-Assistent**: eine Art je Seite – Einstieg die leichteste, Übungsseiten der Reihe nach (bei wenigen Seiten die leichteren, innerhalb einer Art deutlich → ähnlich → fein), „Das kann ich schon“ die schwerste geübte Art, Wiederholung mit nur einem Basis-Kapitel. „Ordnen“ höchstens einmal als Übungsseite, die Bastelseite zählt im Umfang mit. In den Broschüren steht jede Bastelseite auf einer rechten Seite mit leerer Rückseite (Leerseiten setzt `heftNorm`; dadurch kann eine Broschüre einige Seiten länger werden). „Austauschen“ nimmt die Bastelseite mit; „Anderes Blatt wählen“ geht jetzt auch mit „Ordnen“.
  - Doppelte Aufgaben werden bei Basis-Blättern am Bild erkannt (vorher nur am Text, mit einer Art je Blatt wären Blätter halb leer geblieben).
  - Bei „Große Aufgaben“ bleiben Verbinde-Aufgaben kompakter, damit mindestens zwei aufs Blatt passen; die Linien im Beispiel blähen die Aufgabe beim Messen nicht mehr auf.
  - Tests: neu `basis_eine_art.py` (in `run_all.sh`); angepasst `basis_blaetter.py` (Beispiel ganz vorgemacht). `run_all.sh lang`: 67 × ok.

## 0.42.0 – 27.11.2026

Freigegeben von Stefan am 27.11.2026 nach Durchsicht der Testversion („Kannst du alles freigeben ist jetzt super“), auch der Broschüre-Fix auf dem iPad. Anleitungsbilder neu aufgenommen.

- **Broschüre lief auf Handy und altem iPad über** (Rückmeldung Stefan 27.11.2026, 12:39: „Zu lang für ein Blatt“ auf Einstiegs- und „Das kann ich schon“-Seiten, auf dem Smartboard passte es): Vermutete Ursache ist die automatische Schriftvergrößerung von Safari (iOS) bei sehr kleiner Darstellung – in der A5-Broschüre ist die Vorschau auf kleinen Bildschirmen stark verkleinert, Safari vergrößert dann die Schrift, die Seiten werden beim Messen zu lang. Alle Druckdokumente (Blätter, Hefte, Broschüre, Blattsammlung, Legeblätter) haben jetzt `html{-webkit-text-size-adjust:100%;text-size-adjust:100%}` in `SHEET_CSS` (die App selbst hatte das schon). In Chrome nicht nachstellbar (auch nicht mit Handy-Nachbildung und altem Zoom-Verhalten); Stefan hat die Testversion danach geprüft („ist jetzt super“). Test: `heft_stringent.py` prüft die Angabe.
- **Arbeitshefte stringenter** (Backlog U, Stefan 27.11.2026: „Deine Vorschläge 1–3 finde ich super.“; Details per Auswahl):
  - **Heft für einen Bereich** (U1): Im Arbeitsheft wählt man oben „Für ein Kind“ (wie bisher, Förderzone) oder „Für einen Bereich“ – ohne Kind und ohne Test. Dort: Fach, Bereich (z. B. Zahlen bis 20, Rechnen, Uhrzeit, Lesen, Schreiben, Vergleichen und Ordnen), Stufen von … bis … und Themenwelt (Grundstufe, Hauptstufe, Berufsschulstufe; bestimmt Bilder, Texte und die Lineatur „passend zur Stufe“). Jede Stufe wird ein Kapitel, alle Kapitel bekommen gleich viele Seiten (mit − und + änderbar). Die Namenszeile auf dem Deckblatt bleibt leer. Sonst wie beim Heft für ein Kind: Umfang 12/24/36/48, Einstieg, Üben, „Das kann ich schon“, Wiederholung, Geschichte, Große Aufgaben, Schwarz-Weiß, Broschüre, Lösungsheft. Hefte entstehen nur noch im Heft-Assistenten. Code: `heftWeg`, `heftKid`, `heftBereiche`, `heftBer`, `heftPlan` (Bereich: gewählte Stufen, gleich gewichtet), `app.sheetWorld` (Themenwelt beim Bauen), Heft-Daten `H.weg`, `H.bfach`, `H.ber`, `H.von`, `H.bis`, `H.welt`.
  - **Blattsammlung statt „Ins Arbeitsheft“** (U2): „Zur Blattsammlung“ sammelt beliebig viele lose Blätter genau wie in der Vorschau (mit Name, Datum, Rahmen und Lochrand), auch für verschiedene Kinder. „Alle drucken“ druckt sie zusammen, hinter jedem Blatt sein Lösungsblatt (Stefans Wahl). Kein Deckblatt, keine Kapitel, keine Broschüre, kein Mischen mit Heften; ↑ ↓ ✕ zum Ordnen. Gemerkt getrennt vom Heft (`stufenweise.sammlung`, `app.samml`, `sammlAdd`, `buildSamml`, `renderSamml`). Ältere Hefte werden beim ersten Öffnen aufgeteilt (Stefans Wahl): Ein Heft aus dem Assistenten bleibt Heft, früher angehängte Blätter wandern in die Blattsammlung; ein Heft ganz ohne Assistent wird ganz zur Blattsammlung (`heftSplitOld`).
  - **Übungsseite austauschen** (U3): In der Seitenliste hat jede Übungsseite „Austauschen“: „Neue Aufgaben“ würfelt die Seite mit demselben Bauplan neu (`it.spec`), „Anderes Blatt wählen“ führt zum Einzelblatt mit der Leiste „Seite n im Heft austauschen“; „An Seite n setzen“ übernimmt genau diese Aufgaben ohne Namenszeile, mit Lösungen fürs Lösungsheft. Kapitel und Seitenzahl bleiben; Legeblätter und Blätter mit mehreren Seiten gehen nicht. Seiten verschieben oder löschen (↑ ↓ ✕) gibt es im Heft nicht mehr, damit Seitenzahl, Inhalt und Broschüre immer stimmen.
  - Tests: neu `heft_stringent.py`; angepasst `arbeitsheft`, `blatt_auswahl`, `lernort_material`, `tausenderbuch_nachspuren`, `hundertertafel_blaetter`, `blatt_layout` (Blattsammlung bzw. Austausch statt „Ins Arbeitsheft“). Anleitung: neue Abschnitte „Blattsammlung“ und „Arbeitsheft“.

## 0.41.0 – 27.11.2026

Freigegeben von Stefan am 27.11.2026 nach Durchsicht der Testversion („Ich hab alles durchgesehen und will freigeben.“). Anleitungsbilder neu aufgenommen.

- **Rückmeldungen zu Arbeitsblättern und Heften** (Backlog S, Stefan 26.11.2026 abends; Entscheidungen von Stefan per Auswahl):
  - **Große Aufgaben passen in die Breite** (S1: „Schriftlich bis 1000“ lief rechts über): Mit großen Aufgaben höchstens 2 Spalten, Hundertertafel- und Basis-Blätter einspaltig. Materialblätter (z. B. leere Hundertertafel) bleiben normal groß, das Lineal bei „Länge messen“ bleibt in echter Größe (1 cm = 1 cm), Stundenpläne passen in die Breite. Das Aufgabenraster wächst nicht mehr über die Seite hinaus; dabei behoben: „Der Größe nach ordnen“ lief auch ohne große Aufgaben 5 mm über.
  - **Heftseite lief über** (S2, „Das kann ich schon: Längere Texte verstehen“, nicht nachstellbar): In Chrome passt jede solche Seite (je 15 Hefte in Grundstufe, HS und BSS, normal und groß geprüft). Seiten mit großen Aufgaben wurden im fertigen Heft bisher nie verkleinert; ein anderer Browser (iPad) mit etwas anderer Schrift ließ sie dann auf ein zweites Blatt laufen. Jetzt dürfen sie im Heft bis 90 % verkleinert werden; beim Bauen bleibt es streng wie bisher.
  - **Schwarz-Weiß: Material hellgrau** (S3, Stefans Wahl „Material hellgrau“): Hunderterplatten, Zehnerstangen und Einer sind hellgrau mit Umriss und Kästchenlinien, „wie in Farbe, nur ohne farbige Füllung“. Plättchen bleiben schwarz bzw. schraffiert.
  - **Schwarz-Weiß: Pfeil deutlich** (S4): Pfeile, Kreuze und Markierungen, die in Farbe rot sind, werden schwarz (vorher Punktmuster).
  - **Kästchen zum Rechnen ab 1000** (S5/S6, Stefans Wahl „Kästchen in jeder Aufgabe“): „Unterschiede bestimmen“ und „Ergänzen“ bis 1000 haben eine Aufgabe je Zeile, links ein Kästchenfeld (5-mm-Karos), rechts die Antwort. Sachaufgaben brechen nur zwischen den Sätzen um (vorher stand „640“ allein am Zeilenende).
  - **Zehnerfeld als eine Reihe mit 10** (S7, Stefans Wahl „Überall“): in Üben und Test, in der Rechenhilfe und auf der Tafel, im Blitzblick, auf Arbeitsblättern und auf dem Legeblatt (jetzt quer, Felder 25 mm für Wendeplättchen). Das Zwanzigerfeld bleibt 2 × 10.
  - **Lochrand** (S8): Einzelne Arbeitsblätter haben links 20 mm Rand (rechts 12 mm), auch Lösungs- und Hilfeseite. Hefte und Legeblätter bleiben, wie sie sind.
  - **Keine Aufgabe doppelt auf einer Seite** (S9, Rückmeldung 23:11: Heft-Einstieg „Ergänzen bis 10“ mit viermal „9 sind schon drin“): Findet sich nach 20 Versuchen keine neue Aufgabe, bleibt die doppelte weg. Gilt für Blätter, Heftseiten und Wiederholungen.
  - Tests: neu `keine_doppelten.py`, `blatt_rueckmeldungen.py`; `blatt_layout.py` prüft jetzt auch die Breite (alle Blätter, groß bis 1000) und den Lochrand. `run_all.sh` wertet auch den Rückgabewert eines Tests aus (z. B. Syntaxfehler); dabei kamen zwei Tests mit veralteten Erwartungen ans Licht (`hundertertafel_blaetter`, `arbeitsblaetter`, Seitenklassen seit 0.40.0), angepasst.

- **Werkzeug: Tests laufen gleichzeitig** (Backlog R, Wunsch Stefan 26.11.2026; betrifft nur `tests/`, keine App-Änderung): `sh tests/run_all.sh` startet bis zu 4 Tests gleichzeitig (`STUFENWEISE_JOBS`), mit gemeinsamem Server und eigenem Ausgabeordner je Test; `sh tests/run_all.sh nur NAME …` für einzelne Tests; `tests/README.md` mit „Gezielt testen“. Gemessen auf 2 Kernen: schnell 3:33 statt 10:30 min, lang 6:37 statt 18:57 min, gleiche Ergebnisse. `mehrere_fenster.py` wartet, bis das andere Fenster den Stand sieht (unter Last sonst unzuverlässig), `frei_stift.py` ohne festen Pfad.

- **Behoben: Heft-Assistent sprang nach oben** (Rückmeldung Stefan, 26.11.2026): „+“ und „−“ bei den Kapiteln (und jede andere Änderung im Dialog „Material drucken“) zeichneten den Dialog neu, die Liste sprang dabei ganz nach oben. Jetzt bleibt die Scrollposition erhalten (`sheetBodySet`); nur beim Öffnen beginnt der Dialog oben. Test `tests/heft_scroll.py` (iPad- und Handygröße).

- **Lineatur wählbar** (Backlog L, Wunsch Stefan 26.11.2026): Blätter mit Schreibzeilen (Wörter abschreiben, kurze und lange Wörter, Merkstellen, Sätze, Meine Wörter, Uhr in Worten, Kalender, Einkaufen) haben die Auswahl „Lineatur“: **Haus** mit drei Stockwerken (Dach, Erdgeschoss, Keller), **zwei Linien** (Mittel- und Grundlinie) oder **eine Linie**. Standard „passend zur Stufe“ nach Themenwelt des Kindes (Stefan): Grundstufe Haus, Hauptstufe und Berufsschulstufe eine Linie. Nach Stefans Durchsicht (26.11. abends, mit Beispielbildern): Das Haus ist ein eigener Kasten mit Rand und zwei Linien innen, ohne Grau, Erdgeschoss etwas höher als Dach und Keller, mit Abstand zur nächsten Zeile – so sieht man auch bei vielen Zeilen untereinander, wo es langgeht. Eine Linie und zwei Linien sind dünner und liegen tiefer (mehr Platz zum Schreiben über der Linie). Die Wahl wird gemerkt (`app.sheet.lin`, `SHEET_KEEP`). Im Heft-Assistenten gibt es eine eigene Auswahl (`H.lin`); sie gilt für alle Blätter im Heft und die Schreiblinien der Fortsetzungsgeschichte. Nicht für die Tafel. Code: `LIN`, `linFor`, `linSelect`, `sheetHasLines`, CSS `.ab-wline.lin-…`, `.hf-lines.lin-…`. Test `tests/lineatur.py`; alle Heftseiten passen auch mit dem Haus (Grundstufe).
- **Deckblatt: Zwanzigerfeld wie in der App gefüllt** (Rückmeldung Stefan, 26.11.2026: „eine ‚unmögliche‘ Füllung nach unseren Regeln“): Das Bild auf dem Deckblatt zeigte 8 Plättchen oben und 3 unten, nach Fünfern gefärbt. Jetzt wird zeilenweise gelegt wie in der App: oben 8 blaue und 2 orange, unten 1 orange (8 + 3). `zfSvg` legt Farbe 1, dann Farbe 2 in Lesereihenfolge.

## 0.40.0 – 26.11.2026

Freigegeben von Stefan am 26.11.2026 nach Durchsicht der Testversion („Perfekt, kannst du freigeben.“).

- **Testversion: neue Stände werden erkannt** (Rückmeldung Stefan, 26.11.2026): Bisher hatte jede Testversion dieselbe Nummer (z. B. 0.40.0), „Nach neuer Version suchen“ fand einen neueren Stand erst, wenn sich die Nebenversion änderte. `tests/testversion.sh` hängt jetzt den Zeitpunkt als vierte Stelle an (z. B. „0.41.0.2611262110“), in `version.json` und in der Anzeige. Die richtige App ist nicht betroffen.

- **Arbeitsblätter im Design der Arbeitshefte** (Backlog M; Stefan hat am 26.11.2026 aus drei Bild-Vorschlägen „Layout A: wie im Heft“ gewählt): Einzelne Arbeitsblätter haben oben eine schmale Kopfzeile mit Fach und Bereich (z. B. „Mathe · Rechnen“), darunter Titel, Name und Datum wie bisher. Die Aufgabenkästen reichen bis zur Fußzeile. Die Fußzeile steht auf fester Höhe, mit Bildungsplan und Lizenz links und dem Fach rechts; keine Seitenzahl, kein Farbrand. Lösungsblatt („Lösungen“) und Hundertertafel zum Nachschauen haben dieselbe Kopf- und Fußzeile, ihr Aufbau bleibt. Legeblätter bleiben, wie sie sind (Stefan). Umsetzung: `sheetFramed()` mit `heftFrame()` (neu: ohne Seitenzahl, Text rechts), `SHEET_FRAME_CSS`; „Blatt füllen“ misst ohne gestreckte Kästen (`sheetFit` mit `ab-measure`). Heftseiten werden weiter ohne Blatt-Rahmen gebaut (`sheetRaw`), auch bei „Ins Arbeitsheft“. Nebenbei: L8/L9-Blätter („Längere Texte“) laufen ohne große Aufgaben nicht mehr über.
- **Schwarz-Weiß für alle Blätter** (Backlog M, Stefan: „Ja, so“): Das Häkchen „Schwarz-Weiß-Drucker (Muster statt Farben)“ gibt es jetzt bei allen Arbeitsblättern und im Heft-Assistenten immer. Blaue Plättchen und Zehnerstangen werden schwarz, orange Plättchen schraffiert, grüne Einer bekommen ein Gitter, rote Hunderter Punkte; alle übrigen Farben (Bilder, Uhren, Geld, Markierungen) werden Grau gleicher Helligkeit (`swHtml`, `SW_MAP`, Muster `sw-or`/`sw-gr`/`sw-rot` in `B_BW_DEFS`). Basis-Blätter behalten ihre eigenen Muster.
- **Keine Linie mehr über der Fußzeile** (Rückmeldung Stefan, 26.11.2026: „unten die Linie überflüssig, so sieht es komisch aus“): Seit die Kästen bis zur Fußzeile reichen, lag die Linie direkt unter den Kästen. Gilt für Heftseiten und Arbeitsblätter.
- Tests: neu `tests/blatt_layout.py` (Aufbau, alle 64 Blätter passen auf ihre Seiten, Schwarz-Weiß ohne bunte Farben, Legeblätter unverändert, Heft mit genau einem Rahmen); angepasst `basis_blaetter.py`, `heft_zone_optionen.py` (Schwarz-Weiß jetzt überall).

## 0.39.0 – 26.11.2026

Freigegeben von Stefan am 26.11.2026 nach Durchsicht der Testversion („Ich hab in Testversion alles überprüft.“).

- **Hinweis im Safari-Tab** (Backlog P1, aus der Prüfung vom 22.11.2026; Stefan 26.11.2026): Im Safari-Tab löscht Safari die Daten einer Website, wenn sie 7 Tage lang nicht geöffnet wurde (gezählt werden Tage mit Safari-Nutzung), zum Beispiel in den Ferien. Für Apps vom Home-Bildschirm gilt das nicht. Läuft Stufenweise auf iPad oder iPhone im Safari-Tab (`safariTab()`: `navigator.standalone === false`, iPadOS auch als „Macintosh“ mit Touch), steht im Lernstand und unter Einstellungen → Daten sichern ein Hinweis mit dem Weg zum Home-Bildschirm und, wenn schon Kinder angelegt sind, dem Umzug (hier „Sicherung speichern“, in der App „Sicherung laden“). Auf dem Startbildschirm („Was machen wir?“) steht eine kurze Fassung, nur wenn Kinder angelegt sind; sie lässt sich für 30 Tage ausblenden (`settings.safariHide`). Nicht in der Home-Bildschirm-App, nicht in anderen Browsern, nicht beim Üben. Test `tests/safari_tab.py`.
- **Raten im Test begrenzt** (Backlog Q1, aus der Prüfung vom 22.11.2026; Stefan 26.11.2026): Sind die ersten beiden Aufgaben einer Stufe Auswahlaufgaben (ein Bild, Wort oder eine Uhrzeit antippen), gilt die Stufe erst bei 3 von 3 als erreicht. Nach 2 von 2 kommt eine dritte Aufgabe, 2 von 3 ist „teilweise“. Betrifft vor allem Lesen L1–L9, Hören P1–P4, Uhr und Größen. Simulation mit einem Kind, das nur rät: Im Lese-Test steht danach in etwa 20 % statt 69 % der Tests mindestens eine Stufe auf „erreicht“ (im Mittel 0,4 statt 2 Stufen), im Mathe-Test Teil 2 in etwa 20 % statt 49 %. Andere Stufen und der Basis-Test (Blöcke a und b) bleiben, wie sie sind. Anleitung ergänzt. Test `tests/raten.py`.
- **Große Aufgaben im Heft-Assistenten** (Backlog N, Wunsch Stefan 26.11.2026): Neues Häkchen „Große Aufgaben (mehr Platz zum Schreiben und Streichen)“, anfangs aus, im Heft gemerkt (`H.gross`). Damit bekommen Übungsseiten, „Das kann ich schon“ und die Wiederholung große Aufgaben, also weniger Aufgaben je Seite; die Seitenzahl bleibt, große Aufgaben werden nie verkleinert. Passt groß nicht einmal eine Aufgabe (z. B. lange Texte), wird nur diese Seite normal groß (Stefan). Das Heft übernimmt keine Einstellungen des letzten Einzelblatts mehr (große Aufgaben, Materialbilder, Zeichnen, Kleinbuchstaben, Rechenart …), sondern nimmt feste Grundeinstellungen (`SHEET_BASE`); die Einstellungen der Einzelblätter bleiben dabei erhalten. Tests `tests/heft_gross.py`, `tests/heft_seiten_gross.py` (alle Stufen mit großen Aufgaben).

## 0.38.1 – 26.11.2026

- **Voller Speicher wird gemeldet** (Backlog O1, aus der Prüfung vom 22.11.2026; Stefan 26.11.2026): Bisher fing `saveData()` einen Fehler beim Schreiben still ab. Die App arbeitete mit dem Stand im Arbeitsspeicher weiter, und nach einem Neustart fehlte alles Neue. Jetzt erscheint oben eine rote Leiste für die Lehrkraft: „Der Speicher ist voll. Neue Ergebnisse werden gerade nicht gespeichert. Bitte jetzt sichern.“ mit Knopf „Jetzt sichern“. Die Sicherung enthält den Stand aus dem Arbeitsspeicher, also auch das noch nicht Gespeicherte. Die Leiste verschwindet, sobald wieder gespeichert wird. Speichert der Browser aus einem anderen Grund nicht, steht dort „Der Browser speichert gerade nicht …“. Einstellungen und Blatt-Einstellungen melden einen Fehler einmal je Sitzung kurz. Anleitung: wie man Platz schafft (gemerktes Arbeitsheft leeren, Kinder löschen, alte Daten löschen). Test `tests/speicher_voll.py`.

## 0.38.0 – 26.11.2026

- **Heft-Assistent** (Backlog J, Schritt 1; Wunsch Stefan, 25.11.2026): Das „Heft zur Förderzone“ wird zum Heft-Assistenten. Wählbar sind Fach (Mathe, Deutsch, Basis oder gemischt), Umfang (12, 24, 36 oder 48 Seiten, 24 vorausgewählt; Deckblatt und Inhalt zählen mit, das gedruckte Heft hat genau so viele Seiten) und wie weit das Heft vorgreift (nur Förderzone, je eine Stufe weiter, bis das Heft voll ist – Standard). Jede Stufe ist ein Kapitel, zuerst die Förderzone mit den meisten Seiten, dann die nächsten noch nicht erreichten Stufen in Lernreihenfolge (`heftRow`). Jede Seite hat neue Aufgaben. Kapitel lassen sich abwählen, kürzer oder länger machen. Deckblatt mit Fach, Inhalt mit Kapiteln und Seitenzahl, unten „Seite n · Kapitel k“ (Seiten wie gedruckt gezählt). Bisher „Blätter je Stufe 1/2“ entfällt. Funktionen `heftPlan`, `heftMake`, `heftPages`, `heftAssistHtml`; Test `tests/heft_assistent.py`.
- **Kapitelaufbau** (Backlog J, Schritt 2): Jedes Kapitel hat eine Einstiegsseite (große Aufgaben, die erste als Beispiel mit Lösung), Übungsseiten und zum Schluss „Das kann ich schon“ (gemischte Aufgaben, Selbsteinschätzung in drei Stufen mit Worten und Zeichen ●/◐/○ zum Ankreuzen). Nach je zwei Kapiteln eine Wiederholung. Hilfen hinten je nach Inhalt: Hundertertafel, Anlauttabelle (neu als Druckseite), Einmaleins-Tafel (neu). Lösungsheft für die Lehrkraft (drucken oder speichern), mit denselben Seitenzahlen.
- **Mathe-Feinstufen** (Schritt 3): Die Übungsseiten eines Kapitels werden schwerer – mit Bild → Bild selbst zeichnen (bzw. Minus selbst wegstreichen) → im Kopf; dazu wählt `app.sheet.stufe` (0…1, nur im Heft) Aufgaben von leicht nach schwer. Basis V1–V3: Ähnlichkeit deutlich → ähnlich → fein.
- **Deutsch-Stoff** (Schritt 4; Texte von Stefan durchgesehen und freigegeben, 26.11.2026: „Die Texte sind gut“): 42 neue Kurztexte (zusammen 79), 39 mittlere Texte (auf den schwereren Seiten von „Texte lesen und verstehen“), 14 neue längere Texte (zusammen 40), drei Fortsetzungsgeschichten mit je 6 Teilen (Praktikum im Supermarkt, Klassenausflug, Trainingswohnung) – im Deutsch-Heft je Teil eine Seite Text und eine Seite Aufgaben, wenn die Förderzone ab L6 bzw. W5 liegt. Neue Papier-Formate: Lesen und malen (L4, L6), Wörter im Text unterstreichen und Sätze ordnen (L7), Lückenwort (W3), Silben zusammensetzen (W4), Satz zum Bild und Satz abschreiben (W6), Anlaut ankreuzen (P4).
- **Broschürendruck** (Schritt 5): „Drucken als“ A4 einseitig, A5-Heft aus A4-Bögen oder A4-Heft aus A3-Bögen; Seiten in Falt-Reihenfolge, leere Seiten bis zur durch 4 teilbaren Zahl, Hinweis zum beidseitigen Druck.
- Behoben: Merkstellen-Blatt (W5) zeigte bei Puppe, Löffel u. ä. keine Lücke (pp, ff, rr fehlten).
- **Heftseiten laufen nicht mehr über** (Rückmeldung Stefan, 26.11.2026: Testheft 54 statt 48 Seiten, in der Broschüre war eine Seite abgeschnitten): Die Einstiegsseite „Kalender und Termine“ war mit großen Aufgaben länger als ein Blatt. Ursache auch: Mit Feinstufe kamen bei Blättern mit höchstens 2 Aufgaben mehr Aufgaben als gewählt. Jetzt: erst weniger Aufgaben, dann normale statt großer Aufgaben, bei der Wiederholung notfalls nur das neuere Kapitel, zuletzt Verkleinern bis 60 % (`fitlow`). Neuer Test `tests/heft_seiten_passen.py` baut alle Seitenarten für alle 77 Stufen mit Blatt.
- **Seiten gleichmäßig gefüllt** (Stefan, 26.11.): Einstieg, „Das kann ich schon“ und Wiederholung werden einmal mit vielen Aufgaben gebaut und dann auf ganze Reihen gekürzt, bis die Seite gerade voll ist (keine einzelne Aufgabe mehr allein in der letzten Reihe). Große Aufgaben beim Einstieg nur, wenn die Seite damit mindestens zu drei Vierteln voll wird. Geschichte: Textseite mit Feld „Male ein Bild zu diesem Teil“, Aufgabenseite mit Schreiblinien bis unten. Seitenzahl im Heft fest unten in der Mitte (vorher je nach Inhalt unterschiedlich hoch), Kapitel weiter in der Fußzeile.
- **Einheitliches Seitenlayout im Heft** (Stefan hat aus drei Vorschlägen „Layout B: Aufgaben strecken“ gewählt, 26.11.2026): Jede Heftseite hat oben eine schmale Kopfzeile („Kapitel 2 · Üben“, „Einstieg“, „Das kann ich schon“, „Wiederholung“, „Geschichte · Teil 1“, „Zum Nachschauen“) und unten eine Fußzeile auf immer gleicher Höhe (Bildungsplan und Lizenz links, Seitenzahl im Kreis in der Mitte, Kapitel rechts). Die Aufgabenkästen wachsen bis zur Fußzeile, statt unten Platz frei zu lassen. Heftseiten werden nicht mehr verkleinert („Das kann ich schon“ und Wiederholung waren auf etwa 85 %); lieber eine Reihe weniger. Gemessen wird beim Zusammenstellen mit Kopf- und Fußzeile (`heftFrame`, `HEFT_RESERVE`). Ältere, im Browser gemerkte Hefte bekommen den neuen Rahmen beim Drucken.
- **Neues Deckblatt** (Stefan hat Entwurf „C4“ gewählt, 26.11.2026): Farbrand links je Fach (Mathe blau, Deutsch rot, Basis grün; gemischtes Heft halb blau, halb rot). Den Titel bildet die App aus den Kapiteln, z. B. „Rechnen bis 20“, „Lesen und Schreiben“ oder „Rechnen, Lesen und Schreiben“. Darunter stehen klein die Kapitel (`heftTitleAuto`); ein selbst eingetragener Titel bleibt. In der Mitte ein Fachbild (Zwanzigerfeld bzw. ab Zahlenraum 100 Hunderter, Zehner und Einer; Buchstabenkarten; Formen), darunter der Inhalt mit Kapitelnummern. Unten steht „Dieses Heft gehört ____“. Bei mehr als 8 Einträgen hat der Inhalt wie bisher eine eigene Seite (ohne Farbrand, Stefan).
- **Rückseite als Nachguckseite** (Wunsch Stefan): Die letzte Seite ist immer eine Nachguckseite passend zum ersten Kapitel: Zwanzigerfeld mit Zahlenstrahl und Zehnerfreunden (bis 20), Hundertertafel (bis 100), Stellenwerttafel mit Zahlenstrahlen (ab 1000), Einmaleins-Tafel, Anlauttabelle (Anfangsunterricht), Merkwörter (ab „Sätze verstehen“ bzw. W5/W6) oder Formen und Farben (Basis). Ist eine Hilfe angekreuzt, wird sie zur Rückseite. Der Farbrand steht rechts, so läuft er in der Broschüre vom Deckblatt über den Falz weiter: Das Heft lässt sich ins Regal stellen, und die Farbe zeigt das Fach. Leere Seiten in der Broschüre kommen vor die Rückseite.
- **Anlauttabelle:** 7 Spalten mit „Pf“ (Pfanne) dazu, damit die letzte Reihe voll ist (Stefan: unterste Zeile war nicht voll).
- Behoben: Ragte eine Aufgabe ein paar Pixel über die Seite (z. B. „Anfangsbuchstaben schreiben“), verkleinerte Chrome das ganze Heft-PDF minimal. Seiten schneiden jetzt seitlich ab (`overflow-x:clip`).
- **Weniger große Lücken:** Beim Füllen eines Blatts durften bisher keine zwei Aufgaben dasselbe Ergebnis haben. Bei „Plus/Minus bis 20 mit Zehnerübergang“ gibt es nur wenige Ergebnisse, die Seite hatte dann oft nur 4–8 Aufgaben. Jetzt kommen, wenn die Ergebnisse ausgehen, weitere verschiedene Aufgaben mit gleichem Ergebnis dazu (z. B. 7 + 5 und 8 + 4). Gilt auch für „Blatt füllen“ bei einzelnen Arbeitsblättern.
- **Stundenplan neu** (Stefan, 26.11.): gemischter Plan statt „1. Stunde immer Deutsch, 2. Stunde immer Mathe“; Klassen und Fächer passend zur Stufe nach Bildungsplan 2022 GENT (Grundstufe: Deutsch, Mathe, Sachunterricht, Musik, Kunst, Sport, Religion; Hauptstufe zusätzlich AES, Technik, WBO, BNT, Geschichte; Klassen 6–9), Sport und AES/Technik/Kunst als Doppelstunden, Fragen zählen richtig.
- **Weitere Unstimmigkeiten behoben:** „Stimmt das?“-Sätze, die als falsch galten, aber stimmen („Mit dem Messer kann man Papier schneiden“, „Mit dem Handy kann man Fotos machen“, „Die Mütze ist nass“, „Die Pizza ist eckig“, „Die Kerze ist hell“); Kerze, Tasse, Glas „stehen unter dem Tisch“; Sachaufgaben mit unrealistischen Preisen (Helm und Schloss bis 390 €, Strom und Internet bis 390 €); drei neue Texte mit Klassen 7–9 nur noch für Haupt-/Berufsschulstufe. Test `tests/plaene_sinnvoll.py`.
- **Menü „Material drucken“** statt „Arbeitsblätter“ (Wunsch Stefan, 26.11.2026), ebenso die Überschrift des Fensters.
- **Fußzeile ohne Namen** (Backlog K, Wunsch Stefan): Arbeitsblätter, Legeblätter, Hilfeseiten, Heft und Lösungsheft tragen unten „Stufenweise · stufenweise.app · CC BY-SA 4.0“ statt „© Stefan Hackl“. Stefan bleibt im Impressum, in der Lizenz und auf GitHub als Urheber genannt.
- Anleitungsbilder neu aufgenommen (neue Fußzeile, Menü „Material drucken“, Zifferntastatur mit 1 2 3 oben). Testhilfe `tests/simlib.py` setzt Ziffern per JS (Felder sind seit 0.35.1 bei offener Zifferntastatur schreibgeschützt).

## 0.37.0 – 25.11.2026

- **Mehr Sätze zum Legen:** 105 statt 37 (kurz 40, mittel 40, lang 25), Alltag aus Schule, Küche, Werkstatt, Einkaufen, Weg und Freizeit; erlaubte Umstellungen im Satz geprüft (`SATZ_ALT`). An der Tafel kommt jeder Satz einer Länge einmal dran, bevor sich einer wiederholt (`tsGen` mit Warteschlange). Schüttelsätze: in der zweiten Hälfte einer Runde auch lange Sätze (Wunsch Stefan, 25.11.2026).
- **Testversion mit eigenem Symbol und Namen** auf dem Home-Bildschirm: rotes Band „TEST“, Name „SW Test“ (`tests/test_icons.py`, von `tests/testversion.sh` aufgerufen; die richtige App bleibt unverändert).

## 0.36.1 – 25.11.2026

- **Sätze legen: Großbuchstabe vorne, Punkt hinten bleiben fest** (Stefan: „als Anfangs- und End-Symbol … und auch nur so gelten“). Richtig sind nur Umstellungen im Satz, z. B. „Mia stellt die Teller und die Tassen in den Schrank.“ oder „Morgen fahren wir früh mit dem Zug in die Stadt.“. Fassungen mit anderem Satzanfang (aus 0.36.0) gelten nicht mehr; verglichen werden die Karten wieder genau so, wie sie sind.

## 0.36.0 – 25.11.2026

- **Frei legen an der Tafel: gelegte Zahl einblenden.** Im Unterricht gibt es jetzt immer den Knopf „Zahl zeigen“ (bisher nur mit der Einstellung „Ergebnisse und Mengen anzeigen erlauben“). Die Zahl erscheint groß und farbig nach Stellen, dazu H/Z/E; beim Geld die Summe. „Verdecken“ blendet sie wieder aus (Wunsch Stefan, 25.11.2026).
- **Sätze legen mit Ziehen** (Satz-Baukasten an der Tafel, Schüttelsätze, Sätze im Lesen und im Test): Wortkarten lassen sich an eine Stelle im Satz ziehen und im Satz verschieben; ein gelegtes Wort antippen oder nach unten ziehen legt es zurück. Ein orangefarbener Strich zeigt beim Ziehen, wo das Wort landet. Antippen der Reihe nach geht wie bisher (Wunsch Stefan, 25.11.2026). Test `tests/satz_ziehen.py`.
- **Stift beim Frei legen an der Tafel:** Knopf „Stift“ schaltet zwischen Legen und Schreiben um; vier Farben, Radierer, „Strich zurück“, „Schrift weg“ (als Symbole). Die Schrift gehört zur Legefläche (Würfel und Geld), bleibt beim Legen stehen und passt sich der Größe an; „Alles weg“ löscht auch die Schrift. Nur im Unterricht (Wunsch Stefan, 25.11.2026). Test `tests/frei_stift.py`.
- **Sätze legen: weitere richtige Wortstellungen.** Alle Sätze des Satz-Baukastens und der Schüttelsätze geprüft; sinnvolle Umstellungen gelten jetzt als richtig, z. B. „Morgen fahren wir früh mit dem Zug in die Stadt.“, „Ich nehme eine Jacke mit, wenn es regnet.“, „Hunger hat Lea.“, „Gelb ist die Banane.“ (`SATZ_ALT`, `sentMatch`). Verglichen wird ohne Groß-/Kleinschreibung und Satzzeichen (die Karten behalten sie als Hilfe); stimmt der Satz, zeigt die Zeile ihn richtig geschrieben. Auch „Tomate und Gurke.“ am Satzende zählt jetzt.


## 0.35.2 – 25.11.2026

- **Zifferntastatur wie am Telefon:** 1 2 3 oben, 7 8 9 unten, darunter ⌫ 0 ✓ (bisher wie am Taschenrechner mit 7 8 9 oben). So kennen es die Kinder von Handy, Tablet und Smartboard (Rückmeldung Stefan). Der Taschenrechner in der Materialkiste bleibt wie ein echter Taschenrechner.

## 0.35.1 – 25.11.2026

Behoben (Rückmeldung aus dem Einsatz an der Tafel):
- **Satz legen:** Vertauschte Teile bei „und“/„oder“ gelten jetzt als richtig, z. B. „Mia stellt die Teller und die Tassen in den Schrank.“ statt „… die Tassen und die Teller …“ (Satz-Baukasten an der Tafel und Schüttelsätze). Bei Aufzählungen ist jede Reihenfolge richtig, solange die Satzzeichen stimmen. Falsche Tausche wie „Ich koche und Tom spült.“ → „Ich Tom und koche spült.“ bleiben falsch (`sentVariants`, `sentOk`).
- **Smartboard: keine Systemtastatur mehr** neben der eigenen Zifferntastatur. Manche Geräte zeigen ihre Tastatur trotz `inputmode="none"`; solange die Zifferntastatur offen ist, sind Ziffernfelder jetzt schreibgeschützt (eine echte Tastatur geht trotzdem). Eingerollt („▾“) kann man wieder mit der Systemtastatur tippen.
- Test `tests/tafel_rueckmeldung.py`.

## 0.35.0 – 25.11.2026

- Schrift Stufenfibel: großes I als einfacher Strich (ohne Querstriche oben und unten), Ziffer 1 ohne Querstrich unten (Stefan, 25.11.2026). `fonts/schlichte_formen.py`, Í/Î/Ï/Ì mit angepasst.

## 0.34.1 – 25.11.2026

- Testversion zieht nach test.stufenweise.app um: Sie erkennt sich jetzt auch an der Adresse (beginnt mit `test.`) und hält ihre Daten weiter getrennt (Vorsatz `test:`). `tests/testversion.sh` schreibt dafür die Datei `CNAME` mit `test.stufenweise.app`.

## 0.34.0 – 24.11.2026

Neu (Backlog I „Optimierung Deutsch“, Stefans Antworten im Dokument vom 24.11.2026):
- **Bilder beim Schreiben:** nur eindeutige Bilder (Üben, Test, Anfangsbuchstaben, Arbeitsblätter W2–W5); Tulpe, Rose und Kanne weggelassen. **Kenne ich nicht** beim Üben: Wort mit Bild zeigen, abdecken, aus dem Gedächtnis schreiben (zählt „mit Hilfe“); im Schreib-Test ein anderes Bild (höchstens zweimal je Stufe). Lernstand: „Bilder, die nicht erkannt wurden (Wortschatz)“. **Bilder vorher ansehen** (Knopf für die Lehrkraft): die Bilder der nächsten Runde mit Wort. **Bilder abwählen** für die Klasse (Einstellungen → Deutsch).
- **Anhören (Sprachausgabe, zum Ausprobieren):** Lautsprecher-Knopf liest nur das Wort vor (Schreiben, Schreib-Test, Hören, Bildwörterbuch). Nur Stimmen auf dem Gerät, nichts übers Internet. Einstellungen → Deutsch: Standard für alle Kinder, je Kind abweichend, Stimme, Tempo, Probe.
- **W4 Silben:** Kästchen unter Silbenbögen; beim Üben zusätzlich Silbenkarten legen.
- **Hören P1–P4** mit Übungen (Silben zählen, Silben verbinden, Reime, Anlaute) und im Lese-Test, wenn L4 noch nicht erreicht ist; Arbeitsblätter „Hören“.
- **Materialkiste Deutsch:** Anlauttabelle, Bildwörterbuch, Wörter. Die Nutzung steht im ILEB-Vorschlag Lesen/Schreiben.
- **Unterricht Deutsch:** Anlauttabelle, Blitzlesen, Satz-Baukasten.
- **W6 Sätze schreiben** (nur Üben): nur echte Sätze – eigener Satz zum Bild und „Satz merken und aufschreiben“ (Großschreibung und Punkt werden geprüft). Der W6-Test bleibt wie bisher.
- **Schüttelsätze** (neuer Punkt unter Lesen, nur Üben, kein Test): Wortkarten zu einem Satz ordnen, mit und ohne Bild.
- **Einkaufszettel** (neuer Punkt unter Schreiben, nur Üben, kein Test): die Wörter einer Liste kommen nacheinander.
- **Legeblatt „Bildkarten mit Wort“** (Wortschatz, Memory; für ein Kind zuerst seine unbekannten Bilder).
- **Mathe, Hundertertafel „Finden“:** auch teilweise verdeckt (erste Zeile und Zehnerzahlen) und verdeckt; wechselt von selbst (8 richtig → weiter, 3 Fehler → zurück), Lehrkraft wählt oben. Nicht im Test.
- **Mathe-Test „mit Material“** (Stefan 24.11.): Klappt eine Rechenstufe (R1–R7) ohne Material nicht sicher, kommen zwei bis drei Aufgaben derselben Art mit Material: Punktefeld (bis 20), Zehnerstangen und Einer zum Legen mit Tauschen (bis 100), Hunderterplatten (bis 1000), Punktebild (Einmaleins). Gelingt es damit, steht im Lernstand „teilweise – mit Material“ (½ᴹ, im ILEB „Mit Material gelingt: …“). Die Suche im Test springt wie bisher.
- **Mathe-Test, Geld legen:** Scheine und Münzen lassen sich auch ziehen (auf den Tisch und wieder weg).
- **Üben im Kopf:** Plus und Minus haben als letzte Darstellung „Im Kopf“ (nur die Rechnung); Einmaleins wechselt nach 8 auf Anhieb richtigen von „mit Punktebild“ zu „im Kopf“ (3 Fehler → zurück, „Bild zeigen“ hilft).
- **Mengen legen und abzählen** (Zahlen im Konzentrationsmodus): oben „Aufgabe … von 10“ wie bei den anderen Übungen.
- Test `tests/mathe_material.py`; `tests/plusminus_ueben.py` kennt die Stufe „Im Kopf“.
- Test `tests/deutsch_optimierung.py`; `tests/materialkiste.py` zählt jetzt 10 Werkzeuge.

Nach Stefans Rückmeldung zur Testversion (24.11.2026):
- **Satz-Baukasten:** „Neuer Satz“ erzeugt Sätze aus dem Alltag (kurz, mittel, lang); der Satz steht nicht mehr oben sichtbar. „Eigener Satz“ öffnet ein kleines Feld, das Getipptes als Punkte zeigt.
- **Anlauttabelle:** Bilder für alle Buchstaben (neu: Computer, Qualle, Vogel, Xylofon, Yoga, Ähre, Öl, Überraschungsei (ohne Marke gezeichnet), Eule bei Eu). Selbstlaute mit langem (Strich) und kurzem (Punkt) Laut: Ameise/Apfel, Esel/Ente, Igel/Insel, Ofen/Ordner, Uhr/Unterhose; beim Buchstaben getrennt nach „lang gesprochen“ und „kurz gesprochen“. „Anlaute hören“ (P4) nutzt deshalb nur Mitlaute.
- **Bilder neu gezeichnet:** Ente (Stockente statt Badeente), Esel und Kamel ohne Linien an den Übergängen von Kopf, Hals und Körper.

## 0.33.0 – 24.11.2026

Neu (Backlog H, Usability-Review vom 24.11.2026, Stefans Antworten im Dokument):
- **Konzentrationsmodus** für alle Kinder, Standard an (Einstellungen → Kinder): Beim Üben sind Leiste, Einstellleiste, Name und Menü ausgeblendet. Oben stehen „Aufgabe 3 von 10“ mit Punkten, „Weiter“ (erst nach der Lösung oder nach zwei Fehlversuchen) und „Pause“ (zurück zur Startseite). Das Zahnrad zeigt mit der PIN alles bis zur Pause. Auch auf der Startseite keine Leiste. Nicht im Unterricht, im Test und in der Materialkiste.
- **Zahlen mit Material im Konzentrationsmodus = Zählaufgabe:** Die Zahl und die Ziffern erscheinen erst, wenn das Kind richtig gezählt hat (vorher stand bei „Wie viele sind es? Zähle nach.“ die Zahl schon da). Im Lernstand als „Zahlen: Mengen abzählen“.
- **Geld im Konzentrationsmodus:** Auswahl „Betrag legen“ oder „Wechselgeld“ als große Kacheln.

Geändert:
- **Wechselgeld:** oben nur „Lege das Wechselgeld.“, das Feld heißt „Wechselgeld“; die Rechnung (10 € − 7 € = 3 €) erscheint erst nach dem Lösen. Der Tipp (auch bei „Betrag legen“) kommt erst nach einem Fehlversuch.
- **Rundenende:** „Runde vorbei“ statt „Geschafft!“, wenn nichts gelöst oder mindestens die Hälfte übersprungen wurde.
- Startseite: kürzerer Satz („Was möchtest du üben?“); auf dem iPad bleibt nach dem Antippen keine Kachel hell hinterlegt.
- Uhr: „Volle Stunden“ und „Halbe Stunden“ ausgeschrieben; der Pfeil oben heißt „Neue Aufgabe“.
- Umschalter Mathe/Deutsch 44 px hoch; Materialkiste: „Kiste zu“ statt „Fertig“, Taschenrechner ohne Material in der Mitte.
- Lernstand: Sprungmarken je Fach oben; Arbeitsblätter: Druckhilfe aufklappbar („Probleme beim Drucken?“).
- Anleitung: Abschnitt „Konzentrationsmodus“, Bilder neu.

## 0.32.0 – 23.11.2026

Geändert:
- **Hundertertafel-Arbeitsblätter** (Backlog G, Stefan): Die Blätter H1–H6 nennen die Hundertertafel im Titel (zum Beispiel „Nachbarn und Lücken in der Hundertertafel“), und über den Aufgaben steht ein kleines Tafel-Bild mit „Hundertertafel“. Neues Häkchen „Ausgefüllte Hundertertafel als Extraseite zum Nachschauen“ (aus, wird gemerkt): eine Seite mit der Tafel 1 bis 100 nach dem Blatt; kommt auch ins Arbeitsheft.
- **Heft zur Förderzone mit Optionen** (Backlog G, Stefan): Häkchen „Schwarz-Weiß-Drucker“ (nur wenn Basis-Blätter dabei sind) und „Ausgefüllte Hundertertafel als Extraseite zum Nachschauen“ (nur wenn Hundertertafel-Blätter dabei sind; die Tafel kommt einmal hinten ins Heft). Beide werden gemerkt. Bisher übernahm das Heft zur Förderzone die Schwarz-Weiß-Einstellung unsichtbar vom zuletzt gedruckten Basis-Blatt.

## 0.31.0 – 23.11.2026

Geändert:
- **QR-Umzug viel schneller** (Backlog E, Stefan): größere Codes (700 statt 230 Bytes je Code), Übungen kompakter verpackt (etwa halb so viele Daten) und schnellerer Wechsel (0,4 statt 0,65 s). Beispiel 6 Kinder mit je 800 Übungen: 25 statt 148 Codes, ein Durchlauf etwa 10 statt 96 Sekunden. Das empfangende Gerät wertet das Kamerabild genauer aus. Schalter **Kleine Codes** unter den Codes als Rückfall, falls eine Kamera nicht mitkommt (wird gemerkt).
- Beide Geräte brauchen dieselbe Version: Ältere Versionen übergehen die neuen Codes; eine neuere Version meldet am empfangenden Gerät „bitte aktualisieren“. Codes älterer Versionen werden weiter gelesen.

Fehlerbehebung:
- **F3: Druck wie Vorschau** (Stefan, 23.11.): Im Arbeitsheft rutschten das Inhaltsverzeichnis und lange Deutsch-Aufgaben (z. B. „Längere Texte verstehen“) im Druck auf ein weiteres Blatt, oft nur mit der Fußzeile; in der Vorschau sah alles passend aus, weil ein Blatt dort länger als A4 sein durfte. Jetzt wird jedes Blatt, das etwas zu hoch ist, im Druckdokument selbst auf eine Seite verkleinert (höchstens auf 80 %, in allen Browsern, auch in einer gespeicherten Datei). Passt es so nicht, zeigt die Vorschau „wird auf 2 Blätter gedruckt“. Das Deckblatt hatte im Druck andere Maße als in der Vorschau (das ist entfernt); bei mehr als 8 Seiten steht das Inhaltsverzeichnis auf einer eigenen Seite. Legeblätter und Berichte sind unverändert.
- **F2:** Bei sehr vielen Daten zeigte die App „von jedem Kind die letzten 0 Übungen“, übertrug aber alle Übungen (daher z. B. 109 Codes bei 6 Kindern). Jetzt wird nur gekürzt, wenn es auch mit großen Codes nicht passt, und die Anzeige stimmt („mit allen Übungen“, „die letzten …“ oder „ohne Übungen“).

Für Entwickler*innen: Format 2 (`v:2`, Kopfbyte 2), `colPack`/`colUnpack` (verlustfrei, Zeitstempel als Abstände, Schlüsselreihenfolge über Formen), `QR_MODES`, `settings.qrSmall`; neuer Test `tests/qr_umzug.py` (echter Umzug zwischen zwei Browsern über Bilder und den eingebauten Leser). Druck: `PAGE_FIT_JS` (im Kopf von Arbeitsblatt, Legeblatt und Heft; `window.__fitPages`, `.fitz` nur beim Verkleinern, `data-fit`, `data-over`), `sheetFit` misst ohne Verkleinerung; neuer Test `tests/druck_seiten.py` (Chrome-Druck als PDF, Seiten gezählt).

## 0.30.1 – 20.11.2026

Geändert:
- Die Zählung der Materialkiste steht nur noch im Lernstand (auch beim Kopieren) und im ILEB-Vorschlag Mathe, nicht mehr in der Elterninfo (Stefan).

## 0.30.0 – 20.11.2026

Neu:
- **Materialkiste** (Backlog D): vierte Kachel auf der Startseite neben Üben, Unterricht und Testen. Hilfen für Kinder, die eine Aufgabe haben (z. B. vom Arbeitsblatt): Rechenhilfe, Taschenrechner, Frei legen, Zwanzigerfeld, Hundertertafel, Zahlenstrahl, Uhr. Für alle Kinder, auch in der geführten Oberfläche; keine Bewertung, keine Runden, kein „Schwerer/Leichter“, freier Zahlenraum.
- **Taschenrechner** in der Materialkiste: plus, minus, mal (·), geteilt (:) mit Zahlen bis 10 000, große Tasten, auch mit der Tastatur; geteilt mit Rest; Ergebnis wahlweise als Material (Tausender, Hunderter, Zehner, Einer).
- Gezählt wird nur, wie oft ein Kind welches Werkzeug öffnet (Gast: nichts): im Lernstand „Materialkiste (selbst genutzt)“ (auch beim Kopieren und in der Elterninfo; ab 0.30.1 nicht mehr in der Elterninfo) und im ILEB-Vorschlag Mathe als Satz unter „Lernstand“.

Geändert:
- Die Rechenhilfe ist aus der Mathe-Leiste und den Mathe-Kacheln in die Materialkiste umgezogen. Aufgaben in der Rechenhilfe werden nicht mehr protokolliert.
- Hilfe in der App und Anleitung beschreiben die Materialkiste; Bildschirmfotos der Anleitung erneuert.

Für Entwickler*innen: `app.kiste`, `KISTE_TOOLS`, `kisteGo`, `kisteCount`, `data.kiste[pid][werkzeug]` (beim Zusammenführen mehrerer Fenster addiert wie `errs`), Taschenrechner `app.tr`/`renderTcalc` als Werkzeug in `TOOL_MODES` (`tcalc`); neuer Test `tests/materialkiste.py`.

## 0.29.1 – 20.11.2026

Fehlerbehebung:
- **Kinder gingen verloren, wenn die App in mehreren Fenstern offen war** (z. B. installierte App und Browser-Tab, gemeldet von Stefan nach dem Update auf 0.29.0). Jedes Fenster schrieb beim Speichern seinen ganzen eigenen Stand zurück; ein länger offenes Fenster überschrieb so neuere Kinder und Ergebnisse, besonders über „Jetzt aktualisieren“. Jetzt führt jedes Fenster beim Speichern zusammen statt zu überschreiben: Neues aus allen Fenstern bleibt, entfernt wird nur, was ein Fenster wirklich gelöscht hat (Kind löschen, „Daten löschen“, Einstufung entfernen). Fehlerzähler aus beiden Fenstern werden addiert.
- Offene Fenster übernehmen Änderungen anderer Fenster sofort (auf der Startseite gleich sichtbar), auch die Einstellungen.
- Sicherheitsnetz: Ein Stand ohne Kinder wird nie über einen Stand mit Kindern gespeichert, außer beim Löschen des letzten Kindes oder beim Ersetzen durch eine Sicherung.
- „Jetzt aktualisieren“ speichert vor dem Neuladen nicht mehr extra.
- Ein nicht lesbarer gespeicherter Stand wird vor dem Überschreiben unter `stufenweise.data.defekt` im Browser aufgehoben.

Für Entwickler*innen: `saveData()` mit Dreiwege-Abgleich (`dataBase`, `merge3`, `mergeStores`, `adoptStore`), `storage`-Listener; neuer Test `tests/mehrere_fenster.py` (16 Prüfungen, auch im schnellen Testlauf).

## 0.29.0 – 20.11.2026

Neu:
- **Basis-Test** in drei kurzen Teilen (V1–V4, V5–V8, O2–O4): Vormachen vor jeder neuen Aufgabenart, je Stufe leichte und schwerere Form, Kompetenzmatrix mit zwei Bereichszeilen, Förderzone, ILEB-Vorschläge, Elterninfo, Lernlandkarte; Hinweis im Lernstand, wenn Mathe „Zahlen bis 10, Stufe I“ oder Lesen L1 nicht erreicht ist.
- **Eingang „Testen“** auf der Startseite (Testen → Wer? → Welcher Test?), nach Fach geordnet mit Stand und Wiederholung. Die Test-Knöpfe im Fenster „Wer übt?“ sind weg; dort gibt es das Häkchen Basis pro Kind.
- **Plus und Minus aufgeteilt** (Backlog A): Üben mit Zufallsaufgaben, die Darstellung kommt von selbst nacheinander (bis 20 Material → Zwanzigerfeld → Zahlenstrahl, bis 100 Material → Hundertertafel → Zahlenstrahl, bis 1000 Material → Zahlenstrahl; nach 8 richtigen weiter, nach 3 Fehlern zurück); neue **Rechenhilfe** für eigene Aufgaben mit freier Darstellung, für alle Kinder.
- **Basis: schwerer durch Ähnlichkeit** (Backlog C): V1–V3 steigen in zwei Richtungen, mehr Bilder und deutlich → ähnlich → fein; 12 neue Bilder; Arbeitsblätter V1–V3 mit Auswahl „Ähnlichkeit“.
- **Unterricht, Zwanzigerfeld: Zahl vorgeben** (Backlog B): Zahl eingeben oder „Zufallszahl“; „Zahl verdecken“ wirkt auch auf die Anzahl allein.

Geändert:
- Basis „Jedem eins“: frei hinlegen mit mehr im Vorrat, damit man auch etwas falsch machen kann.
- Basis-Arbeitsblätter: Das Beispiel zeigt nur den ersten Schritt; Kuchengabel mit 3 Zinken.
- Texte V3 und V6 passen zu dem, was der Test prüft.
- Anleitung und Hilfe in der App beschreiben Testen, Basis-Test, Rechenhilfe und Ähnlichkeit; Bildschirmfotos erneuert.

Durchsicht vor der Freigabe (20.11.2026):
- Rechenhilfe schlägt kein „Schwerer/Leichter“ mehr vor (sonst wurde aus der eigenen Aufgabe eine Zufallsaufgabe).
- Rechenhilfe endet sauber, wenn man über die Startseite in eine andere Übung geht.
- Toter Knopf-Code der alten Test-Knöpfe entfernt; `tests/anleitung_bilder.py` läuft wieder (über „Testen“).

Für Entwickler*innen: Testversion mit eigenem Speicher (`TEST_BUILD`, Vorsatz `test:`) und Skript `tests/testversion.sh`; Arbeitsweise mit zwei Zweigen in `docs/entwicklung.md`; `BACKLOG.md`, `IN_PROGRESS.md`, `CHANGELOG.md`; neue Test-Haken in `docs/neues-fach.md`.

## 0.28.5 – 17.11.2026 (Release v0.28.5, eingefrorener Stand für Schulen)

- Basis: Aufgabe springt und schrumpft nicht mehr beim Vormachen; kein Zahlenstrahl-Symbol mehr bei „Dazulegen“.

## 0.28.4 – 17.11.2026

- Arbeitsblätter: Auswahl in drei Schritten (Fach → Bereich → Blatt), „Zuletzt benutzt“.

## 0.28.0 – 0.28.3 – 17.11.2026

- Basis üben in der App: Bild wählen, Sortieren, Dazulegen, der Reihe nach legen, kurz zeigen; Fach pro Kind einschaltbar.
- Eine Aufgabenart nach der anderen, Vormachen vor jeder neuen Art, Schieben statt Linien, Vorgabe und Auswahl gleich groß, Basis zuerst in der Fachwahl (Rückmeldungen Stefan).

## 0.27.0 – 17.11.2026

- Basis-Arbeitsblätter V1–V7, O2–O4 (auch schwarz-weiß) und Legeblätter Sortierunterlage, Zuordnungsleiste, Musterstreifen.

## 0.26.0 – 0.26.2 – 17.11.2026

- App für mehr als zwei Fächer umgebaut (`SUBJECTS`, `TESTS`, `AXES`; `docs/neues-fach.md`).
- Basis: Bilder (Alltagsgegenstände, Formen, Pfeile, Spiegelzeichen, Punktbilder) und Stufentexte.

## 0.25.0 und älter

- Handy-Ansicht (0.25.0), Durchsicht aller Tests vor dem Einsatz mit Kindern (0.24.0), Fortschrittsanzeige im Test (0.23.0), Zehnerpartner, Arbeitsblatt-Optionen und vieles mehr: siehe Git-Historie.
