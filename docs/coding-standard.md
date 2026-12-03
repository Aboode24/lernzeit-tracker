# Coding-Standard

**Stand:** 03.12.2026 (Paket 6; am selben Tag nach Prüfung mit ChatGPT korrigiert: Tests,
SQL in Tests, Kopfkommentar, Entscheidung für Ruff; Ruff am 03.12.2026 eingerichtet und
vorhandener Code angepasst). Festgelegt für den gesamten Python-Code in `src/` und
`tests/`.

Die Aufgabenstellung verlangt einen festgelegten Coding-Standard, der dokumentiert und nach
Möglichkeit per Linter geprüft wird. Nach Kursbuch Kap. 10.2.12 übernehme ich dafür einen
bestehenden Standard, PEP 8, und lege hier nur ergänzend fest, was ein Werkzeug nicht
prüfen kann, z. B. fachliche Namen und Kommentare.

**Geltung:** Neue Funktionen schreibe ich ab sofort nach diesem Standard. Der vorhandene
Code ist am 03.12.2026 auf dem Branch `codequalitaet-und-ruff` angepasst worden (siehe
[Abweichungen im vorhandenen Code](#abweichungen-im-vorhandenen-code)).

## 1. Grundlage

| Regel | Festlegung | Quelle |
|---|---|---|
| Python-Version | Python 3.9; keine Sprachmittel neuerer Versionen, z. B. kein `int \| None` und kein `match` | ADR-001 |
| Stil | PEP 8 | Kursbuch Kap. 5.3, 10.2.12 |
| Docstrings | PEP 257 | Kursbuch Kap. 5.2.3; Folie 37 (Implementierung) |
| Sprache | Fachliche Namen, Kommentare, Docstrings und Fehlermeldungen auf Deutsch | eigene Festlegung |

## 2. Formatierung

- **Einrückung:** 4 Leerzeichen je Ebene, keine Tabulatoren.
- **Zeilenlänge:** höchstens 79 Zeichen für Code, höchstens 72 Zeichen für Kommentare und
  Docstrings (Kursbuch Kap. 5.3.1). Lange Ausdrücke werden innerhalb von Klammern
  umbrochen, nicht mit `\`.
- **Leerzeilen:** zwei Leerzeilen vor jeder Funktion und Klasse auf oberster Ebene, eine
  Leerzeile zwischen Methoden einer Testklasse. Innerhalb einer Funktion höchstens eine
  Leerzeile am Stück.
- **Leerzeichen:** keine Leerzeichen am Zeilenende und keine Zeilen, die nur aus
  Leerzeichen bestehen. Ein Leerzeichen um Zuweisungen und Vergleiche, keins innerhalb von
  Klammern.
- **Dateiende:** Jede Datei endet mit einem Zeilenumbruch. Kodierung UTF-8.

## 3. Importe

- Ganz oben in der Datei, direkt nach dem Kopfkommentar.
- PEP 8 ordnet Importe in Gruppen: Standardbibliothek, fremde Pakete, eigene Module.
  Fremde Pakete gibt es hier nicht (ADR-001). Es bleiben zwei Gruppen: zuerst die
  Standardbibliothek, nach einer Leerzeile die eigenen Module. Innerhalb einer Gruppe
  alphabetisch. Nach den Importen folgen zwei Leerzeilen.
- Ein Modul je `import`-Zeile: `import sqlite3` und `import unittest` in zwei Zeilen, nicht
  `import sqlite3, unittest` (Kursbuch Kap. 5.3.1). Mehrere Namen aus einem Modul in einer
  `from`-Zeile sind erlaubt: `from typing import List, Optional`.
- **In `src/`:** eigene Module relativ importieren, wie im vorhandenen Code:
  `from .speicherung import modul_speichern`.
- **In `tests/`:** einheitlich absolut über das Paket: `from src.anwendungslogik import
  modul_anlegen`. Nicht in derselben Datei zusätzlich `from src import anwendungslogik`
  verwenden.
- Kein `from modul import *`. Ein Alias (`as`) nur, wenn zwei Namen sonst gleich wären,
  z. B. `module_laden as gespeicherte_module_laden` in `anwendungslogik.py`.
- Keine ungenutzten Importe.

## 4. Namen

| Element | Schreibweise | Beispiel |
|---|---|---|
| Module (Dateien) | snake_case, Kleinbuchstaben | `anwendungslogik.py` |
| Funktionen | snake_case: Objekt und Verb im Infinitiv | `modul_anlegen`, `dauer_pruefen` |
| Interne Funktionen und Modulvariablen | mit führendem Unterstrich | `_modulname_verfuegbar_pruefen`, `_angezeigter_montag` |
| Variablen und Parameter | snake_case, Substantiv | `modul_id`, `dauer_minuten` |
| Wahrheitswerte | Zustand als Adjektiv oder Partizip | `ziel_erreicht` |
| Konstanten | Großbuchstaben mit Unterstrich, am Anfang des Moduls | `KATEGORIEN`, `DATENBANKDATEI` |
| Testklassen | `Test` + Bereich in PascalCase | `TestModulUmbenennen` |
| Testmethoden | `test_` + erwartetes Verhalten | `test_umbenennen_doppelter_name` |
| Tabellen und Spalten (SQL) | snake_case, Singular | `aktivitaet`, `dauer_minuten` |

- **Fachliche Begriffe auf Deutsch**, wie in Anforderungen und Glossar (Modul, Aktivität,
  Wochenziel, Kategorie). Umlaute und ß werden in Namen ersetzt: `ae`, `oe`, `ue`, `ss`
  (`aendern`, `pruefen`). In Texten für die Lernenden bleiben die Umlaute erhalten.
- **Aussagekräftig statt abgekürzt:** `verbindung` statt `con`, `modul_id` statt `mid`.
  Einbuchstabige Namen nur als kurze Schleifenvariable.
- **Einheit im Namen,** wenn ein Wert eine Einheit hat: `dauer_minuten`, `ziel_minuten`.
- **Reihenfolge:** Das Kursbuch empfiehlt im Englischen Verb und Substantiv
  (`calculate_total`, Kap. 5.3.2.2). Auf Deutsch steht wie im Schnittstellenentwurf das
  Objekt vorn und das Verb im Infinitiv hinten (`wochenziel_festlegen`).
- Die Funktionsnamen und Signaturen aus dem [Schnittstellenentwurf](design/schnittstellen.md)
  sind verbindlich.

## 5. Typangaben

- Jede Funktion in `src/` hat Typangaben für alle Parameter und für die Rückgabe, auch
  `-> None`.
- Schreibweise für Python 3.9 aus dem Modul `typing`: `Optional[int]`, `List[...]`,
  `Tuple[...]`, `Dict[...]`, `Any`. `Connection` aus `sqlite3`, `date` aus `datetime`.
- Die Typen entsprechen dem Schnittstellenentwurf.

```python
from datetime import date
from sqlite3 import Connection
from typing import Optional


def wochenziel_laden(verbindung: Connection, montag: date) -> Optional[int]:
    ...
```

## 6. Kopfkommentar und Docstrings

**Kopfkommentar (Modul-Docstring):** Für die einzelnen Dateiarten gilt:

| Dateien | Kopfkommentar |
|---|---|
| `src/*.py` mit Inhalt | **Pflicht:** Modul-Docstring mit Beschreibung, wie unten |
| leere `__init__.py` in `src/` und `tests/` | nicht verlangt |
| `tests/*.py` | nicht verlangt; der Dateiname `test_<modul>.py` nennt das getestete Modul. Steht doch ein Modul-Docstring am Anfang, enthält er nur eine Beschreibung. |
| `docs/design/diagramme_erzeugen.py` | Hilfsskript, gehört nicht zur Anwendung und nicht zum Geltungsbereich dieses Standards (`src/` und `tests/`). Sein vorhandener Modul-Docstring beschreibt Zweck, erzeugte Dateien und Aufruf; das bleibt so. |

In keiner Datei werden Autor oder Erstellungsdatum angegeben.

Der Modul-Docstring einer Datei in `src/` nennt, was das Modul tut und zu welcher Schicht
es gehört. Die Aufgabenstellung verlangt
Dokumentation an öffentlichen Schnittstellen; der Projektfahrplan sieht dafür Docstrings an
allen öffentlichen Funktionen vor. Das Kursbuch empfiehlt im Modulkopf zusätzlich Autor
und Erstellungsdatum (Kap. 5.2.4). Diese Angaben nehme ich nicht auf: Wer eine Datei wann
angelegt und geändert hat, zeigt die Git-Historie zuverlässig, und nachträglich eingesetzte
Daten könnten falsch sein.

```python
"""Datenspeicherung des Lernzeit-Trackers.

Speichert und lädt Module, Aktivitäten und Wochenziele in SQLite.
Einzige Schicht mit SQL-Befehlen (ADR-002, ADR-003).
"""
```

**Docstrings für öffentliche Funktionen** (Name ohne Unterstrich) nach PEP 257:

- Erste Zeile: ein kurzer Satz, was die Funktion tut, mit Punkt am Ende.
- Danach eine Leerzeile und, soweit vorhanden, die Abschnitte `Parameter:`,
  `Rückgabe:` und `Ausnahmen:`.
- Bezug zu Regeln oder Anforderungen mit ID, z. B. `(E14)` oder `(REQ-01)`.

```python
def module_laden(verbindung: Connection) -> List[Tuple[int, str]]:
    """Lädt alle Module in der Reihenfolge des Anlegens.

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung.

    Rückgabe:
        Liste von (modul_id, name), sortiert nach modul_id.
    """
```

Interne Funktionen erhalten einen Docstring, wenn ihr Zweck nicht aus dem Namen klar ist.
Testmethoden brauchen keinen Docstring; der Name beschreibt das erwartete Verhalten.

## 7. Kommentare

- Kommentare erklären, **warum** etwas so gelöst ist, nicht was die Zeile tut.
- Verweis auf Regeln mit ID, z. B. `# E13: keine Aktivitäten für künftige Tage`.
- Kein auskommentierter Code und keine veralteten Kommentare.

## 8. Fehlerbehandlung

- Ungültige Eingaben lösen in Anwendungslogik und Speicherung `ValueError` mit einer
  verständlichen deutschen Meldung aus, z. B. `"Bitte gib einen Modulnamen ein."`
  (Schnittstellenentwurf, Grundsatz 4).
- Die Oberfläche fängt `ValueError` ab und zeigt die Meldung an. Andere Fehler werden
  nicht still verschluckt.
- Kein leeres `except:` und kein `except Exception:` ohne erneutes Auslösen.
- Erwartete, fachlich erklärbare Verletzungen von Datenbankbedingungen übersetzt
  `speicherung.py` gezielt in einen `ValueError` mit verständlicher Meldung, z. B. ein
  nicht vorhandenes Modul (Entscheidung T-4 im [Datenmodell](design/datenmodell.md)).
  Unerwartete Datenbankfehler werden nicht pauschal in einen `ValueError` umgewandelt und
  nicht verschluckt.
- Schreibvorgänge stehen in `with verbindung:`, damit bei einem Fehler nichts halb
  gespeichert wird.

## 9. SQL

- Im Anwendungscode steht SQL nur in `src/speicherung.py` (ADR-002).
- In Integrationstests sind gezielte SQL-Abfragen erlaubt, um den Zustand der Datenbank zu
  prüfen, z. B. `SELECT name FROM modul`. Auch dort werden Werte als Parameter übergeben.
- **Werte immer als Parameter** mit Platzhalter `?` übergeben:
  `verbindung.execute("UPDATE modul SET name = ? WHERE modul_id = ?", (neuer_name,
  modul_id))`. Werte werden nie mit f-Strings, `format` oder `+` in den SQL-Text
  eingesetzt.
- SQL-Schlüsselwörter in Großbuchstaben, Tabellen und Spalten wie im
  [Datenmodell](design/datenmodell.md).
- Mehrzeiliges SQL in dreifachen Anführungszeichen, eingerückt wie der umgebende Code.
- Jede Verbindung schaltet die Fremdschlüsselprüfung mit `PRAGMA foreign_keys = ON` ein
  (geplant in `verbindung_oeffnen`).

## 10. Tests

- Werkzeug: `unittest` aus der Standardbibliothek. Testbefehl:
  `py -3.9 -m unittest discover -s tests -t . -v`.
- Dateien `tests/test_<modul>.py`, Klassen `Test<Bereich>`, Methoden `test_<verhalten>`.
- Jeder Test prüft ein Verhalten. Bezieht er sich auf ein Akzeptanzkriterium, steht die ID
  als Kommentar über dem Test, z. B. `# AC-02.4`.
- **Unit-Tests** prüfen Funktionen ohne Datenbank, z. B. `modulname_pruefen`.
- **Integrationstests** verwenden normalerweise eine Datenbank im Arbeitsspeicher
  (`":memory:"`). Jeder Test schließt seine Verbindung (`self.addCleanup`).
- **Persistenztests für REQ-06** müssen prüfen, ob Daten nach dem Schließen und erneuten
  Öffnen erhalten bleiben. Dafür ist eine temporäre Datenbankdatei ausdrücklich erlaubt
  und erforderlich, z. B. in einem Ordner aus `tempfile.TemporaryDirectory()`, der nach
  dem Test gelöscht wird.
- Die produktive Datei `lernzeit.db` darf durch Tests weder angelegt noch verändert
  werden.
- Datumsabhängige Tests übergeben ein festes Datum als `heute` (S-3), nicht
  `date.today()`.
- Für Fehlermeldungen `assertRaisesRegex`; für Grenzwerte beide Seiten testen (z. B. 1440
  und 1441 Minuten).
- Für Tests gelten Formatierung, Importe und Namen dieses Standards; Docstrings und
  Typangaben sind in Tests nicht verlangt.

## 11. Prüfung mit Ruff

**Entscheidung CS-1 vom 03.12.2026:** Als Linter wird Ruff verwendet. Ruff ist
ausschließlich ein Entwicklungswerkzeug. Die Anwendung braucht Ruff nicht zum Laufen; es
ist keine Laufzeitabhängigkeit.

### Installation und Prüfbefehl

Ich verwende Ruff 0.17.6 mit Python 3.9. Aus dem Projektordner:

```powershell
py -3.9 -m pip install ruff==0.17.6
py -3.9 -m ruff check src tests
```

Die feste Versionsnummer sorgt dafür, dass ein späterer Lauf dieselben Regeln verwendet.
Ruff legt beim Prüfen den Ordner `.ruff_cache/` an. Er enthält eine eigene `.gitignore`
und wird deshalb nicht versioniert.

### Einstellungsdatei `ruff.toml`

Die Einstellungen stehen in `ruff.toml` im Projektstammverzeichnis. Eine weitere
Ruff-Konfiguration, z. B. in einer `pyproject.toml`, gibt es nicht.

```toml
target-version = "py39"
line-length = 79
include = ["src/**/*.py", "tests/**/*.py"]

[lint]
select = ["E", "F", "I", "W"]
```

| Einstellung | Bedeutung | Abschnitt |
|---|---|---|
| `target-version = "py39"` | Ruff geht von Python 3.9 aus. | 1 |
| `line-length = 79` | Höchstlänge einer Codezeile | 2 |
| `include` | Geprüft werden nur `src/` und `tests/`, nicht der Diagrammgenerator. | 6 |
| `E`, `W` | PEP 8: Zeilenlänge, Leerzeichen, z. B. am Zeilenende oder in Leerzeilen | 2 |
| `F` | undefinierte Namen, ungenutzte Importe und Variablen | 3 |
| `I` | Reihenfolge und Gruppen der Importe | 3 |

**Was Ruff mit diesen Einstellungen nicht prüft:** Namen (Abschnitt 4), Typangaben
(Abschnitt 5), Kopfkommentare und Docstrings (Abschnitt 6), die Länge von Kommentaren und
Docstrings (72 Zeichen), die Zahl der Leerzeilen zwischen Funktionen und Methoden sowie
Kommentare, Fehlerbehandlung, parametrisiertes SQL und Testaufbau (Abschnitte 7 bis 10).
Diese Regeln prüfe ich im Code-Review.

### Vergleich mit Pylint

Die Folien nennen für Python Ruff und Pylint (Folie 46, Statische Qualitätssicherung). Der
Vergleich, auf dem die Entscheidung beruht:

| | Ruff | Pylint |
|---|---|---|
| Prüft | PEP 8, undefinierte Namen, ungenutzte Importe, Reihenfolge der Importe, Namen, Docstrings, Typangaben (je nach gewählten Regeln) | PEP 8, undefinierte Namen, ungenutzte Importe, Namen, Docstrings, zusätzlich Hinweise zum Aufbau (z. B. zu viele Parameter) |
| Korrigiert automatisch | Formatierungsfehler wie Leerzeilen und Leerzeichen (`--fix`) | nein |
| Einrichtung | ein Paket, Einstellungen in einer Datei `ruff.toml` | ein Paket, Einstellungen in `.pylintrc` oder `pyproject.toml` |

**Begründung:** Ruff prüft die Formatierung und die Importe mit einer kurzen
Einstellungsdatei und korrigiert einfache Formatierungsfehler selbst.

*Historie:* Ein früherer Entwurf dieses Abschnitts (03.12.2026, Paket 6) sah zusätzlich die
Regelgruppen `N`, `D` und `ANN`, eine Höchstlänge von 72 Zeichen für Docstrings und den
Vorschau-Modus vor. Eingerichtet ist die schlankere Konfiguration oben.

### Prüfläufe

Die tatsächlich ausgeführten Ruff-Läufe stehen im
[Testbericht](testing/testlaeufe.md#statische-prüfung-mit-ruff).

## Abweichungen im vorhandenen Code

Bei der Durchsicht am 03.12.2026 (Claude, manuell sowie mit einem Probelauf der
vorgeschlagenen Ruff-Einstellungen auf einer Kopie der Dateien in Claudes
Arbeitsumgebung, nicht im Projekt) weicht der vorhandene Code in diesen Punkten ab:

| Datei | Abweichung | Abschnitt |
|---|---|---|
| `src/anwendungslogik.py` | Kopfkommentar, Docstrings und Typangaben fehlen. | 5, 6 |
| `src/anwendungslogik.py` | Vor den Funktionen fehlt jeweils die zweite Leerzeile; zwischen den Importen und `modulname_pruefen` fehlen beide. Zeile 8 enthält nur Leerzeichen. | 2, 3 |
| `src/speicherung.py` | Kopfkommentar, Docstrings und Typangaben fehlen. | 5, 6 |
| `src/speicherung.py` | Zeile 14 hat 90 Zeichen (Vergleich in `_modulname_verfuegbar_pruefen`). Vor `module_laden` fehlt eine Leerzeile. | 2 |
| `tests/test_anwendungslogik.py` | Gemischter Importstil (`from src import anwendungslogik` und `from src.anwendungslogik import ...`); eigenes Modul vor der Standardbibliothek; `unittest` vor `sqlite3`. | 3 |
| `tests/test_anwendungslogik.py` | Leerzeilen: zwischen `test_leerer_name` und `test_nur_leerzeichen` fehlt eine, vor zwei Testklassen fehlt je eine, vor zwei Testmethoden steht je eine zu viel. Zeile 22 enthält nur Leerzeichen. | 2 |
| `tests/test_anwendungslogik.py` | Keine AC-IDs an den Tests. | 10 |

Eingehalten sind bereits: parametrisierte SQL-Abfragen, deutsche Fachnamen in
snake_case, `ValueError` mit deutscher Meldung, interne Funktion mit Unterstrich,
Datenbank im Arbeitsspeicher und `addCleanup` in den Integrationstests.

Die Anpassung des Codes ist ein eigener Schritt und erfolgt erst nach meiner Zustimmung.

*Ergänzt am 03.12.2026:* Mein erster Ruff-Lauf auf dem Windows-PC hat fünf dieser
Abweichungen gemeldet (I001, W293 und E501; siehe
[Testbericht](testing/testlaeufe.md#ruff-lauf-1--erster-lauf-auf-dem-vorhandenen-code)).
Auf dem Branch `codequalitaet-und-ruff` sind alle Abweichungen der Tabelle behoben:

- Kopfkommentare in `src/anwendungslogik.py` und `src/speicherung.py`;
- Docstrings an allen öffentlichen Funktionen und an `_modulname_verfuegbar_pruefen`;
- Typangaben nach dem Schnittstellenentwurf;
- Importe, Leerzeilen und Zeilenlänge;
- in der Testdatei einheitliche Importe über `from src.anwendungslogik import ...` und
  AC-IDs als Kommentare über den Tests.

Das Verhalten des Codes und die Testfälle sind unverändert. Ob Ruff danach keine Befunde
mehr meldet und die Tests weiter bestehen, wird mit einem zweiten Lauf auf meinem PC
nachgewiesen.

*Ergänzt am 03.12.2026:* Nachgewiesen vor dem Commit auf meinem Windows-PC (Python 3.9.1,
Ruff 0.17.6): Ruff-Lauf 2 meldet keine Befunde, und alle acht Tests bestehen
([Testbericht](testing/testlaeufe.md#ruff-lauf-2--lokale-prüfung-nach-den-korrekturen)).

## Entscheidung

| Nr. | Frage | Entscheidung vom 03.12.2026 |
|---|---|---|
| CS-1 | Welcher Linter wird verwendet? | Ruff. Installation, Anlegen und Prüfen von `ruff.toml` und der erste Lauf folgen im nächsten Arbeitsschritt; das Ergebnis wird dann dokumentiert. *Umgesetzt am 03.12.2026:* Ruff 0.17.6 installiert, `ruff.toml` angelegt, erster Lauf im Testbericht. |
