# Lernzeit-Tracker

Einzelprojekt im Modul Software Engineering (HS Flensburg, WS 2026/27).

Der Lernzeit-Tracker hilft Studierenden, ihre Lernzeiten pro Modul zu erfassen und ihren
Fortschritt beim Wochenlernziel zu sehen. Neben dem Lernen lassen sich auch Arbeit,
Freizeit und Sonstiges eintragen. Die Wochenübersicht zeigt, wie sich die Zeit einer
Kalenderwoche verteilt und wie viel bis zum selbst gesetzten Wochenziel noch fehlt.

- **Zielgruppe:** Studierende, die ihr Lernen für mehrere Module selbst organisieren
  ([Produktvision](docs/requirements/vision.md)).
- **Art der Anwendung:** lokale Desktop-Anwendung für Windows für eine Person, ohne
  Internetverbindung und ohne Benutzerkonto. Die Daten bleiben in einer Datei auf dem
  eigenen Rechner.
- **Technik:** Python 3.9, Tkinter für die Oberfläche, SQLite für die Speicherung,
  aufgebaut in drei Schichten (Oberfläche, Anwendungslogik, Datenspeicherung).

**Entwicklungsstand (16.12.2026):** Alle sieben funktionalen Anforderungen REQ-01 bis
REQ-07 sind umgesetzt und automatisiert getestet (213 von 213 Tests bestanden), die
Oberfläche ist gestalterisch überarbeitet (#74). Alle 65 Akzeptanzkriterien sind in
persönlichen Abnahmetests bestanden (#28). Die Qualitätsanforderungen NFR-01, NFR-02,
NFR-04 und NFR-05 sind gemessen und erfüllt (#29). Die Ergebnisse fasst der
[Testbericht](docs/testing/testbericht.md) zusammen (#30), die Rückverfolgbarkeit die
[Traceability-Matrix](docs/traceability.md) (#31). Rückblickend bewertet die
[Projektreflexion](docs/reflexion.md) das Vorgehen (#32). Veröffentlichte Releases sind bisher
`v0.1`, `v0.2` und `v0.3` (Dokumentationsstände); die Releases `v0.9` und `v1.0` sind
geplant, aber noch nicht erstellt.
*Seit 16.12.2026:* Das Release `v0.9` (Implementierung, Oberfläche und README) ist
veröffentlicht. Dieser Stand ist als Release `v1.0` für die Abgabe am 18.12.2026
vorgesehen.

## Inhalt

- [Funktionen auf einen Blick](#funktionen-auf-einen-blick)
- [Systemvoraussetzungen](#systemvoraussetzungen)
- [Installation unter Windows](#installation-unter-windows)
- [Anwendung starten und beenden](#anwendung-starten-und-beenden)
- [Bedienung](#bedienung)
- [Beispiel: die erste Woche in fünf Schritten](#beispiel-die-erste-woche-in-fünf-schritten)
- [Datenhaltung und Datensicherung](#datenhaltung-und-datensicherung)
- [Automatisierte Tests](#automatisierte-tests)
- [Codeprüfung mit Ruff](#codeprüfung-mit-ruff)
- [Projektstruktur](#projektstruktur)
- [Projektdokumentation](#projektdokumentation)
- [Häufige Probleme beim Start](#häufige-probleme-beim-start)
- [Projektverlauf](#projektverlauf)
- [Änderungen an diesem README](#änderungen-an-diesem-readme)

## Funktionen auf einen Blick

| Bereich | Was man dort tun kann |
|---|---|
| **Aktivität eintragen** | Aktivität mit Datum, Dauer in Minuten und Kategorie speichern (bei „Lernen“ mit Modul); Einträge der angezeigten Woche ansehen und einzelne Einträge nach einer Sicherheitsabfrage löschen |
| **Wochenübersicht** | Kennzahlen Gelernt, Wochenziel und Noch offen; Fortschrittsbalken mit Prozentangabe; Wochenziel festlegen, ändern und löschen; Lernzeit je Modul und Zeit je Kategorie |
| **Module** | Module anlegen und umbenennen; Liste aller Module mit Anzahl |
| **Wochenleiste** (oben, in allen Bereichen) | angezeigte Kalenderwoche mit Datumsbereich; zur vorherigen oder nächsten Woche wechseln |

Module können nicht gelöscht und Einträge nicht bearbeitet werden (Entscheidungen E6 und
E7). Ein falscher Eintrag wird gelöscht und neu eingetragen.

**Aktivität eintragen**

![Bereich „Aktivität eintragen“ mit Formular und Einträgen der Woche](docs/testing/bilder-74/06_aktivitaeten.png)

**Wochenübersicht mit Dashboard**

![Wochenübersicht mit Kennzahlen, Fortschritt zum Wochenziel bei 53 % und Summen](docs/testing/bilder-74/02_dashboard_ziel_teilweise.png)

**Module**

![Bereich „Module“ mit Anlegen, Modulliste und Umbenennen](docs/testing/bilder-74/07_module.png)

Die Bilder sind echte Aufnahmen der Anwendung mit Beispieldaten. Weitere Zustände
(Ziel erreicht, Woche ohne Ziel, lange Listen, kleinste Fenstergröße, Meldungen) zeigt
[`docs/testing/bilder-74/`](docs/testing/bilder-74/).

## Systemvoraussetzungen

**Für die Benutzung:**

| Voraussetzung | Angabe |
|---|---|
| Betriebssystem | Windows. Entwickelt und geprüft unter Windows 11; andere Betriebssysteme sind nicht geprüft. |
| Python | **Python 3.9** (geprüft mit Python 3.9.1, 64 Bit). Andere Python-Versionen sind nicht geprüft. |
| Tkinter | gehört zur Standardbibliothek; im Python-Installer für Windows enthalten (Tk 8.6) |
| SQLite | gehört zur Standardbibliothek (Modul `sqlite3`, geprüft mit SQLite 3.33.0); keine eigene Installation nötig |
| Weitere Bibliotheken | **keine.** Die Anwendung nutzt nur die Python-Standardbibliothek. Es gibt keine `requirements.txt`, keinen Installer und keine EXE-Datei. |
| Bildschirm | Das Fenster ist mindestens 720 × 560 Pixel groß (Startgröße 980 × 680). Kleinere Fenstergrößen, zum Beispiel wenn Windows-Snap das Fenster schmaler als die Mindestbreite anordnet, werden nicht unterstützt. |

**Zusätzlich für die Entwicklung:**

| Werkzeug | Zweck | Installation |
|---|---|---|
| Git | Repository klonen | nur für Variante A der Installation |
| Ruff 0.17.6 | statische Codeprüfung (Linter) | `py -3.9 -m pip install ruff==0.17.6` |
| coverage.py | Überdeckungsmessung (optional, siehe [Testkonzept, Abschnitt 9](docs/testing/testkonzept.md#9-white-box-tests-und-überdeckung)) | `py -3.9 -m pip install coverage` |

Ruff und coverage.py sind nur Entwicklungswerkzeuge; zum Starten und Testen der Anwendung
werden sie nicht gebraucht. Die automatisierten Tests nutzen `unittest` aus der
Standardbibliothek.

## Installation unter Windows

Die Befehle sind für die **Windows PowerShell** geschrieben.

### Schritt 1: Python 3.9 prüfen oder installieren

```powershell
py -3.9 --version
```

Erwartete Ausgabe: `Python 3.9.1` oder eine andere Version 3.9.x. Erscheint stattdessen
`Requested Python version (3.9) not installed`, Python 3.9 installieren:

1. Auf [python.org/downloads/windows](https://www.python.org/downloads/windows/) einen
   Windows-Installer für Python 3.9 herunterladen.
2. Im Installer den Python-Launcher (`py`) mitinstallieren. Unter „Optional Features“
   muss „tcl/tk and IDLE“ ausgewählt sein; das ist Tkinter.
3. Die PowerShell neu öffnen und `py -3.9 --version` wiederholen.

`py -0` zeigt alle installierten Python-Versionen.

### Schritt 2: Projekt beziehen

Das Repository [`Aboode24/lernzeit-tracker`](https://github.com/Aboode24/lernzeit-tracker)
ist **privat**. Zugriff haben nur Personen, die der Inhaber auf GitHub eingeladen hat.
Ohne Einladung erhält man das Projekt als Kopie (z. B. ZIP-Datei) vom Projektinhaber.

> **Sie haben eine ZIP-Datei bekommen?** Dann brauchen Sie weder Git noch ein
> GitHub-Konto. **Überspringen Sie Variante A** und machen Sie direkt mit
> [Variante B](#schritt-2-projekt-beziehen) weiter. `git clone` würde ohne Einladung mit
> `Repository not found` abbrechen.

**Variante A – mit Git und Zugriff auf das Repository:**

```powershell
git clone https://github.com/Aboode24/lernzeit-tracker.git
```

Git fragt beim ersten Mal nach der Anmeldung bei GitHub. Zugangsdaten gehören nie in das
Repository oder in Dateien des Projekts.

**Variante B – mit einer bereitgestellten Kopie:** Die ZIP-Datei in einen beliebigen
Ordner entpacken. Wichtig ist nur, dass im Projektordner direkt die Ordner `src`, `tests`
und `docs` und die Datei `README.md` liegen.

1. Im Explorer mit der rechten Maustaste auf die ZIP-Datei klicken, „Alle extrahieren …“
   wählen und bestätigen.
2. Den entpackten Ordner öffnen. Oft liegt darin noch ein Ordner `lernzeit-tracker`; dann
   auch diesen öffnen. **Projektordner** ist der Ordner, in dem `README.md` und der Ordner
   `src` direkt zu sehen sind.
3. Weiter mit Schritt 3, Variante B: Die PowerShell wird **direkt in diesem Ordner**
   geöffnet.

### Schritt 3: In den Projektordner wechseln

```powershell
cd lernzeit-tracker
```

Bei Variante B den Pfad des entpackten Ordners angeben, z. B.
`cd C:\Projekte\lernzeit-tracker`. Alle weiteren Befehle werden in diesem Ordner
ausgeführt.

**Bei Variante B (ZIP-Datei) ist es einfacher, die PowerShell direkt im entpackten
Projektordner zu öffnen;** dann entfällt der `cd`-Befehl:

1. Im Explorer den Projektordner öffnen (dort liegen `README.md` und `src`).
2. Oben in die Adressleiste klicken, `powershell` eintippen und die Eingabetaste drücken.
   Es öffnet sich ein PowerShell-Fenster, das schon in diesem Ordner steht.
3. Zur Kontrolle eingeben:

   ```powershell
   Test-Path .\README.md, .\src
   ```

   Erwartete Ausgabe: zweimal `True`. Erscheint `False`, steht die PowerShell im falschen
   Ordner (häufig eine Ebene zu hoch, siehe Variante B, Punkt 2).

### Schritt 4: Voraussetzungen prüfen

```powershell
py -3.9 -c "import tkinter, sqlite3; print('Tkinter', tkinter.TkVersion, '- SQLite', sqlite3.sqlite_version)"
```

Erwartete Ausgabe zum Beispiel: `Tkinter 8.6 - SQLite 3.33.0`. Weitere Pakete müssen
**nicht** installiert werden.

## Anwendung starten und beenden

Im Projektordner (dort, wo `README.md` liegt):

```powershell
py -3.9 -m src.main
```

- **Nach dem Start** öffnet sich das Fenster „Lernzeit-Tracker“ mit der Navigation links
  und dem Bereich „Aktivität eintragen“. Oben steht die aktuelle Kalenderwoche, z. B.
  „KW 50: 07.12.2026 – 13.12.2026“.
- **Beenden:** das Fenster mit dem Schließen-Knopf (×) oben rechts schließen. Gespeichert
  ist dann schon alles; einen eigenen Speichern-Befehl gibt es nicht.
- **Datenbank:** Beim ersten Start legt die Anwendung die Datei `lernzeit.db` im
  Projektordner an. Bei jedem weiteren Start lädt sie diese Datei; alle Module, Einträge
  und Wochenziele sind wieder da.

## Bedienung

### Aufbau des Fensters

- **Navigation (links):** „Aktivität eintragen“, „Wochenübersicht“ und „Module“. Der
  geöffnete Bereich ist hervorgehoben.
- **Wochenleiste (oben):** angezeigte Kalenderwoche mit Nummer und Datumsbereich, dazu
  „◀ Vorherige Woche“ und „Nächste Woche ▶“. Eine Woche beginnt am Montag und endet am
  Sonntag (ISO 8601). Beim Start wird die aktuelle Woche gezeigt; gewechselt werden kann
  ohne Grenze in vergangene und künftige Wochen, auch über den Jahreswechsel. Die Liste
  der Einträge und die Wochenübersicht zeigen immer diese Woche.
- **Meldungen:** Ungültige Eingaben werden nicht gespeichert. Ein Meldungsfenster nennt
  den Grund; die Eingabe bleibt zum Korrigieren stehen. Erfolgreiche Aktionen bestätigt
  eine grüne Zeile, z. B. „Gespeichert: Lernen am 10.12.2026, Modul „Mathematik“.“.

### Module verwalten

1. In der Navigation **Module** wählen.
2. **Neues Modul anlegen:** unter „Modulname“ den Namen eingeben und **Anlegen** wählen.
   Das Modul erscheint unter „Vorhandene Module“; oben rechts steht die Anzahl.
3. **Umbenennen:** ein Modul in der Liste anklicken. Sein Name steht dann im Feld
   „Neuer Name“ unten. Den Namen ändern und **Umbenennen** wählen.

Regeln für Modulnamen (E14):

- 1 bis 50 Zeichen; Leerzeichen am Anfang und Ende werden entfernt.
- Kein Name darf doppelt vorkommen, auch nicht mit anderer Groß- und Kleinschreibung
  („Mathematik“ und „mathematik“). Den eigenen Namen nur anders zu schreiben ist beim
  Umbenennen erlaubt.
- Die Liste zeigt die Module in der Reihenfolge des Anlegens.
- Nach dem Umbenennen gehören alle bisherigen Lernzeiten weiter zu diesem Modul.
- Module können nicht gelöscht werden.

### Aktivitäten erfassen

1. In der Navigation **Aktivität eintragen** wählen.
2. **Datum** im Format TT.MM.JJJJ eingeben, z. B. `05.11.2026` (Tag und Monat zweistellig).
   Vorbelegt ist der heutige Tag. Erlaubt sind heute und vergangene Tage, kein Datum in
   der Zukunft.
3. **Dauer in Minuten** als ganze Zahl eingeben: mindestens 1, höchstens 1440 (ein Tag).
   Dezimalzahlen, Vorzeichen und Text werden abgelehnt.
4. **Kategorie** wählen:

   | Kategorie | Bedeutung |
   |---|---|
   | Lernen | Lernzeit für ein Modul; nur sie zählt für das Wochenziel |
   | Arbeit | z. B. Nebenjob |
   | Freizeit | freie Zeit, wird nicht bewertet |
   | Sonstiges | alles andere |

5. Nur bei **Lernen**: unter „Modul (nur bei Lernen)“ das Modul wählen. Bei den anderen
   Kategorien ist die Auswahl gesperrt. Gibt es noch kein Modul, zuerst eines im Bereich
   „Module“ anlegen.
6. **Speichern** wählen.

Danach bestätigt eine grüne Zeile den Eintrag, das Feld „Dauer“ wird geleert und das Datum
bleibt stehen. Der Eintrag erscheint unter „Einträge der angezeigten Woche“. Liegt er in
einer anderen Woche als der angezeigten, wechselt die Anzeige zur Woche des Eintrags.

Die Liste zeigt Datum, Dauer (Minuten), Kategorie und Modul, sortiert nach Datum; Einträge
desselben Tages stehen in der Reihenfolge des Speicherns.

Typische Meldungen bei ungültigen Eingaben:

| Eingabe | Meldung (Auszug) |
|---|---|
| Dauer leer, `0`, `1441`, `2,5` oder Text | „Bitte gib eine Dauer in Minuten ein.“ bzw. „Die Dauer muss …“ |
| Datum in einem anderen Format, z. B. `1.2.2026` | „Das Datum muss im Format TT.MM.JJJJ stehen, z. B. 05.11.2026.“ |
| Datum, das es nicht gibt, z. B. `31.02.2026` | „Dieses Datum gibt es nicht. …“ |
| Datum in der Zukunft | „Das Datum darf nicht in der Zukunft liegen. …“ |
| Lernen ohne Modul | „Bitte wähle ein Modul für die Lernaktivität.“ |

### Aktivitäten löschen

1. Im Bereich **Aktivität eintragen** die Woche des Eintrags anzeigen und den Eintrag in
   der Liste anklicken.
2. Oben rechts an der Liste **Ausgewählten Eintrag löschen** wählen.
3. Die Sicherheitsabfrage nennt Datum, Dauer, Kategorie und Modul des Eintrags.
   **Ja** löscht ihn, **Nein** (vorgewählt) bricht ab, und nichts wird geändert.

Nach dem Löschen sind die Liste, die Summen und der Zielvergleich sofort aktualisiert.
Ohne ausgewählten Eintrag erscheint nur ein Hinweis; gelöscht wird nichts.

### Wochenübersicht

In der Navigation **Wochenübersicht** wählen. Angezeigt wird immer die Woche aus der
Wochenleiste.

![Wochenübersicht bei überschrittenem Wochenziel (114 %)](docs/testing/bilder-74/04_ziel_ueberschritten.png)

- **Kennzahlen:** **Gelernt** (Lernzeit der Woche, nur Kategorie Lernen), **Wochenziel**
  und **Noch offen**, jeweils in Stunden und Minuten, z. B. `1:35 h`.
- **Fortschritt zum Wochenziel:** ein Satz wie „Gelernt 1:35 Stunden von 3:00 Stunden,
  noch offen 1:25 Stunden.“, ein Balken und eine Prozentangabe (siehe
  [Wochenziel](#wochenziel)).
- **Lernzeit je Modul:** Minuten je Modul; es erscheinen nur Module mit Lernzeit in
  dieser Woche.
- **Zeit je Kategorie:** Minuten für alle vier Kategorien, jeweils mit Farbmarke, auch
  wenn sie 0 sind.
- **Leere Woche:** Ohne Einträge steht „Gelernt 0:00 h“, die Liste „Lernzeit je Modul“
  zeigt einen Hinweis und alle vier Kategorien haben 0 Minuten.

### Wochenziel

Jede Kalenderwoche kann ein eigenes Wochenziel haben. Es gilt nur für diese Woche und wird
nicht in andere Wochen übernommen.

1. In der **Wochenübersicht** die gewünschte Woche anzeigen.
2. In der Karte „Fortschritt zum Wochenziel“ unter „Ziel in ganzen Stunden (1 bis 168)“
   die Stunden eingeben, z. B. `3`.
3. **Ziel speichern** wählen. Rechts steht danach „Wochenziel dieser Woche: 3 Stunden“.

- **Ändern:** eine neue Zahl eingeben und wieder **Ziel speichern** wählen.
- **Löschen:** **Ziel löschen** wählen und die Sicherheitsabfrage mit **Ja** bestätigen;
  **Nein** lässt das Ziel unverändert. Danach kann wieder ein neues Ziel festgelegt
  werden.
- **Erlaubte Werte:** ganze Stunden von 1 bis 168. `0`, `169`, Dezimalzahlen wie `2,5`,
  Text und leere Eingaben werden mit einer Meldung abgelehnt; ein vorhandenes Ziel bleibt
  dann unverändert.
- **Ohne Wochenziel:** Wochenziel, Noch offen und Prozentangabe zeigen „–“, der Balken
  bleibt leer und der Satz lautet „Für diese Woche ist kein Wochenziel festgelegt.“.

**So liest man die Fortschrittsanzeige:**

| Lage | Anzeige |
|---|---|
| Ziel noch nicht erreicht | Prozentangabe in Blau, z. B. `53 %`, Balken anteilig gefüllt; bis knapp unter dem Ziel höchstens `99 %` |
| Ziel genau erreicht | `✓ 100 %` in Grün, Balken ganz gefüllt, „✓ Ziel erreicht“ unter „Noch offen 0:00 h“, Satz „Ziel erreicht: gelernt …“ |
| Ziel überschritten | der tatsächliche Wert, z. B. `✓ 114 %`; der Balken bleibt ganz gefüllt (er kann nicht über 100 % hinausgehen); „Noch offen“ bleibt `0:00 h` |

### Tastaturbedienung

| Taste | Wirkung |
|---|---|
| Alt+A | Bereich „Aktivität eintragen“ |
| Alt+W | Bereich „Wochenübersicht“ |
| Alt+M | Bereich „Module“ |
| Strg+Tab / Strg+Umschalt+Tab | nächster / vorheriger Bereich |
| Tab | zum nächsten Feld (Datum → Dauer → Kategorie → Modul → Speichern) |
| Eingabetaste in Datum, Dauer, Kategorie oder Modul | Aktivität speichern |
| Eingabetaste in „Modulname“ | Modul anlegen |
| Eingabetaste in „Neuer Name“ | Modul umbenennen |
| Eingabetaste im Feld des Wochenziels | Ziel speichern |

Die unterstrichenen Anfangsbuchstaben in der Navigation erinnern an Alt+A, Alt+W und
Alt+M.

## Beispiel: die erste Woche in fünf Schritten

Ausgangslage: Anwendung frisch gestartet, noch keine Daten, angezeigt wird die aktuelle
Woche.

1. **Module** → Modulname `Mathematik` → **Anlegen**.
2. **Aktivität eintragen** → Datum von heute lassen, Dauer `45`, Kategorie `Lernen`,
   Modul `Mathematik` → **Speichern**.
3. Dauer `120`, Kategorie `Arbeit` → **Speichern**.
4. **Wochenübersicht** → Ziel `3` → **Ziel speichern**.
5. Die Wochenübersicht ansehen.

Erwartetes Ergebnis:

| Anzeige | Wert |
|---|---|
| Gelernt | `0:45 h` |
| Wochenziel | `3:00 h` |
| Noch offen | `2:15 h` |
| Fortschritt | `25 %`, Balken zu einem Viertel gefüllt |
| Zielvergleich | „Gelernt 0:45 Stunden von 3:00 Stunden, noch offen 2:15 Stunden.“ |
| Lernzeit je Modul | Mathematik 45 Minuten |
| Zeit je Kategorie | Lernen 45, Arbeit 120, Freizeit 0, Sonstiges 0 Minuten |

Die 120 Minuten Arbeit zählen nicht zum Wochenziel. Nach dem Schließen und erneuten Starten
sind alle Werte wieder da.

## Datenhaltung und Datensicherung

- Alle Daten liegen in **einer** SQLite-Datei: `lernzeit.db` im Projektordner (neben
  `README.md`). Die Anwendung bestimmt den Ort aus ihrem eigenen Speicherort, nicht aus dem
  aktuellen Arbeitsverzeichnis.
- Jede Änderung wird sofort gespeichert und bleibt nach dem Schließen und Neustarten
  erhalten.
- Die Datei ist über `*.db` in `.gitignore` von der Versionsverwaltung ausgeschlossen.
  Persönliche Daten gelangen so nicht in das Repository.
- **Datensicherung:** Die Anwendung schließen und dann die Datei kopieren, z. B.

  ```powershell
  Copy-Item lernzeit.db lernzeit-sicherung.db
  ```

  Während die Anwendung läuft, sollte die Datei nicht kopiert, verschoben oder geändert
  werden.
- Wer mit leeren Daten testen möchte, startet am besten eine **eigene Kopie** des
  Projektordners. Dort entsteht eine eigene `lernzeit.db`; die bisherigen Daten bleiben
  unberührt.

## Automatisierte Tests

Im Projektordner:

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

- Der Lauf dauert je nach Rechner etwa 20 bis 70 Sekunden.
- **Vollständig erfolgreich** ist er nur, wenn alle drei Bedingungen erfüllt sind
  (Stand 10.12.2026):
  1. Am Ende steht `Ran 213 tests in …`.
  2. Die letzte Zeile lautet genau `OK`, ohne Zusatz in Klammern.
  3. Kein Test ist fehlgeschlagen und keiner übersprungen.
- `FAILED (failures=…)` oder `FAILED (errors=…)` bedeutet, dass mindestens ein Test
  fehlgeschlagen ist; die Ausgabe nennt den Test.
- `OK (skipped=…)` heißt: Die ausgeführten Tests sind bestanden, die übersprungenen aber
  nicht geprüft. Das ist **kein** vollständiger Nachweis aller 213 Tests.
- Die Oberflächentests erzeugen echte Tk-Fenster; einige erscheinen kurz auf dem
  Bildschirm. Dafür ist eine Windows-Sitzung mit Bildschirm nötig. Kann Tk kein Fenster
  öffnen, werden diese Tests übersprungen und die Ausgabe nennt sie mit `skipped`.
- Die Tests benutzen eine Datenbank im Arbeitsspeicher oder in einem temporären Ordner.
  Die eigene `lernzeit.db` wird dabei nicht verändert.
- Die automatisierten Tests prüfen Logik, Speicherung und Oberfläche. Sie ersetzen nicht
  die Abnahmetests durch Menschen (#28); die Ergebnisse der bisherigen Läufe
  stehen in den [Testläufen](docs/testing/testlaeufe.md). *Seit 16.12.2026:* Die
  Abnahmetests (65 von 65 bestanden) stehen in den
  [Akzeptanztests](docs/testing/akzeptanztests.md), die Zusammenfassung aller Prüfungen
  im [Testbericht](docs/testing/testbericht.md).

## Codeprüfung mit Ruff

Ruff ist ein Entwicklungswerkzeug (Linter) und wird einmal installiert:

```powershell
py -3.9 -m pip install ruff==0.17.6
```

Prüfung im Projektordner mit zwei Befehlen:

```powershell
py -3.9 -m ruff check src tests
py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py werkzeuge/nfr02_testdaten.py werkzeuge/nfr02_messung.py
```

- Der **erste Befehl** ist die eigentliche Codeprüfung: Er prüft alle Python-Dateien in
  `src/` und `tests/` (Stand 10.12.2026: 45 Dateien, 25 in `src/` und 20 in `tests/`).
- Der **zweite Befehl** ist eine zusätzliche Prüfung der drei Hilfsskripte in
  `werkzeuge/`: `bilder_erzeugen.py` hat das Anwendungsicon und die Navigationssymbole
  erzeugt, `nfr02_testdaten.py` und `nfr02_messung.py` dienten der Messung von NFR-02
  (*seit #29*; *bis 16.12.2026* nannte der Befehl nur `bilder_erzeugen.py`). Die Skripte
  gehören nicht zur Anwendung und liegen außerhalb des Geltungsbereichs des
  Coding-Standards.

- `All checks passed!` bedeutet: Ruff hat in den geprüften Dateien keinen Verstoß gegen
  die eingestellten Regeln gefunden. Sonst nennt Ruff Datei, Zeile und Regel.
- Die Einstellungen stehen in [`ruff.toml`](ruff.toml) (Python 3.9, höchstens 79 Zeichen
  je Zeile, Regelgruppen E, F, I und W); Regeln und Begründungen im
  [Coding-Standard](docs/coding-standard.md).
- **Hinweis:** `ruff.toml` beschränkt die Prüfung mit `include` auf `src/` und `tests/`.
  Ein Ordnername wie `werkzeuge` im Befehl wird deshalb übergangen
  (`warning: No Python files found under the given path(s)`); nur eine ausdrücklich
  genannte Datei wird geprüft. Welche Dateien Ruff prüft, zeigt
  `py -3.9 -m ruff check --show-files src tests`.

## Projektstruktur

```text
lernzeit-tracker/
├── src/                     Programmcode
│   ├── main.py              Startmodul: öffnet die Datenbank, verbindet die Schichten
│   ├── datenobjekte.py      Datenobjekte Modul, Aktivitaet, Wochenuebersicht
│   ├── oberflaeche/         Oberfläche (Tkinter): hauptfenster, navigation,
│   │   │                    aktivitaet_ansicht, wochenuebersicht_ansicht,
│   │   │                    wochenziel_ansicht, modul_ansicht, dialoge,
│   │   │                    formatierung, gestaltung, bausteine
│   │   └── bilder/          Anwendungsicon und Navigationssymbole (PNG)
│   ├── logik/               Anwendungslogik: module, aktivitaeten, kalenderwoche,
│   │                        wochenziele, wochenauswertung
│   └── speicherung/         SQLite: datenbank und je ein Repository für Module,
│                            Aktivitäten und Wochenziele
├── tests/                   automatisierte Tests (unittest), test_*.py und
│                            oberflaeche_hilfen.py
├── docs/                    Projektdokumentation (siehe unten)
├── werkzeuge/               Hilfsskripte, gehören nicht zur Anwendung:
│                            bilder_erzeugen.py (Icon und Symbole),
│                            nfr02_testdaten.py und nfr02_messung.py (Messung
│                            von NFR-02 in einer Testkopie, #29)
├── ruff.toml                Einstellungen des Linters
├── CHANGELOG.md             Änderungen je Release
├── CLAUDE.md                Projektregeln für das KI-Werkzeug Claude Code
└── README.md                diese Datei
```

Die drei Schichten importieren nur von oben nach unten: Oberfläche → Logik → Speicherung
([ADR-002](docs/architecture/adr-002-schichtenarchitektur.md),
[ADR-004](docs/architecture/adr-004-verfeinerung-der-schichten.md)).

## Projektdokumentation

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
| [adr-004-verfeinerung-der-schichten.md](docs/architecture/adr-004-verfeinerung-der-schichten.md) | ADR-004: Verfeinerung der Schichten (Ansichten, Services, Repositories) |
| [verteilung.md](docs/architecture/verteilung.md) | Verteilungsdiagramm |

### Detailentwurf (`docs/design/`)

| Datei | Inhalt |
|---|---|
| [schnittstellen.md](docs/design/schnittstellen.md) | Methoden der Ansichten, Services und Repositories mit Parametern, Rückgaben und Ausnahmen |
| [klassendiagramm.md](docs/design/klassendiagramm.md) | UML-Klassendiagramm nach ADR-004 |
| [datenmodell.md](docs/design/datenmodell.md) | Datenmodell mit SQLite-Tabellen und ER-Diagramm |
| [ablauf-uc-01.md](docs/design/ablauf-uc-01.md) | Sequenzdiagramm „Aktivität eintragen“ |
| [ablauf-uc-02.md](docs/design/ablauf-uc-02.md) | Sequenzdiagramme „Wochenübersicht anzeigen“ |
| [entwurfsprinzipien.md](docs/design/entwurfsprinzipien.md) | Entwurfsprinzipien und Muster |
| [gestaltungskonzept.md](docs/design/gestaltungskonzept.md) | Gestaltung der Oberfläche: Farben, Schrift, Abstände, Navigation, Dashboard (*seit #74*) |

### Implementierung und Tests

| Datei | Inhalt |
|---|---|
| [coding-standard.md](docs/coding-standard.md) | Coding-Standard, Prüfung mit Ruff, Code-Review-Checkliste |
| [testkonzept.md](docs/testing/testkonzept.md) | Testkonzept: Teststufen, Äquivalenzklassen, Grenzwerte, Testfälle mit IDs |
| [testlaeufe.md](docs/testing/testlaeufe.md) | Protokolle der Testläufe, der Ruff-Prüfungen und der Messung der Qualitätsanforderungen (#29) |
| [akzeptanztests.md](docs/testing/akzeptanztests.md) | Abnahmeprotokoll: 65 Abnahmetests, einer je Akzeptanzkriterium (#28) |
| [testbericht.md](docs/testing/testbericht.md) | Testbericht: Ergebnisse aller Prüfungen, Überdeckung, Befunde, Einschränkungen, Bewertung (#30) |

### Traceability, Versionen und KI-Nutzung

| Datei | Inhalt |
|---|---|
| [traceability.md](docs/traceability.md) | Traceability-Matrix: Anforderungen, Akzeptanzkriterien, Use Cases, Architektur, Entwurf, Code, Tests, Abnahme und Issues; Endstand im Abschnitt [Endstand](docs/traceability.md#endstand-16122026-31) |
| [CHANGELOG.md](CHANGELOG.md) | Änderungen je Release |
| [ki-nutzung.md](docs/ki-nutzung.md) | Offenlegung der KI-Unterstützung |
| [reflexion.md](docs/reflexion.md) | Projektreflexion: was gut lief, was ich anders machen würde, welche Artefakte am meisten geholfen haben; persönliche Erfahrungen von mir, sprachliche Formulierung und Strukturierung mit Unterstützung von ChatGPT (#32) |
| [CLAUDE.md](CLAUDE.md), `docs/agents/` | Projektregeln und Konfiguration für die KI-Werkzeuge |

## Häufige Probleme beim Start

| Problem | Ursache und Lösung |
|---|---|
| `Requested Python version (3.9) not installed` | Python 3.9 fehlt. Installieren wie in [Schritt 1](#schritt-1-python-39-prüfen-oder-installieren); `py -0` zeigt die vorhandenen Versionen. |
| `py` wird nicht erkannt | Der Python-Launcher fehlt. Den Python-Installer erneut ausführen und den Launcher mitinstallieren; danach die PowerShell neu öffnen. |
| `Error while finding module specification for 'src.main' (ModuleNotFoundError: No module named 'src')` | Der Befehl wurde nicht im Projektordner ausgeführt. Mit `cd` in den Ordner wechseln, in dem `README.md` und der Ordner `src` liegen. |
| `No module named ruff` | Ruff ist nicht installiert: `py -3.9 -m pip install ruff==0.17.6`. Zum Starten der Anwendung ist Ruff nicht nötig. |
| `No module named 'tkinter'` oder `_tkinter` fehlt | Python wurde ohne Tkinter installiert. Den Python-Installer erneut ausführen („Modify“) und „tcl/tk and IDLE“ auswählen. |
| `git clone` meldet `Repository not found` oder fragt erneut nach der Anmeldung | Das Repository ist privat. Mit dem GitHub-Konto anmelden, das der Inhaber eingeladen hat, oder eine Projektkopie (Variante B) verwenden. Wer eine ZIP-Datei bekommen hat, braucht `git clone` nicht: Variante A überspringen und mit [Variante B](#schritt-2-projekt-beziehen) weitermachen. |
| `Test-Path .\README.md, .\src` zeigt `False` | Die PowerShell steht nicht im Projektordner, oft eine Ebene zu hoch, weil die ZIP-Datei einen Ordner im Ordner anlegt. Den inneren Ordner `lernzeit-tracker` öffnen und dort die PowerShell starten ([Schritt 3](#schritt-3-in-den-projektordner-wechseln)). |

## Projektverlauf

| Datum | Stand |
|---|---|
| 12.11.2026 | Projektstart: Produktvision und Mindestumfang |
| 22.11.2026 | Release `v0.1` – Anforderungsstand (zwei Nutzergespräche am 20.11.2026) |
| 24.11.2026 | Release `v0.2` – Architektur und technischer Entwurf |
| 06.12.2026 | Release `v0.3` – Detailentwurf und Testkonzept; Modulverwaltung nach ADR-004 |
| 06.–09.12.2026 | Anwendungslogik und Speicherung für REQ-01 bis REQ-07 (#8, #19 bis #24, #49 bis #52) |
| 09.12.2026 | Oberfläche für Module und Aktivitäten (#25), Wochenübersicht, Wochenziel und Löschen (#26) |
| 10.12.2026 | Gestalterische Überarbeitung der Oberfläche (#74); README mit Installation, Start und Bedienung (#27) |
| 11.–14.12.2026 | Abnahmetests: 65 von 65 Akzeptanzkriterien bestanden (#28) |
| 15.–16.12.2026 | Messung der Qualitätsanforderungen NFR-01, NFR-02, NFR-04, NFR-05: alle erfüllt (#29) |
| 16.12.2026 | Testbericht (#30) und Endstand der Traceability-Matrix (#31) |
| 16.12.2026 | Projektreflexion (#32) |
| 16.12.2026 | Persönliche Prüfungen zur Gestaltung der Oberfläche (#74); README nach zwei Fremdtests verbessert und bestätigt (#27) |
| 16.12.2026 | Release `v0.9` – Implementierung, Oberfläche und README; Abschlusskontrolle (#34) |

Einzelheiten stehen im [CHANGELOG](CHANGELOG.md). Geplant sind die Releases `v0.9` und
`v1.0`; die Abgabe ist am 18.12.2026. *Seit 16.12.2026* ist `v0.9` veröffentlicht;
`v1.0` ist der Abgabestand.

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
- **10.12.2026 (#27):** README zur vollständigen Projekt- und Benutzerdokumentation
  ausgebaut: Kurzbeschreibung mit Entwicklungsstand, Funktionsübersicht mit
  Bildschirmfotos aus #74, Systemvoraussetzungen, Installation unter Windows, Start und
  Beenden, Bedienung aller Bereiche, Beispiel, Datenhaltung, Tests, Ruff,
  Projektstruktur, häufige Probleme. ADR-004 in der Dokumentenübersicht ergänzt.
  **Ersetzt** sind die überholten Abschnitte „Stand“ (Verlauf vom 12.11. bis 03.12.2026,
  der noch „Es gibt noch keinen Programmcode“ bzw. nur Teile von REQ-01 beschrieb),
  „Technischer Entwurf“, „Implementierung“ (`src/` „bisher Anwendungslogik und
  Speicherung für einen Teil von REQ-01“) und die nach Issues gegliederte Kurzbedienung
  aus #25, #26 und #74 einschließlich der früheren Stände „noch nicht startbar“ und
  „folgen mit #26“. Ihr Inhalt ist in den Abschnitten „Projektverlauf“, „Bedienung“ und
  „Projektstruktur“ aufgegangen; der frühere Wortlaut steht in der Git-Historie
  (`README.md` auf `b831eee`). Die Angaben zu „Geplant“ in den Tabellen des
  Detailentwurfs sind entfernt, weil die Entwürfe umgesetzt sind.
- **10.12.2026 (#27, nach dem Review durch ChatGPT):** Ruff-Prüfung in zwei eindeutige
  Befehle getrennt (`src tests` und zusätzlich das Hilfsskript); *bis dahin* stand dort
  `py -3.9 -m ruff check src tests werkzeuge` mit einem Hinweis, dass `werkzeuge/`
  übergangen wird. Im Abschnitt „Automatisierte Tests“ die Bedingungen für einen
  vollständig erfolgreichen Lauf ergänzt (213 Tests, `OK` ohne Zusatz, nichts
  übersprungen).
- **16.12.2026 (#31):** Entwicklungsstand auf den 16.12.2026 aktualisiert; *bis dahin*
  endete er mit „System- und Abnahmetests (#28) und die Messung der
  Qualitätsanforderungen (#29) stehen noch aus.“ Hinweise auf Abnahmetests und
  Testbericht im Abschnitt „Automatisierte Tests“; zweiter Ruff-Befehl um die beiden
  Messskripte aus #29 ergänzt (am 16.12.2026 mit `All checks passed!` geprüft);
  Projektstruktur um die Messskripte in `werkzeuge/` ergänzt; Abnahmeprotokoll und
  Testbericht in der Dokumentenübersicht; Projektverlauf bis zum 16.12.2026. Kein
  Release als veröffentlicht angegeben, das es noch nicht gibt. Am selben Tag von mir
  persönlich geprüft und bestätigt.
- **16.12.2026 (#32):** Projektreflexion im Entwicklungsstand, in der Dokumentenübersicht
  und im Projektverlauf ergänzt. Die persönlichen Erfahrungen in der Reflexion stammen von
  mir; ChatGPT hat mich bei der sprachlichen Formulierung und Strukturierung unterstützt.
  Die Reflexion habe ich am selben Tag persönlich geprüft und bestätigt.
- **16.12.2026 (#27, nach dem ersten Fremdtest):** Installationsweg mit ZIP-Datei
  verdeutlicht: In Schritt 2 steht, dass bei einer bereitgestellten ZIP-Datei Variante A
  übersprungen wird; Variante B beschreibt das Entpacken und den inneren Ordner; Schritt 3
  erklärt, wie man die PowerShell direkt im entpackten Projektordner öffnet, mit Kontrolle
  über `Test-Path`. Unter „Häufige Probleme“ die Zeile zu `Repository not found` ergänzt
  und eine Zeile zu `Test-Path` neu. Bisherige Texte bleiben erhalten.
- **16.12.2026 (#74):** Bei den Systemvoraussetzungen ergänzt, dass Fenstergrößen unter
  der Mindestgröße (z. B. durch Windows-Snap) nicht unterstützt werden.
- **16.12.2026 (#27, nach dem zweiten Fremdtest):** Eine zweite fremde Person hat die
  Anwendung mit dem verbesserten README ohne Hilfe gestartet. Projektverlauf ergänzt;
  Installationsschritte unverändert.
- **16.12.2026 (#34):** Entwicklungsstand und Projektverlauf um das Release `v0.9` und den
  vorgesehenen Abgabestand `v1.0` ergänzt; die bisherigen Sätze zu den geplanten Releases
  bleiben als Verlauf.
