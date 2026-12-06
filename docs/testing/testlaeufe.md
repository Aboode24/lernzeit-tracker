# Testläufe – Lernzeit-Tracker

Dieses Dokument protokolliert tatsächlich ausgeführte automatisierte Tests mit dem jeweiligen Git-Stand und der Konsolenausgabe.

*Ergänzt am 03.12.2026:* Zusätzlich protokolliert es die tatsächlich ausgeführten Prüfungen
mit dem Linter Ruff (Abschnitt [Statische Prüfung mit Ruff](#statische-prüfung-mit-ruff)).

*Ergänzt am 03.12.2026 (abends):* Außerdem protokolliert es die Prüfung des
Datenbankentwurfs mit SQLite (Abschnitt
[Schemaprüfung des Datenbankentwurfs](#schemaprüfung-des-datenbankentwurfs)). Die
Prüffälle dieser Schemaprüfung sind **keine** automatisierten Anwendungstests und werden
nicht zu den acht Tests in `tests/` gezählt.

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

*Ergänzt am 03.12.2026 (abends):* Die Tabellendefinition aus dem Datenmodell ist inzwischen
mit SQLite 3.33.0 geprüft (siehe [Schemaprüfung 1](#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc)).
Implementiert sind die Tabellen `aktivitaet` und `wochenziel` weiterhin nicht.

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

*Ergänzt am 03.12.2026 (abends):* Diese Prüfung ist inzwischen erfolgt (siehe
[Schemaprüfung 1](#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc)).

## Lauf 5 – Modulverwaltung nach ADR-004 (Issue #49)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Branch | `refactoring-modulverwaltung-49` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `ff19ef4` (Merge von PR #59) plus die noch nicht committeten Änderungen von #49 in `src/` und `tests/` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`) |
| Bezug | Issue #49; REQ-01 (Zuordnung je AC in der [Traceability-Matrix](../traceability.md)); NFR-05 |
| Gesamtergebnis | 16 von 16 bestanden, Ausgabe `OK` |
| Laufzeit | 0,012 Sekunden |

Die acht bisherigen Tests stehen jetzt in `tests/test_module.py`. Ihre fachlichen
Erwartungen sind unverändert; geändert haben sich nur die Importe und die Aufrufform
(`ModulService` statt Funktionen mit Verbindung, `Modul` statt Tupel bei der Modulliste).
Zwei von ihnen decken ihren Testfall aus dem [Testkonzept](testkonzept.md) nur teilweise
ab:

- TC-U-NAM-03 prüft `"  Mathematik  "` statt `"  Statistik  "`.
- TC-I-MOD-05 prüft zwei statt drei Module.

Neu sind fünf Testfälle aus dem Testkonzept in sechs Methoden: TC-U-NAM-04, TC-U-NAM-06,
TC-I-MOD-06, TC-I-MOD-07 und TC-I-MOD-08, der einmal für das Anlegen und einmal für das
Umbenennen geprüft wird. Dazu kommen der Architekturtest TC-I-ARC-01 und eine
Selbstprüfung des Architekturtests.

**Lauf vor dem Umbau (Test-First, Red):** Die Tests wurden vor dem Code geschrieben und
einmal ausgeführt. Das Ergebnis war `Ran 11 tests`, `FAILED (failures=1, errors=1)`:

- `tests.test_module` ließ sich nicht laden
  (`ModuleNotFoundError: No module named 'src.datenobjekte'`), weil die neuen
  Schnittstellen nach ADR-004 noch nicht existierten.
- TC-I-ARC-01 schlug fehl, weil es die Pakete `src.logik` und `src.speicherung` noch nicht
  gab.

Dieser Fehllauf zeigt nur, dass die Tests die neue Struktur verlangen. Er ist **kein
Nachweis**, dass die Tests fachliche Fehler erkennen. Die neuen Testfälle der
Modulverwaltung prüfen bestehendes Verhalten (Charakterisierungstests). Mit dem alten Code
und angepasster Aufrufform würden sie voraussichtlich bestehen; einen solchen Lauf gab es
nicht. Dass der Architekturtest Verstöße erkennt, zeigt die Selbstprüfung
`test_pruefung_erkennt_verstoesse`: Sie bestand schon im Lauf vor dem Umbau und erkennt
vier absichtlich falsche Importe.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
ff19ef4 Merge pull request #59 from Aboode24/testkonzept-18
Python 3.9.1
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_doppelter_modulname (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_50_zeichen_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_eigenen_namen_anders_schreiben (tests.test_module.TestModulUmbenennen) ... ok
test_modul_umbenennen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_50_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_module.TestModulUmbenennen) ... ok
test_unbekannte_modul_id (tests.test_module.TestModulUmbenennen) ... ok
test_module_laden (tests.test_module.TestModulliste) ... ok
test_gueltige_laengen (tests.test_module.TestModulname) ... ok
test_leerer_name (tests.test_module.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_module.TestModulname) ... ok
test_nur_leerzeichen (tests.test_module.TestModulname) ... ok
test_randleerzeichen_zaehlen_nicht (tests.test_module.TestModulname) ... ok

----------------------------------------------------------------------
Ran 16 tests in 0.012s

OK
```

### Auswertung

- Die acht bisherigen Tests bestehen mit unveränderten fachlichen Erwartungen.
- TC-I-ARC-01 meldet 0 Verstöße gegen die Importregeln von NFR-05. Die Selbstprüfung
  zeigt, dass der Test vier absichtlich falsche Importe erkennt.
- TC-U-NAM-03 und TC-I-MOD-05 sind nur teilweise abgedeckt (siehe oben); die übrigen
  zehn Testfälle sind wie geplant abgedeckt.
- Nicht enthalten sind TC-U-NAM-05 und TC-I-MOD-09 (51 Zeichen ablehnen): Die
  Längengrenze ist neues Verhalten und gehört zu Issue #8. Erhalt der Lernzeit beim
  Umbenennen (AC-01.4, TC-I-AKT-16) und die Oberfläche sind weiter offen.

### Wiederholung nach den Abschlusskorrekturen (06.12.2026)

Seit dem ersten Lauf 5 haben sich in `src/` nichts und in `tests/` nur die Kommentare zu
TC-U-NAM-03 und TC-I-MOD-05 geändert. Erneut von Claude Code auf meinem PC ausgeführt,
weiterhin vor dem Commit (Branch `refactoring-modulverwaltung-49`, Basis `ff19ef4`):

| Prüfung | Befehl | Tatsächliche Ausgabe (gekürzt auf das Ergebnis) |
|---|---|---|
| alle Tests | `py -3.9 -m unittest discover -s tests -t . -v` | dieselben 16 Testmethoden mit `ok`; `Ran 16 tests in 0.036s`, `OK` |
| Architekturtest einzeln | `py -3.9 -m unittest tests.test_architektur -v` | `Ran 2 tests in 0.011s`, `OK` |
| Ruff | `py -3.9 -m ruff check src tests` (`ruff 0.17.6`) | `All checks passed!` |

## Lauf 6 – Längengrenze und vollständige Modultests (Issue #8)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Branch | `modulverwaltung-8` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `f3849d6` (Merge von PR #60) plus die noch nicht committeten Änderungen von #8 in `src/logik/module.py` und `tests/test_module.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`) |
| Bezug | Issue #8; REQ-01 (Zuordnung je AC in der [Traceability-Matrix](../traceability.md)); NFR-05 |
| Gesamtergebnis | 21 von 21 bestanden, Ausgabe `OK` |
| Laufzeit | 0,011 Sekunden |

Neu oder geändert gegenüber Lauf 5:

- **Neu, neues Verhalten:** TC-U-NAM-05 (`test_name_mit_51_zeichen`) und TC-I-MOD-09,
  einmal für das Anlegen (`test_name_mit_51_zeichen_nicht_anlegen`) und einmal für das
  Umbenennen (`test_umbenennen_in_51_zeichen`).
- **Vervollständigt:** TC-U-NAM-03 prüft jetzt die Eingabe `"  Statistik  "` aus AC-01.10;
  TC-I-MOD-05 prüft drei Module („Mathematik“, „BWL“, „Statistik“) in der Reihenfolge des
  Anlegens. Beide sind damit wie im Testkonzept beschrieben abgedeckt.
- **Neu, ergänzt im Testkonzept:** TC-I-MOD-10 (`test_name_ohne_randleerzeichen_speichern`,
  AC-01.10: der Name wird bereinigt **gespeichert**) und TC-I-MOD-11
  (`test_leeren_namen_nicht_anlegen`, AC-01.2: es wird **kein Modul gespeichert**). Bisher
  prüften nur Unit-Tests die Namensprüfung, nicht den Zustand der Datenbank.

**Lauf vor der Implementierung (Test-First, Red):** Die Tests wurden vor dem Code
geschrieben und einmal ausgeführt. Ergebnis: `Ran 21 tests`, `FAILED (failures=3)`. Genau
die drei Testmethoden für 51 Zeichen schlugen mit `AssertionError: ValueError not raised`
fehl: Der Code nahm Namen mit 51 Zeichen noch an. Anders als in Lauf 5 ist das ein
**fachlicher** Fehlschlag, kein Ladefehler; die Tests erkennen also das fehlende Verhalten.
Die übrigen 18 Tests bestanden schon vor der Implementierung. Für die vervollständigten
Testfälle TC-U-NAM-03 und TC-I-MOD-05 und die neuen TC-I-MOD-10 und TC-I-MOD-11 war das zu
erwarten, weil sie bestehendes Verhalten prüfen; sie sind kein Nachweis für den neuen Code.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
f3849d6 Merge pull request #60 from Aboode24/refactoring-modulverwaltung-49
Python 3.9.1
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_doppelter_modulname (tests.test_module.TestModulAnlegen) ... ok
test_leeren_namen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_50_zeichen_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_51_zeichen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_ohne_randleerzeichen_speichern (tests.test_module.TestModulAnlegen) ... ok
test_eigenen_namen_anders_schreiben (tests.test_module.TestModulUmbenennen) ... ok
test_modul_umbenennen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_50_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_51_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_module.TestModulUmbenennen) ... ok
test_unbekannte_modul_id (tests.test_module.TestModulUmbenennen) ... ok
test_module_laden (tests.test_module.TestModulliste) ... ok
test_gueltige_laengen (tests.test_module.TestModulname) ... ok
test_leerer_name (tests.test_module.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_module.TestModulname) ... ok
test_name_mit_51_zeichen (tests.test_module.TestModulname) ... ok
test_nur_leerzeichen (tests.test_module.TestModulname) ... ok
test_randleerzeichen_zaehlen_nicht (tests.test_module.TestModulname) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.011s

OK
```

Der Architekturtest allein (`py -3.9 -m unittest tests.test_architektur -v`) ergab
`Ran 2 tests in 0.007s`, `OK`.

### Auswertung

- Alle 19 Testmethoden zu REQ-01 und die 2 Testmethoden des Architekturtests bestehen.
- Grenzwerte der Namenslänge: 49 und 50 Zeichen werden angenommen (TC-U-NAM-04, beim
  Anlegen und Umbenennen TC-I-MOD-08), 51 Zeichen werden abgelehnt (TC-U-NAM-05, beim
  Anlegen und Umbenennen TC-I-MOD-09). Bei der Ablehnung bleibt die Datenbank unverändert.
- Die bisher bestehenden Erwartungen, z. B. die Eindeutigkeit ohne Rücksicht auf Groß- und
  Kleinschreibung (TC-I-MOD-01, 03, 06), sind unverändert und bestehen weiter.
- TC-I-ARC-01 meldet weiterhin 0 Verstöße gegen die Importregeln von NFR-05.
- Weiter offen: die CHECK-Bedingung in der Datenbank (TC-I-DB-06, #23), der Erhalt der
  Lernzeit beim Umbenennen (AC-01.4, TC-I-AKT-16, #19/#20) und die Oberfläche (#25).

## Lauf 7 – Datenbank, Schema und Persistenz (Issue #23)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Branch | `datenbank-23` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `cfdda1e` (Merge von PR #61) plus die noch nicht committeten Änderungen von #23 in `src/speicherung/datenbank.py`, `tests/test_datenbank.py` und `tests/test_architektur.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0 |
| Bezug | Issue #23; REQ-06 (AC-06.1 nur Module, AC-06.2), REQ-06.3; Datenmodell (T-1); NFR-05 |
| Gesamtergebnis | 28 von 28 bestanden, Ausgabe `OK` |
| Laufzeit | 0,234 Sekunden |

Neu gegenüber Lauf 6 (die 21 bisherigen Tests sind unverändert):

- `tests/test_datenbank.py` mit fünf Testmethoden in einer temporären Datei, nie
  `lernzeit.db`: TC-I-DB-01, TC-I-DB-02, TC-I-DB-06 aus dem Testkonzept sowie die mit #23
  ergänzten TC-I-DB-07 (Module nach Schließen und erneutem Öffnen) und TC-I-DB-08
  (Fremdschlüssel wirkt, mit Gegenprobe).
- In `tests/test_architektur.py` der mit #23 ergänzte TC-I-ARC-02 (kein Modul in `src/`
  importiert ein Netzwerkmodul, REQ-06.3) und seine Selbstprüfung.

**Lauf vor der Implementierung (Test-First, Red), in zwei Schritten:**

1. Nur die Tests geschrieben, Code unverändert: `Ran 24 tests`, `FAILED (errors=1)`.
   `tests.test_datenbank` ließ sich nicht laden
   (`ImportError: cannot import name 'verbindung_oeffnen'`). Das zeigt nur, dass die
   Schnittstelle fehlte, und ist **kein** Nachweis einer fachlichen Fehlererkennung. Die
   übrigen 23 Tests, darunter TC-I-ARC-02 und seine Selbstprüfung, bestanden.
2. Nur `verbindung_oeffnen` ergänzt, Tabellendefinition noch wie vor #23:
   `Ran 28 tests`, `FAILED (failures=1, errors=5)`. Fachlich fehlgeschlagen:
   - TC-I-DB-06, Fall „Name mit 51 Zeichen“: `AssertionError: IntegrityError not raised`,
     weil die CHECK-Bedingung fehlte;
   - TC-I-DB-01 (beide Teilprüfungen), TC-I-DB-06 (Dauer 0, Lernen ohne Modul) und
     TC-I-DB-08: `sqlite3.OperationalError: no such table`, weil die Tabellen
     `aktivitaet` und `wochenziel` fehlten.

   TC-I-DB-02 und TC-I-DB-07 bestanden schon in Schritt 2: Die Tabelle `modul` und das
   dauerhafte Speichern in einer Datei gab es bereits. Sie sichern bestehendes Verhalten
   ab und sind kein Nachweis für den neuen Code. TC-I-ARC-02 bestand von Anfang an, weil
   `src/` keine Netzwerkmodule importiert; dass die Prüfung solche Importe erkennt, zeigt
   nur ihre Selbstprüfung.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
cfdda1e Merge pull request #61 from Aboode24/modulverwaltung-8
Python 3.9.1
3.33.0
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_doppelter_modulname (tests.test_module.TestModulAnlegen) ... ok
test_leeren_namen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_50_zeichen_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_51_zeichen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_ohne_randleerzeichen_speichern (tests.test_module.TestModulAnlegen) ... ok
test_eigenen_namen_anders_schreiben (tests.test_module.TestModulUmbenennen) ... ok
test_modul_umbenennen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_50_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_51_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_module.TestModulUmbenennen) ... ok
test_unbekannte_modul_id (tests.test_module.TestModulUmbenennen) ... ok
test_module_laden (tests.test_module.TestModulliste) ... ok
test_gueltige_laengen (tests.test_module.TestModulname) ... ok
test_leerer_name (tests.test_module.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_module.TestModulname) ... ok
test_name_mit_51_zeichen (tests.test_module.TestModulname) ... ok
test_nur_leerzeichen (tests.test_module.TestModulname) ... ok
test_randleerzeichen_zaehlen_nicht (tests.test_module.TestModulname) ... ok

----------------------------------------------------------------------
Ran 28 tests in 0.234s

OK
```

Der Architekturtest allein (`py -3.9 -m unittest tests.test_architektur -v`) ergab
`Ran 4 tests in 0.012s`, `OK`. Nach dem Lauf gab es im Projektordner keine Datei
`lernzeit.db` (`ls *.db`: keine Datei).

### Auswertung

- Alle 21 bisherigen Tests bestehen unverändert; das Verhalten der Modulverwaltung ist
  erhalten, auch mit der neuen CHECK-Bedingung.
- Die Tabellendefinition im Code entspricht dem SQL-Block des Datenmodells. Die
  Datenbankbedingungen sind im Code nur mit den Fällen aus TC-I-DB-06 und TC-I-DB-08
  geprüft; die 75 Fälle der [Schemaprüfung 1](#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc)
  betrafen den Entwurf, nicht den Code.
- TC-I-ARC-01 meldet 0 Verstöße, TC-I-ARC-02 0 Netzwerkimporte.
- Nicht enthalten: TC-I-DB-03 bis 05 (Persistenz von Einträgen und Wochenzielen) gehören
  laut Testkonzept zu #19, #21, #22 und #24, weil es die Repositories dafür noch nicht gibt.

**Einmalige Untersuchung einer Datenbank mit altem Schema (kein automatisierter Test):**
Claude Code hat am 06.12.2026 in einem temporären Ordner eine Datei mit der Tabelle `modul`
in der Form vor #23 (ohne CHECK-Bedingung) und dem Modul „Mathematik“ angelegt und danach
`verbindung_oeffnen` und `tabellen_anlegen` aufgerufen. Tatsächliches Ergebnis:

```text
Daten: [(1, 'Mathematik')]
Tabellen: ['aktivitaet', 'modul', 'wochenziel']
Schema modul: CREATE TABLE modul (modul_id INTEGER PRIMARY KEY, name TEXT NOT NULL)
51 Zeichen per SQL: angenommen
```

Die Daten bleiben also erhalten, und die fehlenden Tabellen werden ergänzt. Die alte
Tabelle `modul` erhält die CHECK-Bedingung aber nicht; ein Name mit 51 Zeichen wird dort
direkt per SQL weiterhin angenommen. Über die Anwendung lehnt `modulname_pruefen` ihn
trotzdem ab. Wie mit solchen Dateien umgegangen wird, ist eine offene Entscheidung zu T-1
(siehe [Datenmodell](../design/datenmodell.md#technische-entscheidungen)).
*Entschieden am 06.12.2026:* keine Migration und keine Schemaerkennung im MVP; die
Einschränkung bleibt dokumentiert, bestehende Daten werden nicht gelöscht.

## Lauf 8 – Prüfung von Dauer und Datum (Issue #50)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Branch | `eingabevalidierung-50` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `9b60358` (Merge von PR #63) plus die noch nicht committeten neuen Dateien `src/logik/aktivitaeten.py` und `tests/test_aktivitaeten.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0 |
| Bezug | Issue #50; REQ-02.2, REQ-02.3; E12, E13, E18, E19 |
| Gesamtergebnis | 51 von 51 bestanden, Ausgabe `OK` |
| Laufzeit | 0,264 Sekunden |

Neu gegenüber Lauf 7 (die 28 bisherigen Tests sind unverändert):

- `tests/test_aktivitaeten.py` mit 23 Unit-Tests ohne Datenbank, genau nach dem
  Testkonzept (Abschnitt 6.1): TC-U-DAU-01 bis 13 für `dauer_pruefen` und TC-U-DAT-01
  bis 10 für `datum_pruefen` mit dem festen Datum `heute = date(2026, 11, 13)`. Mehrere
  Werte einer Grenzwertreihe stehen in einer Methode mit `subTest`; zusammen sind es 38
  Einzelprüfungen (20 zur Dauer, 18 zum Datum).

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben. Damit
der Red-Lauf nicht nur an einem Importfehler scheitert, enthielt `aktivitaeten.py` dabei
nur eine Hülle: Beide Funktionen gaben `None` zurück und prüften nichts. Befehl
`py -3.9 -m unittest tests.test_aktivitaeten`, tatsächliches Ergebnis:
`Ran 23 tests`, `FAILED (failures=38)`, keine `errors`. Alle 23 Testmethoden schlugen
fachlich fehl, das heißt mit `AssertionError`: Gültige Eingaben lieferten `None` statt
des erwarteten Werts, ungültige Eingaben lösten keinen `ValueError` aus. Die 38
Fehlschläge sind die 38 Einzelprüfungen: `unittest` zählt jeden fehlgeschlagenen
`subTest`-Wert einzeln. Danach wurde die Hülle durch die Umsetzung ersetzt.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
9b60358 Merge pull request #63 from Aboode24/anforderungsstatus-10
Python 3.9.1
3.33.0
test_falsches_format_aus_ac (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_gestern (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_gueltige_kalendertage (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_heute (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_leeres_datum (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_morgen (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_tag_gibt_es_nicht (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_weitere_falsche_formate (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_weitere_ungueltige_tage (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_1441_minuten (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_andere_ziffernzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_dezimalzahl (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_exponent (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_gueltige_dauer (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_gueltige_grenzwerte (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_leere_dauer (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_null_minuten (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_text (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_trennzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_vorzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_doppelter_modulname (tests.test_module.TestModulAnlegen) ... ok
test_leeren_namen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_50_zeichen_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_51_zeichen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_ohne_randleerzeichen_speichern (tests.test_module.TestModulAnlegen) ... ok
test_eigenen_namen_anders_schreiben (tests.test_module.TestModulUmbenennen) ... ok
test_modul_umbenennen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_50_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_51_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_module.TestModulUmbenennen) ... ok
test_unbekannte_modul_id (tests.test_module.TestModulUmbenennen) ... ok
test_module_laden (tests.test_module.TestModulliste) ... ok
test_gueltige_laengen (tests.test_module.TestModulname) ... ok
test_leerer_name (tests.test_module.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_module.TestModulname) ... ok
test_name_mit_51_zeichen (tests.test_module.TestModulname) ... ok
test_nur_leerzeichen (tests.test_module.TestModulname) ... ok
test_randleerzeichen_zaehlen_nicht (tests.test_module.TestModulname) ... ok

----------------------------------------------------------------------
Ran 51 tests in 0.264s

OK
```

Der Architekturtest allein (`py -3.9 -m unittest tests.test_architektur -v`) ergab
`Ran 4 tests in 0.013s`, `OK`; er prüft auch die neue Datei `src/logik/aktivitaeten.py`.
Nach dem Lauf gab es im Projektordner keine Datei `lernzeit.db` (`ls *.db`: keine Datei).

### Auswertung

- Alle 28 bisherigen Tests bestehen unverändert.
- Jede Äquivalenzklasse DAU (G1, U1 bis U4 mit den Unterfällen U2a bis U2f) und DAT (G1,
  G2, U1 bis U4) ist durch mindestens einen Test abgedeckt. Die Grenzwerte 0, 1, 2, 1439,
  1440, 1441 Minuten, gestern, heute, morgen und die Kalendergrenzen aus Abschnitt 4.2 des
  Testkonzepts sind mit ihren Nachbarn geprüft.
- Geprüft ist die **Logik**. Dass bei einer ungültigen Eingabe kein Eintrag gespeichert
  wird und die Meldung in der Oberfläche erscheint, ist damit noch nicht nachgewiesen; das
  folgt mit TC-I-AKT-14 (#19) und den Abnahmetests (#28).

**Zusätzliche Stichprobe (kein automatisierter Test):** Claude Code hat am 06.12.2026
einige Eingaben außerhalb des Testkatalogs direkt aufgerufen. Tatsächliches Ergebnis:
`"0045"` ergibt 45, `"0000"` die Meldung zum Bereich, Vollbreiten-Ziffer `"９"` und
hochgestellte `"\xb2"` die Meldung „ganze Zahl“, `"01.01.0000"` die Meldung „gibt es
nicht“, `"31.12.9999"` und `"29.02.2028"` die Meldung zur Zukunft (mit heute =
13.11.2026), eine Dauer aus 5000 Ziffern die Meldung zum Bereich.

## Lauf 9 – Kalenderwochen (Issue #51)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Branch | `kalenderwochen-51` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `bf90e93` (Merge von PR #64) plus die noch nicht committeten neuen Dateien `src/logik/kalenderwoche.py` und `tests/test_kalenderwoche.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0 |
| Bezug | Issue #51; REQ-05.1; E10, E11; AC-04.9, AC-05.3, AC-05.6, AC-05.7 |
| Gesamtergebnis | 59 von 59 bestanden, Ausgabe `OK` |
| Laufzeit | 0,208 Sekunden |

Neu gegenüber Lauf 8 (die 51 bisherigen Tests sind unverändert):

- `tests/test_kalenderwoche.py` mit 8 Unit-Tests ohne Datenbank: TC-U-KW-01 bis 05 aus dem
  Testkonzept und die mit #51 ergänzten TC-U-KW-06 (AC-04.9: Start am 07.12.2026 zeigt
  KW 50), TC-U-KW-07 (KW 52 aus AC-05.7) und TC-U-KW-08 (Monatswechsel, Schalttag
  29.02.2024, 31.12.2024 in KW 1/2025).

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben.
`kalenderwoche.py` enthielt dabei nur eine Hülle, deren drei Funktionen `None` zurückgaben.
Befehl `py -3.9 -m unittest tests.test_kalenderwoche`, tatsächliches Ergebnis:
`Ran 8 tests`, `FAILED (failures=13)`, keine `errors`. Alle 8 Testmethoden schlugen
fachlich mit `AssertionError` fehl (z. B. `None != (2026, 53)`); die 13 Fehlschläge sind
die einzelnen `subTest`-Werte und Methoden ohne `subTest`. Danach wurde die Hülle durch die
Umsetzung ersetzt.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
bf90e93 Merge pull request #64 from Aboode24/eingabevalidierung-50
Python 3.9.1
3.33.0
test_falsches_format_aus_ac (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_gestern (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_gueltige_kalendertage (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_heute (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_leeres_datum (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_morgen (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_tag_gibt_es_nicht (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_weitere_falsche_formate (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_weitere_ungueltige_tage (tests.test_aktivitaeten.TestDatumPruefen) ... ok
test_1441_minuten (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_andere_ziffernzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_dezimalzahl (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_exponent (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_gueltige_dauer (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_gueltige_grenzwerte (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_leere_dauer (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_null_minuten (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_text (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_trennzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_vorzeichen (tests.test_aktivitaeten.TestDauerPruefen) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_doppelter_modulname (tests.test_module.TestModulAnlegen) ... ok
test_leeren_namen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_50_zeichen_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_mit_51_zeichen_nicht_anlegen (tests.test_module.TestModulAnlegen) ... ok
test_name_ohne_randleerzeichen_speichern (tests.test_module.TestModulAnlegen) ... ok
test_eigenen_namen_anders_schreiben (tests.test_module.TestModulUmbenennen) ... ok
test_modul_umbenennen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_doppelter_name (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_50_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_in_51_zeichen (tests.test_module.TestModulUmbenennen) ... ok
test_umbenennen_leerer_name (tests.test_module.TestModulUmbenennen) ... ok
test_unbekannte_modul_id (tests.test_module.TestModulUmbenennen) ... ok
test_module_laden (tests.test_module.TestModulliste) ... ok
test_gueltige_laengen (tests.test_module.TestModulname) ... ok
test_leerer_name (tests.test_module.TestModulname) ... ok
test_leerzeichen_entfernen (tests.test_module.TestModulname) ... ok
test_name_mit_51_zeichen (tests.test_module.TestModulname) ... ok
test_nur_leerzeichen (tests.test_module.TestModulname) ... ok
test_randleerzeichen_zaehlen_nicht (tests.test_module.TestModulname) ... ok

----------------------------------------------------------------------
Ran 59 tests in 0.208s

OK
```

Der Architekturtest allein (`py -3.9 -m unittest tests.test_architektur`) ergab
`Ran 4 tests in 0.014s`, `OK`; er prüft auch die neue Datei `src/logik/kalenderwoche.py`.
Nach dem Lauf gab es im Projektordner keine Datei `lernzeit.db` (`ls *.db`: keine Datei).
Die erwarteten Daten und KW-Nummern der Tests hat Claude Code vorher mit
`date.weekday()` und `date.isocalendar()` nachgerechnet; das ist dieselbe Bibliothek wie im
Code und deshalb nur eine Plausibilitätsprüfung. Unabhängig davon stehen die Werte aus
AC-05.6, AC-05.7 und E10 in den Anforderungen.

### Auswertung

- Alle 51 bisherigen Tests bestehen unverändert.
- Geprüft sind die Wochengrenze Sonntag/Montag (15./16.11.2026), der Jahreswechsel mit
  KW 52/2026, KW 53/2026 und KW 1/2027, der Wechsel um +1 und −2 Wochen, der
  Monatswechsel, ein Schalttag und ein 31.12., der nach ISO 8601 zur KW 1 des Folgejahres
  gehört.
- Geprüft ist die **Logik**. Anzeige von KW und Datumsbereich, Start mit der aktuellen
  Woche und die Schaltflächen zum Wechseln gehören zu `Hauptfenster` und
  `WochenuebersichtService` (#22, #26); dafür sind TC-I-UEB-11 und ST-10 geplant.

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

### Ruff-Lauf 4 – Modulverwaltung nach ADR-004 (Issue #49)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 5](#lauf-5--modulverwaltung-nach-adr-004-issue-49), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff --version
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
ruff 0.17.6
All checks passed!
```

#### Auswertung

Vor diesem Lauf gab es für den vorhandenen Code aus #48 keine offenen Befunde. Während
des Umbaus meldete Ruff zwei Befunde `E501` (81 und 80 Zeichen) in den neuen
Paket-Docstrings von `src/speicherung/__init__.py` und `src/logik/__init__.py`. Beide
waren echte Befunde und wurden von Hand gekürzt, ohne `--fix`.

### Ruff-Lauf 5 – Längengrenze (Issue #8)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 6](#lauf-6--längengrenze-und-vollständige-modultests-issue-8), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff --version
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
ruff 0.17.6
All checks passed!
```

#### Auswertung

Ruff meldete auch während der Arbeit an #8 keine Befunde. Die Zahl 50 steht im Code nur
noch als Konstante `MAX_MODULNAME_LAENGE` (keine Magic Number, Coding-Standard
Abschnitt 12); das prüft Ruff nicht, sondern das Code-Review.

### Ruff-Lauf 6 – Datenbank (Issue #23)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 7](#lauf-7--datenbank-schema-und-persistenz-issue-23), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff --version
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
ruff 0.17.6
All checks passed!
```

#### Auswertung

Ruff meldete während der Arbeit an #23 keine Befunde. Eine Kommentarzeile in
`tests/test_architektur.py` war mit 73 Zeichen länger als die 72 Zeichen für Kommentare
aus dem Coding-Standard; das prüft Ruff nicht (Grenze dort 79). Sie wurde im Review
gekürzt.

### Ruff-Lauf 7 – Prüfung von Dauer und Datum (Issue #50)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 8](#lauf-8--prüfung-von-dauer-und-datum-issue-50), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | keine Befunde |

#### Befehl

```powershell
py -3.9 -m ruff --version
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe

```text
ruff 0.17.6
All checks passed!
```

#### Auswertung

Ruff meldete keine Befunde. Zusätzlich wurde geprüft, was Ruff nicht prüft: In den beiden
neuen Dateien ist keine Zeile länger als 79 Zeichen und kein Kommentar oder Docstring
länger als 72 Zeichen.

### Ruff-Lauf 8 – Kalenderwochen (Issue #51)

| Merkmal | Wert |
|---|---|
| Datum | 06.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 9](#lauf-9--kalenderwochen-issue-51), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | erster Lauf 1 Befund, nach der Korrektur keine Befunde |

#### Befund im ersten Lauf

| Regel | Datei | Befund | Bewertung und Maßnahme |
|---|---|---|---|
| `I001` | `tests/test_kalenderwoche.py`, Zeile 2 | Importblock nicht sortiert: `woche_wechseln` muss vor `wochenbeginn_bestimmen` stehen (der Unterstrich sortiert vor dem Buchstaben `n`) | berechtigt; Reihenfolge von Hand korrigiert, nicht mit `--fix` |

#### Befehl

```powershell
py -3.9 -m ruff --version
py -3.9 -m ruff check src tests
```

#### Tatsächliche Ausgabe nach der Korrektur

```text
ruff 0.17.6
All checks passed!
```

#### Auswertung

Nach der Korrektur meldete Ruff keine Befunde. Zusätzlich wurde geprüft, was Ruff nicht
prüft: Der Klassen-Docstring von `TestErgaenzteGrenzfaelle` war mit 76 Zeichen länger als
die 72 Zeichen für Docstrings aus dem Coding-Standard und wurde gekürzt. Danach ist in den
beiden neuen Dateien keine Zeile länger als 79 Zeichen und kein Kommentar oder Docstring
länger als 72 Zeichen.

## Schemaprüfung des Datenbankentwurfs

Die Schemaprüfung prüft die **entworfene** Tabellendefinition aus dem
[Datenmodell](../design/datenmodell.md#tabellendefinition-entwurf) mit SQLite. Sie ist von
den automatisierten Anwendungstests getrennt:

| | Schemaprüfung | Automatisierte Anwendungstests |
|---|---|---|
| Gegenstand | SQL-Block „Tabellendefinition (Entwurf)“ in `docs/design/datenmodell.md` | Code in `src/` (Anwendungslogik und Speicherung) |
| Umfang | 75 Prüffälle (Einfügen und Löschen von Datensätzen) | 8 Tests in `tests/test_anwendungslogik.py` |
| Werkzeug | Prüfskript [`schema_pruefung.py`](schema_pruefung.py) | `unittest` |
| Nachweis für | Bedingungen von Tabellen, Schlüsseln und CHECK-Bedingungen im Entwurf | Verhalten der implementierten Funktionen |

Die Schemaprüfung ist kein Nachweis eines Akzeptanzkriteriums: Die Funktionen, die diese
Tabellen nutzen sollen, sind noch nicht implementiert, und die implementierte Tabelle
`modul` hat die CHECK-Bedingung für die Länge des Namens noch nicht (Entscheidung T-1).

*Ergänzt am 06.12.2026 (#23):* Seit #23 legt `datenbank.tabellen_anlegen` die Tabellen mit
dieser Definition an, auch mit der CHECK-Bedingung für `modul`. Die automatisierten Tests
dazu stehen in [Lauf 7](#lauf-7--datenbank-schema-und-persistenz-issue-23). Die
Schemaprüfung bleibt ein Nachweis für den Entwurf; die Zahl „8 Tests“ in der Tabelle
oben beschreibt den Stand vom 03.12.2026.

### Schemaprüfung 1 – Tabellendefinition mit SQLite 3.33.0 auf dem Windows-PC

| Merkmal | Wert |
|---|---|
| Datum | 03.12.2026 |
| Branch | `konsistenzrunde-v0-3` |
| Geprüfter Stand | Commit `f81e6da`; `docs/design/datenmodell.md` in diesem Stand |
| Art des Laufs | lokale Prüfung auf meinem Windows-PC |
| Umgebung | Windows-PC, Python 3.9.1, SQLite 3.33.0 |
| Prüfskript | `schema_pruefung.py`, beim Lauf im Ordner `Downloads` gespeichert; unverändert übernommen nach [`docs/testing/schema_pruefung.py`](schema_pruefung.py) (SHA-256 `908454c926bc8609287a89555b6b5e6c9b4cef90f3754dfd971657a397d6633b`) |
| Datenbank | ausschließlich `:memory:`; jeder Prüffall in einer neuen, leeren Datenbank. `lernzeit.db` wurde nicht geöffnet. |
| Ergebnis | 75 von 75 Prüffällen wie erwartet (26 erwartete Annahmen, 49 erwartete Ablehnungen), 0 Abweichungen, Rückgabewert 0 |

#### Tatsächlich ausgeführter Befehl

Im Projektstammverzeichnis, laut meiner PowerShell-Ausgabe:

```powershell
py -3.9 "$HOME\Downloads\schema_pruefung.py" docs\design\datenmodell.md
```

#### Befehl zum Wiederholen

Im Projektstammverzeichnis:

```powershell
py -3.9 docs\testing\schema_pruefung.py docs\design\datenmodell.md
```

Das Skript liest das Datenmodell nur und legt keine Datei an. Der Rückgabewert ist 0, wenn
alle Fälle wie erwartet ausgehen, sonst 1.

#### Ergebnis

Die vollständige Konsolenausgabe hat ChatGPT mit mir geprüft. Abschließender Ausschnitt der
tatsächlichen Ausgabe (die 75 Zeilen der einzelnen Prüffälle sind hier nicht wiedergegeben):

```text
Fälle: 75, wie erwartet: 75, Abweichungen: 0
ERGEBNIS: ALLE FÄLLE WIE ERWARTET
Rückgabewert: 0
```

Die anschließende Ausführung von `git status --short` lieferte keine Ausgabe.

Die folgenden Werte habe ich aus der Ausgabe übertragen:

| Prüfpunkt | Ergebnis |
|---|---|
| SQL-Block | 30 Zeilen, 3 `CREATE TABLE`-Befehle |
| Umgebung | 3 Tabellen angelegt; `PRAGMA foreign_keys` = 1 im normalen Prüfbetrieb; kein Index `aktivitaet_datum_idx` (T-3) |
| Prüffälle | 75, davon 26 erwartete Annahmen und 49 erwartete Ablehnungen |
| Abweichungen | 0 |
| Rückgabewert | 0 |
| Git-Arbeitsverzeichnis | nach der Prüfung unverändert |

#### Geprüfte Bereiche

| Bereich | Prüffälle | Inhalt |
|---|---|---|
| Modul | 1–7 | Namen mit 1, 50 und 51 Zeichen, leer, `NULL`; Leerzeichen am Rand und Doppelnamen werden angenommen, weil nur der Python-Code sie prüft (E14, T-2) |
| Datum | 8–33 | gültige Tage, Schaltjahre, Jahre 0001 und 9999; nicht existierende Tage, Monat 00 und 13, Tag 00 und 32, Jahr 0000, falsche Formate, Uhrzeit, Leerzeichen, julianisches Datum, leerer Text, `NULL`; ein Datum in der Zukunft wird angenommen, weil nur der Python-Code E13 prüft |
| Dauer | 34–41 | 1 und 1440 Minuten; 0, −5, 1441, Dezimalzahl, Text, `NULL` |
| Kategorie und Modul | 42–50 | alle vier Kategorien; unbekannte Kategorie, Kleinschreibung, `NULL`; Lernen ohne Modul, Arbeit mit Modul |
| Fremdschlüssel | 51–53 | nicht vorhandenes Modul mit `foreign_keys = ON` (abgelehnt) und `OFF` (angenommen); Löschen eines Moduls, das eine Lernaktivität hat (abgelehnt) |
| Wochenziel | 54–73 | Montage in vergangenen, aktuellen und künftigen Wochen; Dienstag, Sonntag, ungültiger Tag, Jahr 0000, falsches Format, `NULL`, zweites Ziel für denselben Montag; 60, 180 und 10.080 Minuten; 0, 59, 90, 10.140, Dezimalzahl, `NULL` |
| Beispiel | 74–75 | Beispielwoche KW 46 aus dem Datenmodell; Löschen eines Wochenziels |

#### Grenzen der Prüfung

- Geprüft ist der **Entwurf** der Tabellen, nicht der Code. `aktivitaet` und `wochenziel`
  sind nicht implementiert; `modul` ist ohne die CHECK-Bedingung für die Länge
  implementiert.
- Regeln, die nur der Python-Code prüft (Leerzeichen am Rand, Eindeutigkeit der
  Modulnamen mit `casefold()`, Datum nicht in der Zukunft, Umwandlung von `TT.MM.JJJJ`),
  sind hier nicht nachgewiesen. Die Prüffälle zeigen nur, dass SQLite sie nicht abfängt.
- Prüffall 75 (Wochenziel löschen) vergleicht nur die **Anzahl** der Aktivitäten vor und
  nach dem Löschen. Ob die Aktivitäten inhaltlich unverändert bleiben und die
  Wochenübersicht danach richtig angezeigt wird, ist nicht geprüft. **AC-04.11 ist dadurch
  nicht vollständig getestet.**
- Der Fall mit `foreign_keys = OFF` zeigt nur, warum `PRAGMA foreign_keys = ON` nötig ist.
  Ob die geplante Funktion `verbindung_oeffnen` den Befehl setzt, ist erst nach ihrer
  Umsetzung prüfbar.
- Die Abfragen für die Wochenübersicht (Summen je Modul und Kategorie) sind nicht geprüft.
- Das Prüfskript ist ein Hilfsskript und gehört nicht zum Geltungsbereich des
  Coding-Standards und der Ruff-Prüfung (`src/` und `tests/`), ebenso wie
  `docs/design/diagramme_erzeugen.py`.
