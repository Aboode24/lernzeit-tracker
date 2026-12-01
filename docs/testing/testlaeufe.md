# Testläufe – Lernzeit-Tracker

Dieses Dokument protokolliert tatsächlich ausgeführte automatisierte Tests mit dem jeweiligen Git-Stand und der Konsolenausgabe.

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
