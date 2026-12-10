# Lernzeit-Tracker

Einzelprojekt im Modul Software Engineering (HS Flensburg, WS 2026/27).

Der Lernzeit-Tracker hilft Studierenden, ihre Lernzeiten pro Modul zu erfassen
und ihren Fortschritt beim Wochenlernziel zu sehen.

## Stand

**12.11.2026 – Projektstart.** Es gibt noch keinen Programmcode.
Vorhanden sind die Produktvision und der Mindestumfang als Entwurf.

**18.11.2026 – Anforderungen in Arbeit.** Die funktionalen Anforderungen
und der Entwurf zu den Stakeholdern liegen vor. Zwei Nutzergespräche
sind geplant. Interviewleitfaden und Protokollvorlage sind vorbereitet.

**24.11.2026 – Technischer Entwurf dokumentiert.** Die beiden Nutzergespräche
vom 20.11.2026 sind ausgewertet. Die Architekturentscheidungen, das Datenmodell
und die Abläufe für das Eintragen einer Aktivität und die Wochenübersicht sind
dokumentiert.

**03.12.2026 – Anforderungen überarbeitet, Modulverwaltung teilweise umgesetzt.**

- Die Anforderungen REQ-01 bis REQ-07 mit 56 Akzeptanzkriterien sind nach den
  Nutzergesprächen überarbeitet. Die früheren Annahmen sind entschieden (E10 bis E17).
  Für jede Kalenderwoche kann optional ein eigenes Wochenziel festgelegt werden (E9).
  Priorisierung, Vergleich der beiden Gespräche, Grenzen der Erhebung und ein Glossar
  sind dokumentiert
  ([anforderungen.md](docs/requirements/anforderungen.md),
  [stakeholder.md](docs/requirements/stakeholder.md)).
- Programmcode gibt es bisher nur für einen Teil der Modulverwaltung (REQ-01) in `src/`:
  Modulnamen prüfen, Module anlegen, umbenennen und laden sowie doppelte Namen ablehnen,
  mit Speicherung in SQLite. Eine Oberfläche gibt es noch nicht, und die Längengrenze für
  Modulnamen (E14) ist noch nicht umgesetzt. REQ-02 bis REQ-07 sind noch nicht
  implementiert.
