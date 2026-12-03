# In Arbeit

Was gerade begonnen ist. Erledigtes wandert nach `CHANGELOG.md`, Geplantes steht in `BACKLOG.md`.
Arbeitsweise mit zwei Zweigen: `docs/entwicklung.md`.

Stand: 03.12.2026 – **Startassistent: Geräte-Rolle** (Ausnahme vom Cut, Stefan 03.12.2026, OK 21:31).

Entscheidungen (Auswahl 03.12.2026):
- Beim ersten Start eines Geräts fragt Stufenweise einmal „Wofür ist dieses Gerät?“: **Tafel** (nur Unterricht, keine Namen, nichts gespeichert), **Lehrergerät** (alles wie bisher, PIN freiwillig), **Schülergerät** (Üben, Testen, Materialkiste; kein Unterricht).
- Auch Geräte, die schon benutzt werden, sehen den Assistenten einmal nach dem Update. Wer dort „Tafel“ wählt, erfährt: Gespeicherte Kinder werden nur ausgeblendet, nicht gelöscht.
- **Schülergerät: PIN ist Pflicht.** Ohne PIN legt der Assistent gleich eine fest; sie lässt sich ändern, aber nicht entfernen. Lernstand, Arbeitsblätter, Einstellungen und Testen nur mit PIN. Menü für Kinder nur „Vollbild“ und „Lehrkraft“ (Stefan 21:39).
- **Tafel: nur Unterricht.** Erreichbar bleiben nur die Einstellungen (Rolle ändern).
- Rolle ändern: Einstellungen → Allgemein → „Dieses Gerät“. Die Rolle gehört zum Gerät und wird bei Sicherung und QR-Umzug nicht übertragen.

Dazu **Projektseite** `projekt/index.html` (Stefan 21:41: „jetzt bau noch die Projektseite“): Adresse `/projekt/`, ohne Foto (Initialen), Kontakt nur über GitHub-Meldungen und Post (Impressum). Link auf dem ersten Bildschirm, nicht auf Schüler-/Tafelgeräten.

Dazu **Entwurf „Unterstützen“** `unterstuetzen.html` (Stefan 22:46: „Seite schon mal vorbereiten … später bauen wir den Link ein, wenn die Rahmenbedingungen geklärt sind“). Satz zur Finanzierung bestätigt (Stefan 22:52/22:53: Sponsoring oder Kooperation mit einem Träger oder Verein), verlinkt von der Projektseite (22:53). Offen: Sponsors-Link (Stefan hat GitHub Sponsors zur Prüfung eingereicht), Dienstrecht (Nebentätigkeit/Zuwendungen) mit der Schulleitung klären, Impressum „keine Einnahmen“ anpassen, sobald Geld fließt. Nie aus der App verlinken.
