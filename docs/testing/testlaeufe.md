# Testläufe – Lernzeit-Tracker

Dieses Dokument protokolliert tatsächlich ausgeführte automatisierte Tests mit dem jeweiligen Git-Stand und der Konsolenausgabe.

*Ergänzt am 03.12.2026:* Zusätzlich protokolliert es die tatsächlich ausgeführten Prüfungen
mit dem Linter Ruff (Abschnitt [Statische Prüfung mit Ruff](#statische-prüfung-mit-ruff)).

*Ergänzt am 03.12.2026 (abends):* Außerdem protokolliert es die Prüfung des
Datenbankentwurfs mit SQLite (Abschnitt
[Schemaprüfung des Datenbankentwurfs](#schemaprüfung-des-datenbankentwurfs)). Die
Prüffälle dieser Schemaprüfung sind **keine** automatisierten Anwendungstests und werden
nicht zu den acht Tests in `tests/` gezählt.

*Ergänzt am 16.12.2026 (#29):* Außerdem protokolliert es die Messung der
Qualitätsanforderungen (Abschnitt
[Messung der Qualitätsanforderungen](#messung-der-qualitätsanforderungen-issue-29)).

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

*Anonymisiert am 16.12.2026:* In der folgenden Ausgabe ist der Windows-Benutzername im Pfad durch `<Benutzer>` ersetzt. Sonst ist die Ausgabe unverändert; das Testergebnis ist davon nicht berührt.

```text
PS C:\Users\<Benutzer>\lernzeit-tracker-projekt> py -3.9 -m unittest discover -s tests -t . -v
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

## Lauf 10 – Aktivität speichern (Issue #19)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Branch | `aktivitaeten-19` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `b23a4a2` (Merge von PR #65) plus die noch nicht committeten Änderungen in `src/logik/aktivitaeten.py`, `tests/test_aktivitaeten.py`, `tests/test_datenbank.py` und die neue Datei `src/speicherung/aktivitaet_repository.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0 |
| Bezug | Issue #19; REQ-02.1, REQ-02.4, REQ-03.1 (Logik), REQ-06.1 (Einträge); E3, E4, L-1, L-2, T-4 |
| Gesamtergebnis | 72 von 72 bestanden, Ausgabe `OK` |
| Laufzeit | 0,783 Sekunden |

Neu gegenüber Lauf 9 (die 59 bisherigen Tests sind unverändert):

- In `tests/test_aktivitaeten.py` die Klasse `TestKategorien` mit dem mit #19 ergänzten
  TC-U-KAT-01 (AC-02.6 auf Logikebene; die TC-ID wurde nach diesem Lauf nur im Kommentar
  des Tests nachgetragen) und die Klasse `TestAktivitaetEintragen` mit TC-I-AKT-01 bis 16 aus dem Testkonzept
  (11 Testmethoden, mehrere Werte mit `subTest`), jeweils mit einer Datenbank im
  Arbeitsspeicher und eingeschalteter Fremdschlüsselprüfung.
- In `tests/test_datenbank.py` der mit #19 ergänzte TC-I-DB-09 (Module und Einträge nach
  Schließen und erneutem Öffnen in einer temporären Datei).

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben. Damit
der Red-Lauf nicht nur an einem Importfehler scheitert, gab es dabei nur Hüllen:
`KATEGORIEN = ()`, ein `AktivitaetService`, dessen `eintragen` nichts prüft und `None`
zurückgibt, und ein `AktivitaetRepository`, dessen `speichern` nichts speichert. Befehl
`py -3.9 -m unittest discover -s tests -t .`, tatsächliches Ergebnis: `Ran 72 tests`,
`FAILED (failures=16, errors=4)`. Betroffen waren nur die 13 neuen Testmethoden; die 59
bisherigen bestanden. Die 16 Fehlschläge sind `AssertionError` (11-mal
`ValueError not raised`, dazu fehlende Zeilen, falsche Rückgabe `None` und leere
`KATEGORIEN`). Die 4 `errors` sind `IndexError: list index out of range` in TC-I-AKT-03/04
und TC-I-AKT-15: Der Test liest die zuletzt gespeicherte Zeile, und die Hülle hatte keine
gespeichert. Auch sie zeigen also das fehlende Verhalten, keinen Ladefehler.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
```

### Tatsächliche Konsolenausgabe

```text
b23a4a2 Merge pull request #65 from Aboode24/kalenderwochen-51
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
Ran 72 tests in 0.783s

OK
```

Der Architekturtest allein (`py -3.9 -m unittest tests.test_architektur`) ergab
`Ran 4 tests in 0.030s`, `OK`; er prüft auch die neue Datei
`src/speicherung/aktivitaet_repository.py` und die neuen Importe in
`src/logik/aktivitaeten.py`. Nach dem Lauf gab es im Projektordner keine Datei
`lernzeit.db` (`ls *.db`: keine Datei).

### Überdeckungsmessung (C0 und C1)

Erste tatsächliche Messung im Projekt, nach Testkonzept, Abschnitt 9. `coverage.py` war
vorher nicht installiert; Claude Code hat es am 07.12.2026 auf meinem PC installiert
(`py -3.9 -m pip install coverage`, Version 7.10.7 with C extension). Die Datei `.coverage`
wurde nach der Messung gelöscht.

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                            5      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     57      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      16      0      4      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        143      0     36      0   100%
```

| Maß | Ergebnis | Bewertung |
|---|---|---|
| Anweisungsüberdeckung C0 (`Stmts`/`Miss`) | 143 von 143 Anweisungen ausgeführt | keine ungetestete Anweisung |
| Zweigüberdeckung C1 (`Branch`/`BrPart`) | 36 von 36 Zweigen, 0 nur teilweise ausgeführt | jeder Zweig jeder Bedingung ausgeführt |

Die Spalte `Cover` von coverage.py fasst C0 und C1 zusammen; deshalb sind beide oben
getrennt ausgewiesen. `src/oberflaeche/` und `src/main.py` gibt es noch nicht; der
Ausschluss ist wirkungslos. 100 % Überdeckung heißt nur, dass jede Anweisung und jeder
Zweig mindestens einmal lief, nicht, dass jede fachliche Kombination geprüft ist.

**Mehrfachbedingung „Lernen ohne Modul“** (Testkonzept, Abschnitt 9): Die beiden
Bedingungen „Kategorie ist Lernen“ und „Modul-ID fehlt“ sind in allen vier Kombinationen
getestet: Lernen ohne Modul (TC-I-AKT-05, 06), Lernen mit Modul (TC-I-AKT-01), andere
Kategorie ohne Modul (TC-I-AKT-02 bis 04), andere Kategorie mit Modul (TC-I-AKT-08
bis 10). Den Kontrollflussgraphen von Hand zu zeichnen (Testkonzept, Abschnitt 9) ist
eine Aufgabe für mich und noch nicht erledigt. *Seit 07.12.2026:* siehe
[Kontrollflussanalyse](#kontrollflussanalyse-manuell-testkonzept-abschnitt-9).

### Auswertung

- Alle 59 bisherigen Tests bestehen unverändert.
- **Kombination Kategorie × Modul** (Testkonzept, Abschnitt 5, All Combinations): alle
  10 Fälle getestet: 4 Kategorien mit Modul (TC-I-AKT-01, 08 bis 10), 4 ohne Modul
  (TC-I-AKT-02 bis 05), Lernen ohne Modul bei leerer Modulliste (TC-I-AKT-06), Lernen mit
  unbekanntem Modul (TC-I-AKT-07). **Datum und Dauer** nach Base Choice: je eine
  ungültige Klasse gegenüber der Basis (TC-I-AKT-14) und die Grenzwerte 1 und 1440
  (TC-I-AKT-15); alle Klassen sind schon auf Unit-Ebene geprüft (Lauf 8).
- In jedem Fehlerfall prüft der Test zusätzlich, dass die Tabelle `aktivitaet` leer
  bleibt.
- Geprüft sind Logik und Speicherung. Anzeige der Liste, sichtbare Meldungen und das
  Anzeigen der Woche nach dem Speichern gehören zu #22, #25 und #26.

## Lauf 11 – Nicht-Speichern bei allen ungültigen Klassen (Issue #19)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Branch | `aktivitaeten-19` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: derselbe wie in [Lauf 10](#lauf-10--aktivität-speichern-issue-19), dazu die Erweiterung von TC-I-AKT-14 in `tests/test_aktivitaeten.py`; `src/` unverändert |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe verglichen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #19; AC-02.2, AC-02.4, AC-02.5, AC-02.10 (Nicht-Speichern) |
| Gesamtergebnis | 72 von 72 bestanden, Ausgabe `OK` |
| Laufzeit | 0,571 Sekunden |

**Änderung:** TC-I-AKT-14 (`test_ungueltiges_datum_oder_dauer_speichert_nichts`) prüfte
in Lauf 10 nur DAT-U4 und DAU-U3. Jetzt prüft er außerdem je einen Vertreter von DAT-U1
(`""`), DAT-U2 (`"2026-11-12"`), DAT-U3 (`"31.02.2026"`), DAU-U4 (`"1441"`), DAU-U1
(`""`) und DAU-U2a (`"abc"`), mit den Eingaben aus TC-U-DAT-05, 06, 08 und
TC-U-DAU-06, 07, 08. In jedem Fall erwartet er den `ValueError` mit der passenden Meldung
und eine leere Tabelle `aktivitaet`. Die übrigen Integrationstests für ungültige Eingaben
(TC-I-AKT-05 bis 13) prüfen die leere Tabelle schon seit Lauf 10.

**Kein Red-Lauf:** Die Erweiterung prüft vorhandenes Verhalten; `src/` wurde nicht
geändert. Die neuen Fälle bestanden deshalb sofort. Das ist kein Test-First-Nachweis,
sondern eine Ergänzung der Prüfung.

**Ausgabe:** Befehl `py -3.9 -m unittest discover -s tests -t . -v`. Die Ausgabe ist
Zeile für Zeile gleich der Ausgabe von Lauf 10 (mit `diff` verglichen), bis auf die
letzte Zeile `Ran 72 tests in 0.571s`; die Anzahl der Testmethoden ist gleich, weil nur
Untertests hinzukamen. Architekturtest allein: `Ran 4 tests in 0.016s`, `OK`. Keine Datei
`lernzeit.db`.

**Überdeckung (C0 und C1):** dieselben Befehle wie in Lauf 10; `.coverage` danach
gelöscht. Ergebnis unverändert:

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                            5      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     57      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      16      0      4      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        143      0     36      0   100%
```

| Maß | Ergebnis |
|---|---|
| C0 (Anweisungen) | 143 von 143 |
| C1 (Zweige) | 36 von 36, 0 nur teilweise |

Die Überdeckung ändert sich nicht, weil die neuen Fälle nur schon ausgeführte Zweige
nehmen. Der Nutzen liegt darin, dass das Nicht-Speichern jetzt für jede ungültige Klasse
von Datum und Dauer in der Datenbank geprüft ist und nicht nur aus dem Ablauf folgt.

**Eigener Kontrolllauf (07.12.2026, nach meinen Angaben):** Auf demselben Arbeitsstand
habe ich in PowerShell 72 von 72 Tests, 4 von 4 Architekturtests, Ruff ohne Befunde,
`git diff --check` ohne Fehler und C0 143/143, C1 36/36 (ohne Oberfläche und `main.py`)
erhalten; die Coverage-Dateien habe ich danach entfernt. Die Konsolenausgabe ist hier nicht
abgelegt.

## Kontrollflussanalyse (manuell, Testkonzept Abschnitt 9)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 11](#lauf-11--nicht-speichern-bei-allen-ungültigen-klassen-issue-19), vor dem Commit |
| Funktionen | `aktivitaeten.dauer_pruefen`, `AktivitaetService.eintragen` mit der privaten Hilfsmethode `_modul_pruefen` |
| Vergleich mit | Zweigdaten von coverage.py 7.10.7 je Zeile (`coverage json`, derselbe Befehl wie in Abschnitt 9 des Testkonzepts), ausgeführt von Claude Code am 07.12.2026; `.coverage` danach gelöscht |
| Entstehung | Ich habe die beiden Graphen mit ChatGPT am tatsächlichen Code erarbeitet. Diese Fassung lag Claude Code nicht vor. Die Graphen, Pfade und Zuordnungen unten hat **Claude Code aus dem Code abgeleitet** und mit den Zweigdaten verglichen. Ein Abgleich mit der ChatGPT-Fassung durch mich steht aus. |

Zeilennummern beziehen sich auf `src/logik/aktivitaeten.py` auf diesem Stand.

**Unterscheidung:** *Direkte Entscheidungen* sind `if`-Bedingungen in der Funktion selbst.
Nur sie zählt coverage.py als Zweige (C1). *Ausnahmewege* entstehen, wenn eine aufgerufene
Funktion einen `ValueError` auslöst; die Ausführung verlässt die Funktion dann an der
Aufrufstelle. coverage.py zählt sie nicht als Zweig. Sie sind deshalb unten getrennt
aufgeführt und gesondert Testfällen zugeordnet.

### Kontrollflussgraph `dauer_pruefen`

```mermaid
flowchart TD
    S([Start]) --> N1["54: text = eingabe.strip()"]
    N1 --> D1{"55: text == ''"}
    D1 -- ja --> E1(["56: ValueError leer"])
    D1 -- nein --> D2{"57: fullmatch(DAUER_MUSTER) is None"}
    D2 -- ja --> E2(["58: ValueError keine ganze Zahl"])
    D2 -- nein --> N2["62: minuten = int(text)"]
    N2 --> D3{"63: not 1 <= minuten <= 1440"}
    D3 -- ja --> E3(["64: ValueError Bereich"])
    D3 -- nein --> R(["68: return minuten"])
```

Drei direkte Entscheidungen, keine aufgerufene Funktion mit fachlichem Ausnahmeweg
(`int(text)` kann nach der Musterprüfung keinen Fehler mehr auslösen). Zyklomatische
Zahl 3 + 1 = 4, also vier Pfade:

| Pfad | Entscheidungen | Ergebnis | Testfälle |
|---|---|---|---|
| P1 | D1 ja | ValueError leer | TC-U-DAU-07; integriert TC-I-AKT-14 (`""`) |
| P2 | D1 nein, D2 ja | ValueError keine ganze Zahl | TC-U-DAU-08 bis 13; integriert TC-I-AKT-14 (`"abc"`) |
| P3 | D1 nein, D2 nein, D3 ja | ValueError Bereich | TC-U-DAU-05 (`"0"`), TC-U-DAU-06 (`"1441"`); integriert TC-I-AKT-14 |
| P4 | D1 nein, D2 nein, D3 nein | Rückgabe | TC-U-DAU-01 bis 04 |

**C0:** P1 bis P4 zusammen führen jede Anweisung aus. **C1:** Die sechs Zweige sind
55→56, 55→57, 57→58, 57→62, 63→64, 63→68; P1 bis P4 nehmen jeden mindestens einmal.
**Mehrfachbedingung in D3:** `1 <= minuten <= 1440` besteht aus zwei Vergleichen.
Unterschritten (`"0"`, TC-U-DAU-05), überschritten (`"1441"`, TC-U-DAU-06) und beide
erfüllt (TC-U-DAU-04 mit 1 und 1440) sind getestet; beide verletzt ist unmöglich.
coverage.py zählt D3 nur als einen Zweigpunkt.

### Kontrollflussgraph `AktivitaetService.eintragen`

```mermaid
flowchart TD
    S([Start]) --> A1["163: datum = datum_pruefen(...)"]
    A1 -. ValueError .-> X1([Ausnahmeweg X1])
    A1 --> A2["164: dauer_minuten = dauer_pruefen(...)"]
    A2 -. ValueError .-> X2([Ausnahmeweg X2])
    A2 --> D1{"167: kategorie not in KATEGORIEN"}
    D1 -- ja --> E1(["168: ValueError Kategorie"])
    D1 -- nein --> A3["172: _modul_pruefen(...)"]
    A3 -. ValueError .-> X3([Ausnahmeweg X3])
    A3 --> A4["173: speichern(...)"]
    A4 -. ValueError .-> X4([Ausnahmeweg X4, T-4])
    A4 --> R(["176: return datum"])
```

```mermaid
flowchart TD
    S([Start _modul_pruefen]) --> M1{"190: kategorie != 'Lernen'"}
    M1 -- ja --> M2{"191: modul_id is not None"}
    M2 -- ja --> F1(["192: ValueError Nur Lernaktivitäten"])
    M2 -- nein --> R1(["196: return"])
    M1 -- nein --> M3{"197: modul_id is None"}
    M3 -- nein --> R2(["Ende ohne return"])
    M3 -- ja --> M4{"201: alle_laden() nicht leer"}
    M4 -- ja --> F2(["202: ValueError Modul wählen"])
    M4 -- nein --> F3(["205: ValueError zuerst Modul anlegen"])
```

**Direkte Entscheidungen:** eine in `eintragen` (D1, Zeile 167) und vier in
`_modul_pruefen` (M1 bis M4). Zyklomatische Zahl: `eintragen` 1 + 1 = 2,
`_modul_pruefen` 4 + 1 = 5.

**Ausnahmewege aufgerufener Funktionen** (keine C1-Zweige):

| Weg | Aufruf | Auslöser | Testfälle |
|---|---|---|---|
| X1 | `datum_pruefen` (Zeile 163) | DAT-U1 bis U4 | TC-I-AKT-14 (`"14.11.2026"`, `""`, `"2026-11-12"`, `"31.02.2026"`); die Entscheidungen in `datum_pruefen` selbst prüfen TC-U-DAT-01 bis 10 |
| X2 | `dauer_pruefen` (Zeile 164) | DAU-U1 bis U4 | TC-I-AKT-14 (`"0"`, `"1441"`, `""`, `"abc"`); Entscheidungen siehe oben |
| X3 | `_modul_pruefen` (Zeile 172) | Wege F1, F2, F3 | TC-I-AKT-08/09/10, 05, 06 |
| X4 | `AktivitaetRepository.speichern` (Zeile 173) | Modul existiert nicht (T-4) | TC-I-AKT-07 |

Ein `sqlite3.Error` aus `speichern` wäre ein weiterer, unerwarteter Ausnahmeweg. Er wird
nach T-4 nicht abgefangen und ist nicht getestet.

**Pfade durch `eintragen`:**

| Pfad | Verlauf | Ergebnis | Testfälle |
|---|---|---|---|
| P1 | X1 | ValueError Datum, nichts gespeichert | TC-I-AKT-14 |
| P2 | A1, X2 | ValueError Dauer, nichts gespeichert | TC-I-AKT-14 |
| P3 | A1, A2, D1 ja | ValueError Kategorie, nichts gespeichert | TC-I-AKT-11/12/13 |
| P4 | … D1 nein, M1 ja, M2 ja (F1) | ValueError, nichts gespeichert | TC-I-AKT-08/09/10 |
| P5 | … D1 nein, M1 ja, M2 nein (R1), A4 | gespeichert ohne Modul | TC-I-AKT-02, 03/04, TC-I-DB-09 |
| P6 | … D1 nein, M1 nein, M3 ja, M4 ja (F2) | ValueError, nichts gespeichert | TC-I-AKT-05 |
| P7 | … D1 nein, M1 nein, M3 ja, M4 nein (F3) | ValueError, nichts gespeichert | TC-I-AKT-06 |
| P8 | … D1 nein, M1 nein, M3 nein (R2), X4 | ValueError T-4, nichts gespeichert | TC-I-AKT-07 |
| P9 | … D1 nein, M1 nein, M3 nein (R2), A4 | gespeichert mit Modul | TC-I-AKT-01, 15, 16, TC-I-DB-09 |

### Vergleich mit der Messung

| Funktion | Zweige laut Graph | Zweige laut coverage.py (Zeilenpaare) | nicht ausgeführt |
|---|---|---|---|
| `dauer_pruefen` | 6 | 55→56, 55→57, 57→58, 57→62, 63→64, 63→68 | keine |
| `eintragen` | 2 | 167→168, 167→172 | keine |
| `_modul_pruefen` | 8 | 190→191, 190→197, 191→192, 191→196, 197→Ende, 197→201, 201→202, 201→205 | keine |

Die übrigen 6 der 22 Zweige in `aktivitaeten.py` gehören zu `datum_pruefen` (92, 97,
113). Die 4 Zweige in `aktivitaet_repository.py` (46→47, 46→48, 64→65, 64→Ende) liegen
hinter dem Aufruf in Zeile 173: Zeile 46 ist „Modul-ID vorhanden?“ (P5 gegen P8/P9), Zeile
64 ist der Ausnahmeweg X4 (P8) gegen das Speichern (P9).

**Ergebnis:** Die aus den Graphen abgeleiteten Zweige stimmen mit den von coverage.py
gemeldeten überein; es gibt keinen Zweig, den das Werkzeug kennt und der Graph nicht,
und umgekehrt. Das Ende ohne `return` von `_modul_pruefen` (197→Ende) zeigt das Werkzeug
als eigenen Zweig; es entspricht R2. Die Ausnahmewege X1 bis X4 erscheinen in der Messung
nicht als Zweige. Dass sie ausgeführt werden, zeigen nur die Testfälle der Tabelle oben.
Die Mehrfachbedingung „Lernen ohne Modul“ ist in [Lauf 10](#überdeckungsmessung-c0-und-c1)
ausgewertet (vier Kombinationen).

## Lauf 12 – Aktivität löschen (Issue #24)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Branch | `aktivitaeten-loeschen-24` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `77430e2` (Merge von PR #66) plus die noch nicht committeten Änderungen in `src/logik/aktivitaeten.py`, `src/speicherung/aktivitaet_repository.py`, `tests/test_aktivitaeten.py` und `tests/test_datenbank.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #24; REQ-07.1 (Logik und Speicherung), REQ-06.1 (AC-06.3); E6 |
| Gesamtergebnis | 77 von 77 bestanden, Ausgabe `OK` |
| Laufzeit | 0,682 Sekunden |

Neu gegenüber Lauf 11 (die 72 bisherigen Tests sind fachlich unverändert):

- In `tests/test_aktivitaeten.py` die Klasse `TestAktivitaetLoeschen` mit TC-I-AKT-17, 18
  (zwei Testmethoden: unbekannte ID 99 und denselben Eintrag zweimal löschen) und dem mit
  #24 ergänzten TC-I-AKT-19. Ausgangslage ist AC-07.1 (Mathematik 45 und 30 Minuten).
- In `tests/test_datenbank.py` TC-I-DB-04 (gelöschter Eintrag bleibt nach Schließen und
  erneutem Öffnen gelöscht, das Modul bleibt).
- Refactoring der Tests vor dem Red-Lauf: Der Aufbau von Datenbank und Services steht jetzt
  in der Hilfsfunktion `_dienste_aufbauen`, die `TestAktivitaetEintragen` und
  `TestAktivitaetLoeschen` gemeinsam nutzen; vorher stand er im `setUp` der ersten Klasse.
  Der Modul-Docstring der Testdatei war seit #19 mit 73 Zeichen zu lang und wurde gekürzt.

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben. Damit
der Red-Lauf nicht an fehlenden Methoden scheitert, gab es `AktivitaetService.loeschen`
und `AktivitaetRepository.loeschen` nur als Hüllen mit Docstring und ohne Anweisung.
Befehl `py -3.9 -m unittest discover -s tests -t .`, tatsächliches Ergebnis:
`Ran 77 tests`, `FAILED (failures=5)`, **keine** `errors`. Betroffen waren genau die fünf
neuen Testmethoden; die 72 bisherigen bestanden, auch nach dem Refactoring. Alle fünf
Fehlschläge sind fachlich (`AssertionError`):

| Testmethode | Fehlschlag |
|---|---|
| `test_eintrag_mit_30_minuten_loeschen` (TC-I-AKT-17) | Liste enthält noch den Eintrag mit 30 Minuten |
| `test_unbekannte_id` (TC-I-AKT-18) | `ValueError not raised` |
| `test_denselben_eintrag_zweimal_loeschen` (TC-I-AKT-18) | `ValueError not raised` |
| `test_eintrag_ohne_modul_loeschen` (TC-I-AKT-19) | Liste enthält noch den Eintrag Arbeit 120 |
| `test_geloeschter_eintrag_nach_neuem_oeffnen` (TC-I-DB-04) | nach dem Öffnen noch beide Einträge |

Ein technischer Testfehler (Error) wäre z. B. ein `AttributeError`, weil es die Methode
nicht gibt, oder ein `IndexError` im Testcode. Solche Fehler gab es in diesem Red-Lauf
nicht, weil die Hüllen vorhanden waren.

**Erster Green-Lauf:** 77 von 77 bestanden. Ruff meldete danach einen berechtigten Befund
(siehe [Ruff-Lauf 11](#ruff-lauf-11--aktivität-löschen-issue-24)); nach der Korrektur
des Docstrings ist dies der protokollierte Lauf.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe

```text
77430e2 Merge pull request #66 from Aboode24/aktivitaeten-19
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
Ran 77 tests in 0.682s

OK
```

Der Architekturtest allein ergab `Ran 4 tests in 0.019s`, `OK`; die Importe der beiden
geänderten Dateien sind unverändert. Nach dem Lauf gab es im Projektordner keine Datei
`lernzeit.db`.

### Überdeckungsmessung (C0 und C1) nach #24

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                            5      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      21      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        150      0     38      0   100%
```

**Messgrundlage:** C0 ist die Anweisungsmessung von coverage.py (`Stmts`/`Miss`:
ausführbare Anweisungen nach Zeilen, ohne Kommentare und Docstrings). C1 ist die
Zweigmessung mit `--branch` (`Branch`/`BrPart`). **Messumfang:** alle Dateien in `src/`;
`src/oberflaeche/` und `src/main.py` sind ausgenommen (gibt es noch nicht). Die Datei
`.coverage` wurde nach der Messung gelöscht.

| Datei | C0 (Anweisungen) | C1 (Zweige) |
|---|---|---|
| `src/logik/aktivitaeten.py` | 59 von 59 (100 %) | 22 von 22 (100 %) |
| `src/speicherung/aktivitaet_repository.py` | 21 von 21 (100 %) | 6 von 6 (100 %) |
| übrige Dateien in `src/` | 70 von 70 (100 %) | 10 von 10 (100 %) |
| **gesamt** | **150 von 150 (100 %)** | **38 von 38 (100 %), 0 nur teilweise** |

Gegenüber Lauf 11 (143/143, 36/36) kamen 7 Anweisungen und 2 Zweige hinzu: in
`AktivitaetService.loeschen` eine Anweisung ohne Verzweigung; in
`AktivitaetRepository.loeschen` die Entscheidung `rowcount == 0` (Zeile 76) mit den
Zweigen 76→77 (Fehler, TC-I-AKT-18) und 76→Ende (gelöscht, TC-I-AKT-17, 19, TC-I-DB-04).
Es gibt keine nicht ausgeführte Anweisung und keinen nicht ausgeführten Zweig.

**Nicht getestete Ausnahmewege:** Ein `sqlite3.Error` beim `DELETE` (z. B. gesperrte
Datei) wird nicht abgefangen; der `with`-Block rollt die Transaktion dann zurück. Das ist
nicht getestet. coverage.py zählt Ausnahmewege nicht als Zweige.

### Auswertung

- Alle 72 bisherigen Tests bestehen unverändert.
- **Kombination:** gelöschter Eintrag mit Modul (TC-I-AKT-17, Lernen) und ohne Modul
  (TC-I-AKT-19, Arbeit); jeweils bleiben die übrigen Einträge, die Summe je Modul und das
  Modul selbst erhalten. Ungültige Klasse LOE-U1 mit zwei Vertretern: nie vergebene ID 99
  und eine schon gelöschte ID (TC-I-AKT-18).
- **Persistenz:** Die Löschung bleibt nach Schließen und erneutem Öffnen bestehen
  (TC-I-DB-04, AC-06.3 auf Datenbankebene).
- Nicht geprüft sind Wochenziele: Es gibt noch keinen `WochenzielService` (#21). Das
  `DELETE` betrifft nur die Tabelle `aktivitaet`. Klarstellung vom 07.12.2026: Bei #21
  wird zusätzlich geprüft, dass das Löschen einer Aktivität die gespeicherten Wochenziele
  nicht verändert. Das ist vom vollständigen Persistenztest TC-I-DB-03 zu unterscheiden,
  der wie im Testkonzept (Abschnitt 6.3) bei #22 bleibt.
- Sicherheitsabfrage, Abbruch (AC-07.2) und die Aktualisierung der Anzeige nach dem
  Löschen gehören zur Oberfläche in #26, Liste und Summen in der Logik zu #22, die Abnahme
  zu #28.

## Lauf 13 – Wochenziele (Issue #21)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Branch | `wochenziele-21` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `8ca9d4f` (Merge von PR #67) plus die noch nicht committeten neuen Dateien `src/logik/wochenziele.py`, `src/speicherung/wochenziel_repository.py`, `tests/test_wochenziele.py` und die Änderung in `tests/test_datenbank.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #21; REQ-04.1, REQ-04.2, REQ-06.1 (AC-06.1 Teil Ziele, AC-06.4); E9, E10, E11, E15, E16, E17, E19 |
| Gesamtergebnis | 103 von 103 bestanden, Ausgabe `OK` |
| Laufzeit | 0,510 Sekunden |

Neu gegenüber Lauf 12 (die 77 bisherigen Tests sind unverändert):

- `tests/test_wochenziele.py` mit der Klasse `TestStundenPruefen` (TC-U-ZIE-01 bis 09,
  ohne Datenbank) und der Klasse `TestWochenzielVerwalten` (TC-I-ZIE-01 bis 15, SQLite im
  Speicher). Die Wochen und Werte stammen aus den Akzeptanzkriterien (Testkonzept 6.2,
  „heute“ = 02.12.2026).
- In `tests/test_datenbank.py` TC-I-DB-05 (gelöschtes Ziel bleibt nach Schließen und
  erneutem Öffnen gelöscht) und der mit #21 ergänzte TC-I-DB-10 (Ziele und eine Änderung
  bleiben nach Schließen und erneutem Öffnen erhalten).
- Mit #21 ergänzt (Vorschlag, Bestätigung steht aus): TC-U-ZIE-09 (führende Null),
  TC-I-ZIE-14 (Löschen einer Aktivität ändert die Wochenziele nicht, Klarstellung aus #24),
  TC-I-ZIE-15 (Wochen über den Jahreswechsel) und TC-I-DB-10. *Am 07.12.2026 von mir
  bestätigt.*

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben. Damit
der Red-Lauf nicht an fehlenden Modulen scheitert, gab es `stunden_pruefen`,
`WochenzielService` und `WochenzielRepository` nur als Hüllen mit Docstring und ohne
Anweisung (`laden` gab `None` zurück). Befehl
`py -3.9 -m unittest discover -s tests -t .`, tatsächliches Ergebnis: `Ran 103 tests`,
`FAILED (failures=38)`, **keine** `errors`. Betroffen waren genau die 26 neuen
Testmethoden; die 77 bisherigen bestanden. Die Zahl 38 ist größer als 26, weil
unittest jeden fehlgeschlagenen Untertest (`subTest`) einzeln zählt. Alle Fehlschläge
sind fachlich (`AssertionError`):

| Art des Fehlschlags | Anzahl | Ursache in der Hülle |
|---|---|---|
| `ValueError not raised` | 16 | `stunden_pruefen` und `festlegen` prüfen nichts (TC-U-ZIE-04 bis 08, TC-I-ZIE-11, 13) |
| `None != <erwarteter Wert>`, z. B. `None != 1200` | 22 | `stunden_pruefen` gibt nichts zurück; `speichern` speichert nichts, `laden` liefert `None` |

Ein technischer Testfehler (Error) wäre z. B. ein `ImportError`, weil es die Module noch
nicht gibt. Solche Fehler gab es in diesem Red-Lauf nicht, weil die Hüllen vorhanden
waren.

**Green-Lauf:** Nach der Implementierung 103 von 103 bestanden; das ist der protokollierte
Lauf.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe

```text
8ca9d4f Merge pull request #67 from Aboode24/aktivitaeten-loeschen-24
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 103 tests in 0.510s

OK
```

Der Architekturtest allein ergab `Ran 4 tests in 0.020s`, `OK`: `logik/wochenziele.py`
importiert nur `speicherung` und `logik.kalenderwoche`, `speicherung/wochenziel_repository.py`
importiert nichts aus `logik`. Nach dem Lauf gab es im Projektordner keine Datei
`lernzeit.db`.

### Überdeckungsmessung (C0 und C1) nach #21

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                            5      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      21      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        198      0     48      0   100%
```

**Messgrundlage:** C0 ist die Anweisungsmessung von coverage.py (`Stmts`/`Miss`:
ausführbare Anweisungen nach Zeilen, ohne Kommentare und Docstrings). C1 ist die
Zweigmessung mit `--branch` (`Branch`/`BrPart`). **Messumfang:** alle Dateien in `src/`;
`src/oberflaeche/` und `src/main.py` sind ausgenommen (gibt es noch nicht). Die
einzelnen Zweige wurden zusätzlich mit `py -3.9 -m coverage json` gelesen. Die Datei
`.coverage` und die JSON-Datei wurden nach der Messung gelöscht.

| Datei | C0 (Anweisungen) | C1 (Zweige) |
|---|---|---|
| `src/logik/wochenziele.py` | 31 von 31 (100 %) | 8 von 8 (100 %) |
| `src/speicherung/wochenziel_repository.py` | 17 von 17 (100 %) | 2 von 2 (100 %) |
| übrige Dateien in `src/` (unverändert) | 150 von 150 (100 %) | 38 von 38 (100 %) |
| **gesamt** | **198 von 198 (100 %)** | **48 von 48 (100 %), 0 nur teilweise** |

Gegenüber Lauf 12 (150/150, 38/38) kamen 48 Anweisungen und 10 Zweige hinzu:

| Entscheidung (Zeile) | Zweig | ausgeführt durch |
|---|---|---|
| `wochenziele.py` 46: Eingabe leer? | 46→47 (leer) | TC-U-ZIE-06, TC-I-ZIE-11 (`""`) |
| | 46→48 (nicht leer) | z. B. TC-U-ZIE-01 |
| `wochenziele.py` 48: nur Ziffern? | 48→49 (nein) | TC-U-ZIE-07, 08, TC-I-ZIE-11 |
| | 48→53 (ja) | z. B. TC-U-ZIE-01 |
| `wochenziele.py` 54: 1 bis 168? | 54→55 (nein) | TC-U-ZIE-04, 05, TC-I-ZIE-11 |
| | 54→59 (ja) | TC-U-ZIE-01 bis 03, 09 |
| `wochenziele.py` 73: kein Montag? | 73→74 (Fehler) | TC-I-ZIE-13 |
| | 73→Ende (Montag) | alle übrigen TC-I-ZIE |
| `wochenziel_repository.py` 53: keine Zeile? | 53→54 (`None`) | z. B. TC-I-ZIE-05, 06, TC-I-DB-05 |
| | 53→55 (Wert) | z. B. TC-I-ZIE-01 |

Es gibt keine nicht ausgeführte Anweisung und keinen nicht ausgeführten Zweig.

**Nicht getestete Ausnahmewege:**

- Ein `sqlite3.Error` beim `INSERT OR REPLACE` oder `DELETE` (z. B. gesperrte Datei)
  wird nicht abgefangen; der `with`-Block rollt die Transaktion dann zurück. Das ist
  nicht getestet.
- Ruft man `WochenzielRepository.speichern` direkt mit ungültigen Minuten oder einem
  anderen Tag als Montag auf, lehnt die Datenbank das mit `sqlite3.IntegrityError` ab
  (CHECK-Bedingungen). Diese Bedingungen der Tabelle `wochenziel` wurden nur in der
  [Schemaprüfung 1](#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc)
  geprüft, nicht mit einem automatisierten Test. Im Programm prüft der Service vorher.
  *Seit [Lauf 14](#lauf-14--check-bedingungen-der-wochenziele-issue-21):* mit TC-I-DB-11
  am implementierten Schema getestet.
- coverage.py zählt Ausnahmewege nicht als Zweige.

### Auswertung

- Alle 77 bisherigen Tests bestehen unverändert.
- **Äquivalenzklassen und Grenzwerte** (Testkonzept 5): gültig ZIEL-G1 (20, mit
  Randleerzeichen, mit führender Null), Grenzwerte 1, 2, 167, 168 gültig und 0, 169
  ungültig; ungültig ZIEL-U1 (leer), ZIEL-U2 (Text, Dezimalzahl, Minus, Plus, Leerzeichen
  in der Zahl, Exponent), ZIEL-U3 (0) und ZIEL-U4 (169); MON-U1 (Dienstag statt Montag).
- **Kombinationen Wochenart × Aktion:** alle neun Paare sind abgedeckt.

  | Aktion | vergangene Woche | aktuelle Woche | künftige Woche |
  |---|---|---|---|
  | festlegen (noch kein Ziel) | TC-I-ZIE-09 | TC-I-ZIE-01 | TC-I-ZIE-03 |
  | ändern | TC-I-ZIE-04 | TC-I-ZIE-02 | TC-I-ZIE-07 |
  | löschen | TC-I-ZIE-06 | TC-I-ZIE-05 | TC-I-ZIE-08 |

  Dazu: neu festlegen nach dem Löschen (TC-I-ZIE-10, E16), ungültige Eingabe bei
  vorhandenem Ziel (TC-I-ZIE-11), Löschen ohne Ziel (TC-I-ZIE-12) und Wochen über den
  Jahreswechsel (TC-I-ZIE-15). Außer in TC-I-ZIE-01, 11 und 13 (dort gibt es nur eine
  Woche mit Ziel) wird jeweils mindestens eine andere Woche mitgeprüft (E9).
- **Klarstellung aus #24:** TC-I-ZIE-14 bestanden. Nach dem Löschen einer Aktivität mit
  `AktivitaetService.loeschen` gibt es keinen Eintrag mehr; die Ziele von KW 48 (1200
  Minuten) und KW 50 (1800 Minuten) sind unverändert. Das ist nicht der vollständige
  Persistenztest TC-I-DB-03; dieser bleibt bei #22.
- **Persistenz:** Ziele, eine Änderung und eine Löschung bleiben nach Schließen und
  erneutem Öffnen erhalten (TC-I-DB-10, TC-I-DB-05). Ein Neustart des Programms mit
  Oberfläche ist das nicht; der folgt mit #25 und der Abnahme in #28.
- Nicht Teil dieses Laufs: Zielvergleich (#52), Wochenübersicht mit Summen (#22),
  Eingabefeld, Anzeige, Sicherheitsabfrage und Abbruch beim Löschen (#26), Abnahme
  (#28).

## Lauf 14 – CHECK-Bedingungen der Wochenziele (Issue #21)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Branch | `wochenziele-21` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `8ca9d4f` (Merge von PR #67) plus alle noch nicht committeten Änderungen zu #21 wie in Lauf 13, dazu TC-I-DB-11 in `tests/test_datenbank.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #21; Datenmodell (Tabelle `wochenziel`); E9, E10, E15 |
| Gesamtergebnis | 104 von 104 bestanden, Ausgabe `OK` |
| Laufzeit | 0,550 Sekunden |

Neu gegenüber Lauf 13 ist nur TC-I-DB-11
(`TestDatenbankbedingungen.test_bedingungen_der_wochenziele`): Er prüft die
CHECK-Bedingungen und den Primärschlüssel der Tabelle `wochenziel` direkt per SQL am
Schema, das `tabellen_anlegen` tatsächlich anlegt. Bis dahin waren diese Bedingungen nur in
der [Schemaprüfung 1](#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc)
am Entwurf geprüft.

**Kein Red-Lauf:** Der Test prüft ein schon vorhandenes Schema und bestand deshalb beim
ersten Lauf. Damit er Fehler erkennen kann, hat Claude Code eine Gegenprobe außerhalb des
Projekts gemacht: dieselben Fälle gegen eine Tabelle `wochenziel` **ohne**
CHECK-Bedingungen in einer Datenbank im Speicher. Ergebnis: Sieben der acht Fälle wurden
angenommen, nur das zweite Ziel derselben Woche scheiterte am Primärschlüssel. Ohne die
Bedingungen würde TC-I-DB-11 also fehlschlagen. Dabei fiel auf, dass im ersten Entwurf
des Tests vier Fälle denselben Montag nutzten; ein fälschlich angenommener Fall hätte die
folgenden über den Primärschlüssel scheitern lassen und so verdeckt. Jeder Fall hat jetzt
einen eigenen Montag.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe

```text
8ca9d4f Merge pull request #67 from Aboode24/aktivitaeten-loeschen-24
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 104 tests in 0.550s

OK
```

Der Architekturtest allein ergab `Ran 4 tests in 0.021s`, `OK`. Nach dem Lauf gab es im
Projektordner keine Datei `lernzeit.db`.

### Überdeckungsmessung (C0 und C1) nach TC-I-DB-11

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                            5      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      21      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        198      0     48      0   100%
```

Messgrundlage und Messumfang wie in Lauf 13; die Datei `.coverage` wurde danach gelöscht.
C0 198 von 198 (100 %), C1 48 von 48 (100 %), unverändert gegenüber Lauf 13, weil
TC-I-DB-11 nur SQL auf das Schema ausführt und keinen Code in `src/` neu durchläuft.

### Auswertung

- Alle 103 Tests aus Lauf 13 bestehen unverändert.
- TC-I-DB-11 bestanden: Die Grenzwerte 60 und 10080 Minuten an Montagen werden
  gespeichert. 59 und 10140 Minuten, 90 Minuten (nicht durch 60 teilbar), 60.5 Minuten
  (keine ganze Zahl), ein Dienstag, der 30.02.2026, das Format `07.12.2026` und ein
  zweites Ziel derselben Woche lösen jeweils `sqlite3.IntegrityError` aus. In der Tabelle
  stehen danach nur die zwei Zeilen der Gegenprobe.
- Nicht geprüft ist ein Text wie `'60'` als Minutenwert: SQLite wandelt ihn wegen der
  Spaltenart `INTEGER` vor der Prüfung in die Zahl 60 um. Das ist kein Fehler des
  Schemas, sondern Verhalten von SQLite. *Am 07.12.2026 von mir als bekannte technische
  Eigenschaft übernommen;* TC-I-DB-11 mit der Gegenprobe ist bestätigt.

## Lauf 15 – Wochenübersicht (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Branch | `wochenuebersicht-22` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `ababa65` (Merge von PR #69) plus die noch nicht committeten neuen Dateien `src/logik/wochenauswertung.py` und `tests/test_wochenauswertung.py` und die Änderungen in `src/datenobjekte.py`, `src/speicherung/aktivitaet_repository.py`, `tests/test_datenbank.py`, `tests/test_aktivitaeten.py` und `tests/test_wochenziele.py` (in den beiden letzten nur Kommentare) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #22; REQ-05.2, REQ-05.3, REQ-06.1 (AC-06.1); AC-05.1 bis AC-05.5, AC-05.8; E10, E21, E22 |
| Gesamtergebnis | 115 von 115 bestanden, Ausgabe `OK` |
| Laufzeit | 0,659 Sekunden |

Neu gegenüber Lauf 14 (die 104 bisherigen Tests sind fachlich unverändert):

- `tests/test_wochenauswertung.py` mit der Klasse `TestWochenuebersichtBerechnen`
  (TC-I-UEB-01 bis 04, 10 bis 15, SQLite im Speicher). Die Einträge werden wie in der App
  über den `AktivitaetService` gespeichert; die Wochen und Werte stammen aus den
  Akzeptanzkriterien (Beispielwoche KW 46, 09.–15.11.2026).
- In `tests/test_datenbank.py` TC-I-DB-03 (Module, Einträge und Ziele bleiben nach
  Schließen und erneutem Öffnen erhalten; die Übersicht ändert die Ziele nicht).
- Mit #22 ergänzt (Vorschlag, Bestätigung steht aus): TC-I-UEB-14 (AC-05.5 auf
  Logikebene) und TC-I-UEB-15 (Einträge um den Jahreswechsel). *Am 08.12.2026 von mir
  bestätigt.*
- In `tests/test_datenbank.py`, `tests/test_aktivitaeten.py` und `tests/test_wochenziele.py`
  sind vier Kommentare angepasst, die „folgt mit #22“ ankündigten. Die Tests selbst lesen
  weiter per SQL und sind unverändert.

**Lauf vor der Implementierung (Test-First, Red):** Zuerst die Tests geschrieben. Damit
der Red-Lauf nicht an fehlenden Modulen scheitert, gab es die Datenobjekte `Aktivitaet`
und `Wochenuebersicht` bereits vollständig (nur Felder, kein Verhalten), dazu die drei
Lesemethoden des `AktivitaetRepository` als Hüllen mit leerer Rückgabe (`[]` bzw. `{}`)
und `WochenuebersichtService.berechnen` als Hülle ohne Anweisung (Rückgabe `None`).
Befehl `py -3.9 -m unittest discover -s tests -t .`, tatsächliches Ergebnis:
`Ran 115 tests`, `FAILED (failures=3, errors=10)`. Betroffen waren genau die 11 neuen
Testmethoden; die 104 bisherigen bestanden.

| Art | Anzahl | Ursache in der Hülle |
|---|---|---|
| Fehlschlag `ValueError not raised` | 2 | `berechnen` prüft den Montag nicht (TC-I-UEB-13, Dienstag und Sonntag als Untertests) |
| Fehlschlag `Lists differ: [] != [Aktivitaet(...)]` | 1 | `im_zeitraum_laden` liefert nichts (TC-I-DB-03) |
| Fehler `AttributeError: 'NoneType' object has no attribute ...` | 10 | `berechnen` gibt `None` zurück (TC-I-UEB-01 bis 04, 10, 11, 12, 14, 15; TC-I-UEB-04 mit zwei Untertests) |

Anders als in Lauf 13 gab es diesmal **Fehler** (Errors) und nicht nur Fehlschläge: Die
Tests greifen auf Felder der zurückgegebenen `Wochenuebersicht` zu, und die Hülle gab
`None` zurück. Die Ursache ist die fehlende Implementierung, kein Fehler im Testcode;
ein `ImportError` trat nicht auf.

**Green-Lauf:** Nach der Implementierung 115 von 115 bestanden; das ist der protokollierte
Lauf.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe

```text
ababa65 Merge pull request #69 from Aboode24/anforderungen-quellenpruefung-10
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 115 tests in 0.659s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.022s

OK
```

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           25      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 16      0      2      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        243      0     50      0   100%
```

Messgrundlage und Messumfang wie in Lauf 13 (`src/` ohne Oberfläche und `main`, die es
noch nicht gibt); die Datei `.coverage` wurde danach gelöscht. C0 243 von 243 (100 %),
C1 50 von 50 (100 %). Neu sind `src/logik/wochenauswertung.py` (16 Anweisungen,
2 Zweige: Montag oder kein Montag), 20 Anweisungen in `src/datenobjekte.py` und
9 Anweisungen in `src/speicherung/aktivitaet_repository.py`. Kein Zweig ist offen.
coverage.py zählt die Ergänzung fehlender Kategorien mit `dict.get(kategorie, 0)` nicht
als Zweig; dass sowohl vorhandene als auch fehlende Kategorien vorkommen, zeigen
TC-I-UEB-02 (Sonstiges fehlt) und TC-I-UEB-04 (alle fehlen).

### Auswertung

- Alle 104 Tests aus Lauf 14 bestehen unverändert.
- TC-I-UEB-01, 02 (AC-05.1, 05.2): Mathematik 75, BWL 60, Lernzeit 135; je Kategorie
  Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0 in der Reihenfolge von `KATEGORIEN`.
- TC-I-UEB-03, 04 (AC-05.3, 05.4): Sonntag und Montag zählen zu verschiedenen Wochen; eine
  Woche ohne Einträge liefert überall 0 und leere Listen, auch wenn die Nachbarwochen
  direkt an den Grenzen Einträge haben.
- TC-I-UEB-10 bis 12, 15 (E22, AC-05.6, AC-05.8, E10): nur Module mit Lernzeit; KW 53/2026
  mit Sonntag 03.01.2027; Reihenfolge der Einträge nach Datum und Eintragen; Einträge um
  den Jahreswechsel in der Woche ihres Montags.
- TC-I-UEB-13: Dienstag und Sonntag als `montag` lösen „kein Montag“ aus.
- TC-I-UEB-14 (AC-05.5, Logik): nach einem weiteren Eintrag liefert die nächste
  Berechnung 95 statt 75 Minuten. Die Anzeige ohne Neustart prüft erst ST-04 (#26).
- TC-I-DB-03 (AC-06.1): zwei Module, drei Einträge (mit ID, Datum, Dauer, Kategorie und
  Modulname) und die Ziele KW 48 = 1200 und KW 50 = 1800 Minuten sind nach dem erneuten
  Öffnen unverändert, KW 49 hat kein Ziel; die Übersicht der KW 48 ändert daran nichts.
- Nicht geprüft ist die Anzeige in der Oberfläche; es gibt sie noch nicht (#26).

## Lauf 16 – Neuberechnung nach dem Löschen (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Branch | `wochenuebersicht-22` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `ababa65` plus alle noch nicht committeten Änderungen zu #22 wie in Lauf 15, dazu TC-I-UEB-16 in `tests/test_wochenauswertung.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #22; AC-07.1 (Liste und Summen nach dem Löschen), REQ-05.2, REQ-05.3, REQ-07.1 |
| Gesamtergebnis | gezielt 1 von 1, gesamt 116 von 116 bestanden, Ausgabe jeweils `OK` |
| Laufzeit | gezielt 0,014 Sekunden, gesamt 0,579 Sekunden |

Neu gegenüber Lauf 15 ist nur TC-I-UEB-16
(`TestWochenuebersichtBerechnen.test_neu_berechnen_nach_loeschen`, am 08.12.2026 auf
meinen Auftrag ergänzt): In KW 46 werden Mathematik 45 Minuten (12.11.) und 30 Minuten
(13.11.) über den `AktivitaetService` eingetragen und die Übersicht berechnet. Die ID des
Eintrags mit 30 Minuten stammt aus `eintraege` dieser Übersicht. Nach
`AktivitaetService.loeschen` wird dieselbe Woche erneut berechnet. Geprüft werden vorher
Mathematik 75, Lernen 75 und zwei Einträge, nachher Mathematik 45, Lernen 45, nur der
Eintrag vom 12.11. mit 45 Minuten, und dass die gelöschte ID fehlt.

**Kein Red-Lauf:** Das Löschen ist seit #24 und die Neuberechnung seit Lauf 15 umgesetzt;
der Test bestand deshalb beim ersten Lauf. Einen Fehler habe ich dafür nicht künstlich
erzeugt. Damit der Test Fehler erkennen kann, hat Claude Code eine Gegenprobe außerhalb
des Projekts gemacht: ein Skript im temporären Arbeitsordner, das denselben Test mit einem
`AktivitaetService.loeschen` ohne Wirkung ausführt. Ergebnis: `FAILED (failures=1)`,
`AssertionError: Tuples differ: (('Mathematik', 75),) != (('Mathematik', 45),)`. Ohne
wirksames Löschen schlägt TC-I-UEB-16 also fehl.

*Ergänzt zu Lauf 15:* TC-I-UEB-14 und TC-I-UEB-15 sind am 08.12.2026 von mir bestätigt,
ebenso die Reihenfolge von `lernzeit_je_modul` nach `modul_id` und die Abgrenzung zu #52.

### Befehle

```powershell
py -3.9 -m unittest tests.test_wochenauswertung.TestWochenuebersichtBerechnen.test_neu_berechnen_nach_loeschen -v
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe – gezielter Lauf

```text
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.014s

OK
```

### Tatsächliche Konsolenausgabe – alle Tests und Architekturtests

```text
ababa65 Merge pull request #69 from Aboode24/anforderungen-quellenpruefung-10
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 116 tests in 0.579s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.022s

OK
```

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           25      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 16      0      2      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        243      0     50      0   100%
```

Messgrundlage und Messumfang wie in Lauf 15; die Datei `.coverage` wurde danach gelöscht.
C0 243 von 243 (100 %), C1 50 von 50 (100 %), unverändert gegenüber Lauf 15, weil
TC-I-UEB-16 nur schon durchlaufenen Code in `src/` nutzt.

### Auswertung

- Alle 115 Tests aus Lauf 15 bestehen unverändert; die vier Architekturtests bestehen.
- TC-I-UEB-16 bestanden: Nach dem Löschen zählt die neu berechnete Übersicht den Eintrag
  nicht mehr. Bestätigung vor dem Löschen und Anzeige prüft erst #26.

## Lauf 17 – Aktueller Modulname nach dem Umbenennen (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Branch | `wochenuebersicht-22` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `ababa65` plus alle noch nicht committeten Änderungen zu #22 wie in Lauf 16, dazu TC-I-UEB-17 in `tests/test_wochenauswertung.py` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #22; AC-01.4 (Einträge unter dem neuen Namen, Logikebene), REQ-01.2, REQ-05.2, REQ-05.3 |
| Gesamtergebnis | gezielt 1 von 1, gesamt 117 von 117 bestanden, Ausgabe jeweils `OK` |
| Laufzeit | gezielt 0,002 Sekunden, gesamt 0,648 Sekunden |

Neu gegenüber Lauf 16 ist nur TC-I-UEB-17
(`TestWochenuebersichtBerechnen.test_aktueller_modulname_nach_umbenennen`, am 08.12.2026
auf meinen Auftrag ergänzt): In KW 46 wird Mathematik 45 Minuten (12.11.) über den
`AktivitaetService` eingetragen und die Übersicht berechnet. Danach wird das Modul mit
`ModulService.umbenennen` in „Mathematik 1“ umbenannt und dieselbe Woche erneut
berechnet. Geprüft werden vorher `lernzeit_je_modul` = Mathematik 45 und der Modulname
„Mathematik“ im Eintrag, nachher `lernzeit_je_modul` = Mathematik 1 45,
`lernzeit_minuten` 45, Lernen 45 und genau derselbe Eintrag (gleiche ID, Datum, Dauer,
Kategorie, Modul) mit dem Modulnamen „Mathematik 1“.

**Kein Red-Lauf:** Die Lesemethoden des `AktivitaetRepository` lesen den Modulnamen seit
Lauf 15 bei jeder Berechnung aus der Tabelle `modul`; der Test bestand deshalb beim ersten
Lauf. Einen Fehler habe ich dafür nicht künstlich erzeugt. Damit der Test Fehler erkennen
kann, hat Claude Code zwei Gegenproben außerhalb des Projekts gemacht (Skript im
temporären Arbeitsordner, Projektdateien unverändert):

- `ModulService.umbenennen` ohne Wirkung: fehlgeschlagen mit
  `AssertionError: Tuples differ: (('Mathematik', 45),) != (('Mathematik 1', 45),)`.
- `lernzeit_je_modul` und `im_zeitraum_laden` geben das Ergebnis der ersten Berechnung
  erneut zurück (Name beim ersten Laden festgehalten): fehlgeschlagen mit derselben
  Meldung.

Ohne wirksames Umbenennen oder ohne erneutes Lesen des Namens schlägt TC-I-UEB-17 also
fehl.

### Befehle

```powershell
py -3.9 -m unittest tests.test_wochenauswertung.TestWochenuebersichtBerechnen.test_aktueller_modulname_nach_umbenennen -v
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
```

### Tatsächliche Konsolenausgabe – gezielter Lauf

```text
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.002s

OK
```

### Tatsächliche Konsolenausgabe – alle Tests und Architekturtests

```text
ababa65 Merge pull request #69 from Aboode24/anforderungen-quellenpruefung-10
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 117 tests in 0.648s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.024s

OK
```

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           25      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 16      0      2      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        243      0     50      0   100%
```

Messgrundlage und Messumfang wie in Lauf 15 und 16; die Datei `.coverage` wurde danach
gelöscht. C0 243 von 243 (100 %), C1 50 von 50 (100 %), unverändert gegenüber Lauf 16,
weil TC-I-UEB-17 nur schon durchlaufenen Code in `src/` nutzt.

### Auswertung

- Alle 116 Tests aus Lauf 16 bestehen unverändert; die vier Architekturtests bestehen.
- TC-I-UEB-17 bestanden: Nach dem Umbenennen zeigt die neu berechnete Übersicht den
  neuen Modulnamen bei der Lernzeit je Modul und beim Eintrag; Summe und Eintrag bleiben
  erhalten. Die Anzeige in der Oberfläche prüft erst #25 und #26.
- Abweichungen gegenüber Lauf 16: ein Test mehr (117 statt 116); Überdeckung, Ruff und
  Architekturtests unverändert. Die Laufzeiten schwanken zwischen den Läufen leicht und
  sind kein Prüfkriterium.

## Lauf 18 – Gesamtlauf nach der Review-Korrektur in `test_datenbank.py` (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Branch | `wochenuebersicht-22` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `ababa65` plus alle noch nicht committeten Änderungen zu #22 wie in Lauf 17, dazu die Review-Korrektur in `tests/test_datenbank.py` (`self.addCleanup(verbindung.close)` in `test_alle_daten_nach_neuem_oeffnen`) und die seither geänderte Dokumentation |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. *Seit 09.12.2026:* ausgeführt, siehe „Eigener Kontrolllauf“ am Ende dieses Laufs. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #22; Abschlussprüfung vor dem Commit; REQ-05.2, REQ-05.3, AC-06.1 (TC-I-DB-03) |
| Gesamtergebnis | 117 von 117 Tests bestanden, Architekturtests 4 von 4 bestanden, Ausgabe jeweils `OK`; Ruff ohne Befunde; C0 243/243, C1 50/50 |
| Laufzeit | gesamt 0,663 Sekunden, Architekturtests 0,038 Sekunden |

Lauf 17 dokumentiert den Stand **vor** der Review-Korrektur in `tests/test_datenbank.py`:
In `test_alle_daten_nach_neuem_oeffnen` (TC-I-DB-03) schließt
`self.addCleanup(verbindung.close)` die erste Datenbankverbindung jetzt auch bei einem
vorzeitigen Testabbruch; das bisherige `verbindung.close()` vor dem erneuten Öffnen
bleibt. Nach dieser Korrektur waren bisher nur Ruff und der gezielte Test ausgeführt.
Lauf 18 ist der vollständige Lauf auf dem Stand vor dem Commit. Neue Tests und
Änderungen in `src/` gibt es gegenüber Lauf 17 nicht.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests
```

### Tatsächliche Konsolenausgabe – alle Tests und Architekturtests

```text
ababa65 Merge pull request #69 from Aboode24/anforderungen-quellenpruefung-10
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 117 tests in 0.663s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.038s

OK
```

### Ruff-Prüfung

| Merkmal | Wert |
|---|---|
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           25      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 16      0      2      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        243      0     50      0   100%
```

Messgrundlage und Messumfang wie in Lauf 15 bis 17. Die Messdaten lagen in einem
temporären Ordner außerhalb des Projekts und wurden danach gelöscht; im Projekt ist keine
Datei `.coverage` entstanden. C0 243 von 243 (100 %), C1 50 von 50 (100 %), alle
gemessenen Dateien 100 %; unverändert gegenüber Lauf 17, weil sich nur ein Test geändert
hat und `src/` gleich geblieben ist.

### Auswertung

- Alle 117 Tests bestehen, auch TC-I-DB-03 mit der Review-Korrektur; die vier
  Architekturtests bestehen.
- Ruff meldet keine Befunde.
- Abweichungen gegenüber Lauf 17: keine im Ergebnis; Zahl der Tests, Überdeckung, Ruff und
  Architekturtests unverändert. Die Laufzeiten schwanken zwischen den Läufen leicht und
  sind kein Prüfkriterium.

**Eigener Kontrolllauf (09.12.2026, nach meinen Angaben):** Nach dem Commit `b771903` habe
ich in PowerShell 117 von 117 Tests in 0,725 Sekunden und Ruff ohne Befunde erhalten; das
Ergebnis steht in PR #70. Eine Überdeckungsmessung gehörte nicht zu diesem Kontrolllauf.
Die Konsolenausgabe ist hier nicht abgelegt.

## Lauf 19 – Zielvergleich (Issue #52)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `zielvergleich-52` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `3b52029` (Merge von PR #70) plus die noch nicht committeten Änderungen in `src/logik/wochenauswertung.py`, `src/datenobjekte.py`, `tests/test_wochenauswertung.py` und `tests/test_datenbank.py` und die seither geänderte Dokumentation |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #52; REQ-04.3; AC-04.3, AC-04.4, AC-04.5, AC-04.6, AC-04.15, AC-04.22; E9, E20 |
| Gesamtergebnis | 125 von 125 Tests bestanden, Architekturtests 4 von 4 bestanden, Ausgabe jeweils `OK`; Ruff ohne Befunde; C0 257/257, C1 52/52 |
| Laufzeit | gesamt 0,586 Sekunden, Architekturtests 0,024 Sekunden |

Neu gegenüber Lauf 18 (die 117 bisherigen Tests sind fachlich unverändert):

- In `tests/test_wochenauswertung.py` die neue Klasse `TestFehlendeMinutenBerechnen` mit
  TC-U-VGL-01 bis 03 (Unit-Tests ohne Datenbank, Werte aus dem Testkonzept, Abschnitt
  6.1). TC-U-VGL-02 prüft die Grenzwerte 179, 180 und 181 als Untertests.
- In der Klasse `TestWochenuebersichtBerechnen` TC-I-UEB-05 bis 09 (SQLite im Speicher).
  Die Ziele werden wie in der App über `WochenzielService.festlegen` in Stunden
  festgelegt, die Einträge über den `AktivitaetService`. TC-I-UEB-06 lässt die Lernzeit
  einer Woche schrittweise auf 179, 180, 181 und 200 Minuten wachsen (Untertests).
  TC-I-UEB-07 berechnet vor und nach dem Eintragen der 120 Minuten Arbeit (AC-04.5).
  TC-I-UEB-08 prüft über die Zeile im Testkonzept hinaus, dass KW 48 ihr eigenes Ziel
  (1200 Minuten) behält (Ziel in der richtigen Woche, E9; *Vorschlag von Claude Code,
  meine Bestätigung steht aus*). *Am 09.12.2026 von mir bestätigt.*
- Angepasst, nicht abgeschwächt: `setUp` von `TestWochenuebersichtBerechnen` und
  TC-I-DB-03 in `tests/test_datenbank.py` übergeben dem `WochenuebersichtService` jetzt
  auch das `WochenzielRepository`, weil der Konstruktor es nach dem
  [Schnittstellenentwurf](../design/schnittstellen.md) verlangt. Die Zusicherungen dieser
  Tests sind unverändert.

**Läufe vor der Implementierung (Test-First, Red):** Die Tests wurden in zwei Schritten vor
dem Code geschrieben; es gab keine Hüllen.

1. Zuerst nur TC-U-VGL-01 bis 03. Befehl
   `py -3.9 -m unittest tests.test_wochenauswertung -v`, tatsächliches Ergebnis:
   `ImportError: cannot import name 'fehlende_minuten_berechnen' from
   'src.logik.wochenauswertung'`, `Ran 1 test`, `FAILED (errors=1)`. Das Testmodul ließ
   sich nicht laden, deshalb liefen auch die 12 bisherigen Tests dieser Datei nicht. Nach
   dem Schreiben von `fehlende_minuten_berechnen` bestanden 15 von 15 Tests der Datei.
2. Danach TC-I-UEB-05 bis 09 und die beiden angepassten Konstruktoraufrufe, der Service
   noch unverändert. Befehl `py -3.9 -m unittest discover -s tests -t .`, tatsächliches
   Ergebnis: `Ran 125 tests`, `FAILED (errors=18)`, jedes Mal
   `TypeError: __init__() takes 2 positional arguments but 3 were given`. Betroffen waren
   die 17 Testmethoden von `TestWochenuebersichtBerechnen` (12 bisherige, 5 neue; Fehler
   in `setUp`) und TC-I-DB-03; die übrigen 107 bestanden.

Weil der Konstruktor im zweiten Schritt schon in `setUp` scheiterte, erreichten die neuen
Integrationstests ihre Zusicherungen zu `ziel_minuten`, `fehlende_minuten` und
`ziel_erreicht` im Red-Lauf noch nicht. Dass diese Zusicherungen Fehler erkennen, zeigen
die Gegenproben unten.

**Green-Lauf:** Nach der Implementierung 125 von 125 bestanden; das ist der protokollierte
Lauf. Davor hat ein Skript von Claude Code (siehe Ruff-Prüfung) eine Docstring-Zeile mit
mehr als 72 Zeichen gefunden; sie wurde gekürzt, danach wurde alles erneut ausgeführt.

**Gegenproben:** Claude Code hat `src/logik/wochenauswertung.py` mit einem Skript im
temporären Arbeitsordner vorübergehend verändert, alle Tests ausgeführt und danach den
ursprünglichen Inhalt wiederhergestellt. Danach bestanden wieder 125 von 125.
*Ergänzt am 09.12.2026:* In Lauf 20 mit den Fehlermeldungen und einer Prüfsumme der Datei
wiederholt.

| Veränderung | Ergebnis | Fehlgeschlagene Tests |
|---|---|---|
| `fehlende_minuten_berechnen` ohne `max(…, 0)` (negative Werte möglich) | `FAILED (failures=4)` | TC-U-VGL-02 (181), TC-U-VGL-03, TC-I-UEB-06 (181, 200) |
| `ziel_erreicht` erst bei Lernzeit **über** dem Ziel | `FAILED (failures=1)` | TC-I-UEB-06 (180) |
| alle Kategorien statt nur „Lernen“ zählen für den Vergleich | `FAILED (failures=1)` | TC-I-UEB-07 |
| Ziel der Vorwoche statt der eigenen Woche laden | `FAILED (failures=8)` | TC-I-UEB-05, TC-I-UEB-06 (alle vier), 07, 08, 09 |

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests
```

### Tatsächliche Konsolenausgabe – alle Tests und Architekturtests

```text
3b52029 Merge pull request #70 from Aboode24/wochenuebersicht-22
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 125 tests in 0.586s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.024s

OK
```

### Ruff-Prüfung

| Merkmal | Wert |
|---|---|
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Siehe [Ruff-Lauf 18](#ruff-lauf-18--zielvergleich-issue-52).

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Messgrundlage und Messumfang wie in Lauf 15 bis 18. Die Messdaten lagen in einem
temporären Ordner außerhalb des Projekts und wurden danach gelöscht; im Projekt ist keine
Datei `.coverage` entstanden. C0 257 von 257 (100 %), C1 52 von 52 (100 %), alle
gemessenen Dateien 100 %. Gegenüber Lauf 18 kommen 14 Anweisungen hinzu (3 in
`datenobjekte.py` für die drei neuen Felder, 11 in `wochenauswertung.py`) und 2 Zweige
(mit und ohne Ziel in `berechnen`).

### Auswertung

- Alle 125 Tests bestehen, auch die 8 neuen Testmethoden zu #52; die vier
  Architekturtests bestehen. Der neue Import `wochenauswertung` → `wochenziel_repository`
  zeigt von `logik` nach `speicherung` und ist erlaubt (TC-I-ARC-01).
- Ruff meldet keine Befunde; `git diff --check` meldet keine Fehler.
- Geprüft ist der Zielvergleich auf Logikebene in Minuten. Die Anzeige („1:15 von 3:00“,
  „Ziel erreicht“, der Hinweis ohne Ziel) gehört zur Oberfläche (#26) und ist nicht
  getestet.
- Die Laufzeiten schwanken zwischen den Läufen leicht und sind kein Prüfkriterium.

## Lauf 20 – Kontrolllauf nach der Korrekturrunde (Issue #52)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `zielvergleich-52` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `3b52029` plus alle noch nicht committeten Änderungen zu #52 wie in Lauf 19, dazu aus der Korrekturrunde `docs/design/diagramme_erzeugen.py`, das neu erzeugte `docs/design/klassendiagramm.svg` und die seither geänderte Dokumentation; `src/` und `tests/` sind gegenüber Lauf 19 unverändert |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. *Seit 09.12.2026:* ausgeführt, siehe „Eigener Kontrolllauf“ am Ende dieses Laufs. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #52, Korrekturrunde: TC-I-UEB-08 bestätigt, Abhängigkeit im Klassendiagramm, E19 in der Traceability, Gegenproben mit Fehlermeldungen |
| Gesamtergebnis | 125 von 125 Tests bestanden, Architekturtests 4 von 4 bestanden, Ausgabe jeweils `OK`; Ruff ohne Befunde; C0 257/257, C1 52/52 |
| Laufzeit | gesamt 0,587 Sekunden, Architekturtests 0,023 Sekunden |

Neue Tests gibt es gegenüber Lauf 19 nicht; dieselben 125 Testmethoden bestehen.

**Gegenproben, wiederholt mit Fehlermeldungen:** Wie in Lauf 19 hat ein Skript von Claude
Code im temporären Arbeitsordner `src/logik/wochenauswertung.py` je Gegenprobe
vorübergehend verändert, alle Tests ausgeführt und danach den ursprünglichen Inhalt
zurückgeschrieben. Die SHA-256-Prüfsumme der Datei war danach gleich wie vorher
(`1c486d4bcdcb9f41…`); `git diff` zeigt nur die Umsetzung von #52. Die Ergebnisse stimmen
mit Lauf 19 überein:

| Gegenprobe | Veränderung | Tatsächliches Ergebnis (je `Ran 125 tests`) | Fehlgeschlagener Test: erste Meldung |
|---|---|---|---|
| G1 | `return ziel_minuten - lernzeit_minuten` statt `max(…, 0)` | `FAILED (failures=4)` | TC-U-VGL-02 (181): `-1 != 0`; TC-U-VGL-03: `-20 != 0`; TC-I-UEB-06 (181): `-1 != 0`; TC-I-UEB-06 (200): `-20 != 0` |
| G2 | `ziel_erreicht = lernzeit_minuten > ziel_minuten` statt `fehlende_minuten == 0` | `FAILED (failures=1)` | TC-I-UEB-06 (180): `False is not True` |
| G3 | Summe aller Kategorien statt `lernzeit_minuten` für den Vergleich | `FAILED (failures=1)` | TC-I-UEB-07: `0 != 105` |
| G4 | `laden(montag - timedelta(days=7))`, also Ziel der Vorwoche | `FAILED (failures=8)` | TC-I-UEB-05: `None != 180`; TC-I-UEB-06 (179, 180, 181, 200): `None != 1` bzw. `None != 0`; TC-I-UEB-07: `None != 180`; TC-I-UEB-08: `1200 is not None`; TC-I-UEB-09: `None != 300` |

Die Red-Läufe in Lauf 19 scheiterten dagegen an `ImportError` (Schritt 1) und
`TypeError` am Konstruktor (Schritt 2), nicht an fachlichen Zusicherungen.

**Klassendiagramm:** `py -3.9 docs/design/diagramme_erzeugen.py` hat alle drei SVG-Dateien
neu geschrieben. Geändert ist nur `klassendiagramm.svg` (ein neuer gestrichelter Pfeil,
seine Beschriftung, eine verschobene Beschriftung); `komponentendiagramm.svg` und
`verteilungsdiagramm.svg` sind laut `git status` unverändert. Vor der Änderung erzeugte das
Skript alle drei Dateien unverändert. Das Bild wurde zur Sichtprüfung in einem Browser
gerendert: Pfeilrichtung zu `aktivitaeten`, keine überlagerten Linien oder Beschriftungen.
Das Skript gehört nicht zum Ruff-Umfang (`src`, `tests`); mit `ruff.toml` geprüft meldet
es vor und nach der Änderung je 139 Befunde `E501` (Zeile zu lang), also keinen neuen.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests
```

### Tatsächliche Konsolenausgabe – alle Tests und Architekturtests

```text
3b52029 Merge pull request #70 from Aboode24/wochenuebersicht-22
Python 3.9.1
3.33.0
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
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
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 125 tests in 0.587s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.023s

OK
```

### Ruff-Prüfung

| Merkmal | Wert |
|---|---|
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Siehe [Ruff-Lauf 19](#ruff-lauf-19--kontrolllauf-nach-der-korrekturrunde-issue-52).

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Messgrundlage und Messumfang wie in Lauf 19; die Messdaten lagen außerhalb des Projekts
und wurden danach gelöscht. C0 257 von 257, C1 52 von 52, unverändert gegenüber Lauf 19,
weil `src/` und `tests/` gleich geblieben sind.

### Auswertung

- Alle 125 Tests und die vier Architekturtests bestehen; Ruff meldet keine Befunde;
  `git diff --check` meldet keine Fehler; Links in den geänderten Dokumenten geprüft.
- Abweichungen gegenüber Lauf 19: keine im Ergebnis. Die Laufzeiten schwanken leicht und
  sind kein Prüfkriterium.

**Nachtrag nach dem Code-Review:** Nach Lauf 20 hat Claude Code im Code-Review den
Klassen-Docstring von `TestWochenuebersichtBerechnen` korrigiert, der nur REQ-05.2,
REQ-05.3 und #22 nannte; er nennt jetzt auch REQ-04.3 (#52). Testcode und Zusicherungen
sind sonst unverändert. Danach erneut ausgeführt, tatsächliche Ergebnisse: alle Tests
`Ran 125 tests in 0.565s`, `OK`; Architekturtests `Ran 4 tests in 0.022s`, `OK`; Ruff
`All checks passed!`; Überdeckung `TOTAL 257 0 52 0 100%`; `git diff --check` ohne Fehler.
Die ausführliche Ausgabe oben gehört zum Stand vor dieser Docstring-Korrektur.

**Eigener Kontrolllauf (09.12.2026, nach meinen Angaben):** Nach dem Commit `e3cb91c` habe
ich in PowerShell 125 von 125 Tests in 0,687 Sekunden und Ruff mit `All checks passed!`
erhalten und drei zentrale Codestellen gezielt selbst geprüft; das Ergebnis steht in
PR #71, gemergt mit dem Merge-Commit `0c0bd89`. Eine Überdeckungsmessung gehörte nicht zu
diesem Kontrolllauf. Die Konsolenausgabe ist hier nicht abgelegt.

## Lauf 21 – Oberfläche für Module und Aktivitäten (Issue #25)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `oberflaeche-module-aktivitaeten-25` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `0c0bd89` plus alle noch nicht committeten Änderungen zu #25 (neu: `src/main.py`, Paket `src/oberflaeche/`, sieben Testdateien, `docs/testing/bilder-25/`; geändert: Dokumentation) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf nach dem Commit steht noch aus. *Seit 09.12.2026:* eigener Kontrolllauf und persönliche Bedienprüfung auf dem Branch vor dem Commit ausgeführt, siehe „Eigener Kontrolllauf und persönliche Bedienprüfung“ am Ende dieses Laufs. Ein Lauf nach dem Commit steht noch aus. *Nachtrag (09.12.2026):* eigener Kontrolllauf auf dem Commit `9d49ca4` vor dem Merge ausgeführt, siehe „Nachtrag“ am Ende dieses Laufs. |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Tk 8.6, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #25; REQ-01 bis REQ-03 in der Oberfläche, `main` (S-3, S-5, S-7, AC-06.2) |
| Gesamtergebnis | 150 von 150 Tests bestanden, Architekturtests 4 von 4 bestanden, Ausgabe jeweils `OK`, nichts übersprungen; Ruff ohne Befunde; Logik und Speicherung C0 257/257, C1 52/52; Oberfläche und `main` getrennt: C0 255/256, C1 23/24 |
| Laufzeit | gesamt 5,715 Sekunden, Architekturtests 0,050 Sekunden |

Neu sind 25 Testmethoden: TC-U-FMT-02 (`tests/test_formatierung.py`) und TC-I-OBF-01 bis 24
(`tests/test_modul_ansicht.py`, `tests/test_aktivitaet_ansicht.py`,
`tests/test_hauptfenster.py`, `tests/test_main.py`, `tests/test_dialoge.py`; Hilfen in
`tests/oberflaeche_hilfen.py`). Die Oberflächentests öffnen ein unsichtbares Tk-Fenster;
deshalb dauert der Lauf etwa 5 statt 0,6 Sekunden.

### Test-First: Red- und Green-Läufe

Alle Läufe mit `py -3.9 -m unittest discover -s tests -t .` auf demselben Commit `0c0bd89`,
tatsächliche Ergebnisse:

| Schritt | Stand | Ergebnis | Art der Fehler |
|---|---|---|---|
| Red 1 | Tests geschrieben, `src/oberflaeche/` und `src/main.py` fehlen | `Ran 131 tests`, `FAILED (errors=6)`; die 125 bisherigen Tests bestehen | nur **Importfehler**: fünfmal `ModuleNotFoundError: No module named 'src.oberflaeche'`, einmal `ImportError: cannot import name 'main' from 'src'`; keine fachliche Zusicherung wurde ausgeführt |
| Red 2 | leere Gerüste: Klassen und Funktionen mit den Signaturen, ohne Verhalten | `Ran 150 tests`, `FAILED (failures=51)` (Teilfälle mit `subTest` einzeln gezählt), keine `errors` | nur **Zusicherungsfehler** (`AssertionError`), z. B. „Widget 'datum_eingabe' nicht gefunden“, `'' != '12.11.2026'`, `'tk' != 'Lernzeit-Tracker'`, „Expected 'mainloop' to be called once. Called 0 times.“, „RuntimeError not raised“ |
| Green 1 | Umsetzung | `Ran 150 tests`, `FAILED (failures=1)` | ein **Fehler im Test**: TC-I-OBF-22 verglich `heute_liefern` mit `assertIs(…, date.today)`; `date.today` erzeugt bei jedem Zugriff ein neues Methodenobjekt. Korrigiert auf `assertEqual` mit Kommentar; der Produktionscode blieb unverändert |
| Green 2 | nach der Testkorrektur | `Ran 150 tests in 4.496s`, `OK` | – |

Umgebungsfehler (Tk nicht verfügbar) traten nicht auf; dafür würden die Tests mit
`skipped` übersprungen, nicht als bestanden gezählt.

**Korrekturen nach Green 2 (aus Code-Review und grafischer Prüfung), danach jeweils alle
Tests erneut grün:**

1. Beim ersten vollständigen Lauf nach Green erschien zwischen den Tests die Tk-Ausgabe
   `can't invoke "event" command: application has been destroyed` (`ttk::ThemeChanged`),
   ohne dass ein Test fehlschlug. Ursache: Ein Test zerstörte sein Tk-Fenster, bevor Tk die
   wartenden Leerlauf-Aufgaben nach einer Stiländerung ausgeführt hatte; sie liefen dann im
   nächsten Test. Nur einzeln mit `tests.test_hauptfenster` bzw. `tests.test_aktivitaet_ansicht`
   vor `tests.test_modul_ansicht` reproduzierbar. Korrektur nur in der Testhilfe:
   `update_idletasks()` vor `destroy()`. In der echten App führt die Ereignisschleife diese
   Aufgaben aus.
2. `ModulAnsicht`: Die Prüfung `self._liste.exists(...)` beim Wiederherstellen der Auswahl
   entfernt, weil Module nicht gelöscht werden (E7) und der Zweig deshalb nicht erreichbar
   war; in `_auswahl_uebernehmen` die Abfrage auf eine leere Auswahl durch eine Schleife
   über die Auswahl ersetzt (gleiches Verhalten, kein unerreichbarer Zweig).
3. `Hauptfenster`: Spaltenkopf der Modulliste fett (grafische Prüfung: „Modulname“ war von
   den Zeilen kaum zu unterscheiden); Schriftgrößen und Innenabstände als benannte
   Konstanten statt Zahlen im Code; Klassen-Docstring nennt REQ statt Issue.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -c "import tkinter; print(tkinter.TkVersion)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests
```

### Tatsächliche Konsolenausgabe – alle Tests, Architekturtests und Ruff

```text
0c0bd89 Merge pull request #71 from Aboode24/zielvergleich-52
Python 3.9.1
3.33.0
8.6
test_andere_kategorien_ohne_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datum_mit_heute_vorbelegt (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datumsmeldung_nennt_format (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_genau_vier_kategorien (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernaktivitaet_mit_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_vorhandene_module (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_modulauswahl_nur_bei_lernen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_module_aktualisieren (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltige_dauer_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltiges_datum_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_zeigt_text_als_fehlermeldung (tests.test_dialoge.TestMeldungZeigen) ... ok
test_format_tt_mm_jjjj (tests.test_formatierung.TestDatumText) ... ok
test_fenster_aufbau (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neues_modul_in_modulauswahl (tests.test_hauptfenster.TestHauptfenster) ... ok
test_starten (tests.test_hauptfenster.TestHauptfenster) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_start_baut_anwendung_zusammen (tests.test_main.TestMain) ... ok
test_verbindung_bei_fehler_geschlossen (tests.test_main.TestMain) ... ok
test_auswahl_fuellt_feld_fuer_neuen_namen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_anlegen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_umbenennen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_umbenennen_ohne_auswahl (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltigen_namen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltiges_umbenennen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_vorhandene_module_in_reihenfolge_des_anlegens (tests.test_modul_ansicht.TestModulAnsicht) ... ok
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
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 150 tests in 5.715s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.050s

OK
All checks passed!
```

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
py -3.9 -m coverage report --show-missing --include="src/oberflaeche/*,src/main.py"
```

Logik, Speicherung und Datenobjekte (Messumfang wie in den bisherigen Läufen):

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Oberfläche und `main`, getrennt ausgewiesen (Testkonzept, Abschnitt 9):

```text
Name                                    Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------------------------
src\main.py                                23      1      2      1    92%   55
src\oberflaeche\__init__.py                 0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py      74      0     12      0   100%
src\oberflaeche\dialoge.py                  4      0      0      0   100%
src\oberflaeche\formatierung.py             3      0      0      0   100%
src\oberflaeche\hauptfenster.py            59      0      0      0   100%
src\oberflaeche\modul_ansicht.py           93      0     10      0   100%
-----------------------------------------------------------------------------------
TOTAL                                     256      1     24      1    99%
```

- Logik und Speicherung: C0 257 von 257, C1 52 von 52, unverändert gegenüber Lauf 20.
- Oberfläche und `main`: C0 255 von 256, C1 23 von 24. Nicht ausgeführt ist nur
  `src/main.py`, Zeile 55: der Aufruf `main()` unter `if __name__ == "__main__":` (und
  damit dessen Zweig). Er läuft nur beim Start als Programm; die Tests rufen `main()`
  direkt auf. Ausgeführt wurde er beim echten Start in der grafischen Prüfung (unten).
- Über beide Berichte zusammen gibt es also **keine** 100 % Überdeckung; die 100 % gelten
  nur für Logik, Speicherung und Datenobjekte. Die Messdaten lagen außerhalb des Projekts
  und wurden danach gelöscht.

### Grafische Prüfung durch Claude Code

Claude Code hat die echte App auf meinem Windows-PC (Windows 11, Anzeigeskalierung > 100 %)
gestartet und Bildschirmfotos gemacht. Es gab keine Prüfung durch einen Menschen; meine
persönliche Bedienprüfung steht aus. *Seit 09.12.2026:* Meine persönliche Bedienprüfung
ist durchgeführt; siehe „Eigener Kontrolllauf und persönliche Bedienprüfung“ unten.

- **Eigene Testdatenbank:** Der Ordner `src/` wurde in einen temporären Ordner außerhalb
  des Projekts kopiert (Inhalt mit `diff -r` als gleich geprüft) und dort gestartet. Die
  Datei `lernzeit.db` im Projektordner wurde weder angelegt noch verändert; es gibt sie
  dort nicht.
- **Echter Start:** `py -3.9 -m src.main` in der Kopie. Das Fenster erschien
  (Bild 01); ein PowerShell-Skript schickte danach die Nachricht zum Schließen
  (`WM_CLOSE`), wie beim Klick auf „X“. Ergebnis: Prozess mit Exitcode 0 beendet, in der
  Kopie neu angelegte `lernzeit.db` mit den Tabellen `aktivitaet`, `modul`, `wochenziel`.
- **Bedienung per Skript:** Ein Skript startete `main()` der Kopie und bediente die
  Widgets wie in den Oberflächentests (Text eingeben, `invoke()`), aber mit sichtbarem
  Fenster und echten Meldungsfenstern. Ablauf: Module „Mathematik“, „Statistik“, „BWL“
  anlegen, „BWL“ in „BWL 1“ umbenennen (Bild 02); „mathematik“ anlegen → Meldung „Dieses
  Modul gibt es bereits.“ (Bild 04); Lernen, Mathematik, 45 Minuten speichern (Bild 03);
  Dauer „2,5“ → Meldung „Die Dauer muss eine ganze Zahl in Minuten sein, z. B. 45.“
  (Bild 05); Arbeit, 120 Minuten speichern (Modulauswahl gesperrt); Fenster auf die
  Mindestgröße 620 × 460 gesetzt (Bild 06). Danach enthielt die Datenbank der Kopie die
  Module (1, Mathematik), (2, Statistik), (3, BWL 1) und die Einträge
  (2026-12-09, 45, Lernen, 1) und (2026-12-09, 120, Arbeit, NULL).
- **Beobachtet:** alle Bedienelemente auch in der Mindestgröße vollständig sichtbar;
  Meldungsfenster mit Titel „Lernzeit-Tracker“ und Fehlersymbol; grüne Erfolgszeile nach
  dem Speichern. Einziger Befund: der Spaltenkopf „Modulname“ hob sich kaum ab; korrigiert
  (siehe oben), die Bilder zeigen den korrigierten Stand.
- **Nicht geprüft:** Bedienung mit echter Maus und Tastatur (Tab-Reihenfolge,
  Eingabetaste, Alt+A/Alt+M), Lesbarkeit für andere Personen, NFR-01 (Zeitmessung) und
  ein Neustart mit vorhandenen Daten. Das bleibt für meine Bedienprüfung, die Systemtests
  und #28/#29. *Seit 09.12.2026:* Den Wechsel der Reiter per Tastatur, das Verkleinern
  des Fensters und den Neustart mit vorhandenen Modulen habe ich in meiner Bedienprüfung
  geprüft (siehe unten). Tab-Reihenfolge, Eingabetaste, Lesbarkeit für andere Personen
  und NFR-01 bleiben für die Systemtests und #28/#29.

Bilder in [`bilder-25/`](bilder-25/): `01_start_aktivitaet.png` (Hauptfenster nach dem
Start), `02_module.png` (Modulverwaltung), `03_aktivitaet_gespeichert.png`
(Aktivitätsverwaltung), `04_fehlermeldung_modul.png` und `05_fehlermeldung_dauer.png`
(Fehlermeldungen), `06_mindestgroesse_module.png` (kleinste Fenstergröße).

### Auswertung

- Alle 150 Tests und die vier Architekturtests bestehen; Ruff meldet keine Befunde;
  `git diff --check` meldet keine Fehler.
- Der Architekturtest prüft jetzt auch das Paket `oberflaeche` und `main.py`: 0 Verstöße
  (die Oberfläche importiert weder `speicherung` noch `sqlite3`).
- Abweichungen gegenüber Lauf 20: 25 neue Tests, längere Laufzeit durch die Tk-Fenster.

### Eigener Kontrolllauf und persönliche Bedienprüfung (09.12.2026, nach meinen Angaben)

**Eigener Kontrolllauf:** Auf dem Branch `oberflaeche-module-aktivitaeten-25`, vor dem
Commit, habe ich in PowerShell 150 von 150 Tests in 7,606 Sekunden und Ruff mit
`All checks passed!` erhalten; `git diff --check` meldete für die bereits versionierten
Dateien keine Befunde (neue, noch nicht versionierte Dateien prüft dieser Befehl nicht).
Eine Überdeckungsmessung gehörte nicht zu diesem Kontrolllauf. Die Konsolenausgabe ist
hier nicht abgelegt.

**Persönliche Bedienprüfung:** Ich habe die Anwendung in einer separaten Testkopie
außerhalb des Repositorys gestartet und von Hand bedient. Alle elf Prüfpunkte waren
erfolgreich:

| Nr. | Prüfpunkt | Bezug |
|---|---|---|
| P1 | Anwendung startet ohne Fehlermeldung | AC 1 von #25; AC-06.2 |
| P2 | Modul „Mathematik“ anlegen | AC-01.1 |
| P3 | Modul „Statistik“ anlegen | AC-01.1 |
| P4 | „Statistik“ in „Statistik 1“ umbenennen | AC-01.4 (nur Umbenennen) |
| P5 | doppelten Modulnamen „mathematik“ ablehnen | AC-01.3 |
| P6 | 45 Minuten „Lernen“ für „Mathematik“ speichern | AC-03.1 (Speichern) |
| P7 | Modulauswahl bei der Kategorie „Arbeit“ gesperrt | AC-03.4 |
| P8 | ungültige Dauer „abc“ ablehnen | AC-02.2 |
| P9 | ungültiges Datum „31.02.2026“ mit Fehlermeldung ablehnen | AC-02.10 |
| P10 | Reiter per Tastatur wechseln und Fenster verkleinern | Gestaltung (#25) |
| P11 | Module bleiben nach einem Neustart erhalten | AC-06.1 (nur Module) |

**Abgrenzung:** Diese Bedienprüfung ist ein eigener, kurzer Durchgang durch die Funktionen
von #25. Sie ist **kein Abnahmetest**: Die vollständigen Abnahmetests (#28) mit den
Szenarien aus dem Testkonzept, die Systemtests ST-01 bis ST-10 und die Messung von NFR-01
(#29) stehen weiter aus. Nicht Teil der Bedienprüfung waren zum Beispiel ein leerer
Modulname, ein Name mit 51 Zeichen, die Dauer-Grenzwerte 0 und 1441, ein Datum in der
Zukunft und „Lernen“ ohne Modul; diese Fälle sind nur automatisiert geprüft (TC-I-OBF).
Eine eigene Überdeckungsmessung oder eine Prüfung des Datenbankinhalts habe ich dabei nicht
vorgenommen.

**Weitere Entscheidungen am 09.12.2026:** Die 25 neuen Testfälle (TC-I-OBF-01 bis 24,
TC-U-FMT-02) habe ich akzeptiert. Die sechs Bilder in `bilder-25/` bleiben im Repository.
Die bestehende Gestaltung akzeptiere ich als funktionale Grundlage; eine einheitliche
gestalterische Überarbeitung ist nach #26 vorgesehen. Zusätzlich hat ChatGPT die neuen
Produktions- und Testdateien geprüft (siehe [KI-Nutzung](../ki-nutzung.md)).

**Nachtrag: eigener Kontrolllauf nach dem Commit (09.12.2026, nach meinen Angaben):** Auf
dem Implementierungscommit `9d49ca4` (Issue #25), also **vor** dem Merge, habe ich
150 von 150 Tests in 5,237 Sekunden und Ruff mit `All checks passed!` erhalten. Danach
wurde PR #72 gemergt (Merge-Commit `5b0f48b`); mein lokaler `main` war danach aktuell und
der Arbeitsbaum sauber. Meine Bedienprüfung mit elf von elf Prüfpunkten (oben) fand vor
dem Commit statt. Eine eigene Überdeckungsmessung, ein vollständiges eigenes Code-Review
oder eine eigene Prüfung der SQLite-Datenbank gehörten nicht zu diesem Kontrolllauf. Die
Konsolenausgabe ist hier nicht abgelegt.

## Lauf 22 – Oberfläche für Wochenübersicht, Wochenziel und Löschen (Issue #26)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `oberflaeche-wochenuebersicht-ziel-loeschen-26` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: Commit `5b0f48b` (Merge von PR #72) plus alle noch nicht committeten Änderungen zu #26 (neu: `src/oberflaeche/wochenziel_ansicht.py`, `src/oberflaeche/wochenuebersicht_ansicht.py`, `tests/test_wochenziel_ansicht.py`, `tests/test_wochenuebersicht_ansicht.py`, `docs/testing/bilder-26/`; geändert: `src/main.py`, vier Dateien in `src/oberflaeche/`, sechs Dateien in `tests/`, Dokumentation) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf und meine persönliche Bedienprüfung stehen aus. *Seit 09.12.2026:* eigener Kontrolllauf vor dem Commit ausgeführt (siehe „Eigener Kontrolllauf“ am Ende dieses Laufs); die persönliche Bedienprüfung steht weiter aus. *Später am 09.12.2026:* persönliche Bedienprüfung durchgeführt, 15 von 15 Prüfpunkten erfolgreich (siehe „Eigener Kontrolllauf und persönliche Bedienprüfung zu #26“ am Ende von Lauf 23). |
| Umgebung | Windows-PC, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Tk 8.6, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation) |
| Bezug | Issue #26; REQ-04, REQ-05, REQ-07 und AC-06.1 bis 06.4 in der Oberfläche |
| Gesamtergebnis | 181 von 181 Tests bestanden, Architekturtests 4 von 4 bestanden, Ausgabe jeweils `OK`, nichts übersprungen; Ruff ohne Befunde; Logik und Speicherung C0 257/257, C1 52/52; Oberfläche und `main` C0 456/457, C1 45/46; alle Dateien in `src/` C0 713/714, C1 97/98 |
| Laufzeit | gesamt 9,750 Sekunden, Architekturtests 0,054 Sekunden (Wiederholung um 20:37 Uhr, siehe unten) |

Ausgangsstand vor #26 auf `main` (`5b0f48b`): `Ran 150 tests in 4.068s`, `OK`; Ruff
`All checks passed!`; Architekturtests 4 von 4.

Neu sind 31 Testmethoden: TC-U-FMT-01, 03 und 04 (`tests/test_formatierung.py`),
TC-I-OBF-25 bis 32 (`tests/test_wochenuebersicht_ansicht.py`), TC-I-OBF-33 bis 38
(`tests/test_hauptfenster.py`), TC-I-OBF-39 bis 45 (`tests/test_wochenziel_ansicht.py`),
TC-I-OBF-46 bis 50 und 52 (`tests/test_aktivitaet_ansicht.py`) und TC-I-OBF-51
(`tests/test_dialoge.py`). Angepasst sind TC-I-OBF-19 (drei Bereiche und Wochenknöpfe) und
TC-I-OBF-22 (vier Services); die übrigen Tests von #25 übergeben der `AktivitaetAnsicht`
zusätzlich eine Ersatzfunktion für `woche_anzeigen`. Die Hilfen in
`tests/oberflaeche_hilfen.py` erzeugen jetzt alle vier Services und bieten
`bestaetigung_abfangen`, `zeilen_lesen` und `fenster_erzeugen`.

### Test-First: Red- und Green-Läufe

Alle Läufe mit `py -3.9 -m unittest discover -s tests -t .` auf demselben Commit `5b0f48b`,
tatsächliche Ergebnisse:

| Schritt | Stand | Ergebnis | Art der Fehler |
|---|---|---|---|
| Red 1 | Tests geschrieben und angepasst, Produktionscode unverändert | `Ran 177 tests`, `FAILED (errors=44)` | nur **Fehler beim Aufruf, keine Zusicherung ausgeführt**: einmal `ImportError` (`stunden_text_erzeugen` fehlt in `formatierung`, deshalb wurde `tests.test_formatierung` nicht geladen), zehnmal `AttributeError` (`dialoge.loeschen_bestaetigen` fehlt), 32-mal `TypeError` (`__init__()` von `AktivitaetAnsicht` bzw. `Hauptfenster` mit 6 bzw. 7 statt 5 Argumenten, jeweils mit `self`), einmal `ValueError` (TC-I-OBF-22: `main` übergibt 4 statt 6 Argumente) |
| Red 2 | leere Gerüste: neue Klassen, Funktionen und Parameter mit den Signaturen, ohne Verhalten | `Ran 180 tests`, `FAILED (failures=51)` (Teilfälle mit `subTest` einzeln gezählt), keine `errors` | nur **Zusicherungsfehler** (`AssertionError`), z. B. „Widget 'woche_anzeige' nicht gefunden“, `'' != '1:15'`, falsche Liste der Bereiche, „Expected 'askyesno' to be called once“, nicht aufgerufene Ersatzfunktion `woche_anzeigen`, `None is not an instance of WochenzielService` |
| Green 1 | Umsetzung | `Ran 180 tests`, `FAILED (failures=1)` | ein **Fehler im Produktionscode**: TC-I-OBF-42 erwartete die gesperrte Schaltfläche „Ziel löschen“, erhielt aber `'normal' != 'disabled'`. Ursache: `ttk`-Methode `state(["disabled"])` ändert nicht den Wert von `cget("state")`. Korrigiert auf `configure(state="disabled")` bzw. `configure(state="normal")`; der Test blieb unverändert |
| Green 2 | nach der Korrektur | `Ran 180 tests`, `OK` | – |

Umgebungsfehler (Tk nicht verfügbar) traten nicht auf.

**Nach Green 2 ergänzt:** TC-I-OBF-52 (Eintrag ist beim Löschen nicht mehr gespeichert)
hat Claude Code im Code-Review als fehlenden Fehlerfall von `_loeschen_klicken` gefunden
und **nach** der Implementierung geschrieben. Er bestand sofort, weil der Zweig schon umgesetzt
war; er ist also kein Test-First-Test, sondern ein nachträglicher Test für einen
vorhandenen Zweig.

**Korrekturen nach Green 2 (aus Ruff, Code-Review und grafischer Prüfung), danach jeweils
alle Tests erneut grün:**

1. Ruff: sechs Befunde, siehe [Ruff-Lauf 21](#ruff-lauf-21--oberfläche-für-wochenübersicht-wochenziel-und-löschen-issue-26).
2. Code-Review: drei Docstrings und ein Kommentar waren länger als 72 Zeichen und wurden
   gekürzt; die Spaltenbreiten der Summenlisten sind benannte Konstanten (`BREITE_NAME`,
   `BREITE_MINUTEN`) statt Zahlen; bei `_zeilen_setzen` fehlte der Typhinweis des
   Parameters `paare`.
3. TC-I-OBF-38 (Neustart): Das Zerstören des ersten Tk-Fensters im Test führte beim
   Aufräumen zu einem Fehler. Die Testhilfe `_beenden` schließt jetzt nur die Verbindung,
   wie `main` nach dem Schließen; ein überflüssiges `event_generate` ist entfernt. Nur
   Testcode.
4. Grafische Prüfung: Bei einer Mindesthöhe von 600 Pixeln passte das Fenster auf kleinen
   Bildschirmen knapp nicht. Mindestgröße auf 720 × 560 und Startgröße auf 820 × 620
   gesetzt und mit Bildschirmfotos geprüft; danach wurden alle Bilder mit dem endgültigen
   Code und einer neuen Datenbank neu aufgenommen.

### Befehle

```powershell
git --no-pager log -1 --oneline
py -3.9 --version
py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"
py -3.9 -c "import tkinter; print(tkinter.TkVersion)"
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests
```

Der erste vollständige Abschlusslauf um 20:25 Uhr ergab `Ran 181 tests in 16.474s`, `OK`,
0 übersprungen. Weil die vier neuen Dateien danach beim Prüfen der Zeilenenden neu
geschrieben wurden (Inhalt unverändert), hat Claude Code alle Befehle um 20:37 Uhr wiederholt;
`git log` zeigt den Commit, auf dem der Arbeitsstand liegt. Die Ausgabe unten stammt aus
dieser Wiederholung. Die Laufzeiten schwanken mit den Tk-Fenstern.

### Tatsächliche Konsolenausgabe – alle Tests, Architekturtests und Ruff

```text
5b0f48b Merge pull request #72 from Aboode24/oberflaeche-module-aktivitaeten-25
Python 3.9.1
3.33.0
8.6
test_andere_kategorien_ohne_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datum_mit_heute_vorbelegt (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datumsmeldung_nennt_format (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_genau_vier_kategorien (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernaktivitaet_mit_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_vorhandene_module (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_modulauswahl_nur_bei_lernen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_module_aktualisieren (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltige_dauer_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltiges_datum_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_woche_des_eintrags_anzeigen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ausgewaehlten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_eintrag_nicht_mehr_vorhanden (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_letzten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_abgebrochen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_ohne_auswahl (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ja_nein_fenster (tests.test_dialoge.TestLoeschenBestaetigen) ... ok
test_zeigt_text_als_fehlermeldung (tests.test_dialoge.TestMeldungZeigen) ... ok
test_format_tt_mm_jjjj (tests.test_formatierung.TestDatumText) ... ok
test_minuten_als_stunden_und_minuten (tests.test_formatierung.TestStundenText) ... ok
test_kw_und_datumsbereich (tests.test_formatierung.TestWocheText) ... ok
test_ganze_stunden (tests.test_formatierung.TestZielText) ... ok
test_fehler_beim_speichern_behaelt_woche (tests.test_hauptfenster.TestHauptfenster) ... ok
test_fenster_aufbau (tests.test_hauptfenster.TestHauptfenster) ... ok
test_nach_speichern_woche_des_eintrags (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neues_modul_in_modulauswahl (tests.test_hauptfenster.TestHauptfenster) ... ok
test_starten (tests.test_hauptfenster.TestHauptfenster) ... ok
test_umbenennen_aktualisiert_uebersicht (tests.test_hauptfenster.TestHauptfenster) ... ok
test_wochenwechsel_ueber_jahreswechsel (tests.test_hauptfenster.TestHauptfenster) ... ok
test_daten_nach_neustart (tests.test_hauptfenster.TestNeustart) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_start_baut_anwendung_zusammen (tests.test_main.TestMain) ... ok
test_verbindung_bei_fehler_geschlossen (tests.test_main.TestMain) ... ok
test_auswahl_fuellt_feld_fuer_neuen_namen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_anlegen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_umbenennen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_umbenennen_ohne_auswahl (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltigen_namen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltiges_umbenennen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_vorhandene_module_in_reihenfolge_des_anlegens (tests.test_modul_ansicht.TestModulAnsicht) ... ok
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
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_liste_der_eintraege (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_start_mit_leerer_woche (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_summen_je_modul_und_kategorie (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_woche_ohne_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_wochengrenze_sonntag_montag (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ziel_erreicht_genau_und_darueber (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_mehrere_module (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_unter_dem_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ungueltiges_ziel_ablehnen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_woche_ohne_ziel (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_festlegen_und_grenzwerte (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_je_woche_getrennt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_abgebrochen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_bestaetigt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_nach_loeschen_neu_festlegen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 181 tests in 9.750s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.054s

OK
All checks passed!
```

### Überdeckungsmessung (C0 und C1)

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
py -3.9 -m coverage report --show-missing --include="src/oberflaeche/*,src/main.py"
py -3.9 -m coverage report --include="src/*"
```

Logik, Speicherung und Datenobjekte (Messumfang wie in den bisherigen Läufen):

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Oberfläche und `main`, getrennt ausgewiesen (Testkonzept, Abschnitt 9):

```text
Name                                          Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------------------------------
src\main.py                                      26      1      2      1    93%   65
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           123      0     22      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  13      0      2      0   100%
src\oberflaeche\hauptfenster.py                  96      0      0      0   100%
src\oberflaeche\modul_ansicht.py                 93      0     10      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py      54      0      6      0   100%
src\oberflaeche\wochenziel_ansicht.py            46      0      4      0   100%
-----------------------------------------------------------------------------------------
TOTAL                                           457      1     46      1    99%
```

Alle Dateien in `src/` zusammen:

```text
Name                                          Stmts   Miss Branch BrPart  Cover
-------------------------------------------------------------------------------
src\__init__.py                                   0      0      0      0   100%
src\datenobjekte.py                              28      0      0      0   100%
src\logik\__init__.py                             0      0      0      0   100%
src\logik\aktivitaeten.py                        59      0     22      0   100%
src\logik\kalenderwoche.py                        9      0      0      0   100%
src\logik\module.py                              20      0      4      0   100%
src\logik\wochenauswertung.py                    27      0      4      0   100%
src\logik\wochenziele.py                         31      0      8      0   100%
src\main.py                                      26      1      2      1    93%
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           123      0     22      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  13      0      2      0   100%
src\oberflaeche\hauptfenster.py                  96      0      0      0   100%
src\oberflaeche\modul_ansicht.py                 93      0     10      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py      54      0      6      0   100%
src\oberflaeche\wochenziel_ansicht.py            46      0      4      0   100%
src\speicherung\__init__.py                       0      0      0      0   100%
src\speicherung\aktivitaet_repository.py         30      0      6      0   100%
src\speicherung\datenbank.py                     11      0      0      0   100%
src\speicherung\modul_repository.py              25      0      6      0   100%
src\speicherung\wochenziel_repository.py         17      0      2      0   100%
-------------------------------------------------------------------------------
TOTAL                                           714      1     98      1    99%
```

- Logik und Speicherung: C0 257 von 257, C1 52 von 52, unverändert gegenüber Lauf 21.
- Oberfläche und `main`: C0 456 von 457, C1 45 von 46. Nicht ausgeführt ist nur
  `src/main.py`, Zeile 65: der Aufruf `main()` unter `if __name__ == "__main__":` (und
  damit dessen Zweig), wie in Lauf 21 (dort Zeile 55). Er lief beim echten Start in der
  grafischen Prüfung (unten).
- Alle Dateien zusammen: C0 713 von 714, C1 97 von 98 (99 %). Es gibt also **keine**
  100 % Überdeckung der ganzen Anwendung.
- Dieselben drei Berichte hat Claude Code um 20:37 Uhr mit einem wiederholten Messlauf
  erneut erzeugt; die Summenzeilen waren gleich. Die Messdaten lagen außerhalb des Projekts und wurden
  danach gelöscht.

### Grafische Prüfung durch Claude Code

Claude Code hat die echte App auf meinem Windows-PC (Windows 11, Anzeigeskalierung > 100 %)
gestartet und Bildschirmfotos gemacht. Es gab keine Prüfung durch einen Menschen; meine
persönliche Bedienprüfung steht aus. *Seit 09.12.2026:* Meine Bedienprüfung ist
durchgeführt (Lauf 23, „Eigener Kontrolllauf und persönliche Bedienprüfung zu #26“).

- **Eigene Testdatenbank:** Der Ordner `src/` wurde in einen temporären Ordner außerhalb
  des Projekts kopiert und dort gestartet; die App legte dort eine eigene `lernzeit.db` an.
  Die echte Projektdatenbank wurde nicht benutzt (zu einer Datei `lernzeit.db` im
  Projektordner siehe die Auswertung unten).
- **Echter Start:** `py -3.9 -m src.main` in der Kopie; das Fenster erschien (Bild 01) und
  wurde mit `WM_CLOSE` wie beim Klick auf „X“ geschlossen. Ergebnis: Exitcode 0,
  Datenbank der Kopie mit den drei Tabellen.
- **Bedienung per Skript** (Widgets wie in den Oberflächentests, aber sichtbar und mit
  echten Meldungs- und Abfragefenstern):
  - Module „Mathematik“ und „BWL“; Einträge 07.12. Lernen Mathematik 45, 08.12. Lernen
    BWL 30, 08.12. Arbeit 120, 09.12. Freizeit 60 (Bild 02);
  - Wochenziel 3 → „Gelernt 1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden.“
    (Bild 03); Ziel 169 → Meldung „Das Wochenziel muss zwischen 1 und 168 Stunden
    liegen.“, das Ziel blieb 3 (Bild 04);
  - weitere 105 Minuten Lernen → genau 3:00, „Ziel erreicht: … noch offen 0:00 Stunden.“
    (Bild 05); weitere 20 Minuten → 3:20, weiterhin „Ziel erreicht“ (Bild 06);
  - Eintrag löschen, Abfrage (Bild 07) mit „Nein“ → weiter 6 Einträge; mit „Ja“ →
    5 Einträge, Erfolgszeile „Gelöscht: Lernen am 09.12.2026.“ (Bild 08), Übersicht
    „Gelernt 1:35 Stunden von 3:00 Stunden, noch offen 1:25 Stunden.“ (Bild 09);
  - „Nächste Woche“ → „KW 51: 14.12.2026 – 20.12.2026“ mit dem Hinweis ohne Ziel; weiter
    bis „KW 53: 28.12.2026 – 03.01.2027“ (Bild 10), „KW 1: 04.01.2027 – 10.01.2027“ und
    zurück bis KW 50;
  - Alt+M, Alt+W und Alt+A (mit `event_generate`) wechselten zu den Bereichen 3, 2 und 1;
  - Fenster auf die Mindestgröße 720 × 560 gesetzt (Bilder 11 bis 13);
  - Neustart der Kopie: KW 50, „Gelernt 1:35 … noch offen 1:25 Stunden.“, 5 Einträge
    (Bild 14).
- **Datenbank der Kopie danach:** Module (1, Mathematik), (2, BWL); Aktivitäten mit den
  IDs 1, 2, 3, 4 und 6 (ID 5 gelöscht); Wochenziel (2026-12-07, 180).
- **Beobachtet:** alle Bedienelemente auch in der Mindestgröße sichtbar; Abfragefenster
  mit Titel „Lernzeit-Tracker“, Warnsymbol und „Nein“ vorgewählt; Meldungsfenster mit
  Fehlersymbol.
- **Nicht geprüft:** Bedienung mit echter Maus und Tastatur (Tab-Reihenfolge,
  Eingabetaste), Lesbarkeit für andere Personen und NFR-01 (Zeitmessung). Das bleibt für
  meine Bedienprüfung, die Systemtests und #28/#29. *Seit 09.12.2026:* Meine
  Bedienprüfung von Hand ist durchgeführt (P1 bis P15, siehe Lauf 23); Lesbarkeit für
  andere Personen, Systemtests und NFR-01 bleiben für #28/#29.

Bilder in [`bilder-26/`](bilder-26/): `01_start_leere_woche.png`,
`02_eintraege_der_woche.png`, `03_ziel_nicht_erreicht.png`, `04_fehlermeldung_ziel.png`,
`05_ziel_genau_erreicht.png`, `06_ziel_ueberschritten.png`, `07_loeschabfrage.png`,
`08_nach_loeschen_liste.png`, `09_nach_loeschen_uebersicht.png`,
`10_kw53_leere_woche_ohne_ziel.png`, `11_mindestgroesse_eintragen.png`,
`12_mindestgroesse_uebersicht.png`, `13_mindestgroesse_module.png`,
`14_nach_neustart.png`.

### Auswertung

- Alle 181 Tests und die vier Architekturtests bestehen; Ruff meldet keine Befunde;
  `git diff --check` meldet keine Fehler; die neuen, noch nicht versionierten Dateien
  haben CRLF-Zeilenenden und keine Leerzeichen am Zeilenende (eigenes Prüfskript).
- Der Architekturtest prüft auch die beiden neuen Ansichten: 0 Verstöße (die Oberfläche
  importiert weder `speicherung` noch `sqlite3`).
- Abweichungen gegenüber Lauf 21: 31 neue Testmethoden, längere Laufzeit durch mehr
  Tk-Fenster.
- Im Projektordner liegt eine Datei `lernzeit.db` (ignoriert über `*.db`). Sie entstand
  um 19:26 Uhr, also vor Beginn der Arbeit an #26, und stammt nicht von dieser Prüfung.
  Claude Code hat sie nur lesend geöffnet: alle drei Tabellen sind leer. Sie ist
  unverändert.

### Eigener Kontrolllauf (09.12.2026, nach meinen Angaben)

Auf dem Branch `oberflaeche-wochenuebersicht-ziel-loeschen-26`, vor dem Commit und vor
TC-I-OBF-53, habe ich in PowerShell 181 von 181 Tests in 10,326 Sekunden und Ruff mit
`All checks passed!` erhalten. `git diff --check` meldete für die versionierten Dateien
keine Befunde; `git check-ignore -v lernzeit.db` zeigte den Ausschluss durch
`.gitignore:6:*.db`. Eine eigene Überdeckungsmessung, ein eigenes Code-Review und eine
Bedienprüfung gehörten nicht zu diesem Kontrolllauf; meine persönliche Bedienprüfung von
#26 steht aus. *Seit 09.12.2026:* durchgeführt, siehe Lauf 23. Die Konsolenausgabe ist hier nicht abgelegt.

Zusätzlich hat ChatGPT die geänderten Produktions- und Testdateien, die
Schnittstellenbeschreibung und alle 14 Bilder geprüft, ohne schwerwiegende funktionale
Fehler, und drei Nachbesserungen vorgeschlagen (siehe Lauf 23 und
[KI-Nutzung](../ki-nutzung.md)). Am 09.12.2026 habe ich entschieden: Die 31 neuen
Testmethoden sind akzeptiert, die 14 Bilder bleiben im Repository, die Gestaltung ist als
funktionale Grundlage akzeptiert (professionelle Überarbeitung nach #26 in einem eigenen
Issue), die Zeitdarstellung bleibt nach den Akzeptanzkriterien (Minuten, Zielvergleich in
Stunden und Minuten).

## Lauf 23 – Nachbesserungen nach der Prüfung (Issue #26)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026, 20:55 Uhr |
| Branch | `oberflaeche-wochenuebersicht-ziel-loeschen-26` |
| Geprüfter Stand | Arbeitsstand von Lauf 22 plus die Nachbesserungen, vor dem Commit, auf `5b0f48b` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen |
| Umgebung | wie Lauf 22 |
| Bezug | Issue #26; AC-04.9 |
| Gesamtergebnis | 182 von 182 Tests bestanden, Architekturtests 4 von 4, jeweils `OK`, nichts übersprungen; Ruff ohne Befunde; Überdeckung unverändert gegenüber Lauf 22 |
| Laufzeit | gesamt 10,304 Sekunden, Architekturtests 0,051 Sekunden |

**Nachbesserungen:** Im CHANGELOG den Hinweis „alphabetische Liste“ aus #25 korrigiert
(Reihenfolge des Anlegens, E22); Änderungseintrag zu #26 und eine Lesehilfe im
Schnittstellenentwurf; Punkte für die spätere Designüberarbeitung vermerkt; ein neuer
Test. Der Produktionscode ist unverändert.

**Neuer Test TC-I-OBF-53 (AC-04.9):** `TestNeustart.test_ziel_kuenftiger_woche_beim_spaeteren_start`
in `tests/test_hauptfenster.py`. Er nutzt eine Datei-Datenbank in einem temporären Ordner
und feste Datumswerte: erster Start am 02.12.2026 (KW 49), Ziel 25 für KW 49 und nach
„Nächste Woche“ Ziel 30 für KW 50, dann Verbindung schließen; zweiter Start am
07.12.2026. Erwartet und geprüft: KW 50 mit Ziel 30 im Feld, in der Zielzeile und im
Zielvergleich; KW 49 behält 25; in der Tabelle `wochenziel` genau (2026-11-30, 1500) und
(2026-12-07, 1800). Die Hilfsmethode `_starten` der Testklasse hat dafür einen Parameter
`heute` erhalten (Standard 13.11.2026 wie bisher).

**Ehrlicher Hinweis:** TC-I-OBF-53 ist **nach** der Implementierung entstanden und ist
kein Test-First-Test. Er bestand beim ersten Lauf (`Ran 10 tests`, `OK` für
`tests.test_hauptfenster`), weil die Umsetzung aus #26 den Fall schon abdeckt; der
Produktionscode wurde nicht geändert. **Gegenprobe:** In einer temporären Kopie der
Testdatei startete der zweite Start am 02.12.2026 statt am 07.12.2026. Ergebnis:
`FAILED (failures=1)` mit `AssertionError: 'KW 49: 30.11.2026 – 06.12.2026' != 'KW 50:
07.12.2026 – 13.12.2026'`. Der Test erkennt also eine falsch angezeigte Woche. Die Kopie
wurde danach gelöscht.

### Befehle

Wie in Lauf 22, dazu `git diff --check` und `git check-ignore -v lernzeit.db`.

### Tatsächliche Konsolenausgabe – alle Tests, Architekturtests und Ruff

```text
5b0f48b Merge pull request #72 from Aboode24/oberflaeche-module-aktivitaeten-25
Python 3.9.1
3.33.0
8.6
test_andere_kategorien_ohne_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datum_mit_heute_vorbelegt (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datumsmeldung_nennt_format (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_genau_vier_kategorien (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernaktivitaet_mit_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_vorhandene_module (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_modulauswahl_nur_bei_lernen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_module_aktualisieren (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltige_dauer_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltiges_datum_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_woche_des_eintrags_anzeigen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ausgewaehlten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_eintrag_nicht_mehr_vorhanden (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_letzten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_abgebrochen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_ohne_auswahl (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ja_nein_fenster (tests.test_dialoge.TestLoeschenBestaetigen) ... ok
test_zeigt_text_als_fehlermeldung (tests.test_dialoge.TestMeldungZeigen) ... ok
test_format_tt_mm_jjjj (tests.test_formatierung.TestDatumText) ... ok
test_minuten_als_stunden_und_minuten (tests.test_formatierung.TestStundenText) ... ok
test_kw_und_datumsbereich (tests.test_formatierung.TestWocheText) ... ok
test_ganze_stunden (tests.test_formatierung.TestZielText) ... ok
test_fehler_beim_speichern_behaelt_woche (tests.test_hauptfenster.TestHauptfenster) ... ok
test_fenster_aufbau (tests.test_hauptfenster.TestHauptfenster) ... ok
test_nach_speichern_woche_des_eintrags (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neues_modul_in_modulauswahl (tests.test_hauptfenster.TestHauptfenster) ... ok
test_starten (tests.test_hauptfenster.TestHauptfenster) ... ok
test_umbenennen_aktualisiert_uebersicht (tests.test_hauptfenster.TestHauptfenster) ... ok
test_wochenwechsel_ueber_jahreswechsel (tests.test_hauptfenster.TestHauptfenster) ... ok
test_daten_nach_neustart (tests.test_hauptfenster.TestNeustart) ... ok
test_ziel_kuenftiger_woche_beim_spaeteren_start (tests.test_hauptfenster.TestNeustart) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_start_baut_anwendung_zusammen (tests.test_main.TestMain) ... ok
test_verbindung_bei_fehler_geschlossen (tests.test_main.TestMain) ... ok
test_auswahl_fuellt_feld_fuer_neuen_namen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_anlegen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_umbenennen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_umbenennen_ohne_auswahl (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltigen_namen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltiges_umbenennen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_vorhandene_module_in_reihenfolge_des_anlegens (tests.test_modul_ansicht.TestModulAnsicht) ... ok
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
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_liste_der_eintraege (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_start_mit_leerer_woche (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_summen_je_modul_und_kategorie (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_woche_ohne_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_wochengrenze_sonntag_montag (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ziel_erreicht_genau_und_darueber (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_mehrere_module (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_unter_dem_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ungueltiges_ziel_ablehnen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_woche_ohne_ziel (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_festlegen_und_grenzwerte (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_je_woche_getrennt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_abgebrochen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_bestaetigt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_nach_loeschen_neu_festlegen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 182 tests in 10.304s

OK
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.051s

OK
All checks passed!
```

### Überdeckungsmessung (C0 und C1)

Befehle wie in Lauf 22. Logik, Speicherung und Datenobjekte:

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Oberfläche und `main`:

```text
Name                                          Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------------------------------
src\main.py                                      26      1      2      1    93%   65
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           123      0     22      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  13      0      2      0   100%
src\oberflaeche\hauptfenster.py                  96      0      0      0   100%
src\oberflaeche\modul_ansicht.py                 93      0     10      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py      54      0      6      0   100%
src\oberflaeche\wochenziel_ansicht.py            46      0      4      0   100%
-----------------------------------------------------------------------------------------
TOTAL                                           457      1     46      1    99%
```

Alle Dateien in `src/`:

```text
Name                                          Stmts   Miss Branch BrPart  Cover
-------------------------------------------------------------------------------
src\__init__.py                                   0      0      0      0   100%
src\datenobjekte.py                              28      0      0      0   100%
src\logik\__init__.py                             0      0      0      0   100%
src\logik\aktivitaeten.py                        59      0     22      0   100%
src\logik\kalenderwoche.py                        9      0      0      0   100%
src\logik\module.py                              20      0      4      0   100%
src\logik\wochenauswertung.py                    27      0      4      0   100%
src\logik\wochenziele.py                         31      0      8      0   100%
src\main.py                                      26      1      2      1    93%
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           123      0     22      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  13      0      2      0   100%
src\oberflaeche\hauptfenster.py                  96      0      0      0   100%
src\oberflaeche\modul_ansicht.py                 93      0     10      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py      54      0      6      0   100%
src\oberflaeche\wochenziel_ansicht.py            46      0      4      0   100%
src\speicherung\__init__.py                       0      0      0      0   100%
src\speicherung\aktivitaet_repository.py         30      0      6      0   100%
src\speicherung\datenbank.py                     11      0      0      0   100%
src\speicherung\modul_repository.py              25      0      6      0   100%
src\speicherung\wochenziel_repository.py         17      0      2      0   100%
-------------------------------------------------------------------------------
TOTAL                                           714      1     98      1    99%
```

- Gleiche Werte wie in Lauf 22: Logik und Speicherung C0 257/257, C1 52/52; Oberfläche
  und `main` C0 456/457, C1 45/46; alle Dateien C0 713/714, C1 97/98. Nicht ausgeführt
  ist weiterhin nur `main()` unter `if __name__ == "__main__":` (`src/main.py`, Zeile 65).

### Auswertung

- 182 von 182 Tests und die vier Architekturtests bestehen; Ruff meldet keine Befunde;
  `git diff --check` ohne Befunde; `git check-ignore -v lernzeit.db` ergab
  `.gitignore:6:*.db	lernzeit.db`. Die Datei `lernzeit.db` ist unverändert (Zeitstempel
  19:26 Uhr).
- Es gibt keine persönliche Überdeckungsmessung, kein persönliches Code-Review und keine
  Abnahmetests; meine Bedienprüfung von #26 steht aus. *Seit 09.12.2026:* Meine
  persönliche Bedienprüfung ist durchgeführt; siehe den folgenden Abschnitt.

### Eigener Kontrolllauf und persönliche Bedienprüfung zu #26 (09.12.2026, nach meinen Angaben)

**Eigener Kontrolllauf:** Auf dem Branch `oberflaeche-wochenuebersicht-ziel-loeschen-26`,
mit dem Arbeitsstand von Lauf 23 und vor dem Commit, habe ich 182 von 182 Tests in
24,233 Sekunden und Ruff mit `All checks passed!` erhalten; `git diff --check` meldete für
die versionierten Dateien keine Befunde (neue, noch nicht versionierte Dateien prüft
dieser Befehl nicht). Die Laufzeit ist länger als in Lauf 23 (10,304 Sekunden); die
Ursache ist nicht untersucht, das Ergebnis ist dasselbe. Eine Überdeckungsmessung gehörte
nicht zu diesem Kontrolllauf. Die Konsolenausgabe ist hier nicht abgelegt.

**Persönliche Bedienprüfung:** Ich habe die Anwendung in einer separaten temporären
Testkopie außerhalb des Repositorys gestartet und von Hand bedient. ChatGPT hat die
Prüfung angeleitet und mit mir ausgewertet (siehe [KI-Nutzung](../ki-nutzung.md)). Alle
15 Prüfpunkte waren erfolgreich.

Spalte „AC von #26“: 1 = Aktivitäten der Woche werden angezeigt, 2 = Wechsel zwischen
Kalenderwochen, 3 = Wochenziel festlegen, 4 = erfasste und verbleibende Lernzeit,
5 = „Ziel erreicht“, 6 = Löschen nach Bestätigung, 7 = Übersicht nach dem Löschen
aktualisiert. „Sinngemäß“ heißt: derselbe Ablauf wie im Akzeptanzkriterium, aber mit
anderen Werten oder Wochen.

| Nr. | Prüfpunkt und Ergebnis | AC von #26 | AC aus den Anforderungen |
|---|---|---|---|
| P1 | Programmstart mit der aktuellen Kalenderwoche und leeren Listen | – | AC-06.2; Start mit der aktuellen Woche (REQ-05.1) |
| P2 | Module Mathematik und BWL angelegt, drei Aktivitäten gespeichert und angezeigt | 1 | AC-01.1; AC-03.1 (Modul in der Liste) |
| P3 | Wochenziel 3 Stunden festgelegt; gelernt 1:15 Stunden, offen 1:45 Stunden | 3, 4 | AC-04.1 (sinngemäß, 3 statt 20 Stunden); AC-04.3 |
| P4 | ungültiges Wochenziel 169 abgelehnt; bisheriges Ziel bleibt unverändert | 3 | AC-04.2 (nur der Wert 169, Ziel 3 statt 20 Stunden) |
| P5 | weitere 105 Minuten Mathematik; bei genau 3 Stunden erscheint „Ziel erreicht“ | 4, 5 | AC-04.22 |
| P6 | weitere 20 Minuten BWL; gelernt 3:20 Stunden, offene Zeit 0 | 4 | AC-04.4 (200 Minuten, offene Zeit 0 und nicht negativ) |
| P7 | Löschen des Eintrags mit 105 Minuten abgebrochen; keine Veränderung | 6 | AC-07.2 (sinngemäß) |
| P8 | Löschen bestätigt; gelernt 1:35 Stunden, offen 1:25 Stunden | 1, 4, 6, 7 | AC-07.1 (sinngemäß) |
| P9 | Löschen ohne Auswahl ergibt einen Hinweis | 6 | kein AC (Fall aus TC-I-OBF-49) |
| P10 | Wechsel zur nächsten Woche: leere Listen, kein Wochenziel | 1, 2 | AC-04.6 (Ziel der Vorwoche nicht übernommen, sinngemäß); AC-05.4 (Woche ohne Einträge) |
| P11 | Wochenziel 5 Stunden für die nächste Woche gespeichert; Ziel der KW 50 bleibt 3 Stunden | 2, 3 | AC-04.8 (sinngemäß, KW 51 statt KW 50) |
| P12 | Löschen des Wochenziels zuerst abgebrochen, dann bestätigt; KW 50 unverändert | 2 | AC-04.21 (sinngemäß); AC-04.14 (sinngemäß, KW 51 statt KW 50) |
| P13 | Wechsel über KW 53 bis KW 1/2027 und zurück | 2 | AC-05.6; AC-05.7 (sinngemäß) |
| P14 | Tastenkürzel Alt+A, Alt+W, Alt+M und Mindestfenstergröße | – | kein AC; Gestaltung (#25, #26) |
| P15 | Neustart: Module, verbleibende Aktivitäten und Wochenziel korrekt erhalten | 1 | AC-06.1 (sinngemäß); AC-06.3 (sinngemäß: nur die verbleibenden Aktivitäten sind vorhanden) |

**Alle sieben AC von #26 sind damit persönlich überprüft:** 1 (P2, P8, P10, P15),
2 (P10 bis P13), 3 (P3, P4, P11), 4 (P3, P5, P6, P8), 5 (P5), 6 (P7, P8, P9),
7 (P8).

**Abgrenzung:**

- **Persönliche Bedienprüfung** (dieser Abschnitt): ein eigener, kurzer Durchgang von Hand
  durch die Funktionen von #26 in einer Testkopie.
- **Automatisierte Tests:** TC-U-FMT und TC-I-OBF in Lauf 22 und Lauf 23, von Claude Code
  ausgeführt; mein Kontrolllauf oben wiederholt sie mit demselben Ergebnis.
- **KI-gestütztes Code-Review:** das Code-Review von Claude Code (Lauf 22) und die
  unabhängige Prüfung durch ChatGPT anhand von `review-26.txt`. Ein vollständiges
  persönliches Code-Review habe ich nicht vorgenommen.
- **Spätere vollständige Abnahmetests:** Die Abnahmetests mit den Szenarien aus dem
  Testkonzept und die Systemtests ST-01 bis ST-10 (#28) sowie die Messung von NFR-01 und
  NFR-02 (#29) stehen weiter aus. Die Bedienprüfung ersetzt sie nicht.

Nicht Teil der Bedienprüfung waren zum Beispiel die Grenzwerte 1 und 168 und weitere
ungültige Zielwerte (0, Text, leer), AC-04.5 (Arbeit zählt nicht zum Ziel), AC-04.9 (Start
an einem späteren Tag in einer Woche mit vorher festgelegtem Ziel), AC-04.6 und AC-06.4
mit gelöschtem Ziel nach einem Neustart und die Reihenfolge gleicher Tage (AC-05.8); diese
Fälle sind nur automatisiert geprüft. Eine eigene Überdeckungsmessung oder eine direkte
Prüfung des Datenbankinhalts habe ich nicht vorgenommen. Der eigene Kontrolllauf nach dem
Commit steht noch aus. *Nachgetragen am 10.12.2026:* Er ist durchgeführt; siehe den
folgenden Abschnitt.

### Eigener Kontrolllauf nach dem Commit zu #26 (09.12.2026, nach meinen Angaben)

*Nachgetragen am 10.12.2026 (bei der Arbeit an #74).* Die Angaben stammen von mir; Claude
Code hat sie nur eingetragen. Die Konsolenausgabe ist hier nicht abgelegt.

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026, nach dem Commit |
| Bezug | Issue #26 |
| Geprüfter Stand | Implementierungscommit `1f72beb` („Implementiere Wochenübersicht, Wochenziel und Löschfunktionen (Refs #26)“), **vor** dem Merge |
| Tests | 182 von 182 bestanden in 10,301 Sekunden |
| Ruff | `All checks passed!` |
| Danach | PR #73 gemergt, Merge-Commit `df0c658`; mein lokaler Branch `main` ist auf diesem Stand, das Arbeitsverzeichnis war sauber |
| Persönliche Bedienprüfung | 15 von 15 Prüfpunkten erfolgreich (siehe den Abschnitt darüber) |

Damit ist der im Abschnitt darüber offene Punkt „Der eigene Kontrolllauf nach dem Commit
steht noch aus“ erledigt. Der Kontrolllauf lief auf dem Implementierungscommit vor dem
Merge, nicht auf dem Merge-Commit `df0c658`. Den Ausgangsstand für #74 auf `df0c658` hat
Claude Code am 09.12.2026 um 23:53 Uhr gemessen: 182 von 182 Tests (siehe Lauf 24).
Eine eigene Überdeckungsmessung, ein vollständiges persönliches Code-Review und eine
direkte Prüfung des Datenbankinhalts habe ich auch hier nicht vorgenommen.

## Lauf 24 – Professionelles und modernes UI-Design (Issue #74)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026, 23:53 Uhr (Ausgangsstand) bis 10.12.2026, 00:49 Uhr (Endlauf) |
| Branch | `professionelles-ui-design-74`, abgezweigt von `main` auf `df0c658` |
| Geprüfter Stand | Arbeitsstand **vor dem Commit**: `df0c658` plus alle noch nicht committeten Änderungen zu #74 (neu: `src/oberflaeche/gestaltung.py`, `bausteine.py`, `navigation.py`, `src/oberflaeche/bilder/`, `werkzeuge/bilder_erzeugen.py`, `tests/test_gestaltung.py`, `test_bausteine.py`, `test_navigation.py`, `docs/testing/bilder-74/`, `docs/design/gestaltungskonzept.md`; geändert: sechs Dateien in `src/oberflaeche/`, fünf Dateien in `tests/`, Dokumentation) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen. Ein eigener Kontrolllauf, meine Sichtprüfung und meine persönliche Bedienprüfung stehen aus. *Seit 10.12.2026:* eigener Kontrolllauf auf diesem Stand (212 von 212) und Bedienprüfung im bestätigten Umfang durchgeführt; danach Korrektur des Fortschrittsbalkens (siehe [Lauf 25](#lauf-25--korrektur-des-fortschrittsbalkens-und-abschlussprüfung-issue-74)). |
| Umgebung | Windows 11, Python 3.9.1 (`py -3.9`), SQLite 3.33.0, Tk 8.6.9, Ruff 0.17.6, coverage.py 7.10.7 (keine neue Installation, keine neue Abhängigkeit) |
| Bezug | Issue #74 (AK 1 bis 11); keine Änderung an REQ und AC |
| Gesamtergebnis | 212 von 212 Tests bestanden, 0 übersprungen; Architekturtests 4 von 4; Ruff ohne Befunde; Überdeckung siehe unten |
| Laufzeit | gesamt 20,343 Sekunden, Architekturtests 0,075 Sekunden |

**Ausgangsstand** auf `df0c658` (09.12.2026, 23:53 Uhr, vor jeder Änderung):
`Ran 182 tests in 11.167s`, `OK`.

**Vergleich mit 182:** 212 − 182 = 30 neue Testmethoden: TC-U-FMT-05 und 06
(`tests/test_formatierung.py`), TC-I-OBF-54 bis 58 und 81 (`tests/test_gestaltung.py`),
TC-I-OBF-59 bis 64 und 80 (`tests/test_bausteine.py`), TC-I-OBF-65 bis 71 und 79
(`tests/test_navigation.py`), TC-I-OBF-72 bis 75 (`tests/test_wochenuebersicht_ansicht.py`),
TC-I-OBF-76 und 77 (`tests/test_aktivitaet_ansicht.py`) und TC-I-OBF-78
(`tests/test_modul_ansicht.py`). **Kein bestehender Test wurde geändert oder
abgeschwächt:** `git diff --numstat` zeigt in den fünf vorher vorhandenen Testdateien nur
hinzugefügte Zeilen (13 + 79 + 42 + 47 + 162 = 343, 0 gelöscht). Neu in
`tests/oberflaeche_hilfen.py` ist die Hilfe `fenster_darstellen`.

### Test-First: Red- und Green-Läufe

| Lauf | Zeit (Ende) | Stand | Ergebnis |
|---|---|---|---|
| Ausgangsstand | 09.12., 23:53 | `df0c658` | `Ran 182 tests`, `OK` |
| Red 1 | 10.12., 00:07 | neue Tests, Produktionscode unverändert | `Ran 195 tests`, `FAILED (failures=25, errors=4)`; die vier `ERROR` sind Importfehler, weil `gestaltung`, `bausteine` und die neuen Funktionen in `formatierung` noch fehlen; die Testdateien wurden dadurch nur teilweise geladen |
| Red 2 | 00:11 | Gerüst: Module mit Konstanten und leeren Funktionen, damit alle Tests laden | `Ran 209 tests`, `FAILED (failures=55)`, ausschließlich `AssertionError` in den neuen Tests; alle 182 bisherigen Tests bestanden |
| Green 1 | 00:21 | Umsetzung | `Ran 209 tests in 18.364s`, `OK`, 0 übersprungen |
| Red 3 | 00:25 | neuer Test TC-I-OBF-79 nach der Sichtprüfung der Bildschirmfotos | `FAILED (failures=6)`: Navigationstext „Aktivität eintragen“ abgeschnitten; in der Mindestgröße zu wenige sichtbare Zeilen in `eintrag_liste`, `modul_summen`, `kategorie_summen`, `modul_liste`; abgeschnittene Beschriftungen |
| Red 4 | 00:27 | neuer Test TC-I-OBF-80 | `FAILED (errors=1)`: `ImportError: cannot import name 'kopf_ergaenzen'` |
| Red 5 | 00:30 | TC-I-OBF-79 mit dem längsten Zielsatz („Ziel erreicht …“, Ziel 9 statt 20 Stunden in den Testdaten) | `FAILED (failures=2)`: `modul_summen` und `kategorie_summen` |
| Red 6 | 00:33 | TC-I-OBF-79 strenger: Zeilen über `yview()` gezählt | `FAILED (failures=1)`: `kategorie_summen` zeigte nur 3 von 4 Zeilen ganz |
| Endlauf | 00:49 | Arbeitsstand dieses Laufs | `Ran 212 tests in 20.343s`, `OK`, 0 übersprungen |

Zwischen Green 1 und dem Endlauf gab es weitere grüne Gesamtläufe (211 und 212 Tests).
TC-I-OBF-81 (Ersatzschrift, unbekannte Kategorie) ist nach der Überdeckungsmessung
entstanden und bestand sofort; er ist **kein** Test-First-Test, sondern schließt zwei
nicht ausgeführte Zweige in `gestaltung.py`.

**Anpassungen an neuen Tests während #74 (mit Begründung):**

- TC-I-OBF-68: `focus_force()` vor der Eingabetaste. Tastenereignisse gehen in Tk an das
  Feld mit dem Fokus; ohne Fokus prüfte der Test nichts Echtes (Fehler im Testaufbau,
  nicht im Code).
- TC-I-OBF-69: `update_idletasks()` vor der Größenabfrage. Tk übernimmt die Größe erst im
  Leerlauf; vorher meldet es `1x1` (Fehler im Testaufbau).
- TC-I-OBF-63: Hilfe `_farbe` meldet ein fehlendes Element jetzt als Fehlschlag statt als
  `IndexError` (verständlichere Meldung, gleiche Erwartung).
- TC-I-OBF-79: Testdaten mit Ziel 9 statt 20 Stunden, damit der längste Satz („Ziel
  erreicht …“) geprüft wird, und Zählung der Zeilen über `yview()`, weil eine Zeile, der
  1 Pixel fehlt, nicht gezeichnet wird. Beides macht den Test **strenger**.

Keine dieser Anpassungen betrifft einen Test, der vor #74 bestand.

**Was Red 3 bis 6 zeigen:** TC-I-OBF-70 (alle Bedienelemente in der Mindestgröße
sichtbar) bestand in Green 1, obwohl die Bildschirmfotos abgeschnittene Texte und Listen
ohne sichtbare Zeile zeigten. Daraufhin entstand TC-I-OBF-79. Behoben wurde das durch:
Zielbereich in die Karte „Fortschritt“ verschoben, Umbruch langer Sätze (`umbrechen`),
Kategoriespalte in natürlicher Breite, Löschknopf und Modulanzahl in die Titelzeile der
Karte (`kopf_ergaenzen`), Seitenrand 12 statt 16, aktive Navigation nicht mehr fett,
kleinere Abstände unter den Kennzahlen und unter der Trennlinie (8 Pixel Reserve).

### Befehle

```powershell
py -3.9 -m unittest discover -s tests -t . -v
py -3.9 -m unittest tests.test_architektur -v
py -3.9 -m ruff check src tests werkzeuge
git diff --check
$env:COVERAGE_FILE = "<Ordner außerhalb des Projekts>\.coverage"
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
py -3.9 -m coverage report --show-missing --include="src/oberflaeche/*,src/main.py"
py -3.9 -m coverage report --include="src/*"
```

Die Überdeckungsdaten liegen über `COVERAGE_FILE` außerhalb des Projekts, damit keine
Datei `.coverage` im Repository entsteht.

### Tatsächliche Konsolenausgabe – alle Tests (Endlauf, 10.12.2026, 00:49 Uhr)

```text
test_andere_kategorien_ohne_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datum_mit_heute_vorbelegt (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datumsmeldung_nennt_format (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_genau_vier_kategorien (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernaktivitaet_mit_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_vorhandene_module (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_modulauswahl_nur_bei_lernen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_module_aktualisieren (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltige_dauer_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltiges_datum_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_woche_des_eintrags_anzeigen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_leere_liste_und_viele_eintraege (tests.test_aktivitaet_ansicht.TestAktivitaetGestaltung) ... ok
test_tab_reihenfolge_und_knoepfe (tests.test_aktivitaet_ansicht.TestAktivitaetGestaltung) ... ok
test_ausgewaehlten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_eintrag_nicht_mehr_vorhanden (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_letzten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_abgebrochen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_ohne_auswahl (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_fuellung_in_allen_zustaenden (tests.test_bausteine.TestFortschrittsbalken) ... ok
test_karte_und_kennzahl (tests.test_bausteine.TestKarteUndKennzahl) ... ok
test_kopfzeile_und_umbruch (tests.test_bausteine.TestKarteUndKennzahl) ... ok
test_hinweis_bei_leerer_liste (tests.test_bausteine.TestTabelle) ... ok
test_lange_namen_nicht_abgeschnitten (tests.test_bausteine.TestTabelle) ... ok
test_scrollleisten_nur_bei_bedarf (tests.test_bausteine.TestTabelle) ... ok
test_werte_und_streifen (tests.test_bausteine.TestTabelle) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ja_nein_fenster (tests.test_dialoge.TestLoeschenBestaetigen) ... ok
test_zeigt_text_als_fehlermeldung (tests.test_dialoge.TestMeldungZeigen) ... ok
test_format_tt_mm_jjjj (tests.test_formatierung.TestDatumText) ... ok
test_prozent_mit_grenzwerten (tests.test_formatierung.TestFortschrittProzent) ... ok
test_kennzahl_in_stunden_oder_strich (tests.test_formatierung.TestKennzahlText) ... ok
test_minuten_als_stunden_und_minuten (tests.test_formatierung.TestStundenText) ... ok
test_kw_und_datumsbereich (tests.test_formatierung.TestWocheText) ... ok
test_ganze_stunden (tests.test_formatierung.TestZielText) ... ok
test_anwendungsicon_setzen (tests.test_gestaltung.TestBilder) ... ok
test_bilder_unabhaengig_vom_arbeitsverzeichnis (tests.test_gestaltung.TestBilder) ... ok
test_ersatzschrift_und_unbekannte_kategorie (tests.test_gestaltung.TestErsatzwerte) ... ok
test_vier_verschiedene_farben (tests.test_gestaltung.TestKategorieFarbe) ... ok
test_kontrast_der_textfarben (tests.test_gestaltung.TestStile) ... ok
test_stile_einrichten (tests.test_gestaltung.TestStile) ... ok
test_fehler_beim_speichern_behaelt_woche (tests.test_hauptfenster.TestHauptfenster) ... ok
test_fenster_aufbau (tests.test_hauptfenster.TestHauptfenster) ... ok
test_nach_speichern_woche_des_eintrags (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neues_modul_in_modulauswahl (tests.test_hauptfenster.TestHauptfenster) ... ok
test_starten (tests.test_hauptfenster.TestHauptfenster) ... ok
test_umbenennen_aktualisiert_uebersicht (tests.test_hauptfenster.TestHauptfenster) ... ok
test_wochenwechsel_ueber_jahreswechsel (tests.test_hauptfenster.TestHauptfenster) ... ok
test_daten_nach_neustart (tests.test_hauptfenster.TestNeustart) ... ok
test_ziel_kuenftiger_woche_beim_spaeteren_start (tests.test_hauptfenster.TestNeustart) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_start_baut_anwendung_zusammen (tests.test_main.TestMain) ... ok
test_verbindung_bei_fehler_geschlossen (tests.test_main.TestMain) ... ok
test_anzahl_hinweis_und_viele_lange_module (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_auswahl_fuellt_feld_fuer_neuen_namen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_anlegen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_umbenennen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_umbenennen_ohne_auswahl (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltigen_namen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltiges_umbenennen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_vorhandene_module_in_reihenfolge_des_anlegens (tests.test_modul_ansicht.TestModulAnsicht) ... ok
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
test_anwendungsicon (tests.test_navigation.TestNavigation) ... ok
test_aufbau_und_start (tests.test_navigation.TestNavigation) ... ok
test_eingabetaste_in_den_feldern (tests.test_navigation.TestNavigation) ... ok
test_erreichbar_in_mindestgroesse (tests.test_navigation.TestNavigation) ... ok
test_fenstergroesse (tests.test_navigation.TestNavigation) ... ok
test_inhalte_in_mindestgroesse_lesbar (tests.test_navigation.TestNavigation) ... ok
test_klick_wechselt_bereich (tests.test_navigation.TestNavigation) ... ok
test_tastenkuerzel (tests.test_navigation.TestNavigation) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_aktualisierung_ueber_die_oberflaeche (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_kategorien_und_viele_lange_module (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_ohne_ziel_und_null_prozent (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_teilweise_genau_und_ueberschritten (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_liste_der_eintraege (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_start_mit_leerer_woche (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_summen_je_modul_und_kategorie (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_woche_ohne_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_wochengrenze_sonntag_montag (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ziel_erreicht_genau_und_darueber (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_mehrere_module (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_unter_dem_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ungueltiges_ziel_ablehnen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_woche_ohne_ziel (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_festlegen_und_grenzwerte (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_je_woche_getrennt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_abgebrochen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_bestaetigt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_nach_loeschen_neu_festlegen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 212 tests in 20.343s

OK
```

### Tatsächliche Konsolenausgabe – Architekturtests und Ruff

```text
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.075s

OK

$ py -3.9 -m ruff check src tests werkzeuge
All checks passed!

$ git diff --check
(keine Ausgabe)
```

### Überdeckungsmessung (C0 und C1)

Messlauf: `Ran 212 tests`, `OK`. Logik, Speicherung und Datenobjekte:

```text
Name                                       Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------
src\__init__.py                                0      0      0      0   100%
src\datenobjekte.py                           28      0      0      0   100%
src\logik\__init__.py                          0      0      0      0   100%
src\logik\aktivitaeten.py                     59      0     22      0   100%
src\logik\kalenderwoche.py                     9      0      0      0   100%
src\logik\module.py                           20      0      4      0   100%
src\logik\wochenauswertung.py                 27      0      4      0   100%
src\logik\wochenziele.py                      31      0      8      0   100%
src\speicherung\__init__.py                    0      0      0      0   100%
src\speicherung\aktivitaet_repository.py      30      0      6      0   100%
src\speicherung\datenbank.py                  11      0      0      0   100%
src\speicherung\modul_repository.py           25      0      6      0   100%
src\speicherung\wochenziel_repository.py      17      0      2      0   100%
--------------------------------------------------------------------------------------
TOTAL                                        257      0     52      0   100%
```

Oberfläche und `main`:

```text
Name                                          Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------------------------------
src\main.py                                      26      1      2      1    93%   65
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           113      0     18      0   100%
src\oberflaeche\bausteine.py                    135      0     26      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  27      0      8      0   100%
src\oberflaeche\gestaltung.py                   121      0     16      0   100%
src\oberflaeche\hauptfenster.py                  75      0      2      0   100%
src\oberflaeche\modul_ansicht.py                 96      0     12      0   100%
src\oberflaeche\navigation.py                    53      0      4      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py     117      0     12      0   100%
src\oberflaeche\wochenziel_ansicht.py            51      0      4      0   100%
-----------------------------------------------------------------------------------------
TOTAL                                           820      1    104      1    99%
```

Alle Dateien in `src/`:

```text
Name                                          Stmts   Miss Branch BrPart  Cover
-------------------------------------------------------------------------------
src\__init__.py                                   0      0      0      0   100%
src\datenobjekte.py                              28      0      0      0   100%
src\logik\__init__.py                             0      0      0      0   100%
src\logik\aktivitaeten.py                        59      0     22      0   100%
src\logik\kalenderwoche.py                        9      0      0      0   100%
src\logik\module.py                              20      0      4      0   100%
src\logik\wochenauswertung.py                    27      0      4      0   100%
src\logik\wochenziele.py                         31      0      8      0   100%
src\main.py                                      26      1      2      1    93%
src\oberflaeche\__init__.py                       0      0      0      0   100%
src\oberflaeche\aktivitaet_ansicht.py           113      0     18      0   100%
src\oberflaeche\bausteine.py                    135      0     26      0   100%
src\oberflaeche\dialoge.py                        6      0      0      0   100%
src\oberflaeche\formatierung.py                  27      0      8      0   100%
src\oberflaeche\gestaltung.py                   121      0     16      0   100%
src\oberflaeche\hauptfenster.py                  75      0      2      0   100%
src\oberflaeche\modul_ansicht.py                 96      0     12      0   100%
src\oberflaeche\navigation.py                    53      0      4      0   100%
src\oberflaeche\wochenuebersicht_ansicht.py     117      0     12      0   100%
src\oberflaeche\wochenziel_ansicht.py            51      0      4      0   100%
src\speicherung\__init__.py                       0      0      0      0   100%
src\speicherung\aktivitaet_repository.py         30      0      6      0   100%
src\speicherung\datenbank.py                     11      0      0      0   100%
src\speicherung\modul_repository.py              25      0      6      0   100%
src\speicherung\wochenziel_repository.py         17      0      2      0   100%
-------------------------------------------------------------------------------
TOTAL                                          1077      1    156      1    99%
```

| Bereich | C0 (Anweisungen) | C1 (Zweige) | vor #74 (Lauf 23) |
|---|---|---|---|
| Logik, Speicherung, Datenobjekte | 257 von 257 = 100 % | 52 von 52 = 100 % | 257/257, 52/52 |
| Oberfläche und `main` | 819 von 820 = 99,88 % | 103 von 104 = 99,04 % | 456/457, 45/46 |
| alle Dateien in `src/` | 1076 von 1077 = 99,91 % | 155 von 156 = 99,36 % | 713/714, 97/98 |

- Nicht ausgeführt ist wie vorher nur `main()` unter `if __name__ == "__main__":`
  (`src/main.py`, Zeile 65) und der zugehörige Zweig. Die Zeile läuft beim echten Start
  (siehe „Grafische Prüfung“).
- `logik/`, `speicherung/` und `datenobjekte.py` sind durch #74 nicht geändert; ihre
  Zahlen sind gleich geblieben.
- Die erste Messung (00:36 Uhr) fand zwei nicht ausgeführte Stellen: den Zweig
  `namensspalte is None` in `Tabelle` (von keiner Ansicht benutzt, deshalb entfernt,
  YAGNI) und die Ersatzschrift ohne Segoe UI sowie die graue Marke für eine unbekannte
  Kategorie in `gestaltung.py` (durch TC-I-OBF-81 abgedeckt).
- Die Prozentzahlen sind keine Aussage über die Qualität der Gestaltung. Die
  Oberflächentests prüfen messbare Eigenschaften, nicht, ob die Oberfläche gut aussieht
  oder gut zu bedienen ist.

### Abhängigkeiten und Geltungsbereich

- **Keine neue Abhängigkeit:** Die neuen und geänderten Dateien importieren nur die
  Standardbibliothek (`tkinter` mit `ttk` und `font`, `pathlib`, `typing`; im Hilfsskript
  `werkzeuge/bilder_erzeugen.py` `math`, `struct`, `zlib`; in den Tests `unittest`,
  `unittest.mock`, `os`, `tempfile`, `datetime`) und Module des Projekts. Kein PIL/Pillow,
  keine Schriftdatei, keine fremden Bilder: Icon und Symbole erzeugt das Hilfsskript aus
  einfachen Formen.
- **Architektur:** Die Architekturtests prüfen auch die drei neuen Dateien in
  `src/oberflaeche/`; 0 Verstöße (keine Importe von `speicherung` oder `sqlite3`).
- **Nicht geändert:** `src/logik/`, `src/speicherung/`, `src/datenobjekte.py`,
  `src/main.py`, alle Anforderungen. Die Texte der Meldungen und des Zielvergleichs und die
  Zeitdarstellung `H:MM` sind unverändert.
- **Echte Datenbank:** `lernzeit.db` im Projektordner ist unverändert (Zeitstempel
  09.12.2026, 19:26 Uhr; über `*.db` ignoriert). Sie wurde für #74 nicht geöffnet.

### Grafische Prüfung durch Claude Code (10.12.2026, 00:34 Uhr)

Claude Code hat die echte App auf meinem Windows-PC (Windows 11, Anzeigeskalierung 175 %,
Tk-Skalierung 1,333) gestartet und Bildschirmfotos des echten Fensters gemacht. **Es gab
keine Prüfung durch einen Menschen.** Die Bilder sind echte Aufnahmen des laufenden
Fensters (Windows-Bildschirmkopie), keine nachgebauten Darstellungen. Bild 12 ist ein
Ausschnitt aus Bild 01.

- **Eigene Testdatenbank:** `src/` wurde in einen frischen temporären Ordner außerhalb
  des Projekts kopiert; die App legte dort eine eigene `lernzeit.db` an. „Heute“ war der
  10.12.2026 (KW 50).
- **Bedienung per Skript** über `main()` der Kopie (Widgets wie in den Oberflächentests,
  aber sichtbar und mit echten Meldungs- und Abfragefenstern):
  - Start im Bereich „Aktivität eintragen“, „KW 50: 07.12.2026 – 13.12.2026“, Hinweis
    „Für diese Woche sind noch keine Einträge vorhanden.“ (Bild 01);
  - Module Mathematik, BWL, Software Engineering und ein Name mit 50 Zeichen (Bild 07);
    neun Einträge vom 01.12. bis 10.12. in allen vier Kategorien (Bild 06);
  - Ziel 3 Stunden: 1:35 h / 3:00 h / 1:25 h / 53 %, „Gelernt 1:35 Stunden von
    3:00 Stunden, noch offen 1:25 Stunden.“ (Bild 02);
  - Ziel 169: Fehlermeldung (Bild 11a), das Ziel blieb 3 Stunden;
  - KW 49 ohne Ziel: 2:15 h / – / – / –, „Für diese Woche ist kein Wochenziel
    festgelegt.“ (Bild 05);
  - +85 Minuten: 3:00 h / 3:00 h / 0:00 h / ✓ 100 %, „Ziel erreicht: …“ (Bild 03);
    +25 Minuten: 3:25 h / 3:00 h / 0:00 h / ✓ 114 % (Bild 04);
  - Eintrag mit 25 Minuten löschen, Abfrage (Bild 11b) mit „Ja“: „Gelöscht: Lernen am
    10.12.2026.“, wieder ✓ 100 %;
  - 22 weitere Module, darunter zwei lange Namen: „26 Module“ (Bilder 08 und 09);
  - Fenster auf die Mindestgröße 720 × 560 (Bilder 10a bis 10c); Alt+M, Alt+W, Alt+A
    wechselten zu den Bereichen 3, 2 und 1;
  - Neustart der Kopie: KW 50, 3:00 h / 3:00 h / 0:00 h / ✓ 100 %.
- **Datenbank der Kopie danach:** 26 Module, 10 Aktivitäten (ID 11 gelöscht), Wochenziel
  (2026-12-07, 180), drei Tabellen.
- **Gemessene Zeilen** (Zeilen ganz sichtbar): bei 980 × 680 Einträge 9, Lernzeit je
  Modul 9, Kategorien 4, Module 8, keine waagerechte Scrollleiste; bei 720 × 560
  Einträge 4, Lernzeit je Modul 3, Kategorien 4, Module 4.

Bilder in [`bilder-74/`](bilder-74/) (*seit Lauf 25 durch neue Aufnahmen mit dem
korrigierten Fortschrittsbalken ersetzt; die Tabelle gilt weiter*):

| Bild | Zustand |
|---|---|
| `01_hauptfenster_start.png` | Start, leere Woche, Navigation, Bereich „Aktivität eintragen“ |
| `02_dashboard_ziel_teilweise.png` | Dashboard, Ziel teilweise erreicht (53 %) |
| `03_ziel_genau_erreicht.png` | Ziel genau erreicht (✓ 100 %) |
| `04_ziel_ueberschritten.png` | Ziel überschritten (✓ 114 %) |
| `05_woche_ohne_ziel.png` | Woche ohne Ziel (Striche, leerer Balken) |
| `06_aktivitaeten.png` | Formular und Liste der Einträge |
| `07_module.png` | Modulverwaltung |
| `08_lange_modulliste.png` | 26 Module mit Scrollleiste |
| `09_lange_modulnamen.png` | lange Modulnamen, Auswahl zum Umbenennen |
| `10a_mindestgroesse_aktivitaet.png` | Mindestgröße, „Aktivität eintragen“ |
| `10b_mindestgroesse_wochenuebersicht.png` | Mindestgröße, „Wochenübersicht“ |
| `10c_mindestgroesse_module.png` | Mindestgröße, „Module“ |
| `11a_fehlermeldung_ziel.png` | Fehlermeldung bei Ziel 169 |
| `11b_loeschabfrage.png` | Sicherheitsabfrage beim Löschen |
| `12_anwendungsicon.png` | Ausschnitt aus Bild 01: Icon in der Titelleiste und Logo in der Navigation |

**Kritische Einschätzung durch Claude Code (keine Prüfung durch einen Menschen):**

- Positiv: einheitliche Karten, Schrift und Abstände in allen Bereichen; der Fortschritt
  ist auf einen Blick erkennbar, „Ziel erreicht“ ist zusätzlich als Text und Häkchen
  sichtbar, nicht nur über die Farbe; die Navigation zeigt den aktiven Bereich deutlich.
- *Nachtrag (Lauf 25):* Übersehen hat Claude Code hier, dass der grüne Balken auf den
  Bildern 03 und 04 nur etwa ein Drittel der Breite füllte. Der Fehler ist in Lauf 25
  behoben.
- Grenzen: In der Mindestgröße sind die Listen „Einträge“ und „Lernzeit je Modul“ bei
  langen Namen nur waagerecht scrollbar; die Minuten sieht man dann erst nach dem
  Scrollen. In der Mindestgröße passen nur 3 bis 4 Zeilen je Liste. Das Taskleistensymbol
  wurde nicht eigens geprüft (nur das Fenstericon in Bild 12). Die Bildschirmfotos zeigen
  nur diesen einen Rechner mit 175 % Skalierung.
- Ob die Gestaltung „professionell und modern“ wirkt, kann kein automatischer Test und
  keine Einschätzung von Claude Code belegen; das bleibt meiner Sichtprüfung vorbehalten.

### Code-Review mit der Checkliste (Coding-Standard, Abschnitt 13) durch Claude Code

| Punkt | Ergebnis |
|---|---|
| Testfälle aus dem Testkonzept, vor dem Code | ja für TC-U-FMT-05, 06 und TC-I-OBF-54 bis 78, 80 (Red 1/2, Red 4); TC-I-OBF-79 nach der Sichtprüfung vor der Korrektur (Red 3); TC-I-OBF-81 nachträglich (siehe oben) |
| Alle Tests bestehen | ja, 212 von 212 |
| Jeder neue Test nennt TC und Bezug | ja, Kommentar mit TC-ID, Issue #74 und AK bzw. AC |
| Eine Aufgabe je Klasse; Klassendiagramm | ja; `Navigation`, `Tabelle`, `Fortschrittsbalken` und die Funktionsmodule `gestaltung` und `bausteine` sind im Klassendiagramm und in `schnittstellen.md` ergänzt |
| Importe von oben nach unten | ja, Architekturtests 4 von 4 |
| Abhängigkeiten über den Konstruktor; interne Attribute | ja; **Befund:** die Instanz von `Navigation` wurde im `Hauptfenster` nicht gespeichert → jetzt `self._navigation` |
| Kein veränderlicher Zustand auf Modulebene | ja, nur Konstanten; geladene Bilder halten die Objekte der Ansichten |
| Docstrings | **Befunde:** fehlende Abschnitte „Ausnahmen“ bei `bild_laden` und `anwendungsicon_setzen`, Parameterabschnitt der Klasse `Tabelle`, ein veralteter Docstring in `navigation.py` → ergänzt bzw. korrigiert |
| Keine Smells (Magic Numbers, doppelter Code, lange Parameterlisten) | **Befunde:** Zahlen für Feldrand und Pfeilgrößen → `FELD_RAND`, `PFEIL_AUSWAHL`, `PFEIL_SCROLLLEISTE`; `_liste_aufbauen` hatte 7 Parameter → 5; der Zweig `namensspalte is None` war toter Code → entfernt. Die wiederholten Abstände aus #25/#26 stehen jetzt zentral in `gestaltung` |
| Ungültige Eingaben, SQL | unverändert; keine neue Prüfung, kein SQL in der Oberfläche |
| Ruff | ohne Befunde (siehe Ruff-Lauf 23) |
| `schnittstellen.md`, Traceability, CHANGELOG | angepasst |

Bekannte Grenzen, die bewusst bleiben: `Tabelle.liste()` gibt das innere `Treeview`
heraus (die Ansichten brauchen Auswahl und Ereignisse), und `WochenuebersichtAnsicht`
stellt mit `zielbereich()` einen Rahmen für die `WochenzielAnsicht` bereit. Beides steht
in den Entwurfsprinzipien. Ein persönliches Code-Review habe ich nicht vorgenommen.

### Auswertung

- 212 von 212 Tests und die vier Architekturtests bestehen, 0 übersprungen; Ruff meldet
  keine Befunde; `git diff --check` ohne Befunde. Die neuen, noch nicht versionierten
  Dateien prüft `git diff --check` nicht; sie wurden mit einem eigenen Skript auf CRLF,
  Leerzeichen am Zeilenende und Zeilenlänge geprüft.
- Alle 182 Tests von vorher bestehen unverändert (#74 AK 11).
- Offen: mein eigener Kontrolllauf, meine Sichtprüfung der Bilder und der App, meine
  persönliche Bedienprüfung (Anleitung im Abschlussbericht von Claude Code) und die
  Bestätigung der Testfälle und der Entwurfsentscheidungen.

## Lauf 25 – Korrektur des Fortschrittsbalkens und Abschlussprüfung (Issue #74)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 08:31 Uhr (Red) bis 08:35 Uhr (Endlauf) |
| Branch | `professionelles-ui-design-74` |
| Geprüfter Stand | Arbeitsstand von Lauf 24 plus die Korrektur in `src/oberflaeche/bausteine.py` (`Fortschrittsbalken._zeichnen`) und TC-I-OBF-82, vor dem Commit, auf `df0c658` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; Ausgabe unverändert übernommen |
| Umgebung | wie Lauf 24 |
| Bezug | Issue #74, AK 4; E20 |
| Gesamtergebnis | 213 von 213 Tests bestanden, 0 übersprungen; Architekturtests 4 von 4; Ruff ohne Befunde; `git diff --check` ohne Befunde; Überdeckung unverändert gegenüber Lauf 24 |
| Laufzeit | gesamt 19,084 Sekunden, Architekturtests 0,073 Sekunden |

### Befund

Auf den Bildschirmfotos `03_ziel_genau_erreicht.png` (✓ 100 %) und
`04_ziel_ueberschritten.png` (✓ 114 %) aus Lauf 24 war der grüne Balken in der normalen
Fenstergröße nicht ganz gefüllt. Den Befund habe ich Claude Code gemeldet; er stammt aus
der Prüfung der Bildschirmfotos (zur visuellen Prüfung durch ChatGPT siehe
[KI-Nutzung](../ki-nutzung.md)). Claude Code hatte ihn bei seiner eigenen grafischen
Prüfung in Lauf 24 übersehen.

**Ursache:** `Fortschrittsbalken._zeichnen` nahm die tatsächliche Breite nur, wenn die
Leinwand gerade dargestellt war (`winfo_ismapped()`), sonst die Ersatzbreite von
240 Pixeln. Die Wochenübersicht wird aber auch aktualisiert, während ein anderer Bereich
sichtbar ist (zum Beispiel nach dem Speichern in „Aktivität eintragen“) oder bevor Tk die
Seite nach einem Bereichswechsel dargestellt hat. Beim Zurückwechseln ändert sich die
Größe der Leinwand nicht. Deshalb kam kein `<Configure>`-Ereignis, und der Balken blieb
240 Pixel lang. Spur und Füllung waren gleich falsch, darum erkannten TC-I-OBF-63 und 73,
die nur das **Verhältnis** von Füllung zu Spur prüfen, den Fehler nicht.

**Gegenprobe in der echten App** (Kopie mit eigener Datenbank, derselbe Ablauf wie in
Lauf 24, nur mit dem **alten** `_zeichnen`): Ziel teilweise „Leinwand 744 Spur 744
Füllung 394“ (zufällig richtig, weil die Seite beim Speichern des Ziels schon dargestellt
war); genau erreicht und überschritten jeweils „Leinwand 744 Spur 240 Füllung 240“.

**Weitere geprüfte Fälle:** Nach einer Größenänderung zeichnet `<Configure>` den Balken
richtig neu. Eine Zieländerung im sichtbaren Bereich zeichnet mit der richtigen Breite.
Betroffen waren nur Aktualisierungen, solange die Leinwand nicht dargestellt war.

### Test-First

TC-I-OBF-82 `TestDashboard.test_balken_fuellt_die_ganze_breite` in
`tests/test_wochenuebersicht_ansicht.py` misst die **Länge** von Spur und Füllung in
Pixeln und vergleicht sie mit der Breite der Leinwand. Geprüft wird nach dem Speichern
des Ziels, nach dem Speichern eines Eintrags im anderen Bereich, nach einer
Größenänderung auf 1100 × 700 und nach einer Zieländerung (50 %).

Red (08:31 Uhr), vor der Korrektur:

*Anonymisiert am 16.12.2026:* In der folgenden Ausgabe ist der Windows-Benutzername im Pfad durch `<Benutzer>` ersetzt. Sonst ist die Ausgabe unverändert; das Testergebnis ist davon nicht berührt.

```text
FAIL: test_balken_fuellt_die_ganze_breite (tests.test_wochenuebersicht_ansicht.TestDashboard)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\<Benutzer>\lernzeit-tracker-projekt\tests\test_wochenuebersicht_ansicht.py", line 408, in test_balken_fuellt_die_ganze_breite
    self.assertEqual((spur, fuellung), (breite, None))
AssertionError: Tuples differ: (240, None) != (744, None)

First differing element 0:
240
744

- (240, None)
?  ^ ^

+ (744, None)
?  ^ ^


----------------------------------------------------------------------
Ran 1 test in 0.818s

FAILED (failures=1)
```

**Korrektur:** `_zeichnen` nimmt jetzt immer `winfo_width()`. Das ist die vergebene
Breite, die auch bei einer ausgeblendeten Seite erhalten bleibt. Nur wenn Tk noch keine
Größe vergeben hat (Wert 1), nimmt es die angeforderte Breite. Es sind 4 geänderte
Zeilen, keine Änderung der Schnittstelle. Danach bestanden
`tests.test_wochenuebersicht_ansicht` und `tests.test_bausteine` mit `Ran 20 tests`,
`OK` (Green), dann der Endlauf.

### Tatsächliche Konsolenausgabe – alle Tests (Endlauf, 10.12.2026, 08:35 Uhr)

```text
test_andere_kategorien_ohne_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datum_mit_heute_vorbelegt (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_datumsmeldung_nennt_format (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_genau_vier_kategorien (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernaktivitaet_mit_modul_speichern (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_lernen_ohne_vorhandene_module (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_modulauswahl_nur_bei_lernen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_module_aktualisieren (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltige_dauer_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_ungueltiges_datum_ablehnen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_woche_des_eintrags_anzeigen (tests.test_aktivitaet_ansicht.TestAktivitaetAnsicht) ... ok
test_leere_liste_und_viele_eintraege (tests.test_aktivitaet_ansicht.TestAktivitaetGestaltung) ... ok
test_tab_reihenfolge_und_knoepfe (tests.test_aktivitaet_ansicht.TestAktivitaetGestaltung) ... ok
test_ausgewaehlten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_eintrag_nicht_mehr_vorhanden (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_letzten_eintrag_loeschen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_abgebrochen (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_loeschen_ohne_auswahl (tests.test_aktivitaet_ansicht.TestEintragLoeschen) ... ok
test_andere_kategorie_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_arbeit_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_freizeit_und_sonstiges_ohne_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_grenzwerte_der_dauer_werden_gespeichert (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernaktivitaet_mit_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_mit_unbekanntem_modul (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_keine_module (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_lernen_ohne_modul_module_vorhanden (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_umbenennen_erhaelt_lernzeit (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_unbekannte_kategorie (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_ungueltiges_datum_oder_dauer_speichert_nichts (tests.test_aktivitaeten.TestAktivitaetEintragen) ... ok
test_denselben_eintrag_zweimal_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_mit_30_minuten_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_eintrag_ohne_modul_loeschen (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
test_unbekannte_id (tests.test_aktivitaeten.TestAktivitaetLoeschen) ... ok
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
test_vier_feste_kategorien (tests.test_aktivitaeten.TestKategorien) ... ok
test_importe_nur_von_oben_nach_unten (tests.test_architektur.TestArchitektur) ... ok
test_keine_netzwerkmodule (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_netzwerkimporte (tests.test_architektur.TestArchitektur) ... ok
test_pruefung_erkennt_verstoesse (tests.test_architektur.TestArchitektur) ... ok
test_fuellung_in_allen_zustaenden (tests.test_bausteine.TestFortschrittsbalken) ... ok
test_karte_und_kennzahl (tests.test_bausteine.TestKarteUndKennzahl) ... ok
test_kopfzeile_und_umbruch (tests.test_bausteine.TestKarteUndKennzahl) ... ok
test_hinweis_bei_leerer_liste (tests.test_bausteine.TestTabelle) ... ok
test_lange_namen_nicht_abgeschnitten (tests.test_bausteine.TestTabelle) ... ok
test_scrollleisten_nur_bei_bedarf (tests.test_bausteine.TestTabelle) ... ok
test_werte_und_streifen (tests.test_bausteine.TestTabelle) ... ok
test_neue_datei_mit_leeren_tabellen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_tabellen_zweimal_anlegen (tests.test_datenbank.TestDatenbankAnlegen) ... ok
test_bedingungen_der_wochenziele (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_bedingungen_lehnen_ungueltige_daten_ab (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_fremdschluessel_wirkt (tests.test_datenbank.TestDatenbankbedingungen) ... ok
test_alle_daten_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_eintraege_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschter_eintrag_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_geloeschtes_ziel_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_module_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ziele_nach_neuem_oeffnen (tests.test_datenbank.TestPersistenz) ... ok
test_ja_nein_fenster (tests.test_dialoge.TestLoeschenBestaetigen) ... ok
test_zeigt_text_als_fehlermeldung (tests.test_dialoge.TestMeldungZeigen) ... ok
test_format_tt_mm_jjjj (tests.test_formatierung.TestDatumText) ... ok
test_prozent_mit_grenzwerten (tests.test_formatierung.TestFortschrittProzent) ... ok
test_kennzahl_in_stunden_oder_strich (tests.test_formatierung.TestKennzahlText) ... ok
test_minuten_als_stunden_und_minuten (tests.test_formatierung.TestStundenText) ... ok
test_kw_und_datumsbereich (tests.test_formatierung.TestWocheText) ... ok
test_ganze_stunden (tests.test_formatierung.TestZielText) ... ok
test_anwendungsicon_setzen (tests.test_gestaltung.TestBilder) ... ok
test_bilder_unabhaengig_vom_arbeitsverzeichnis (tests.test_gestaltung.TestBilder) ... ok
test_ersatzschrift_und_unbekannte_kategorie (tests.test_gestaltung.TestErsatzwerte) ... ok
test_vier_verschiedene_farben (tests.test_gestaltung.TestKategorieFarbe) ... ok
test_kontrast_der_textfarben (tests.test_gestaltung.TestStile) ... ok
test_stile_einrichten (tests.test_gestaltung.TestStile) ... ok
test_fehler_beim_speichern_behaelt_woche (tests.test_hauptfenster.TestHauptfenster) ... ok
test_fenster_aufbau (tests.test_hauptfenster.TestHauptfenster) ... ok
test_nach_speichern_woche_des_eintrags (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_hauptfenster.TestHauptfenster) ... ok
test_neues_modul_in_modulauswahl (tests.test_hauptfenster.TestHauptfenster) ... ok
test_starten (tests.test_hauptfenster.TestHauptfenster) ... ok
test_umbenennen_aktualisiert_uebersicht (tests.test_hauptfenster.TestHauptfenster) ... ok
test_wochenwechsel_ueber_jahreswechsel (tests.test_hauptfenster.TestHauptfenster) ... ok
test_daten_nach_neustart (tests.test_hauptfenster.TestNeustart) ... ok
test_ziel_kuenftiger_woche_beim_spaeteren_start (tests.test_hauptfenster.TestNeustart) ... ok
test_kw_52 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_start_am_07_12_2026 (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_weitere_wochengrenzen (tests.test_kalenderwoche.TestErgaenzteGrenzfaelle) ... ok
test_kw_nach_iso_8601 (tests.test_kalenderwoche.TestKalenderwoche) ... ok
test_wechsel_ueber_jahreswechsel (tests.test_kalenderwoche.TestWocheWechseln) ... ok
test_montag_beginnt_neue_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_tage_einer_woche (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_woche_ueber_jahreswechsel (tests.test_kalenderwoche.TestWochenbeginn) ... ok
test_start_baut_anwendung_zusammen (tests.test_main.TestMain) ... ok
test_verbindung_bei_fehler_geschlossen (tests.test_main.TestMain) ... ok
test_anzahl_hinweis_und_viele_lange_module (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_auswahl_fuellt_feld_fuer_neuen_namen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_anlegen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_modul_umbenennen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_umbenennen_ohne_auswahl (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltigen_namen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_ungueltiges_umbenennen_ablehnen (tests.test_modul_ansicht.TestModulAnsicht) ... ok
test_vorhandene_module_in_reihenfolge_des_anlegens (tests.test_modul_ansicht.TestModulAnsicht) ... ok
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
test_anwendungsicon (tests.test_navigation.TestNavigation) ... ok
test_aufbau_und_start (tests.test_navigation.TestNavigation) ... ok
test_eingabetaste_in_den_feldern (tests.test_navigation.TestNavigation) ... ok
test_erreichbar_in_mindestgroesse (tests.test_navigation.TestNavigation) ... ok
test_fenstergroesse (tests.test_navigation.TestNavigation) ... ok
test_inhalte_in_mindestgroesse_lesbar (tests.test_navigation.TestNavigation) ... ok
test_klick_wechselt_bereich (tests.test_navigation.TestNavigation) ... ok
test_tastenkuerzel (tests.test_navigation.TestNavigation) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_ueber_dem_ziel_nie_negativ (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_unter_dem_ziel (tests.test_wochenauswertung.TestFehlendeMinutenBerechnen) ... ok
test_aktueller_modulname_nach_umbenennen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_arbeit_zaehlt_nicht_zum_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_nach_datum_und_reihenfolge (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_eintraege_ueber_den_jahreswechsel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_grenzwerte_um_das_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kalenderwoche_und_datumsbereich (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_kein_montag (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_aller_module_zaehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_lernzeit_je_modul (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_modul_ohne_lernzeit_fehlt (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neu_berechnen_nach_loeschen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_neuer_eintrag_ohne_neustart (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_sonntag_und_montag_in_verschiedenen_wochen (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_eintraege (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_woche_ohne_ziel (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_zeit_je_kategorie (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_ziel_nicht_erreicht (tests.test_wochenauswertung.TestWochenuebersichtBerechnen) ... ok
test_aktualisierung_ueber_die_oberflaeche (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_balken_fuellt_die_ganze_breite (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_kategorien_und_viele_lange_module (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_ohne_ziel_und_null_prozent (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_teilweise_genau_und_ueberschritten (tests.test_wochenuebersicht_ansicht.TestDashboard) ... ok
test_liste_der_eintraege (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_start_mit_leerer_woche (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_summen_je_modul_und_kategorie (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_woche_ohne_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_wochengrenze_sonntag_montag (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ziel_erreicht_genau_und_darueber (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_mehrere_module (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_zielvergleich_unter_dem_ziel (tests.test_wochenuebersicht_ansicht.TestWochenuebersicht) ... ok
test_ungueltiges_ziel_ablehnen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_woche_ohne_ziel (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_festlegen_und_grenzwerte (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_je_woche_getrennt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_abgebrochen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_loeschen_bestaetigt (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_ziel_nach_loeschen_neu_festlegen (tests.test_wochenziel_ansicht.TestWochenziel) ... ok
test_169_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_fuehrende_null_erlaubt (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltige_grenzwerte (tests.test_wochenziele.TestStundenPruefen) ... ok
test_gueltiges_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leeres_ziel (tests.test_wochenziele.TestStundenPruefen) ... ok
test_leerzeichen_am_rand_entfernen (tests.test_wochenziele.TestStundenPruefen) ... ok
test_null_stunden (tests.test_wochenziele.TestStundenPruefen) ... ok
test_text_dezimalzahl_minus (tests.test_wochenziele.TestStundenPruefen) ... ok
test_vorzeichen_trennzeichen_exponent (tests.test_wochenziele.TestStundenPruefen) ... ok
test_aktivitaet_loeschen_aendert_ziele_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_aktuelle_woche_loeschen_eintraege_bleiben (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_dienstag_als_montag (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_kuenftige_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_loeschen_ohne_ziel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_nach_loeschen_neu_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ungueltige_eingabe_aendert_ziel_nicht (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_aendern (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_loeschen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_vergangene_woche_ohne_ziel_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_wochen_ueber_den_jahreswechsel (tests.test_wochenziele.TestWochenzielVerwalten) ... ok
test_ziel_erstmals_festlegen (tests.test_wochenziele.TestWochenzielVerwalten) ... ok

----------------------------------------------------------------------
Ran 213 tests in 19.084s

OK
```

### Architekturtests, Ruff, Diff-Prüfung und Überdeckung

```text
----------------------------------------------------------------------
Ran 4 tests in 0.073s

OK

$ py -3.9 -m ruff check src tests werkzeuge
All checks passed!

$ git diff --check
(keine Ausgabe)
```

Überdeckung mit denselben Befehlen wie in Lauf 24 (`Ran 213 tests`, `OK`):

| Bereich | C0 (Anweisungen) | C1 (Zweige) |
|---|---|---|
| Logik, Speicherung, Datenobjekte | 257 von 257 = 100 % | 52 von 52 = 100 % |
| Oberfläche und `main` | 819 von 820 = 99,88 % | 103 von 104 = 99,04 % |
| alle Dateien in `src/` | 1076 von 1077 = 99,91 % | 155 von 156 = 99,36 % |

Die Zahlen sind gleich wie in Lauf 24 (`bausteine.py` 135 Anweisungen, 26 Zweige, alle
ausgeführt). Nicht ausgeführt bleibt nur `src/main.py`, Zeile 65.

### Neue Bildschirmfotos

Claude Code hat den ganzen Ablauf aus Lauf 24 mit einer frischen Kopie und eigener
Datenbank um 08:32 Uhr wiederholt. Alle 15 Bilder in [`bilder-74/`](bilder-74/) sind
ersetzt, Bild 12 wieder als Ausschnitt aus Bild 01. Gemessen in der echten App: Ziel
teilweise „Leinwand 744 Spur 744 Füllung 394“ (53 %); genau erreicht, überschritten,
nach dem Löschen und nach dem Neustart jeweils „Leinwand 744 Spur 744 Füllung 744“. Die
übrigen Werte sind wie in Lauf 24 (Kennzahlen, Texte, 26 Module, 720 × 560,
Alt+M/W/A). Auf den neuen Bildern 03, 04 und 10b ist der grüne Balken ganz gefüllt
(Sichtprüfung durch Claude Code; meine Sichtprüfung der neuen Bilder steht aus).

### Eigener Kontrolllauf und persönliche Bedienprüfung zu #74 (10.12.2026, nach meinen Angaben)

Die Angaben stammen von mir; Claude Code hat sie nur eingetragen. Die Konsolenausgabe ist
hier nicht abgelegt.

**Eigener technischer Kontrolllauf** auf dem Branch `professionelles-ui-design-74` mit dem
Arbeitsstand von Lauf 24, also **vor** der Korrektur des Fortschrittsbalkens (212 Tests):

- 212 von 212 automatisierten Tests bestanden in 28,820 Sekunden;
- Ruff auf `src`, `tests` und `werkzeuge`: `All checks passed!`;
- `git diff --check` ohne Befunde;
- keine Änderungen gegenüber `main` an Logik, Speicherung, Datenobjekten und `main.py`.

**Persönliche Bedienprüfung:** Erfolgreich waren:

| Nr. | Prüfpunkt | AK von #74 |
|---|---|---|
| B1 | Löschen ohne ausgewählten Eintrag (Hinweis, nichts gelöscht) | 11 |
| B2 | Löschen mit „Nein“ abbrechen | 11 |
| B3 | Löschen mit „Ja“ bestätigen | 11 |
| B4 | dauerhafte Speicherung nach einem Neustart | 11 |
| B5 | Tastatursteuerung | 10 |
| B6 | Anwendungsicon in der Windows-Taskleiste | 7 |

**Abgrenzung:**

- Eingetragen ist nur, was ich ausdrücklich bestätigt habe. Die übrigen Punkte der
  Anleitung von Claude Code (zum Beispiel Anzeige aller Zielzustände, lange Modulnamen,
  Mindestgröße, Gesamteindruck) stehen hier nicht als persönlich geprüft.
- Kontrolllauf und Bedienprüfung betreffen den Stand **vor** der Korrektur des
  Fortschrittsbalkens. Den korrigierten Balken und die neuen Bildschirmfotos habe ich noch
  nicht selbst geprüft; meinen Kontrolllauf auf dem Stand mit 213 Tests auch nicht.
- Eine eigene Überdeckungsmessung, ein vollständiges persönliches Code-Review und eine
  direkte Prüfung des Datenbankinhalts habe ich nicht vorgenommen.
- System- und Abnahmetests (#28) und die formale Messung der nichtfunktionalen
  Anforderungen (#29) stehen weiter aus. Die automatisierten Tests und diese
  Bedienprüfung ersetzen sie nicht.
- *Seit 10.12.2026 (nachgetragen mit #27):* Den korrigierten Balken und meine
  Kontrollläufe mit 213 Tests siehe den folgenden Abschnitt.

### Eigene Kontrollläufe und abschließende persönliche Prüfung zu #74 (10.12.2026, nach meinen Angaben)

*Nachgetragen am 10.12.2026 mit #27.* Die Angaben stammen von mir; Claude Code hat sie nur
eingetragen. Die Konsolenausgaben sind hier nicht abgelegt. Diese Prüfungen betreffen den
Stand **nach** der Korrektur des Fortschrittsbalkens (213 Tests), die Prüfungen B1 bis B6
oben den Stand **davor**.

**Eigener Kontrolllauf vor dem Commit** (Arbeitsstand von Lauf 25 auf dem Branch
`professionelles-ui-design-74`):

- 213 von 213 automatisierten Tests bestanden in 69,061 Sekunden;
- Ruff mit `py -3.9 -m ruff check src tests werkzeuge` ohne Befunde (zum Geltungsbereich
  bei `werkzeuge/` siehe die Berichtigung bei
  [Ruff-Lauf 23](#ruff-lauf-23--professionelles-und-modernes-ui-design-issue-74));
- `git diff --check` ohne Befunde;
- `lernzeit.db` ist über `.gitignore` von der Versionierung ausgeschlossen.

**Eigener Kontrolllauf nach dem Commit** auf dem Implementierungscommit `47a2725`, vor dem
Merge: 213 von 213 Tests in 46,224 Sekunden; Ruff: `All checks passed!`.

**Abschließende persönliche Prüfung** in einer separaten Testkopie; alle fünf Punkte
erfolgreich:

| Nr. | Prüfpunkt | AK von #74 |
|---|---|---|
| P1 | Fortschritt bei 53 % (Balken anteilig gefüllt) | 4 |
| P2 | Fortschritt bei 100 % (Balken ganz gefüllt) | 4 |
| P3 | Fortschritt bei 114 % (tatsächlicher Wert, Balken ganz gefüllt) | 4 |
| P4 | Balken nach einer Änderung der Fenstergröße | 4 |
| P5 | Gestaltungskonzept persönlich bestätigt | – (Grundlage für AK 1, 5 und 6; keine Prüfung der Umsetzung dieser AK) |

**Merge:** Pull Request #75 ist als `b831eee` in `main` gemergt; mein lokales `main` ist
auf diesem Stand, das Arbeitsverzeichnis war danach sauber.

**Abgrenzung:**

- Persönlich geprüft sind damit AK 4 (P1 bis P4), AK 7 (B6), AK 10 (B5) und AK 11
  teilweise (B1 bis B4). Für AK 1 bis 3, 5, 6, 8 und 9 ist keine persönliche Prüfung
  eingetragen; die Bestätigung des Konzepts (P5) ersetzt sie nicht.
- Nicht eingetragen sind eine Sichtprüfung aller 15 neuen Bildschirmfotos, die
  Bestätigung der Testfälle TC-U-FMT-05, 06 und TC-I-OBF-54 bis 82, eine eigene
  Überdeckungsmessung, ein vollständiges persönliches Code-Review und eine direkte
  Prüfung des Datenbankinhalts.
- System- und Abnahmetests (#28) und die Messung der nichtfunktionalen Anforderungen
  (#29) stehen weiter aus.
- *Seit 16.12.2026:* Sichtprüfung, Bedienprüfung zu AK 8 und 9 und Bestätigung der
  Testfälle und des Schnittstellenentwurfs siehe den folgenden Abschnitt.

### Persönliche Sicht- und Bedienprüfung und Bestätigungen zu #74 (16.12.2026, nach meinen Angaben)

Die Angaben stammen von mir; Claude Code hat sie nur eingetragen. Einzelheiten, die ich
nicht erfasst habe, sind als „nicht erfasst“ gekennzeichnet und nicht ergänzt.

**Sichtprüfung:** Ich habe die Bildschirmfotos 01 bis 07 in [`bilder-74/`](bilder-74/)
geprüft und AK 1, 2, 3, 5 und 6 von #74 persönlich bestätigt. Eine Sichtprüfung aller 15
Bilder wird nicht behauptet; die Bilder 08 bis 12 habe ich dabei nicht eigens geprüft.

**Bedienprüfung in einer frischen Testkopie** (nicht mit der echten `lernzeit.db`):

| Nr. | Prüfpunkt | Ergebnis | AK von #74 |
|---|---|---|---|
| S1 | Modul `Software-Engineering-Vertiefungsmodul-Semester-26A` (50 Zeichen) und weitere Module angelegt | langer Name vollständig lesbar; letzte Zeile durch Scrollen erreichbar | 8 |
| S2 | Fenster in der Mindestgröße 720 × 560 Pixel; alle drei Bereiche geöffnet | Eingabefelder, Tabellen und Knöpfe sichtbar und erreichbar | 9 |

Nicht erfasst: die Gesamtzahl der angelegten Module, die Uhrzeit und der Programmstand
(Commit) der Testkopie. `src/` ist seit `cf575d9` (14.12.2026) unverändert.

**Mindestgröße und Windows-Snap:** Unterstützt sind Fenstergrößen ab der Mindestgröße
720 × 560 Pixel (Startgröße 980 × 680; TC-I-OBF-69). Ordnet Windows-Snap das Fenster
schmaler als die Mindestbreite an, liegt das außerhalb der Spezifikation; für diesen Fall
ist keine vollständige Darstellung zugesagt. Einzelne Snap-Anordnungen sind nicht
protokolliert.

**Fachliche Bestätigungen:** Ich habe alle 31 Testfälle TC-U-FMT-05, 06 und TC-I-OBF-54
bis 82 ([Testkonzept](testkonzept.md)) und alle sieben Zeilen der Tabelle „Stand seit #74“
im [Schnittstellenentwurf](../design/schnittstellen.md) persönlich geprüft und fachlich
bestätigt. Änderungswünsche habe ich nicht.

**Weitere Bedienprüfungen** sind in diesem Durchlauf nicht gemeldet. Gültig bleiben meine
Prüfungen B1 bis B6 und P1 bis P5 vom 10.12.2026 (oben) und die Abnahme mit 65 von 65
bestandenen Abnahmetests vom 11. bis 14.12.2026 auf `cf575d9`, also nach dem Merge von #74
([akzeptanztests.md](akzeptanztests.md)). Ein eigener automatisierter Testlauf ist für
diesen Durchlauf nicht gemeldet.

**Damit persönlich geprüft:** alle elf AK von #74, nämlich AK 1, 2, 3, 5 und 6
(Sichtprüfung der Bilder 01 bis 07), AK 4 (P1 bis P4), AK 7 (B6), AK 8 (S1), AK 9 (S2),
AK 10 (B5) und AK 11 (B1 bis B4 und die Abnahme).

**Abgrenzung, weiterhin gültig:**

- Ein vollständiges persönliches Code-Review ist nicht dokumentiert. Dokumentiert sind nur
  KI-gestützte Reviews (siehe [KI-Nutzung](../ki-nutzung.md)).
- Nicht alle Testfälle sind vor der Umsetzung abgeleitet: TC-I-OBF-79 und 81 sind nach der
  ersten grünen Fassung entstanden, TC-I-OBF-82 nach dem Befund zum Fortschrittsbalken
  (siehe Lauf 24 und Lauf 25).

## Lauf 26 – README-Prüfung (Issue #27)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 17:21 bis 17:24 Uhr (frische Kopie), 17:29 bis 17:30 Uhr (Projekt) |
| Branch | `readme-installation-bedienung-27` (von `main` auf `b831eee`) |
| Geprüfter Stand | frische Kopie von `b831eee` aus GitHub; im Projekt `b831eee` plus die noch nicht committeten Änderungen an README und Dokumentation zu #27; `src/` und `tests/` unverändert |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt und gesteuert; **keine** Prüfung durch einen Menschen |
| Umgebung | Windows 11, Python 3.9.1, Tk 8.6, SQLite 3.33.0, Ruff 0.17.6 |
| Bezug | Issue #27, AK 1 bis 8 |
| Gesamtergebnis | alle geprüften Schritte des README wie beschrieben; 213 von 213 Tests in der Kopie, in einer frischen virtuellen Umgebung und im Projekt; Ruff ohne Befunde |
| Laufzeit | Tests: Kopie 21,880 Sekunden, virtuelle Umgebung 22,137 Sekunden, Projekt 23,452 Sekunden |

### Vorgehen

Claude Code hat das Repository mit `git clone` in einen leeren Ordner außerhalb des
Projekts kopiert (Stand `b831eee`, ohne `lernzeit.db`) und dort die Befehle und Abläufe
des **neuen** README ausgeführt. Die Kopie enthält noch das alte README; geprüft wurden
die neu beschriebenen Schritte. Die echte `lernzeit.db` im Projekt wurde nicht benutzt
und nicht verändert. Die Anwendung in der Kopie hat ein Skript über Tkinter-Ereignisse
bedient; das ist keine Bedienung durch einen Menschen.

### Ergebnisse

| Schritt (README) | Befehl oder Handlung | Tatsächliches Ergebnis |
|---|---|---|
| Python prüfen | `py -3.9 --version` | `Python 3.9.1` |
| Tkinter und SQLite prüfen | Prüfbefehl aus dem README | `Tkinter 8.6 - SQLite 3.33.0` |
| Kopie holen | `git clone https://github.com/Aboode24/lernzeit-tracker.git` | erfolgreich, Stand `b831eee`, keine `lernzeit.db` |
| Starten | `py -3.9 -m src.main` im Projektordner der Kopie | Fenster „Lernzeit-Tracker“ nach 2 Sekunden; `lernzeit.db` im Projektordner angelegt |
| Beenden | Fenster schließen | Prozess beendet mit Exit-Code 0; `git status` sauber (Datenbank ignoriert) |
| Beispiel (siehe unten) | per Skript in der echten Anwendung (`main()` der Kopie) | alle Werte wie im README |
| Neustart | erneut starten | alle Werte des Beispiels unverändert |
| Tests | `py -3.9 -m unittest discover -s tests -t . -v` | `Ran 213 tests in 21.880s`, `OK`, 0 übersprungen |
| Tests ohne Zusatzpakete | dieselben Tests in einer frischen virtuellen Umgebung (nur pip 20.2.3 und setuptools 49.2.1) | `Ran 213 tests in 22.137s`, `OK`; die Anwendung braucht nur die Standardbibliothek |
| Ruff fehlt | `python -m ruff` in der frischen Umgebung | `No module named ruff` (Hinweis im README bestätigt) |
| Ruff | `py -3.9 -m ruff check src tests werkzeuge` und `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py` | jeweils `All checks passed!` |
| falscher Ordner | `py -3.9 -m src.main` außerhalb des Projektordners | `No module named 'src'` (Eintrag in „Häufige Probleme“ bestätigt) |
| fehlende Python-Version | `py -3.8` | `Requested Python version (3.8) not installed, use -0 for available pythons`; das README nennt dieselbe Meldung für 3.9 |

**Beispiel aus dem README:** Start im Bereich „Aktivität eintragen“, Datum mit dem
heutigen Tag 10.12.2026 vorbelegt. Modul „Mathematik“ angelegt („1 Modul“); 45 Minuten
Lernen für Mathematik gespeichert; bei Arbeit ist die Modulauswahl gesperrt, 120 Minuten
Arbeit gespeichert; Wochenziel 3 Stunden („Wochenziel dieser Woche: 3 Stunden“). Die
Wochenübersicht zeigt KW 50 (07.12.2026 – 13.12.2026), Gelernt `0:45 h`, Wochenziel
`3:00 h`, Noch offen `2:15 h`, `25 %` und den Satz „Gelernt 0:45 Stunden von 3:00 Stunden,
noch offen 2:15 Stunden.“; Balken 744 Pixel breit, Füllung 186 Pixel. Lernzeit je Modul:
Mathematik 45 Minuten; Zeit je Kategorie: Lernen 45, Arbeit 120, Freizeit 0, Sonstiges 0.
In der Datenbank der Kopie: ein Modul, zwei Aktivitäten, ein Wochenziel (180 Minuten für
die Woche ab 07.12.2026).

### Endlauf im Projekt

```text
$ py -3.9 -m unittest discover -s tests -t . -v
...
----------------------------------------------------------------------
Ran 213 tests in 23.452s

OK
```

0 übersprungen. Ruff siehe
[Ruff-Lauf 25](#ruff-lauf-25--readme-prüfung-issue-27). `git diff --check` ohne Befunde;
`git diff --stat -- src tests` leer.

### Nicht geprüft

- die Installation von Python selbst und die Optionen des Installationsprogramms;
- die Abhilfe bei fehlendem Tkinter;
- der Weg über ein ZIP-Archiv von GitHub (*seit 10.12.2026:* mit einer selbst erzeugten
  ZIP-Datei des Arbeitsstands geprüft, siehe Nachprüfung unten; ein ZIP-Download von
  GitHub selbst bleibt ungeprüft);
- ein anderer Rechner oder eine frische Windows-Installation;
- die Prüfung durch eine fremde Person (AK 8 von #27). Eine durch Claude Code gesteuerte
  technische Prüfung ist keine Prüfung durch eine fremde menschliche Person.

### Nachprüfung nach dem Review durch ChatGPT (R27-01 bis R27-06)

ChatGPT hat das README, die Ruff-Konfiguration und die Dokumentation zu #27 anhand von
`review-27.txt` geprüft (siehe [KI-Nutzung](../ki-nutzung.md)). Die folgenden Prüfungen
hat Claude Code am 10.12.2026 zwischen 17:49 und 17:52 Uhr auf meinem Windows-PC
ausgeführt. `src/`, `tests/` und `ruff.toml` sind unverändert; die drei Testläufe oben
wurden deshalb nicht wiederholt.

**R27-01 – Geltungsbereich von Ruff.** Mit `--show-files` geprüft:

| Befehl | Geprüfte Dateien | Ergebnis |
|---|---|---|
| `py -3.9 -m ruff check src tests` | 45 (25 in `src/`, 20 in `tests/`) | `All checks passed!` |
| `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py` | 1 (`werkzeuge\bilder_erzeugen.py`) | `All checks passed!` |
| `py -3.9 -m ruff check src tests werkzeuge` | 45, also ohne `werkzeuge/` | (zum Vergleich) |

Das README nennt seitdem die ersten beiden Befehle.

**R27-02 – Installation von Ruff.** Frische virtuelle Umgebung mit `py -3.9 -m venv`
außerhalb des Projekts (nur pip 20.2.3 und setuptools 49.2.1); alle Befehle mit dem
Interpreter dieser Umgebung (`venv_ruff\Scripts\python.exe`), die vorhandene
Python-Installation blieb unverändert.

| Befehl | Tatsächliches Ergebnis |
|---|---|
| `python -m pip install ruff==0.17.6` | `Using cached ruff-0.17.6-py3-none-win_amd64.whl (10.4 MB)`, `Successfully installed ruff-0.17.6` |
| `python -m ruff --version` | `ruff 0.17.6` |
| `python -m ruff check src tests` (im Projektordner) | `All checks passed!` (45 Dateien) |
| `python -m ruff check werkzeuge/bilder_erzeugen.py` | `All checks passed!` |

Grenze: pip hat die Datei aus seinem lokalen Zwischenspeicher genommen; ein Herunterladen
aus dem Internet auf einem anderen Rechner ist damit nicht geprüft. pip meldete
zusätzlich nur einen Hinweis auf eine neuere pip-Version.

**R27-04 – Installation über eine ZIP-Datei (Variante B).** Claude Code hat aus den
130 versionierten Dateien des Arbeitsstands (einschließlich des neuen README) außerhalb
des Repositorys die Datei `lernzeit-tracker.zip` erzeugt und in einen leeren Ordner
entpackt. Die Kopie enthält keine `lernzeit.db`, keinen Ordner `.git`, keine
`__pycache__`-Ordner, keine virtuelle Umgebung und keine Zugangsdaten; das entpackte
README ist bytegleich mit dem neuen README. Ergebnisse in der entpackten Kopie
(17:50 bis 17:51 Uhr), nach den Schritten 3 und 4 und „Anwendung starten und beenden“:

| Schritt | Tatsächliches Ergebnis |
|---|---|
| vor dem Start | kein Ordner `.git`, keine `lernzeit.db` |
| `py -3.9 --version` | `Python 3.9.1` |
| Prüfbefehl aus Schritt 4 | `Tkinter 8.6 - SQLite 3.33.0` |
| `py -3.9 -m src.main` | Fenster „Lernzeit-Tracker“ nach etwa 2 Sekunden |
| eigene Datenbank | `lernzeit.db` im entpackten Projektordner angelegt; Tabellen `modul`, `aktivitaet`, `wochenziel` mit je 0 Zeilen |
| Beenden (Fenster schließen) | Prozess beendet, Launcher mit Exit-Code 0 |

Die echte `lernzeit.db` im Projekt blieb unverändert (10.12.2026, 17:13:17 Uhr). Die
Anwendung hat ein Skript gestartet und geschlossen; die ZIP-Prüfung durch Claude Code
ersetzt nicht die Prüfung durch eine fremde Person (AK 8 bleibt offen).

**R27-05 – Zeichencodierung.** Alle sechs geänderten Dateien sind gültiges UTF-8 ohne
BOM, mit CRLF-Zeilenenden und ohne fehlerhafte Zeichenfolgen wie `Ã¼`. Die falschen
Umlaute entstehen nur beim Lesen in Windows PowerShell 5.1 ohne `-Encoding UTF8`: Mit
`Get-Content README.md -Encoding Default` wird aus „Prüfung“ „PrÃ¼fung“. Die Dateien
sind deshalb nicht geändert.

**R27-03 und R27-06** betreffen nur Text (Traceability und README); keine eigene Prüfung
außer der Link- und Dateiprüfung.

### Persönliche README-Prüfung und eigener Kontrolllauf zu #27 (10.12.2026, nach meinen Angaben)

Die Angaben stammen von mir; Claude Code hat sie nur eingetragen. Die Konsolenausgabe ist
hier nicht abgelegt.

**Vorgehen:** Ich habe selbst eine separate temporäre Projektkopie aus den versionierten
Dateien einschließlich des aktuellen README erstellt und darin nach dem README gearbeitet.
Danach bin ich mit `Pop-Location` in das eigentliche Repository zurückgekehrt.
Systemvoraussetzungen: Python 3.9.1, Tkinter 8.6, SQLite 3.33.0.

**Persönliche Prüfpunkte** (alle erfolgreich):

| Nr. | Prüfpunkt | AK von #27 |
|---|---|---|
| R1 | Python-Version und Voraussetzungen geprüft | 1, 2 |
| R2 | Anwendung nach dem README gestartet | 3 |
| R3 | Modul „Mathematik“ angelegt | 4 |
| R4 | 45 Minuten Lernen für Mathematik gespeichert | 4 |
| R5 | 120 Minuten Arbeit gespeichert | 4 |
| R6 | Wochenziel auf 3 Stunden festgelegt | 4 |
| R7 | Wochenübersicht: Gelernt 0:45 h, Wochenziel 3:00 h, Noch offen 2:15 h, Fortschritt 25 % | 4 |
| R8 | Daten nach dem Neustart erhalten | 3, 4 |
| R9 | README verständlich und nachvollziehbar (meine eigene Einschätzung) | 7 |

**Eigener automatisierter Kontrolllauf** in dieser Kopie mit
`py -3.9 -m unittest discover -s tests -t . -v`: 213 von 213 Tests bestanden in
20,299 Sekunden, keine fehlgeschlagenen und keine übersprungenen Tests (AK 5).

**Eigene statische Prüfung** (AK 6): `py -3.9 -m ruff check src tests` und
`py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py`, jeweils `All checks passed!`.

ChatGPT hat die vollständige Konsolenausgabe kontrolliert und die neun Prüfpunkte
ausgewertet; ChatGPT hat die Anwendung nicht selbst ausgeführt (siehe
[KI-Nutzung](../ki-nutzung.md)).

**Abgrenzung:**

- Meine Prüfung lief auf meinem eigenen Rechner mit der vorhandenen Python-Installation.
  Nicht geprüft sind weiterhin eine Neuinstallation von Python, die Abhilfe bei fehlendem
  Tkinter, ein ZIP-Download von GitHub und ein fremder Rechner.
- Als Projektinhaber bin ich keine fremde Person. **AK 8 bleibt offen**, bis eine fremde
  Person die Anwendung nur mit dem README installiert und gestartet hat.
- System- und Abnahmetests (#28) und die Messung der nichtfunktionalen Anforderungen
  (#29) ersetzt diese Prüfung nicht.
- *Seit 16.12.2026:* persönlicher Ruff-Lauf mit dem zweiten Ruff-Befehl und erster
  Fremdtest (AK 8 nicht uneingeschränkt bestanden) siehe den folgenden Abschnitt;
  zweiter Fremdtest mit T2 bestanden (AK 8 erfüllt), siehe weiter unten.

### Persönlicher Ruff-Lauf und erster Fremdtest zu #27 (16.12.2026, nach meinen Angaben)

Die Angaben stammen von mir; Claude Code hat sie nur eingetragen. Einzelheiten, die ich
nicht erfasst habe, sind als „nicht dokumentiert“ gekennzeichnet und nicht ergänzt.

**Persönlicher Ruff-Lauf** im Projektordner mit dem zweiten Ruff-Befehl des README (seit
#31):

| Befehl | Ergebnis |
|---|---|
| `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py werkzeuge/nfr02_testdaten.py werkzeuge/nfr02_messung.py` | `All checks passed!` |

**Erster Fremdtest (AK 8 von #27):**

| Merkmal | Angabe |
|---|---|
| Datum | 16.12.2026; Uhrzeit nicht dokumentiert |
| Testperson | T1, nicht am Projekt beteiligt |
| Rechner | Windows 11; weitere Rechnerdaten nicht dokumentiert |
| Testkopie | ZIP-Datei vom Projektinhaber, erzeugt am 16.12.2026 aus den versionierten Dateien (ohne `.git` und ohne Datenbank), mit dem README **vor** der Verbesserung des ZIP-Wegs |
| Python | Python 3.9 musste nachinstalliert werden; Unterversion und vorher vorhandene Python-Installation nicht dokumentiert |
| Dauer | etwa 18 Minuten für den gesamten Installations- und Startvorgang einschließlich der Nachinstallation von Python |

**Beobachteter Ablauf:**

1. T1 hatte die ZIP-Datei, versuchte aber zuerst Variante A (`git clone`). Der Klon schlug
   fehl, weil das Repository privat ist.
2. Beobachtet wurden Schwierigkeiten bei der Wahl des Installationswegs und des richtigen
   Projektordners.
3. Mein kurzer Hinweis: Variante B verwenden und die PowerShell direkt im entpackten
   Projektordner öffnen.
4. Danach startete T1 die Anwendung erfolgreich mit `py -3.9 -m src.main`.
5. Die Testkopie wurde anschließend gelöscht.

Nicht einzeln protokolliert sind die Schritte F1 bis F8 der Vorlage, einzelne
Konsolenausgaben, das Beenden über das × und das Anwendungsbeispiel. Eine Bewertung des
README durch T1 ist nicht separat erfasst.

**Ergebnis AK 8: nicht uneingeschränkt bestanden.** T1 konnte die Anwendung starten, aber
erst nach meinem Hinweis. Das Kriterium verlangt einen Start „anhand der README“.

**Folgerung:** Das README ist für den ZIP-Weg verbessert (siehe den folgenden Abschnitt).
Der Wiederholungstest mit dem verbesserten README steht aus; AK 8 bleibt bis dahin offen.
*Erledigt am 16.12.2026:* Wiederholungstest mit T2 bestanden, siehe
[Zweiter Fremdtest](#zweiter-fremdtest-zu-27-16122026-nach-meinen-angaben).

### Technische Prüfung der verbesserten ZIP-Anleitung (16.12.2026)

| Merkmal | Wert |
|---|---|
| Art | von Claude Code auf meinem Windows-PC ausgeführt; **keine** Prüfung durch einen Menschen |
| Geprüfter Stand | `3190a72` plus die noch nicht committeten Änderungen dieses Dokumentations-PR (README, Dokumentation); `src/`, `tests/` und `werkzeuge/` unverändert |
| Umgebung | Windows 11, Python 3.9.1, Tk 8.6, SQLite 3.33.0, Windows PowerShell 5.1 |
| Bezug | Issue #27, AK 2, 7 und 8 |

Änderungen im README: In Schritt 2 steht jetzt ausdrücklich, dass bei einer
bereitgestellten ZIP-Datei Variante A übersprungen wird. Variante B beschreibt das
Entpacken mit „Alle extrahieren“ und den inneren Ordner. Schritt 3 erklärt, wie man die
PowerShell direkt im entpackten Projektordner öffnet, und die Kontrolle mit `Test-Path`.
Unter „Häufige Probleme“ gibt es eine Zeile für `Test-Path` mit `False`.

| Schritt | Befehl oder Handlung | Tatsächliches Ergebnis |
|---|---|---|
| Entpacken | `Expand-Archive` in einen Ordner `lernzeit-tracker` (wie „Alle extrahieren“) | Ordner im Ordner: `lernzeit-tracker\lernzeit-tracker\` |
| Kontrolle im äußeren Ordner | `Test-Path .\README.md, .\src` | `False`, `False` |
| Kontrolle im inneren Ordner | `Test-Path .\README.md, .\src` | `True`, `True` |
| Schritt 1 | `py -3.9 --version` | `Python 3.9.1` |
| Schritt 4 | Prüfbefehl für Tkinter und SQLite | `Tkinter 8.6 - SQLite 3.33.0` |
| Start | `py -3.9 -m src.main` im inneren Ordner | Fenster „Lernzeit-Tracker“ erscheint; `lernzeit.db` in der Kopie angelegt; Prozesse danach beendet |

Nicht geprüft: das Öffnen der PowerShell über die Adressleiste des Explorers (nicht
automatisierbar), ein anderer Rechner und die Bedienung durch einen Menschen. Diese
technische Prüfung ersetzt den Wiederholungstest mit einer fremden Person nicht.

Die ZIP-Datei für den Wiederholungstest liegt außerhalb des Repositorys. Sie enthält die
versionierten Dateien ohne `.git` und ohne Datenbank. Vorher habe ich sie auf
E-Mail-Adressen, Benutzerpfade, Zugangsdaten, Token, SQLite-Dateien und Bild-Metadaten
durchsucht: keine Treffer. Programmstand und Prüfsumme stehen in der Anleitung neben
der ZIP-Datei. Den Windows-Benutzernamen in zwei Konsolenausgaben dieses Dokuments
(Lauf 1 und Lauf 25) habe ich dafür am 16.12.2026 durch `<Benutzer>` ersetzt und an
beiden Stellen als anonymisiert gekennzeichnet; die Testergebnisse sind unverändert.

### Zweiter Fremdtest zu #27 (16.12.2026, nach meinen Angaben)

Die Angaben stammen von mir; Claude Code hat sie nur eingetragen. Einzelheiten, die nicht
erfasst wurden, sind als „nicht dokumentiert“ gekennzeichnet und nicht ergänzt.

| Merkmal | Angabe |
|---|---|
| Datum | 16.12.2026; Uhrzeit nicht dokumentiert |
| Testperson | T2, nicht am Projekt beteiligt, eine andere Person als T1 |
| Rechner | eigener Rechner von T2, Windows 11; weitere Rechnerdaten nicht dokumentiert |
| Testkopie | 5. Fassung von `lernzeit-tracker.zip`, erzeugt mit `git archive` aus Commit `9084b2e` (PR #83), also mit dem verbesserten README für den ZIP-Weg |
| Python | ob Python 3.9 schon vorhanden war oder nachinstalliert wurde, ist nicht dokumentiert |
| Hilfe | **keine**; T2 hat nur das README benutzt |
| Dauer | etwa 7 Minuten einschließlich Entpacken, Lesen der Anleitung und Start |

**Ablauf und Ergebnis:** T2 hat die Anwendung vollständig selbstständig anhand des
überarbeiteten README gestartet. Nach `py -3.9 -m src.main` erschien das Fenster
„Lernzeit-Tracker“. Auffälligkeiten gab es keine. Die Testkopie wurde anschließend gelöscht.

Nicht dokumentiert sind die genaue Vorgehensweise beim Öffnen der PowerShell, die Ausgabe
von `Test-Path` und eine zusätzliche Bewertung des README durch T2.

**Ergebnis AK 8: bestanden.** Eine fremde Person hat die Anwendung ohne Hilfe nur anhand
des README gestartet. Der erste Fremdtest mit T1 (oben) bleibt als Verlauf erhalten; aus
ihm stammen die Verbesserungen des ZIP-Wegs, mit denen T2 getestet hat.

**Bewertung von AK 7 („Alle beschriebenen Schritte wurden überprüft“)** nach allen
vorhandenen Nachweisen:

| Teil des README | Nachweis |
|---|---|
| Python prüfen, Voraussetzungen prüfen, Start, Beenden, Neustart | Lauf 26 (technisch); meine Prüfung R1, R2, R8 (10.12.2026) |
| Python 3.9 nachinstallieren | im ersten Fremdtest von T1 durchgeführt (Einzelheiten nicht dokumentiert) |
| Variante A (`git clone`) | Lauf 26 (technisch, mit Zugriff); bei T1 ohne Zugriff mit dem im README beschriebenen Fehler `Repository not found` |
| Variante B (ZIP) mit dem verbesserten README | technische Prüfung oben; zweiter Fremdtest mit T2 ohne Hilfe |
| Bedienung und Beispiel | Lauf 26 (per Skript); meine Prüfung R3 bis R8 |
| Tests | Lauf 26; mein Kontrolllauf 213 von 213 (10.12.2026) |
| Ruff, beide Befehle | Ruff-Lauf 25 und 26; meine Läufe am 10.12.2026 und am 16.12.2026 (zweiter Befehl mit drei Skripten) |
| Häufige Probleme | `No module named 'src'`, fehlende Python-Version und fehlendes Ruff in Lauf 26 nachgestellt; `Repository not found` bei T1 aufgetreten |

**Ergebnis AK 7: erfüllt**, mit einer Grenze: Die Abhilfe bei fehlendem Tkinter und die
Zeile „`py` wird nicht erkannt“ unter „Häufige Probleme“ sind Hinweise für Fehlerfälle und
wurden nicht nachgestellt.

Damit sind alle acht AK von #27 nachgewiesen.

## Lauf 27 – Abschlusskontrolle vor v1.0 (Issue #34)

| Merkmal | Wert |
|---|---|
| Datum | 16.12.2026, 22:33 Uhr |
| Geprüfter Stand | `f2b54e7` (`main` nach dem Merge von PR #83); Arbeitsverzeichnis sauber; derselbe Commit trägt den Tag `v0.9` |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt; **keine** Prüfung durch einen Menschen |
| Umgebung | Windows 11, Python 3.9.1, Tk 8.6, SQLite 3.33.0, Ruff 0.17.6 |
| Bezug | Issue #34 (Abschlusskontrolle) |
| Gesamtergebnis | 213 von 213 Tests bestanden; Ruff ohne Befunde; keine Leerzeichenfehler; alle Links und Anker gültig |

| Prüfung | Befehl | Tatsächliches Ergebnis |
|---|---|---|
| Automatisierte Tests | `py -3.9 -m unittest discover -s tests -t . -v` | `Ran 213 tests in 28.181s`, `OK`; 213 Zeilen `... ok`, keine mit `FAIL`, `ERROR` oder `skipped` |
| Ruff, Programm und Tests | `py -3.9 -m ruff check src tests` | `All checks passed!` |
| Ruff, Hilfsskripte | `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py werkzeuge/nfr02_testdaten.py werkzeuge/nfr02_messung.py` | `All checks passed!` |
| Leerzeichenfehler im ganzen Baum | `git diff --check` gegen den leeren Baum (ohne Bilder) | keine Befunde |
| Links und Anker | Prüfskript über alle 37 Markdown-Dateien | 782 geprüft, 0 Fehler |
| Kodierung | alle 37 Markdown-Dateien | UTF-8 ohne BOM, Zeilenenden CRLF |
| Persönliche Daten | Suche in allen 135 versionierten Dateien nach E-Mail-Adressen, Benutzerpfaden, Zugangsdaten, Token, SQLite-Dateien und Bild-Metadaten | keine Treffer |

pytest ist nicht installiert; die Tests nutzen wie im ganzen Projekt `unittest`. Die echte
`lernzeit.db` im Projektordner wurde nicht benutzt (Zeitstempel weiterhin 10.12.2026,
17:13:17). Eine neue Überdeckungsmessung gehört nicht zu diesem Lauf; `src/` und `tests/`
sind seit der Messung für den Testbericht (`63eb065`) unverändert.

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

### Ruff-Lauf 9 – Aktivität speichern (Issue #19)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 10](#lauf-10--aktivität-speichern-issue-19), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Ergebnis | keine Befunde |

#### Befund während der Arbeit

| Regel | Datei | Befund | Bewertung und Maßnahme |
|---|---|---|---|
| `I001` | `tests/test_aktivitaeten.py`, Zeile 2 | Importblock nicht sortiert; Ruff wollte `src.speicherung.aktivitaet_repository` als eigene Gruppe vor die Projektimporte stellen | nicht berechtigt: Das Modul existierte beim Schreiben der Tests noch nicht, deshalb hielt Ruff es für eine fremde Bibliothek. Nicht geändert; nach dem Anlegen der Datei verschwand der Befund. |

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

Ruff meldete auf dem fertigen Stand keine Befunde. Zusätzlich wurde geprüft, was Ruff nicht
prüft: Ein Docstring in `AktivitaetService.eintragen` war mit 76 Zeichen länger als die
72 Zeichen aus dem Coding-Standard und wurde gekürzt. Danach ist in den geänderten Dateien
in `src/` keine Zeile länger als 79 Zeichen und kein Kommentar oder Docstring länger als
72 Zeichen.

### Ruff-Lauf 10 – Erweiterung von TC-I-AKT-14 (Issue #19)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 11](#lauf-11--nicht-speichern-bei-allen-ungültigen-klassen-issue-19), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

In den geänderten Zeilen von `tests/test_aktivitaeten.py` ist keine Zeile länger als 79
Zeichen und kein Kommentar länger als 72 Zeichen.

### Ruff-Lauf 11 – Aktivität löschen (Issue #24)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 12](#lauf-12--aktivität-löschen-issue-24), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe auf dem fertigen Stand | `All checks passed!` |

#### Befund während der Arbeit

| Regel | Datei | Befund | Bewertung und Maßnahme |
|---|---|---|---|
| `E501` | `src/logik/aktivitaeten.py`, Zeile 6 | Zeile zu lang (85 > 79) im Modul-Docstring | berechtigt: Docstring neu umbrochen. Der neue Klassen-Docstring von `AktivitaetService` wurde zusätzlich auf 72 Zeichen gekürzt. |

Zusätzlich geprüft, was Ruff nicht prüft: In den vier geänderten Dateien ist keine Zeile
länger als 79 Zeichen und keine Kommentar- oder Docstring-Zeile länger als 72 Zeichen.
Dabei fiel der Modul-Docstring von `tests/test_aktivitaeten.py` auf (73 Zeichen, seit
#19); er wurde gekürzt.

### Ruff-Lauf 12 – Wochenziele (Issue #21)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 13](#lauf-13--wochenziele-issue-21), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Während der Arbeit an #21 gab es keinen Ruff-Befund. Zusätzlich geprüft, was Ruff nicht
prüft: In den vier neuen oder geänderten Dateien ist keine Zeile länger als 79 Zeichen
und keine Kommentar- oder Docstring-Zeile länger als 72 Zeichen.

### Ruff-Lauf 13 – CHECK-Bedingungen der Wochenziele (Issue #21)

| Merkmal | Wert |
|---|---|
| Datum | 07.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 14](#lauf-14--check-bedingungen-der-wochenziele-issue-21), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Kein Befund. In den neuen Zeilen von `tests/test_datenbank.py` ist keine Zeile länger als
79 Zeichen und kein Kommentar länger als 72 Zeichen.

### Ruff-Lauf 14 – Wochenübersicht (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 15](#lauf-15--wochenübersicht-issue-22), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Während der Arbeit an #22 gab es keinen Ruff-Befund. Zusätzlich mit einem kleinen Skript
geprüft, was Ruff nicht prüft: In den sieben neuen oder geänderten Python-Dateien ist
keine Zeile länger als 79 Zeichen und keine Kommentar- oder Docstring-Zeile länger als
72 Zeichen.

### Ruff-Lauf 15 – Neuberechnung nach dem Löschen (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 16](#lauf-16--neuberechnung-nach-dem-löschen-issue-22), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Kein Befund. In `tests/test_wochenauswertung.py` ist keine Zeile länger als 79 Zeichen und
kein Kommentar länger als 72 Zeichen.

### Ruff-Lauf 16 – Aktueller Modulname nach dem Umbenennen (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 17](#lauf-17--aktueller-modulname-nach-dem-umbenennen-issue-22), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Kein Befund. In `tests/test_wochenauswertung.py` ist keine Zeile länger als 79 Zeichen und
kein Kommentar länger als 72 Zeichen.

### Ruff-Lauf 17 – Gesamtlauf nach der Review-Korrektur (Issue #22)

| Merkmal | Wert |
|---|---|
| Datum | 08.12.2026 |
| Branch | `wochenuebersicht-22` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 18](#lauf-18--gesamtlauf-nach-der-review-korrektur-in-test_datenbankpy-issue-22), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Kein Befund. Die Nummerierung der Ruff-Läufe ist von der der Testläufe unabhängig:
Ruff-Lauf 17 gehört zu Lauf 18. Neu gegenüber Ruff-Lauf 16 ist nur die Review-Korrektur in
`tests/test_datenbank.py`; dort ist keine Zeile länger als 79 Zeichen und kein Kommentar
länger als 72 Zeichen.

### Ruff-Lauf 18 – Zielvergleich (Issue #52)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `zielvergleich-52` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 19](#lauf-19--zielvergleich-issue-52), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Während der Arbeit an #52 gab es keinen Ruff-Befund. Ruff-Lauf 18 gehört zu Lauf 19.
Zusätzlich mit einem kleinen Skript geprüft, was Ruff nicht prüft: Die erste Fassung des
Klassen-Docstrings von `WochenuebersichtService` war länger als 72 Zeichen; sie wurde
gekürzt. Danach ist in den vier geänderten Python-Dateien keine Zeile länger als 79
Zeichen und keine Kommentar- oder Docstring-Zeile länger als 72 Zeichen; alle Zeilen
enden mit CRLF.

### Ruff-Lauf 19 – Kontrolllauf nach der Korrekturrunde (Issue #52)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `zielvergleich-52` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 20](#lauf-20--kontrolllauf-nach-der-korrekturrunde-issue-52), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Kein Befund; `src/` und `tests/` sind gegenüber Ruff-Lauf 18 unverändert. Ruff-Lauf 19
gehört zu Lauf 20. Auch nach der Docstring-Korrektur in `tests/test_wochenauswertung.py`
(siehe Nachtrag in Lauf 20) meldet Ruff `All checks passed!`. Das geänderte Skript `docs/design/diagramme_erzeugen.py` liegt außerhalb
des Prüfumfangs; siehe Lauf 20.

### Ruff-Lauf 20 – Oberfläche für Module und Aktivitäten (Issue #25)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `oberflaeche-module-aktivitaeten-25` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 21](#lauf-21--oberfläche-für-module-und-aktivitäten-issue-25), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Während der Arbeit an #25 gab es keinen Ruff-Befund. Ruff-Lauf 20 gehört zu Lauf 21.
*Ergänzt am 09.12.2026:* In meinem eigenen Kontrolllauf auf dem Branch vor dem Commit
meldete Ruff ebenfalls `All checks passed!` (siehe Lauf 21, „Eigener Kontrolllauf und
persönliche Bedienprüfung“).
Zusätzlich mit einem kleinen Skript geprüft, was Ruff nicht prüft: Zwei Klassen-Docstrings
(`AktivitaetAnsicht`, `Hauptfenster`) waren zunächst länger als 72 Zeichen; sie wurden
gekürzt. Danach ist in den neuen Python-Dateien keine Zeile länger als 79 Zeichen und
keine Kommentar- oder Docstring-Zeile länger als 72 Zeichen; alle Zeilen enden mit CRLF.
*Nachtrag (09.12.2026):* Auch in meinem eigenen Kontrolllauf auf dem Commit `9d49ca4` meldete
Ruff `All checks passed!` (siehe Lauf 21, „Nachtrag“).

### Ruff-Lauf 21 – Oberfläche für Wochenübersicht, Wochenziel und Löschen (Issue #26)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Branch | `oberflaeche-wochenuebersicht-ziel-loeschen-26` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 22](#lauf-22--oberfläche-für-wochenübersicht-wochenziel-und-löschen-issue-26), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Der erste Ruff-Lauf nach Green 2 meldete sechs Befunde: einmal I001 (Reihenfolge der
Importe in `src/oberflaeche/hauptfenster.py`) und fünfmal E501 (Zeile zu lang) in
Testdateien. Korrigiert durch Sortieren der Importe, die Konstante `OHNE_ZIEL` in
`tests/test_wochenziel_ansicht.py` und Zeilenumbrüche; danach `All checks passed!`, auch in
der Wiederholung um 20:37 Uhr. Ruff-Lauf 21 gehört zu Lauf 22. Zusätzlich mit einem kleinen
Skript geprüft, was Ruff nicht prüft: keine Kommentar- oder Docstring-Zeile ist länger als
72 Zeichen (drei Docstrings und ein Kommentar wurden gekürzt, siehe Lauf 22), alle Zeilen
enden mit CRLF.

### Ruff-Lauf 22 – Nachbesserungen nach der Prüfung (Issue #26)

| Merkmal | Wert |
|---|---|
| Datum | 09.12.2026 |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 23](#lauf-23--nachbesserungen-nach-der-prüfung-issue-26) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Befehl | `py -3.9 -m ruff check src tests` |
| Tatsächliche Ausgabe | `All checks passed!` |

Ohne Befunde während der Nachbesserungen. *Nach meinen Angaben* meldete Ruff auch in
meinem eigenen Kontrolllauf vor TC-I-OBF-53 `All checks passed!` (siehe Lauf 22), ebenso
in meinem zweiten Kontrolllauf mit 182 Tests (siehe Lauf 23, „Eigener Kontrolllauf und
persönliche Bedienprüfung zu #26“).

### Ruff-Lauf 23 – Professionelles und modernes UI-Design (Issue #74)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 00:49 Uhr |
| Branch | `professionelles-ui-design-74` |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 24](#lauf-24--professionelles-und-modernes-ui-design-issue-74), vor dem Commit |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Werkzeug | Ruff 0.17.6, Einstellungen aus `ruff.toml` (unverändert) |
| Befehl | `py -3.9 -m ruff check src tests werkzeuge` |
| Tatsächliche Ausgabe | `All checks passed!` |

Während der Arbeit meldete Ruff E501 (Zeile zu lang) in neuen Tests; korrigiert durch
Zeilenumbrüche. Zusätzlich im Review gefunden: Eine vorhandene Zeile mit 80 Zeichen in
`tests/test_modul_ansicht.py` meldete Ruff nicht, weil sie keine Leerstelle enthält
(E501 ignoriert solche Zeilen); sie ist umgebrochen. Kommentar- und Docstring-Zeilen über
72 Zeichen wurden gekürzt. `werkzeuge/` liegt außerhalb des Geltungsbereichs des
Coding-Standards (wie `docs/design/diagramme_erzeugen.py`), wurde aber mitgeprüft.

*Berichtigt am 10.12.2026 (#27):* Der letzte Satz stimmt nicht. `ruff.toml` begrenzt die
Prüfung mit `include = ["src/**/*.py", "tests/**/*.py"]`. Ruff überspringt `werkzeuge/`
deshalb auch dann, wenn der Ordner im Befehl steht: `py -3.9 -m ruff check werkzeuge`
meldet `warning: No Python files found under the given path(s)`. Erst die ausdrückliche
Angabe der Datei prüft sie; `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py` ergab am
10.12.2026 `All checks passed!` ([Ruff-Lauf 25](#ruff-lauf-25--readme-prüfung-issue-27)).
Dasselbe gilt für Ruff-Lauf 24 und für die Angabe „Ruff auf `src`, `tests` und
`werkzeuge`“ in meinen Kontrollläufen zu #74: Geprüft wurden dabei `src` und `tests`.
`ruff.toml` bleibt unverändert.

### Ruff-Lauf 24 – Korrektur des Fortschrittsbalkens (Issue #74)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 08:35 Uhr |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 25](#lauf-25--korrektur-des-fortschrittsbalkens-und-abschlussprüfung-issue-74) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Befehl | `py -3.9 -m ruff check src tests werkzeuge` |
| Tatsächliche Ausgabe | `All checks passed!` |

Ohne Befunde. *Nach meinen Angaben* meldete Ruff auch in meinem eigenen Kontrolllauf auf
dem Stand von Lauf 24 `All checks passed!` (siehe Lauf 25).

### Ruff-Lauf 25 – README-Prüfung (Issue #27)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 17:29 Uhr (Projekt); 17:23 Uhr (frische Kopie, Lauf 26) |
| Geprüfter Stand | derselbe Arbeitsstand wie in [Lauf 26](#lauf-26--readme-prüfung-issue-27) |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Befehle | `py -3.9 -m ruff check src tests werkzeuge` und `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py` |
| Tatsächliche Ausgabe | jeweils `All checks passed!`, im Projekt und in der Kopie |

Ohne Befunde. Wegen `include` in `ruff.toml` prüft nur der zweite Befehl
`werkzeuge/bilder_erzeugen.py` (siehe die Berichtigung bei Ruff-Lauf 23).

### Ruff-Lauf 26 – Getrennte Befehle nach dem Review (Issue #27)

| Merkmal | Wert |
|---|---|
| Datum | 10.12.2026, 17:49 Uhr; in der frischen virtuellen Umgebung 17:50 Uhr |
| Geprüfter Stand | Arbeitsstand von [Lauf 26](#lauf-26--readme-prüfung-issue-27) nach der Nachprüfung; `src/`, `tests/`, `werkzeuge/` und `ruff.toml` unverändert |
| Art des Laufs | von Claude Code auf meinem Windows-PC ausgeführt |
| Befehle | `py -3.9 -m ruff check src tests` und `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py`; Geltungsbereich mit `--show-files` |
| Tatsächliche Ausgabe | jeweils `All checks passed!`; 45 Dateien (25 in `src/`, 20 in `tests/`) und 1 Datei |

Ohne Befunde, auch mit dem frisch installierten Ruff 0.17.6 (siehe Nachprüfung in
Lauf 26). Die Befehle in Ruff-Lauf 23 bis 25 bleiben als Verlauf stehen.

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
- Dieses Prüfskript enthält keine eigene Prüfung der Wochenübersicht. Die Wochenübersicht wird jedoch durch die Integrationstests TC-I-UEB-01 bis TC-I-UEB-04 sowie TC-I-UEB-10 bis TC-I-UEB-17 auf Logikebene in unterschiedlichen Teilaspekten geprüft. Dazu gehören unter anderem die Lernzeit je Modul, alle vier Kategorien, die Wochengrenze, eine leere Woche und der aktuelle Modulname nach einer Umbenennung.
- Das Prüfskript ist ein Hilfsskript und gehört nicht zum Geltungsbereich des
  Coding-Standards und der Ruff-Prüfung (`src/` und `tests/`), ebenso wie
  `docs/design/diagramme_erzeugen.py`.

## Messung der Qualitätsanforderungen (Issue #29)

*Ergänzt am 16.12.2026 (#29).* Messung von NFR-01, NFR-02, NFR-04 und NFR-05 nach
[Testkonzept, Abschnitt 8](testkonzept.md#8-messung-der-qualitätsanforderungen) (NT-01,
NT-02, NT-04, NT-05). NFR-03 entfällt; die Offline-Nutzung ist REQ-06.3 und ist mit
AT-AC-06.5 in [akzeptanztests.md](akzeptanztests.md) abgenommen. Die Messungen sind keine
automatisierten Anwendungstests und zählen nicht zu den 213 Tests in `tests/`.

### Messumgebung

| Merkmal | Wert |
|---|---|
| Datum | 15.12.2026 (NT-01, NT-02 Variante A, NT-04, Architekturtest); 16.12.2026 (Stoppuhr NT-02 Variante B, Konstruktor-Prüfung NT-05) |
| Programmstand | `f9fddde` (`main` nach PR #78); `src/` ist seit `cf575d9` unverändert |
| Rechner | Intel Core i5-1035G4 (4 Kerne, 8 Threads), 7,8 GB RAM, SSD; Windows 11 Home 10.0.26300 |
| Software | Python 3.9.1, SQLite 3.33.0, Tk 8.6 |
| Testkopien | vier lokale Klone des Repositorys auf `f9fddde` außerhalb des Projektordners (`lernzeit-nfr-02a`, `lernzeit-nfr-02b`, `lernzeit-nfr-04`, `lernzeit-nfr-01`), jede mit eigener `lernzeit.db`. Die eigene `lernzeit.db` im Projektordner wurde nicht benutzt. |
| Durchführung | NT-02 technische Messung und Architekturtest: Claude Code nach meiner Freigabe. Stoppuhr-Gegenprobe NT-02, NT-04, NT-01 und Konstruktor-Prüfung NT-05: ich selbst; die Ergebnisse stehen hier nach meinen Angaben. |
| Rohdaten | JSON-Dateien, Testdatenbanken und die gemessenen Skriptfassungen mit SHA-256-Prüfsummen in einer Sicherung außerhalb des Repositorys (`nfr29-messdaten-2026-12-15`) |

### Ergebnis

| NT | NFR | erfüllt, wenn | Gemessen | Urteil |
|---|---|---|---|---|
| NT-01 | NFR-01 Bedienbarkeit | alle drei Personen ≤ 60 s | P1 5,30 s, P2 6,30 s, P3 6,71 s | erfüllt |
| NT-02 | NFR-02 Antwortzeit | jede Messung ≤ 2 s | technisch höchstens 0,239 s (A) und 0,029 s (B); Stoppuhr: A alle unter 1,0 s, B alle deutlich unter 2,0 s | erfüllt |
| NT-04 | NFR-04 Wiederherstellbarkeit | 5 von 5 Einträgen vorhanden | 5 von 5 | erfüllt |
| NT-05 | NFR-05 Modularität | 0 Verstöße | TC-I-ARC-01: 0 Verstöße; Konstruktor-Prüfung K1 bis K7 ohne Abweichung | erfüllt |

Das Urteil je NFR habe ich selbst gefällt. Abweichungen oder Fehler wurden bei keiner
Messung festgestellt; es war kein Bug-Issue nötig.

### NT-02 – Antwortzeit mit 1.000 Einträgen (NFR-02)

**Testdaten** mit [`werkzeuge/nfr02_testdaten.py`](../../werkzeuge/nfr02_testdaten.py):
Module „Mathematik“ und „BWL“, Wochenziel KW 50 = 20 Stunden, genau 1.000 Einträge über
den echten `AktivitaetService.eintragen` (mit allen Eingabeprüfungen). Die Anzahl wurde
mit einer schreibgeschützten Abfrage kontrolliert.

| Variante | Testkopie | Verteilung | Einträge | davon KW 50 |
|---|---|---|---|---|
| A (ungünstigster Fall) | `lernzeit-nfr-02a` | alle in KW 50 (07.–13.12.2026); je 250 je Kategorie | 1000 | 1000 (30.460 Minuten) |
| B | `lernzeit-nfr-02b` | 52 Wochen, 15.12.2025 bis 13.12.2026, 364 Tage; jede Woche mit gemischten Kategorien | 1000 | 19 |

Variante A ist mit 30.460 Minuten in einer Woche absichtlich unrealistisch; die App
begrenzt die Summe je Tag nicht. Sie dient als Belastungsfall.

**Messpunkt** (Entscheidung vom 15.12.2026): Die Wochenübersicht wird nicht beim Klick
auf den Reiter berechnet, sondern in `Hauptfenster.woche_anzeigen` beim Start, beim
Wochenwechsel und nach Änderungen. Hauptmessung ist deshalb der Wechsel von KW 51 (leere,
aktuelle Woche) nach KW 50 mit „◀ Vorherige Woche“, während die Wochenübersicht
angezeigt wird. Start und Reiterwechsel sind Zusatzmessungen.

**Technische Messung** mit [`werkzeuge/nfr02_messung.py`](../../werkzeuge/nfr02_messung.py):
Aufbau des Fensters wie in `src/main.py`; Zeit mit `time.perf_counter()` vom Auslösen des
echten Knopfs (`invoke`) bis `update()` zurückkehrt, also bis Tk alle anstehenden
Zeichenaufträge erledigt hat. In jedem Durchlauf prüft das Skript, dass KW 50 mit der
erwarteten Zahl an Zeilen angezeigt wird. Nicht erfasst ist die Wahrnehmung durch einen
Menschen; dafür gibt es die Stoppuhr-Gegenprobe.

```powershell
py -3.9 werkzeuge\nfr02_testdaten.py <Testkopie> A
py -3.9 werkzeuge\nfr02_messung.py <Testkopie> messung.json
```

Einzelwerte in Sekunden (gültige Läufe, 15.12.2026):

| Messung | Variante | 1 | 2 | 3 | 4 | 5 | höchstens |
|---|---|---|---|---|---|---|---|
| **Wochenwechsel KW 51 → KW 50** | A (20:44:15) | 0,239 | 0,139 | 0,145 | 0,141 | 0,118 | **0,239** |
| | B (20:45:12) | 0,022 | 0,022 | 0,029 | 0,025 | 0,029 | **0,029** |
| Zusatz: Start bis gezeichnetes Fenster (zeigt KW 51) | A | 0,544 | 0,682 | 0,575 | 0,638 | 0,594 | 0,682 |
| | B | 0,452 | 0,448 | 0,347 | 0,365 | 0,347 | 0,452 |
| Zusatz: Reiterwechsel zur Wochenübersicht (KW 50) | A | 0,160 | 0,149 | 0,148 | 0,155 | 0,137 | 0,160 |
| | B | 0,072 | 0,075 | 0,064 | 0,068 | 0,072 | 0,075 |

Kontrolle der Anzeige: Variante A zeigte 1000 von 1000 Zeilen und „Ziel erreicht: gelernt
121:10 Stunden von 20:00 Stunden, noch offen 0:00 Stunden.“ (eine eigene SQL-Abfrage ergab
7.270 Minuten Lernen = 121:10); Variante B zeigte 19 von 19 Zeilen und „Gelernt 2:30 Stunden
von 20:00 Stunden, noch offen 17:30 Stunden.“

**Verworfene Läufe** (in der Sicherung als ungültig aufbewahrt):

| Lauf | Grund | Folge |
|---|---|---|
| 15.12.2026, 20:43 (A und B) | Fehler im Messskript: gemessen wurde der Wechsel KW 52 → KW 51 zwischen zwei leeren Wochen; erkannt an der Kontrolle (KW 51, 0 Zeilen) | Wochen- und Reiterwechsel ungültig; Skript korrigiert. Die Startmessung war nicht betroffen: 2,470 / 0,630 / 0,602 / 0,536 / 0,557 s (A) und 0,533 / 0,830 / 0,679 / 0,605 / 0,533 s (B). Der erste Start nach dem Anlegen der Testkopie dauerte also 2,470 s; der Start gehört nicht zu NFR-02. |
| 15.12.2026, 20:44:23 (B) | Fehler in den Testdaten: Jede Woche hatte nur eine Kategorie (52 ist durch 4 teilbar), KW 50 nur „Sonstiges“ | Testdatenskript für B korrigiert, B neu erzeugt und gemessen |

**Stoppuhr-Gegenprobe** (ich selbst; je 5 Durchläufe „◀ Vorherige Woche“ von KW 51 nach
KW 50 bis zur Anzeige der Summen): Variante A am 15.12.2026 alle 5 Werte unter 1,0 s,
Variante B am 16.12.2026 alle 5 Werte deutlich unter 2,0 s. Einzelwerte mit
Nachkommastellen habe ich nicht notiert.

**Entscheidung T-3** (15.12.2026, ich selbst): Auf den Index für `aktivitaet.datum` wird
vorerst verzichtet, weil alle gültigen Hauptmessungen deutlich unter 2 s liegen.

**Hilfsskripte:** Die Fassungen in `werkzeuge/` sind am 16.12.2026 aus den gemessenen
Fassungen übernommen. Geändert sind nur der Schutzpfad (vorher ein fester lokaler Pfad
des Projektordners, jetzt der Ordner über `werkzeuge/`), Zeilenumbrüche für Ruff, die
Reihenfolge der Importe und die Docstrings. Ein Vergleich der Syntaxbäume (ohne
Docstrings, mit sortierten Importen und mit gleichgesetztem Schutzpfad) ergab für beide
Skripte keinen Unterschied. SHA-256 der gemessenen Fassungen: `nfr02_testdaten.py`
`193e9ff64a4adb61934b76165e6d1010852071fb46a827690360e5f5a27d3058`, `nfr02_messung.py`
`ef074bf7eb9a438303f679e85998e5ac0d12dbff094ebad1e93760ae125e03a7`. Wie
`bilder_erzeugen.py` gehören sie nicht zur Anwendung; Ruff prüft sie nur, wenn die Datei
ausdrücklich genannt wird (Ergebnis am 16.12.2026: `All checks passed!`).

### NT-04 – Prozessabbruch nach dem Speichern (NFR-04)

Durchführung am 15.12.2026 durch mich in `lernzeit-nfr-04`: Modul „Mathematik“ angelegt;
dann in 5 Versuchen je ein Eintrag (Datum heute, Lernen, Mathematik, Dauer 11, 12, 13, 14
und 15 Minuten) gespeichert, sobald er in der Liste stand der Prozess über den
Windows-Task-Manager beendet und die App neu gestartet.

| Versuch | Dauer | nach dem Neustart vorhanden und unverändert |
|---|---|---|
| 1 | 11 | ja |
| 2 | 12 | ja |
| 3 | 13 | ja |
| 4 | 14 | ja |
| 5 | 15 | ja |

Keine Auffälligkeiten. Kontrolle durch Claude Code am 16.12.2026 mit einer
schreibgeschützten Verbindung (`mode=ro`) auf die Datenbank der Testkopie (zuletzt
geschrieben am 15.12.2026, 21:04:08): genau diese 5 Einträge (2026-12-15, 11 bis 15
Minuten, Lernen, Modul 1 „Mathematik“), keine weiteren; `PRAGMA integrity_check` = `ok`.

### NT-01 – Drei Testpersonen (NFR-01)

Durchführung am 15.12.2026 durch mich in `lernzeit-nfr-01` mit drei anonymen
Testpersonen P1 bis P3, genau nach dem vorgesehenen Ablauf: kurze Einführung; das Modul
„Mathematik“ war vor jeder Messung über eine vorbereitete Datenbank (`vorlage.db`)
angelegt; Stoppuhr ab dem Klick auf „Aktivität eintragen“ bis zum sichtbaren Eintrag in
der Liste (Entscheidung vom 15.12.2026).

| Person | Zeit | gelungen | Anmerkung (laut meiner Rückmeldung) |
|---|---|---|---|
| P1 | 5,30 s | ja | „Modul angelegt / Aktivität eingetragen, keine Probleme“; laut meiner Klarstellung vom 16.12.2026 war das Modul vor Beginn der Zeitmessung über `vorlage.db` angelegt |
| P2 | 6,30 s | ja | keine Probleme |
| P3 | 6,71 s | ja | keine Probleme |

### NT-05 – Modularität (NFR-05)

- **TC-I-ARC-01** am 15.12.2026, 20:41 Uhr in `lernzeit-nfr-02a` (Claude Code):
  `py -3.9 -m unittest tests.test_architektur -v` – 4 Tests, `OK` (TC-I-ARC-01 mit 0
  Verstößen, die Selbstprüfung, TC-I-ARC-02 und dessen Selbstprüfung). Eine zusätzliche
  Auswertung der Importe aller Dateien in `src/` mit `ast` zeigte dasselbe Bild.
- **Konstruktor-Prüfung** nach der Review-Checkliste ([Coding-Standard](../coding-standard.md),
  Abschnitt 13) und ADR-004, Regeln 2 und 4, am 16.12.2026 durch mich: K1 Repositories
  erhalten nur die Verbindung; K2 Services nur Repositories; K3 Ansichten nur Services,
  Rückruffunktionen und Widgets; K4 nur das `Hauptfenster` erzeugt Ansichten; K5 nur `main`
  öffnet die Verbindung; K6 Ansichten kennen sich nicht gegenseitig; K7 keine öffentlichen
  Attribute, keine eigene Vererbung, kein `global`. Ergebnis: alle erfüllt, keine
  Abweichungen.

### Grenzen der Messung

- Alle Messungen auf einem Rechner; andere Rechner sind nicht gemessen.
- Die Stoppuhr ist auf etwa ±0,3 s genau; für die Grenze von 2 s reicht das.
- NT-01 misst drei Personen; Alter, Vorwissen und Wortlaut der Einführung sind nicht
  protokolliert.
- NT-04 prüft nur den Abbruch über den Task-Manager, nicht Stromausfall oder Fehler des
  Datenträgers (so in NFR-04 festgelegt).
