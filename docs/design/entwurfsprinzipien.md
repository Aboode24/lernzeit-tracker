# Entwurfsprinzipien und Muster

**Stand:** 03.12.2026 (Paket 6; am selben Tag nach Prüfung mit ChatGPT korrigiert)

Dieses Dokument erläutert, welche Entwurfsprinzipien der Lernzeit-Tracker anwendet und
welches Muster er verwendet. Grundlage sind Kursbuch Kap. 4.1 (S. 135–140) und die Folien
zu Designprinzipien. Die Aufgabenstellung verlangt dafür eine kurze Erläuterung im
Detailentwurf.

**Wichtig zum Stand:** Am 03.12.2026 sind nur Teile der Modulverwaltung (REQ-01) in
`src/anwendungslogik.py` und `src/speicherung.py` implementiert. Die Codebelege beziehen
sich auf diese Funktionen. Alles andere ist im [Schnittstellenentwurf](schnittstellen.md)
geplant; dort wird ein Prinzip nur **angestrebt**, nicht nachgewiesen. Jeder Abschnitt
nennt deshalb auch die Einschränkungen.

## Überblick

| Prinzip | Kurz | Stand |
|---|---|---|
| [Modularität](#modularität) | Vier Python-Module mit je einer Aufgabe | zwei Module umgesetzt, zwei geplant |
| [Separation of Concerns](#separation-of-concerns) | Oberfläche, Regeln und Datenzugriff getrennt | im vorhandenen Code eingehalten, mit einer bewussten Ausnahme |
| [Information Hiding](#information-hiding) | SQL und interne Hilfsfunktionen bleiben im Modul | im vorhandenen Code eingehalten |
| [Lose Kopplung](#lose-kopplung) | Abhängigkeiten nur von oben nach unten, wenige Funktionen | eingehalten; ohne Abstraktion zwischen den Schichten |
| [Hohe Kohäsion](#hohe-kohäsion) | Jedes Modul, jede Funktion hat eine Aufgabe | eingehalten; `anwendungslogik.py` wird größer werden |
| [DRY](#dry--dont-repeat-yourself) | Jede Regel an einer Stelle im Python-Code | eingehalten; Regeln bewusst zusätzlich in SQLite |
| [KISS](#kiss--keep-it-simple-stupid) | Funktionen statt Klassen, Standardbibliothek | eingehalten |

Die Abstraktion, das sechste Prinzip der Folien, ist hier nicht eigens aufgeführt. Sie
zeigt sich in den Schnittstellen: Eine Funktion wie `module_laden` liefert Module als
`(modul_id, name)`, ohne dass der Aufrufer die SQL-Abfrage kennen muss.

## Verwendetes Muster: Drei-Schichten-Architektur

Der Lernzeit-Tracker folgt der Schichtenarchitektur aus Kursbuch Kap. 3.3.3 (S. 94–97)
mit drei Schichten ([ADR-002](../architecture/adr-002-schichtenarchitektur.md)):

| Schicht im Kursbuch | Datei | Aufgabe |
|---|---|---|
| Presentation Layer | `src/oberflaeche.py` (geplant) | Eingaben entgegennehmen, Ergebnisse und Meldungen anzeigen |
| Business Logic Layer | `src/anwendungslogik.py` | Eingaben prüfen, Wochen bestimmen, Zielvergleich berechnen |
| Data Access Layer | `src/speicherung.py` | Daten in SQLite speichern und laden, Summen abfragen |

- **Regel:** Jede Schicht ruft nur die Schicht direkt darunter auf. Die Oberfläche greift
  nie auf `speicherung.py` zu.
- **Startmodul:** `src/main.py` (geplant) gehört zu keiner Schicht. Es öffnet die
  Datenbank und startet die Oberfläche (Entscheidung S-7).
- **Darstellung:** [Komponentendiagramm](../architecture/uebersicht.md#komponentendiagramm)
  und Moduldiagramm (seit 05.12.2026 ersetzt durch das [Klassendiagramm](klassendiagramm.md)
  nach ADR-004; dieses Dokument wird in #16 angepasst).

Die Schichtenarchitektur ist ein **Architekturmuster**. Bislang ist sie das einzige
verwendete Muster. Weitere Entwurfsmuster, z. B. Observer, Strategy oder Factory, sind im
Entwurf derzeit weder nachgewiesen noch erforderlich. Auch das Architekturmuster MVC wird
nicht verwendet: Die
geplanten Tkinter-Ereignisfunktionen in `oberflaeche.py` übernehmen Anzeige (View) und
Steuerung (Controller) gemeinsam; diese beiden Teile sind nicht getrennt.

## Modularität

**Erklärung:** Das System wird in kleinere, möglichst unabhängige Module zerlegt, die je
eine bestimmte Funktionalität kapseln (Kursbuch Kap. 4.1.1).

**Codebeleg:**

- `src/anwendungslogik.py` enthält die fachlichen Funktionen der Modulverwaltung:
  `modulname_pruefen`, `modul_anlegen`, `modul_umbenennen`, `module_laden`.
- `src/speicherung.py` enthält die Datenbankfunktionen: `modultabelle_anlegen`,
  `modul_speichern`, `modulname_aendern`, `module_laden`.
- Die Tests liegen getrennt in `tests/test_anwendungslogik.py`. `src/` und `tests/` sind
  Python-Pakete (`__init__.py`).

**Nutzen:** Jedes Modul lässt sich einzeln lesen, ändern und testen. Die Aufgabenstellung
verlangt ausdrücklich Code, der nicht als Monolith in einer Datei steht.

**Einschränkungen:** `main.py` und `oberflaeche.py` existieren noch nicht. Die Zerlegung
in vier Module ist bisher nur entworfen (Moduldiagramm, seit 05.12.2026
[Klassendiagramm](klassendiagramm.md)).

## Separation of Concerns

**Erklärung:** Jeder Teil des Systems hat eine klar abgegrenzte Verantwortung. So können
Teile unabhängig verstanden, geändert und getestet werden (Kursbuch Kap. 4.1.3). Die
Schichtenarchitektur ist dafür das Beispiel aus dem Kursbuch.

**Codebeleg:**

- SQL-Befehle stehen nur in `src/speicherung.py`. `src/anwendungslogik.py` enthält kein
  SQL; `modulname_pruefen` arbeitet nur mit dem übergebenen Text.
- `modul_anlegen` (Anwendungslogik) prüft zuerst den Namen mit `modulname_pruefen` und
  übergibt das Speichern an `speicherung.modul_speichern`.

**Nutzen:** Die Regeln für den Modulnamen sind ohne Datenbank und ohne Fenster prüfbar.
Die drei Unit-Tests in `TestModulname` brauchen keine Datenbankverbindung.

**Einschränkungen:**

- Die Regel „Modulname nicht doppelt“ (E14) ist eine fachliche Regel, wird aber in der
  Speicherung geprüft (`speicherung._modulname_verfuegbar_pruefen`). Grund: Prüfen und
  Einfügen müssen in derselben Transaktion (`BEGIN IMMEDIATE`) stehen, damit nicht zwei
  Vorgänge gleichzeitig denselben Namen eintragen. Das Kursbuch ordnet der Datenzugriffs-
  schicht auch die Konsistenz der Daten zu (Kap. 3.3.3).
- Die Bedingungen in SQLite (geplant im [Datenmodell](datenmodell.md)) wiederholen
  einige Regeln als Absicherung. Maßgeblich für die Meldungen an die Lernenden bleibt die
  Prüfung in der Anwendungslogik.

## Information Hiding

**Erklärung:** Ein Modul verbirgt seine inneren Abläufe und zeigt nach außen nur, was
andere Module brauchen (Kursbuch Kap. 4.1.4).

**Codebeleg:**

- `speicherung._modulname_verfuegbar_pruefen` beginnt mit einem Unterstrich und ist damit
  als intern gekennzeichnet. `anwendungslogik.py` importiert nur `modul_speichern`,
  `modulname_aendern` und `module_laden`.
- Tabellen- und Spaltennamen sowie SQL-Abfragen kennt nur `speicherung.py`. Die
  Anwendungslogik erhält Ergebnisse als Python-Werte, z. B. `module_laden` als Liste von
  `(modul_id, name)`.
- Geplant: Die Oberfläche hält ihren Zustand in den internen Modulvariablen
  `_verbindung` und `_angezeigter_montag` (S-6); ihre Ereignisfunktionen beginnen mit
  einem Unterstrich.

**Nutzen:** Ändert sich eine Tabelle oder eine Abfrage, muss nur `speicherung.py`
angepasst werden, solange Signaturen und Rückgaben gleich bleiben.

**Einschränkungen:**

- Der Unterstrich ist in Python nur eine Vereinbarung; der Zugriff wird nicht verhindert.
- Die Datenbankverbindung wird durch alle Schichten gereicht (S-1). Die Oberfläche
  kennt damit das Verbindungsobjekt, auch wenn sie es nicht selbst benutzt.
- Die Integrationstests prüfen das Ergebnis teilweise mit eigenen SQL-Abfragen, z. B.
  `SELECT name FROM modul` in `test_doppelter_modulname`. Das ist nach dem
  [Coding-Standard](../coding-standard.md) erlaubt, um den Zustand der Datenbank zu
  prüfen. Die Tests hängen dadurch aber vom Tabellenaufbau ab.

## Lose Kopplung

**Erklärung:** Module sollen möglichst wenig voneinander abhängen (Kursbuch Kap. 4.1.5).

**Codebeleg:**

- Die Abhängigkeit läuft nur in eine Richtung: `anwendungslogik.py` importiert aus
  `speicherung.py`; `speicherung.py` importiert nichts aus dem Projekt.
- `anwendungslogik.py` nutzt nur drei Funktionen aus `speicherung.py`.
- Die Verbindung wird als Parameter übergeben (`modul_anlegen(verbindung, name)`), statt
  sie im Modul fest zu öffnen (S-1). Die Tests übergeben deshalb eine Datenbank im
  Arbeitsspeicher (`sqlite3.connect(":memory:")`).
- Geplant: Die Funktionen sind im Komponentendiagramm zu acht schmalen Schnittstellen
  gebündelt, z. B. „Moduldaten“ und „Wochenzieldaten“ ([Schnittstellenentwurf](schnittstellen.md#schnittstellen-im-komponentendiagramm)).

**Nutzen:** Eine Änderung in der Speicherung wirkt sich nicht auf die Oberfläche aus.
Tests können eine eigene Datenbank verwenden, ohne die Datei `lernzeit.db` zu berühren.

**Einschränkungen:** Die Anwendungslogik hängt direkt vom konkreten Modul
`speicherung.py` ab. Eine Abstraktion dazwischen, wie sie das Dependency Inversion
Principle (SOLID, Kursbuch Tab. 4.1) vorsieht, gibt es nicht. Ich verzichte darauf, weil
es nur eine Speicherart gibt und die App klein ist (KISS).

## Hohe Kohäsion

**Erklärung:** Die Aufgaben innerhalb eines Moduls oder einer Funktion gehören eng
zusammen. Nach dem Single Responsibility Principle soll es nur einen Grund für eine
Änderung geben (Kursbuch Kap. 4.1.5).

**Codebeleg:**

- `speicherung.py` hat nur eine Aufgabe: Datenzugriff auf SQLite.
- `modulname_pruefen` prüft nur den Namen und gibt ihn bereinigt zurück; sie speichert
  nichts. `modul_speichern` speichert nur; die Prüfung auf Doppelnamen ist in die
  eigene Funktion `_modulname_verfuegbar_pruefen` ausgelagert.

**Nutzen:** Funktionen sind kurz und einzeln testbar. Bei einer Änderung, z. B. der
Längengrenze für Modulnamen (E14), ist klar, welche Funktion betroffen ist.

**Einschränkungen:** `anwendungslogik.py` wird nach dem Entwurf 16 Funktionen für
Module, Aktivitäten, Wochenziele und die Wochenübersicht enthalten. Das ist weiterhin eine
Schicht mit einer Aufgabe, aber das Modul wird umfangreicher. Eine Aufteilung in mehrere
Dateien ist nicht geplant.

## DRY – Don’t Repeat Yourself

**Erklärung:** Jedes Wissen und jede Regel soll im System genau eine eindeutige
Darstellung haben (Kursbuch Kap. 4.1.6).

**Codebeleg:**

- `modulname_pruefen` wird von `modul_anlegen` und von `modul_umbenennen` aufgerufen.
  Die Regel für Modulnamen steht damit nur einmal im Code.
- `_modulname_verfuegbar_pruefen` wird von `modul_speichern` und `modulname_aendern`
  genutzt. Der Parameter `eigene_modul_id` sorgt dafür, dass beim Umbenennen das Modul
  selbst nicht als Doppelname zählt.
- Geplant: die Konstante `KATEGORIEN` als einzige Quelle der vier Kategorien in Python.

**Nutzen:** Ändert sich eine Regel, wird sie an einer Stelle angepasst.

**Einschränkungen:**

- Die Kategorien und die Grenzen (z. B. 1440 Minuten, 50 Zeichen) stehen nach dem
  [Datenmodell](datenmodell.md) zusätzlich in den CHECK-Bedingungen von SQLite. Das ist
  eine bewusste Wiederholung zur Absicherung. `speicherung.py` kann `KATEGORIEN` nicht aus
  `anwendungslogik.py` importieren, ohne gegen die Aufrufrichtung zu verstoßen. Ändert
  sich eine Regel, müssen beide Stellen angepasst werden.
- In `tests/test_anwendungslogik.py` wiederholen fünf Tests den Aufbau der Datenbank
  (`sqlite3.connect(":memory:")` und `modultabelle_anlegen`). Das kann bei der
  Überarbeitung der Tests in eine gemeinsame `setUp`-Methode verschoben werden.

## KISS – Keep it Simple, Stupid

**Erklärung:** Die Lösung soll so einfach wie möglich bleiben. DRY darf nicht zu
unnötiger Abstraktion führen (Kursbuch Kap. 4.1.6, Folie „DRY vermeidet Redundanz – KISS
verhindert Über-Abstraktion“).

**Codebeleg:**

- Module mit Funktionen statt Klassen (ADR-002); `src/` enthält keine Klasse.
- `module_laden` liefert eine einfache Liste von Tupeln. Geplant: Die Wochenübersicht ist
  ein `dict` mit festen Schlüsseln statt einer eigenen Klasse (S-4).
- Nur die Standardbibliothek (`sqlite3`, geplant `tkinter`, `datetime`), kein
  Datenbank-Framework (ADR-001, ADR-003).

**Nutzen:** Der Code bleibt für mich als Anfänger lesbar und vollständig erklärbar. Es
gibt keine Installation zusätzlicher Pakete.

**Einschränkungen:** Die geplanten Modulvariablen der Oberfläche (S-6) sind ein globaler
Zustand. Der Zustand ist damit weniger klar abgegrenzt, als es eine Klasse wäre.
`anwendungslogik.module_laden` reicht den Aufruf nur an die Speicherung weiter; diese
Zwischenfunktion ist nötig, damit die Oberfläche die Speicherung nicht direkt aufruft.

## Zusammenfassung

Der Entwurf setzt die Prinzipien über die Aufteilung in Schichten und Module um, nicht
über Klassen. Im vorhandenen Code der Modulverwaltung sind Separation of Concerns,
Information Hiding, lose Kopplung, Kohäsion und DRY nachvollziehbar. Für die geplanten
Teile (Oberfläche, Aktivitäten, Wochenziele) zeigt sich erst bei der Umsetzung, ob die
Prinzipien eingehalten werden. Das prüfe ich im Code-Review (ADR-002) und mit dem
[Coding-Standard](../coding-standard.md).