- In `tests/` gibt es acht automatisierte Tests (drei Unit- und fünf Integrationstests).
  Sie bestanden zuletzt am 03.12.2026 unter Python 3.9 auf dem Stand `c3de902`
  ([Testläufe, Lauf 4](docs/testing/testlaeufe.md#lauf-4--kontrolllauf-auf-dem-stand-von-main-nach-pr-46)).
  REQ-01 ist damit noch nicht vollständig nachgewiesen.
- Der Detailentwurf ist vervollständigt: Datenmodell mit SQLite-Tabellen und
  ER-Diagramm, Sequenzdiagramme zu UC-01 und UC-02 mit den geplanten Funktionen,
  Entwurfsprinzipien, Zuordnung zu den 4+1-Sichten und ein Coding-Standard.
- Der Code wird mit dem Linter Ruff geprüft (Einstellungen in `ruff.toml`). Der erste
  Ruff-Lauf meldete fünf Formatierungsbefunde. Danach wurde der vorhandene Code nach dem
  Coding-Standard überarbeitet (Kopfkommentare, Docstrings, Typangaben). Seitdem meldet
  Ruff keine Befunde mehr, und alle acht Tests bestehen weiterhin. Beides wurde auf meinem
  PC zuerst vor dem Commit und danach erneut auf `c3de902` geprüft (siehe
  [Testläufe](docs/testing/testlaeufe.md#statische-prüfung-mit-ruff)).

## Technischer Entwurf

Der Lernzeit-Tracker ist als lokale Windows-App für Studierende geplant.
Für die Oberfläche ist Python mit Tkinter vorgesehen. Module, Aktivitäten
und die Wochenziele werden lokal in SQLite gespeichert. Die Anwendung ist in drei
Schichten aufgebaut: Oberfläche, Anwendungslogik und Datenspeicherung (ADR-002). Alle
Entwurfsdokumente stehen unter „Dokumente“.

## Dokumente

Die Dokumente sind nach den Artefakten der Projektaufgabe gegliedert.

### Anforderungen (`docs/requirements/`)

| Datei | Inhalt |
|---|---|
| [vision.md](docs/requirements/vision.md) | Produktvision |
| [mindestumfang.md](docs/requirements/mindestumfang.md) | Mindestumfang der ersten Version |
| [stakeholder.md](docs/requirements/stakeholder.md) | Stakeholder, Nutzerrolle, Grenzen der Erhebung |
| [interviewleitfaden.md](docs/requirements/erhebung/interviewleitfaden.md), [interview-G-01.md](docs/requirements/erhebung/interview-G-01.md), [interview-G-02.md](docs/requirements/erhebung/interview-G-02.md) | Leitfaden und Protokolle der beiden Nutzergespräche |
| [anforderungen.md](docs/requirements/anforderungen.md) | Funktionale Anforderungen REQ-01 bis REQ-07 als User Stories mit Akzeptanzkriterien, Entscheidungen E1 bis E23, Priorisierung, Glossar |
| [use-cases.md](docs/requirements/use-cases.md) | Use-Case-Diagramm, UC-01 bis UC-08 nach der Kursbuchvorlage, Zuordnung der Teilanforderungen zu den Use Cases |
| [qualitaetsanforderungen.md](docs/requirements/qualitaetsanforderungen.md) | Qualitätsanforderungen NFR-01, NFR-02, NFR-04 und NFR-05 mit Priorität und Begründung (NFR-03 seit 04.12.2026 als REQ-06.3 in den funktionalen Anforderungen) |

### Architektur (`docs/architecture/`)

| Datei | Inhalt |
|---|---|
| [uebersicht.md](docs/architecture/uebersicht.md) | Architekturübersicht, Komponentendiagramm, Zuordnung ADR → NFR, 4+1-Sichten |
| [adr-001-technologiewahl.md](docs/architecture/adr-001-technologiewahl.md) | ADR-001: Python und Tkinter |
| [adr-002-schichtenarchitektur.md](docs/architecture/adr-002-schichtenarchitektur.md) | ADR-002: Schichtenarchitektur |
| [adr-003-datenspeicherung.md](docs/architecture/adr-003-datenspeicherung.md) | ADR-003: Datenspeicherung mit SQLite |
| [verteilung.md](docs/architecture/verteilung.md) | Verteilungsdiagramm |

### Detailentwurf (`docs/design/`)

| Datei | Inhalt |
|---|---|
| [schnittstellen.md](docs/design/schnittstellen.md) | Methoden der Ansichten, Services und Repositories nach ADR-004 mit Parametern, Rückgaben und Ausnahmen (geplant) |
| [klassendiagramm.md](docs/design/klassendiagramm.md) | UML-Klassendiagramm nach ADR-004 (geplant; ersetzt am 05.12.2026 das Moduldiagramm) |
| [datenmodell.md](docs/design/datenmodell.md) | Datenmodell mit SQLite-Tabellen und ER-Diagramm |
| [ablauf-uc-01.md](docs/design/ablauf-uc-01.md) | Sequenzdiagramm „Aktivität eintragen“ |
| [ablauf-uc-02.md](docs/design/ablauf-uc-02.md) | Sequenzdiagramme „Wochenübersicht anzeigen“ |
| [entwurfsprinzipien.md](docs/design/entwurfsprinzipien.md) | Entwurfsprinzipien und Muster |
| [gestaltungskonzept.md](docs/design/gestaltungskonzept.md) | Gestaltung der Oberfläche: Farben, Schrift, Abstände, Navigation, Dashboard (*seit #74*) |

### Implementierung

| Datei | Inhalt |
|---|---|
| `src/` | Programmcode (bisher Anwendungslogik und Speicherung für einen Teil von REQ-01) |
| [coding-standard.md](docs/coding-standard.md) | Coding-Standard und Prüfung mit Ruff |

### Tests

| Datei | Inhalt |
|---|---|
| `tests/` | Automatisierte Tests |
| [testkonzept.md](docs/testing/testkonzept.md) | Testkonzept: Teststufen, Äquivalenzklassen, Grenzwerte, Testfälle mit IDs (geplant) |
| [testlaeufe.md](docs/testing/testlaeufe.md) | Protokolle der Testläufe und der Ruff-Prüfungen |

### Traceability, Versionen und KI-Nutzung

| Datei | Inhalt |
|---|---|
| [traceability.md](docs/traceability.md) | Traceability-Matrix |
| [CHANGELOG.md](CHANGELOG.md) | Änderungen je Release |
| [ki-nutzung.md](docs/ki-nutzung.md) | Offenlegung der KI-Unterstützung |
| [CLAUDE.md](CLAUDE.md), `docs/agents/` | Projektregeln und Konfiguration für die KI-Werkzeuge |

## Installation, Start, Bedienung

*Seit #25:* Die Anwendung ist startbar. Voraussetzung ist Python 3.9 mit Tkinter (unter
Windows im Installer enthalten). Weitere Pakete werden zum Ausführen nicht gebraucht.
Start im Projektordner:

```powershell
py -3.9 -m src.main
```

Beim ersten Start wird die Datei `lernzeit.db` im Projektordner angelegt. Dort bleiben
Module und Einträge auch nach dem Schließen erhalten (*seit #26* auch die Wochenziele).

Bedienung (Stand #25):

- Bereich „Module“: Modulnamen eingeben und „Modul anlegen“ wählen. Zum Umbenennen ein
  Modul in der Liste auswählen, den neuen Namen eingeben und „Umbenennen“ wählen.
- Bereich „Aktivität eintragen“: Datum (TT.MM.JJJJ, vorausgefüllt mit heute), Dauer in
  Minuten und Kategorie eingeben; bei „Lernen“ zusätzlich ein Modul wählen; dann
  „Speichern“.
- Ungültige Eingaben werden nicht gespeichert; eine Meldung nennt den Grund.

Wochenübersicht, Wochenziel, Wochenwechsel und Löschen folgen mit #26.

Ergänzt mit #26:

- Oben im Fenster steht die angezeigte Woche (KW und Datumsbereich). Beim Start ist das
  die aktuelle Woche. Mit „◀ Vorherige Woche“ und „Nächste Woche ▶“ wechselt man ohne
  Grenze in vergangene und künftige Wochen. Nach dem Speichern eines Eintrags wird dessen
  Woche angezeigt.
- Bereich „Aktivität eintragen“: Unter der Eingabe stehen die Einträge der angezeigten
  Woche. Zum Löschen einen Eintrag auswählen, „Ausgewählten Eintrag löschen“ wählen und
  die Sicherheitsabfrage mit „Ja“ bestätigen; „Nein“ bricht ab.
- Bereich „Wochenübersicht“ (Alt+W): Wochenziel in ganzen Stunden (1 bis 168) eingeben und
  „Ziel speichern“ wählen; „Ziel löschen“ fragt vorher nach. Darunter stehen der
  Zielvergleich (gelernt, Ziel und noch offen in Stunden und Minuten, „Ziel erreicht“), die
  Lernzeit je Modul und die Zeit je Kategorie in Minuten.

Ergänzt mit #74 (neue Gestaltung, gleiche Funktionen):

- Links steht die Navigation mit den Bereichen „Aktivität eintragen“, „Wochenübersicht“
  und „Module“; ein Klick oder Alt+A, Alt+W, Alt+M bzw. Strg+Tab wechselt den Bereich.
  Die Reiter oben gibt es nicht mehr. Beim Start ist „Aktivität eintragen“ geöffnet.
- Bereich „Wochenübersicht“: oben die Kennzahlen Gelernt, Ziel und Offen, darunter die
  Karte „Fortschritt“ mit Zielvergleich, Fortschrittsbalken und Prozentangabe
  („✓“ ab dem Ziel). In derselben Karte wird das Wochenziel gespeichert oder gelöscht.
  Ohne Ziel stehen dort Striche und der Balken bleibt leer.
- „Ausgewählten Eintrag löschen“ steht jetzt oben rechts an der Liste der Einträge, die
  Anzahl der Module oben rechts an der Modulliste.
- Startgröße 980 × 680 Pixel, Mindestgröße 720 × 560 Pixel.

Die ausführliche Beschreibung von Installation, Start und Bedienung folgt mit #27.

*Bis #25 stand hier:* „Die Anwendung ist noch nicht startbar: Es gibt noch keine
Oberfläche und kein Startmodul (`src/main.py`, geplant für `v0.9`). Ausführen lassen sich
bisher nur die automatisierten Tests (siehe unten). Installation, Start und Bedienung
werden beschrieben, sobald die Anwendung startbar ist.“

## Entwicklung: Tests und Codeprüfung

Die Befehle werden im Projektordner mit Python 3.9 ausgeführt.

Automatisierte Tests:

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

Codeprüfung mit dem Linter Ruff ([Coding-Standard](docs/coding-standard.md)):

```powershell
py -3.9 -m pip install ruff==0.17.6
py -3.9 -m ruff check src tests
```

Ruff ist nur ein Werkzeug für die Entwicklung. Zum Ausführen der Anwendung wird es nicht
gebraucht. Die Einstellungen stehen in `ruff.toml`.

## Änderungen an diesem README

- **03.12.2026 (Konsistenzrunde vor `v0.3`):** Zwei widersprüchliche Aussagen zum Linter
  („noch nicht eingerichtet“ und „ist eingerichtet“) zu einer aktuellen Beschreibung
  zusammengefasst. Dokumentenübersicht vervollständigt und nach den Artefakten gegliedert;
  die Linkliste unter „Technischer Entwurf“ ist darin aufgegangen. Hinweis ergänzt, dass
  die Anwendung noch nicht startbar ist. Teststand auf Lauf 4 (`c3de902`) aktualisiert.
- **09.12.2026 (#25):** Abschnitt „Installation, Start, Bedienung“ um den Startbefehl und
  eine kurze Bedienung ergänzt; der frühere Hinweis „noch nicht startbar“ ist als
  früherer Stand erhalten. Der Abschnitt „Stand“ ist unverändert und beschreibt weiter
  den 03.12.2026.
- **09.12.2026 (#26):** Bedienung um Wochenwechsel, Liste und Löschen von Einträgen und
  den Bereich „Wochenübersicht“ ergänzt; der Satz „folgen mit #26“ bleibt als früherer
  Stand erhalten. Der Abschnitt „Stand“ ist weiterhin unverändert.
- **10.12.2026 (#74):** Bedienung um die Navigation, das Dashboard und die neue Lage des
  Wochenziels ergänzt; Gestaltungskonzept in der Dokumentenübersicht. Die Abschnitte
  „Stand“ und „Implementierung“ sind weiterhin unverändert.

