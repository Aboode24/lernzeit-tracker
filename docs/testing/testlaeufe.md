# Testläufe – Lernzeit-Tracker

Dieses Dokument protokolliert tatsächlich ausgeführte automatisierte Tests mit dem jeweiligen Git-Stand und der Konsolenausgabe.

*Ergänzt am 03.12.2026:* Zusätzlich protokolliert es die tatsächlich ausgeführten Prüfungen
mit dem Linter Ruff (Abschnitt [Statische Prüfung mit Ruff](#statische-prüfung-mit-ruff)).

## Lauf 1 – Projektstruktur nach dem Merge

| Merkmal | Wert |
|---|---|
| Datum | 01.12.2026 |
| Geprüfter Commit (Kurz-Hash) | `14b8baa` |
| Branch beim Testlauf | `testnachweis` |
| Umgebung | Windows, Python 3.9 |
| Bezug | REQ-01, Issue #8, Issue #11, PR #37 |
| Unit-Tests | 3 von 3 bestanden |
| Integrationstests | 5 von 5 bestanden |
| Gesamtergebnis | 8 von 8 bestanden |
| Laufzeit | 0,031 Sekunden |

### Testbefehl

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
test_doppelter_modulname (tests.test_anwendungslogik.TestModulAnlegen) ... ok
test_modul_umbenennen (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_module_laden (tests.test_anwendungslogik.TestModulliste) ... ok
test_leerer_name (tests.test_anwendungslogik.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_anwendungslogik.TestModulname) ... ok
test_nur_leerzeichen (tests.test_anwendungslogik.TestModulname) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.031s

OK
```

### Auswertung

Alle acht vorhandenen Tests bestehen auch nach dem Verschieben der Python-Dateien nach `src/` und `tests/` und dem Merge von PR #37. Der neue Testbefehl funktioniert unter Python 3.9. Damit ist für die vorhandenen Testfälle kein Fehler durch die Umstrukturierung feststellbar.

REQ-01 ist noch nicht vollständig nachgewiesen: Die Modulauswahl in der Benutzeroberfläche (AC-01.1) und der Erhalt der bisherigen 75 Lernminuten beim Umbenennen (AC-01.4) müssen noch geprüft werden. Die vollständigen Akzeptanztests stehen ebenfalls aus.

### Frühere Testläufe

- Vor der Umstrukturierung wurden bereits acht erfolgreiche Tests in der KI-Dokumentation festgehalten. Die ursprüngliche vollständige Konsolenausgabe wird hier nicht rekonstruiert.
- Am 01.12.2026 nach dem Verschieben und Anpassen der Imports, noch vor dem Commit der neuen Struktur: acht von acht Tests bestanden in 0,021 Sekunden (siehe PR #37). Der obige Lauf dokumentiert den erneuten Test nach dem Merge mit eindeutigem Commit-Bezug.

## Lauf 2 – Kontrolllauf vor Paket 3

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Geprüfter Commit (Kurz-Hash) | `d4bc219` |
| Branch beim Testlauf | `main` (nach dem Merge von PR #43) |
| Umgebung | Windows, Python 3.9 |
| Bezug | Kontrolllauf vor Paket 3 (Issues #14 bis #16); REQ-01 |
| Gesamtergebnis | 8 von 8 bestanden, Ausgabe `OK` |
| Laufzeit | 0,111 Sekunden |

*Korrigiert am 03.12.2026: Der Lauf erfolgte auf `main`, nicht auf dem Branch
`modul-und-komponentendiagramm`.*

### Testbefehl

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
PS C:\Users\apode\lernzeit-tracker-projekt> py -3.9 -m unittest discover -s tests -t . -v
test_doppelter_modulname (tests.test_anwendungslogik.TestModulAnlegen) ... ok
test_modul_umbenennen (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_module_laden (tests.test_anwendungslogik.TestModulliste) ... ok
test_leerer_name (tests.test_anwendungslogik.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_anwendungslogik.TestModulname) ... ok
test_nur_leerzeichen (tests.test_anwendungslogik.TestModulname) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.111s

OK
```

Ausgeführt wurden damit die acht Testmethoden aus `tests/test_anwendungslogik.py` (Stand
`d4bc219`):

| Testklasse | Testmethode | Stufe |
|---|---|---|
| `TestModulname` | `test_leerer_name` | Unit |
| `TestModulname` | `test_nur_leerzeichen` | Unit |
| `TestModulname` | `test_leerzeichen_entfernen` | Unit |
| `TestModulAnlegen` | `test_doppelter_modulname` | Integration |
| `TestModulUmbenennen` | `test_modul_umbenennen` | Integration |
| `TestModulUmbenennen` | `test_umbenennen_doppelter_name` | Integration |
| `TestModulUmbenennen` | `test_umbenennen_leerer_name` | Integration |
| `TestModulliste` | `test_module_laden` | Integration |

### Auswertung

Alle acht vorhandenen Tests bestehen auf dem Stand nach dem Merge von PR #43. Es sind
dieselben acht Tests wie in Lauf 1 (drei Unit-, fünf Integrationstests). Neue Tests sind
nicht hinzugekommen; REQ-01 ist weiterhin nicht vollständig nachgewiesen (siehe Lauf 1).

## Lauf 3 – lokaler Testlauf nach der Überarbeitung des Codes

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Geprüfter Stand | Arbeitsstand auf Branch `codequalitaet-und-ruff` **vor dem Commit** (Kopfkommentare, Docstrings, Typangaben, Importe; siehe [Coding-Standard](../coding-standard.md#abweichungen-im-vorhandenen-code)) |
| Art des Laufs | lokaler Testlauf auf meinem Windows-PC vor dem Commit |
| Umgebung | Windows-PC, Python 3.9.1, SQLite 3.33.0 |
| Bezug | REQ-01; Schritte P-17, K-11 und Q-03 |
| Gesamtergebnis | 8 von 8 bestanden, Ausgabe `OK` |
| Laufzeit | 0,022 Sekunden |

### Testbefehl

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
test_doppelter_modulname (tests.test_anwendungslogik.TestModulAnlegen) ... ok
test_modul_umbenennen (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_module_laden (tests.test_anwendungslogik.TestModulliste) ... ok
test_leerer_name (tests.test_anwendungslogik.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_anwendungslogik.TestModulname) ... ok
test_nur_leerzeichen (tests.test_anwendungslogik.TestModulname) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.022s

OK
```

### Auswertung

Nach der Überarbeitung von `src/anwendungslogik.py`, `src/speicherung.py` und
`tests/test_anwendungslogik.py` bestehen dieselben acht Tests wie in Lauf 1 und Lauf 2.
Für die vorhandenen Testfälle ist damit keine Verhaltensänderung durch die Überarbeitung
feststellbar. Neue Tests sind nicht hinzugekommen; REQ-01 ist weiterhin nicht vollständig
nachgewiesen (siehe Lauf 1).

Die Tabellen `aktivitaet` und `wochenziel` und die geänderte Tabelle `modul` aus dem
[Datenmodell](../design/datenmodell.md) sind noch nicht implementiert. Ihre Prüfung mit
SQLite 3.33.0 bleibt ausdrücklich offen.

## Lauf 4 – Kontrolllauf auf dem Stand von `main` nach PR #46

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Branch | `konsistenzrunde-v0-3` |
| Geprüfter Stand | Commit `c3de902` (Merge von PR #46; derselbe Commit wie `main` und `origin/main`), unveränderter Ausgangsstand vor den Dokumentationskorrekturen der Konsistenzrunde. Seit diesem Lauf wurden ausschließlich Dokumentationsdateien geändert; `src/` und `tests/` entsprechen weiterhin `c3de902`. |
| Art des Laufs | lokaler Testlauf auf meinem Windows-PC |
| Umgebung | Windows-PC, Python 3.9 (`py -3.9`); die genaue Version zeigt diese Ausgabe nicht an |
| Bezug | REQ-01; Testnachweis für `v0.3` |
| Gesamtergebnis | 8 von 8 bestanden, Ausgabe `OK` |
| Laufzeit | 0,032 Sekunden |

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
c3de902 (HEAD -> konsistenzrunde-v0-3, origin/main, origin/HEAD, main) Merge pull request #46 from Aboode24/codequalitaet-und-ruff
```

```text
test_doppelter_modulname (tests.test_anwendungslogik.TestModulAnlegen) ... ok
test_modul_umbenennen (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_anwendungslogik.TestModulUmbenennen) ... ok
test_module_laden (tests.test_anwendungslogik.TestModulliste) ... ok
test_leerer_name (tests.test_anwendungslogik.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_anwendungslogik.TestModulname) ... ok
test_nur_leerzeichen (tests.test_anwendungslogik.TestModulname) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.032s

OK
```

### Auswertung

Die acht Tests bestehen auch auf dem zusammengeführten Stand `c3de902`. Damit ist das
Ergebnis von Lauf 3 (lokal vor dem Commit) für den Commit auf `main` bestätigt. Neue
Tests sind nicht hinzugekommen; REQ-01 ist weiterhin nicht vollständig nachgewiesen
(siehe [Traceability-Matrix](../traceability.md#req-01--modul-anlegen-und-umbenennen)).
Die Prüfung der Tabellendefinition aus dem Datenmodell mit SQLite 3.33.0 bleibt offen.

## Statische Prüfung mit Ruff

### Ruff-Lauf 1 – erster Lauf auf dem vorhandenen Code

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Branch | `codequalitaet-und-ruff` |
| Geprüfter Stand | `src/` und `tests/` vor den Korrekturen: dieselben Dateien wie in Lauf 2; Commit-Hash nicht erfasst |
| Umgebung | Windows-PC, Python 3.9.1, SQLite 3.33.0 |
| Werkzeug | Ruff 0.17.6 |
| Einstellungsdatei | noch keine; alle Einstellungen im Befehl |
| Ergebnis | 5 Befunde, davon 4 mit `--fix` automatisch behebbar |

#### Befehl

```powershell
py -3.9 -m ruff check src tests --target-version py39 --line-length 79 --select E,F,I,W
```

#### Befunde

Die Befunde habe ich aus der Konsolenausgabe übertragen:

| Datei | Zeile | Regel | Bedeutung |
|---|---|---|---|
| `src/anwendungslogik.py` | 1 | I001 | Importblock nicht sortiert oder nicht formatiert |
| `src/anwendungslogik.py` | 8 | W293 | Leerzeile enthält Leerzeichen |
| `src/speicherung.py` | 14 | E501 | Zeile zu lang (90 statt 79 Zeichen) |
| `tests/test_anwendungslogik.py` | 1 | I001 | Importblock nicht sortiert oder nicht formatiert |
| `tests/test_anwendungslogik.py` | 22 | W293 | Leerzeile enthält Leerzeichen |

Zusammenfassung von Ruff: `Found 5 errors.` und `[*] 4 fixable with --fix.`

#### Auswertung

Die Befunde betreffen nur Formatierung und Importe, nicht das Verhalten. Sie entsprechen
den Abweichungen, die im [Coding-Standard](../coding-standard.md#abweichungen-im-vorhandenen-code)
vorab festgehalten sind. Die Korrekturen erfolgen auf dem Branch `codequalitaet-und-ruff`.
Ein zweiter Ruff-Lauf und ein Testlauf nach den Korrekturen auf meinem PC stehen noch aus.

*Ergänzt am 03.12.2026:* Ruff-Lauf 2 und Lauf 3 sind erfolgt; beide waren erfolgreich.

### Ruff-Lauf 2 – lokale Prüfung nach den Korrekturen

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Branch | `codequalitaet-und-ruff` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**, derselbe Stand wie in Lauf 3 |
| Art des Laufs | lokale Prüfung auf meinem Windows-PC vor dem Commit |
| Umgebung | Windows-PC, Python 3.9.1, SQLite 3.33.0 |
| Werkzeug | Ruff 0.17.6 |
| Einstellungsdatei | `ruff.toml` im Projektstammverzeichnis |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
All checks passed!
```

#### Geprüfte Dateien

Zusätzlich habe ich mit `py -3.9 -m ruff check src tests --show-files` angezeigt, welche
Dateien Ruff prüft. Ergebnis: fünf Dateien.

- `src/__init__.py`
- `src/anwendungslogik.py`
- `src/speicherung.py`
- `tests/__init__.py`
- `tests/test_anwendungslogik.py`

#### Auswertung

Alle fünf Befunde aus Ruff-Lauf 1 sind behoben. Ruff prüft genau die Python-Dateien in
`src/` und `tests/`; der Diagrammgenerator `docs/design/diagramme_erzeugen.py` gehört
nicht dazu. Damit ist der in `ruff.toml` vorgesehene Geltungsbereich bestätigt.

### Ruff-Lauf 3 – Kontrolllauf auf dem Stand von `main` nach PR #46

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Branch | `konsistenzrunde-v0-3` |
| Geprüfter Stand | Commit `c3de902`, derselbe Stand wie in Lauf 4 |
| Art des Laufs | lokale Prüfung auf meinem Windows-PC, vor Lauf 4 und vor den Dokumentationskorrekturen der Konsistenzrunde ausgeführt |
| Umgebung | Windows-PC, Python 3.9 (`py -3.9`) |
| Werkzeug | Ruff; die Version zeigt diese Ausgabe nicht an (installiert ist laut Ruff-Lauf 1 die Version 0.17.6) |
| Einstellungsdatei | `ruff.toml` im Projektstammverzeichnis |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
All checks passed!
```

#### Auswertung

Auch nach dem Merge von PR #46 meldet Ruff für `src/` und `tests/` keine Befunde. Das
Ergebnis von Ruff-Lauf 2 (vor dem Commit) ist damit für `c3de902` bestätigt.
