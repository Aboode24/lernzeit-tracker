# Coding-Standard

**Stand:** 03.12.2026 (Paket 6; am selben Tag nach Prüfung mit ChatGPT korrigiert: Tests,
SQL in Tests, Kopfkommentar, Entscheidung für Ruff; Ruff am 03.12.2026 eingerichtet und
vorhandener Code angepasst; am 05.12.2026 nach dem Feedback vom 04.12.2026 um Klassen,
Kommentare, Code Smells und Review-Checkliste ergänzt, Issue #48). Festgelegt für den
gesamten Python-Code in `src/` und `tests/`.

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
  `from .speicherung import modul_speichern`. *Ab 05.12.2026 (ADR-004):* über die Pakete,
  z. B. in `src/logik/module.py`:
  `from ..speicherung.modul_repository import ModulRepository` und
  `from ..datenobjekte import Modul`. Erlaubt sind nur Importe von oben nach unten
  (`oberflaeche` → `logik` → `speicherung`) und aus `datenobjekte` (NFR-05).
- **In `tests/`:** einheitlich absolut über das Paket: `from src.anwendungslogik import
  modul_anlegen`, ab ADR-004 z. B. `from src.logik.module import ModulService`. Nicht in
  derselben Datei zusätzlich `from src import anwendungslogik` verwenden.
- Kein `from modul import *`. Ein Alias (`as`) nur, wenn zwei Namen sonst gleich wären,
  z. B. `module_laden as gespeicherte_module_laden` im heutigen `anwendungslogik.py`
  (Stand 03.12.2026; entfällt mit dem Umbau nach ADR-004, Issue #49).
- Keine ungenutzten Importe.

## 4. Namen

| Element | Schreibweise | Beispiel |
|---|---|---|
| Pakete und Module (Dateien) | snake_case, Kleinbuchstaben | `logik/`, `modul_repository.py` |
| Klassen | PascalCase; Rolle als Endung `Ansicht`, `Service`, `Repository` (ADR-004) | `ModulService`, `AktivitaetAnsicht` |
| Datenobjekte | PascalCase, Substantiv im Singular | `Modul`, `Wochenuebersicht` |
| Funktionen | snake_case: Objekt und Verb im Infinitiv | `modulname_pruefen`, `dauer_pruefen` |
| Methoden | snake_case, Verb im Infinitiv; das Objekt steckt im Klassennamen | `ModulService.anlegen`, `WochenuebersichtService.berechnen` |
| Interne Attribute und Methoden | mit führendem Unterstrich | `_modul_repository`, `_speichern_klicken` |
| Interne Funktionen | mit führendem Unterstrich | `_name_verfuegbar_pruefen` |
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
  Objekt vorn und das Verb im Infinitiv hinten (`modulname_pruefen`). Methoden tragen nur das Verb, weil das Objekt im Klassennamen
  steht (`ModulService.anlegen`).
- Die Namen und Signaturen aus dem [Klassendiagramm](design/klassendiagramm.md) und dem
  [Schnittstellenentwurf](design/schnittstellen.md) sind verbindlich.

## 5. Typangaben

- Jede Funktion in `src/` hat Typangaben für alle Parameter und für die Rückgabe, auch
  `-> None`.
- Schreibweise für Python 3.9 aus dem Modul `typing`: `Optional[int]`, `List[...]`,
  `Tuple[...]`, `Dict[...]`, `Any`. `Connection` aus `sqlite3`, `date` aus `datetime`.
- Die Typen entsprechen dem Schnittstellenentwurf.

```python
from datetime import date
from typing import Optional


class WochenzielRepository:
    def laden(self, montag: date) -> Optional[int]:
        ...
```

*Bis 05.12.2026 stand hier `wochenziel_laden(verbindung, montag)` nach ADR-002.*

## 5a. Klassen und Methoden

*Ergänzt am 05.12.2026 (Issue #48) nach dem Feedback vom 04.12.2026 und
[ADR-004](architecture/adr-004-verfeinerung-der-schichten.md).*

- **Eine Aufgabe je Klasse:** Ansichten zeigen an und nehmen Eingaben entgegen, Services
  prüfen und wenden fachliche Regeln an, Repositories greifen auf genau eine Tabelle zu.
  Eine Klasse, die mehr als eine dieser Aufgaben übernimmt, ist ein Befund im Review
  (Large Class, Divergent Change).
- **Klasse nur bei Zustand oder Abhängigkeiten** (ADR-004, Regel 2). Reine Berechnungen
  ohne Zustand bleiben Funktionen in einem Modul, z. B. `dauer_pruefen`.
- **Abhängigkeiten über den Konstruktor:** Ein Objekt erhält die Objekte, die es nutzt,
  in `__init__` und speichert sie in internen Attributen (Assoziation, Folie 11
  Implementierung). Nur das `Hauptfenster` erzeugt seine Ansichten selbst (Komposition).
  Keine Klasse öffnet selbst eine Datenbankverbindung; das macht nur `main`.
- **Information Hiding:** Alle Attribute einer Klasse sind intern (`self._name`). Andere
  Klassen greifen nur über öffentliche Methoden zu.
- **Kein veränderlicher Zustand auf Modulebene** (ADR-004: Zustand in internen
  Attributen statt in Modulvariablen). Auf Modulebene stehen nur Konstanten in
  Großbuchstaben mit unveränderlichen Werten, z. B. `KATEGORIEN` als Tupel, nie als
  Liste oder `dict`. Kein `global`. Zustand wie die angezeigte Woche gehört in ein
  Objekt, z. B. `Hauptfenster._angezeigter_montag`.
- **Keine Vererbung eigener Klassen, keine abstrakten Basisklassen** (ADR-004, Regel 3).
- **Datenobjekte** in `src/datenobjekte.py` sind `@dataclass(frozen=True)` und haben
  keine Methoden mit Verhalten. Sie werden nach dem Anlegen nicht verändert.
- **Methoden** sind kurz und haben eine Aufgabe. Braucht eine Methode viele Parameter,
  wird geprüft, ob sie zu viel tut (Long Method, Long Parameter List).

```python
class ModulService:
    """Prüft und verwaltet Module (REQ-01)."""

    def __init__(self, modul_repository: ModulRepository) -> None:
        self._modul_repository = modul_repository
```

## 6. Kopfkommentar und Docstrings

**Kopfkommentar (Modul-Docstring):** Für die einzelnen Dateiarten gilt:

| Dateien | Kopfkommentar |
|---|---|
| alle `.py`-Dateien mit Inhalt in `src/` **und seinen Unterpaketen** (`oberflaeche/`, `logik/`, `speicherung/`), z. B. `src/logik/module.py`, `src/datenobjekte.py`, `src/main.py` | **Pflicht:** Modul-Docstring mit Beschreibung, wie unten |
| `__init__.py` der Unterpakete `oberflaeche/`, `logik/`, `speicherung/` | **Pflicht:** ein Satz, welche Schicht das Paket ist (ADR-002, ADR-004) |
| leere `src/__init__.py` und `tests/__init__.py` | nicht verlangt |
| `tests/*.py` | nicht verlangt; der Dateiname `test_<modul>.py` nennt das getestete Modul. Steht doch ein Modul-Docstring am Anfang, enthält er nur eine Beschreibung. |
| `docs/design/diagramme_erzeugen.py` | Hilfsskript, gehört nicht zur Anwendung und nicht zum Geltungsbereich dieses Standards (`src/` und `tests/`). Sein vorhandener Modul-Docstring beschreibt Zweck, erzeugte Dateien und Aufruf; das bleibt so. |

In keiner Datei werden Autor oder Erstellungsdatum angegeben.

Der Modul-Docstring einer Datei in `src/` oder einem Unterpaket nennt, was das Modul tut
und zu welcher Schicht es gehört. Die Aufgabenstellung verlangt
Dokumentation an öffentlichen Schnittstellen; der Projektfahrplan sieht dafür Docstrings an
allen öffentlichen Funktionen vor. Das Kursbuch empfiehlt im Modulkopf zusätzlich Autor
und Erstellungsdatum (Kap. 5.2.4). Diese Angaben nehme ich nicht auf: Wer eine Datei wann
angelegt und geändert hat, zeigt die Git-Historie zuverlässig, und nachträglich eingesetzte
Daten könnten falsch sein.

```python
"""Zugriff auf die Tabelle modul (Schicht Datenspeicherung).

Speichert, benennt um und lädt Module in SQLite (REQ-01, REQ-06).
SQL steht nur im Paket speicherung (ADR-003, ADR-004).
"""
```

*Ab 05.12.2026 Beispiel für `src/speicherung/modul_repository.py`; vorher für
`src/speicherung.py` nach ADR-002.*

**Docstrings für Klassen:** Jede Klasse in `src/` hat einen Docstring mit ihrer Aufgabe
in einem Satz und dem Bezug zur Anforderung, z. B. `"""Prüft und verwaltet Module
(REQ-01)."""`. *Ergänzt am 05.12.2026.*

**Docstrings für öffentliche Funktionen und Methoden** (Name ohne Unterstrich) nach
PEP 257. `__init__` braucht keinen Docstring, wenn der Klassen-Docstring genügt:

- Erste Zeile: ein kurzer Satz, was die Funktion tut, mit Punkt am Ende.
- Danach eine Leerzeile und, soweit vorhanden, die Abschnitte `Parameter:`,
  `Rückgabe:` und `Ausnahmen:`.
- Bezug zu Regeln oder Anforderungen mit ID, z. B. `(E14)` oder `(REQ-01)`.

```python
def umbenennen(self, modul_id: int, neuer_name: str) -> None:
    """Benennt ein vorhandenes Modul um.

    Parameter:
        modul_id: ID des Moduls.
        neuer_name: Neuer Name, wie eingegeben.

    Ausnahmen:
        ValueError: Name leer, länger als 50 Zeichen oder schon vergeben
            (E14).
    """
```

Interne Funktionen erhalten einen Docstring, wenn ihr Zweck nicht aus dem Namen klar ist.
Testmethoden brauchen keinen Docstring; der Name beschreibt das erwartete Verhalten.

## 7. Kommentare

- Kommentare erklären, **warum** etwas so gelöst ist, nicht was die Zeile tut.
- Verweis auf Regeln mit ID, z. B. `# E13: keine Aktivitäten für künftige Tage`.
- Kein auskommentierter Code und keine veralteten Kommentare.

*Ergänzt am 05.12.2026:* Die Folien Implementierung (Folie 33) unterscheiden vier
Kommentararten. So setze ich sie ein:

| Art | Einsatz im Projekt |
|---|---|
| Modulkommentar | Modul-Docstring am Dateianfang (Abschnitt 6) |
| Docstring | jede Klasse und jede öffentliche Methode oder Funktion: Parameter, Rückgabe, Ausnahmen |
| Blockkommentar | über einem Abschnitt, dessen Grund nicht aus dem Code folgt, z. B. warum Prüfen und Speichern in einer Transaktion stehen |
| Inline-Kommentar | sparsam, nur bei nicht offensichtlichem Code, z. B. `# E20: Gleichstand zählt als erreicht` |

Ein Kommentar, der nur wiederholt, was der Code sagt, ist der Code Smell „Comments“
(Abschnitt 12).

## 8. Fehlerbehandlung

- Ungültige Eingaben lösen in Anwendungslogik und Speicherung (ab ADR-004: Services,
  Funktionsmodule und Repositories) `ValueError` mit einer
  verständlichen deutschen Meldung aus, z. B. `"Bitte gib einen Modulnamen ein."`
  (Schnittstellenentwurf, Grundsatz 4).
- Die Oberfläche fängt `ValueError` ab und zeigt die Meldung an. Andere Fehler werden
  nicht still verschluckt.
- Kein leeres `except:` und kein `except Exception:` ohne erneutes Auslösen.
- Erwartete, fachlich erklärbare Verletzungen von Datenbankbedingungen übersetzt
  `speicherung.py` (ab ADR-004: das zuständige Repository) gezielt in einen `ValueError`
  mit verständlicher Meldung, z. B. ein
  nicht vorhandenes Modul (Entscheidung T-4 im [Datenmodell](design/datenmodell.md)).
  Unerwartete Datenbankfehler werden nicht pauschal in einen `ValueError` umgewandelt und
  nicht verschluckt.
- Schreibvorgänge stehen in `with verbindung:`, damit bei einem Fehler nichts halb
  gespeichert wird.

## 9. SQL

- Im Anwendungscode steht SQL nur in `src/speicherung.py` (ADR-002); ab ADR-004 nur im
  Paket `src/speicherung/` (Repositories und `datenbank`).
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
  (in `datenbank.verbindung_oeffnen`; bis #23 geplant).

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

### Umgang mit Befunden

*Ergänzt am 05.12.2026 (Issue #48):* Jeder Ruff-Befund wird einzeln geprüft. Ein echter
Befund wird behoben. Ist ein Befund im konkreten Fall unbegründet (False Positive), bleibt
der Code, und der Befund steht mit Begründung im
[Testbericht](testing/testlaeufe.md). `ruff check --fix` wird nur für reine
Formatierungsbefunde (Leerzeichen, Leerzeilen, Reihenfolge der Importe) verwendet und das
Ergebnis vor dem Commit angesehen. Die Regelgruppen in `ruff.toml` bleiben unverändert;
Namen, Docstrings und Code Smells prüft das Review (Abschnitt 13).

### Prüfläufe

Die tatsächlich ausgeführten Ruff-Läufe stehen im
[Testbericht](testing/testlaeufe.md#statische-prüfung-mit-ruff).

## 12. Code Smells

*Ergänzt am 05.12.2026 (Issue #48) nach dem Feedback vom 04.12.2026.* Code Smells sind
Warnsignale, keine Fehler: Das Programm funktioniert trotzdem, aber Wartung und Tests
werden schwerer (Folie 47 Implementierung). Die Tabelle nennt die Smells aus den Folien
49–53, die im Lernzeit-Tracker naheliegen, und wie der Entwurf sie vermeidet. Sie dient
als Hinweis im Review.

| Ebene | Smell | Woran ich ihn erkenne | Gegenmaßnahme im Projekt |
|---|---|---|---|
| Anwendung | Duplicated Code | gleiche Prüfung an mehreren Stellen | jede Regel einmal: `modulname_pruefen`, `dauer_pruefen`, `datum_pruefen`, `stunden_pruefen` |
| Anwendung | Magic Numbers | Zahlen wie `50`, `1440`, `168`, `60` im Code | benannte Konstanten am Modulanfang, z. B. `MAX_DAUER_MINUTEN = 1440` mit Regel-ID im Kommentar |
| Anwendung | Dead Code | nie aufgerufene Funktion, auskommentierter Code | entfernen; Git bewahrt die Historie |
| Anwendung | Speculative Generality | Interface oder Basisklasse „für später“ | keine (ADR-004, Regel 3; KISS) |
| Anwendung | Global Data, Mutable Data | Modulvariablen mit Zustand, `global`, öffentliche Listen | kein veränderlicher Zustand auf Modulebene (Abschnitt 5a); Zustand in internen Attributen; Konstanten als Tupel; Datenobjekte `frozen=True` |
| Anwendung | Comments | Kommentar wiederholt den Code | Abschnitt 7 |
| Anwendung | Mysterious Name, Uncommunicative Names | `x`, `data`, `tmp` | Abschnitt 4: fachliche, ausgeschriebene Namen |
| Klasse | Large Class | Klasse mit mehreren Aufgaben | eine Aufgabe je Klasse (Abschnitt 5a) |
| Klasse | Middle Man | Methode reicht nur weiter | Service-Methoden prüfen und wenden Regeln an; reines Weiterreichen im Review begründen |
| Klasse | Data Clumps | `montag` und `sonntag` immer zusammen | Sonntag wird aus dem Montag berechnet; Wochenwerte im Datenobjekt `Wochenuebersicht` |
| Klasse | Primitive Obsession | Datum als Text in Logik und Speicherung | Datum nach der Prüfung immer als `date`; Text nur in der Oberfläche und in SQLite |
| Methode | Long Method | Methode, die prüft, speichert und anzeigt | aufteilen nach Schicht: Ansicht → Service → Repository |
| Methode | Long Parameter List | mehr als etwa fünf Parameter | prüfen, ob ein Datenobjekt oder eine Aufteilung passt; Konstruktoren mit Abhängigkeiten sind ausgenommen |
| Methode | Complicated Boolean Expression | verschachtelte `and`/`or` | Bedingung in eine benannte Variable oder Funktion auslagern |
| Methode | Repeated Switches | gleiche `if`-Kette über die Kategorie an mehreren Stellen | Kategorien nur über `KATEGORIEN`; Fallunterscheidung nach der Kategorie nur in `AktivitaetService` (Modulpflicht, E4) |

## 13. Code-Review-Checkliste

*Ergänzt am 05.12.2026 (Issue #48).* Vor jedem Pull Request mit Code gehe ich diese
Liste durch und halte das Ergebnis im Pull Request fest.

**Funktion und Tests**

- [ ] Die Testfälle stammen aus dem Testkonzept (Äquivalenzklassen, Grenzwerte, AC) und
  wurden vor dem Code geschrieben.
- [ ] Alle Tests bestehen: `py -3.9 -m unittest discover -s tests -t . -v`.
- [ ] Jeder neue Test nennt sein Akzeptanzkriterium oder seinen Testfall als Kommentar.

**Struktur (ADR-004, NFR-05)**

- [ ] Jede Klasse hat genau eine Aufgabe; Namen und Signaturen wie im Klassendiagramm.
- [ ] Importe nur von oben nach unten und aus `datenobjekte`; kein `sqlite3` in
  `oberflaeche` und `logik`.
- [ ] Abhängigkeiten kommen über den Konstruktor; Attribute sind intern (`_name`).
- [ ] Kein veränderlicher Zustand auf Modulebene, kein `global`.

**Lesbarkeit und Dokumentation**

- [ ] Modul-Docstring in jeder Datei in `src/` und den Unterpaketen, Klassen-Docstring
  und Docstrings an öffentlichen Methoden mit Parametern, Rückgabe und Ausnahmen.
- [ ] Kommentare erklären das Warum; Regel-IDs (E…, REQ…) wo eine Regel umgesetzt wird.
- [ ] Keiner der Smells aus Abschnitt 12, insbesondere keine Magic Numbers und kein
  doppelter Code.

**Fehler und Daten**

- [ ] Ungültige Eingaben lösen `ValueError` mit verständlicher deutscher Meldung aus.
- [ ] SQL nur in `speicherung`, Werte nur über Platzhalter `?`, Schreibvorgänge in
  `with verbindung:`.

**Werkzeug**

- [ ] `py -3.9 -m ruff check src tests` ohne Befunde, jeder Befund einzeln bewertet
  (Abschnitt 11).
- [ ] `schnittstellen.md`, Traceability und `CHANGELOG.md` sind angepasst, falls sich
  etwas geändert hat.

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

## Änderungen

- **03.12.2026:** Erste Fassung (Paket 6); Ruff eingerichtet (CS-1).
- **05.12.2026 (Issue #48):** Nach dem Feedback vom 04.12.2026 ergänzt: Regeln für Klassen
  und Methoden nach ADR-004 (Abschnitt 5a), Namen für Klassen und Methoden, Importe über
  die Pakete, Docstrings für Klassen, die vier Kommentararten, Umgang mit Ruff-Befunden,
  Code Smells (Abschnitt 12) und Code-Review-Checkliste (Abschnitt 13); Modul-Docstrings
  auch für die Unterpakete; kein veränderlicher Zustand auf Modulebene; Beispiele auf
  Klassen und Methoden umgestellt. Die bisherigen
  Angaben zu Funktionen nach ADR-002 bleiben als Stand vom 03.12.2026 erhalten.
- **06.12.2026 (Issue #23):** In Abschnitt 9 vermerkt, dass `datenbank.verbindung_oeffnen`
  die Fremdschlüsselprüfung jetzt einschaltet. Die Regeln selbst sind unverändert.
