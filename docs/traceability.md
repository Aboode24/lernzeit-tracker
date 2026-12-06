# Traceability-Matrix – Lernzeit-Tracker

- **Stand:** 03.12.2026 (Konsistenzrunde vor `v0.3`; erste Fassung vom 01.12.2026)
- **Bezug:** Issue #31 (fortlaufend), REQ-01 / Issue #8
- **Ausgangsstand:** `c3de902` (`main` nach dem Merge von PR #46)

## Zweck und Pflege

Die Matrix verbindet Anforderungen und Akzeptanzkriterien mit ihrer Quelle, Abhängigkeiten, Use Cases, Architektur, Detailentwurf, Implementierung, Tests und Release. Sie wird bei jeder betroffenen Änderung fortgeschrieben. Ein bestandener automatisierter Test ist nicht automatisch ein bestandener vollständiger Akzeptanztest.

**Begriffe in der Spalte „Status“:**

- **Logik geprüft:** Ein automatisierter Test prüft das Verhalten in Anwendungslogik und Speicherung. Die sichtbare Meldung oder Anzeige in der Oberfläche ist noch nicht geprüft, weil es die Oberfläche noch nicht gibt.
- **Teilweise geprüft:** Ein automatisierter Test prüft nur einen Teil des Akzeptanzkriteriums. Was fehlt, steht in der Zeile.
- **Offen:** Weder umgesetzt noch getestet.

*Bis 06.12.2026:* Es gab noch keine TC-IDs; die Namen der Testmethoden dienten als Referenz. *Seit 06.12.2026:* Die TC-IDs stehen im [Testkonzept](testing/testkonzept.md) (#18); die acht bestehenden Testmethoden sind dort TC-U-NAM-01 bis 03 und TC-I-MOD-01 bis 05 zugeordnet. Die Spalte „Tests“ wird mit dem Umbau (#49) und in #31 auf die TC-IDs umgestellt. Alle genannten Testmethoden stehen in `tests/test_anwendungslogik.py`. Use-Case-IDs werden nur genannt, wenn der Use Case existiert.

## Übersicht

| Anforderung | Priorität | Akzeptanzkriterien | Use Case | Code | Automatisierte Tests | Status |
|---|---|---|---|---|---|---|
| REQ-01 Modul anlegen und umbenennen | Must, Rang 6 | AC-01.1 bis AC-01.10 | kein eigener; Modulauswahl bei Lernaktivitäten in UC-01 (siehe unten) | teilweise | 8 | teilweise; Details im nächsten Abschnitt |
| REQ-02 Aktivität eintragen | Must, Rang 3 | AC-02.1 bis AC-02.9 | UC-01 | offen | keine | offen |
| REQ-03 Lernaktivität einem Modul zuordnen | Must, Rang 5 | AC-03.1 bis AC-03.4 | UC-01 | offen (nur `module_laden` aus REQ-01 vorhanden) | keine eigenen | offen |
| REQ-04 Wochenlernziel festlegen und vergleichen | Must, Rang 1 | AC-04.1 bis AC-04.21 | UC-02 (nur Vergleich) | offen | keine | offen |
| REQ-05 Wochenübersicht anzeigen | Must, Rang 2 | AC-05.1 bis AC-05.6 | UC-02 | offen | keine | offen |
| REQ-06 Daten dauerhaft speichern | Must, Rang 4 | AC-06.1 bis AC-06.5 (AC-06.5 Offline-Nutzung, bis 04.12.2026 NFR-03) | kein Use Case (Systemeigenschaft) | teilweise (nur Tabelle `modul`) | keine eigenen | offen |
| REQ-07 Eintrag löschen | Must, Rang 7 | AC-07.1 bis AC-07.2 | kein eigener (siehe unten) | offen | keine | offen |
| NFR-01 Bedienbarkeit | Must | – | – | – | – | offen |
| NFR-02 Antwortzeit | Should | – | – | – | – | offen |
| NFR-04 Wiederherstellbarkeit | Should | – | – | – | – | offen |
| NFR-05 Modularität | Must | – | – | – | automatisierte Importprüfung (geplant) | offen |

Quellen: [anforderungen.md](requirements/anforderungen.md) (Prioritäten und Akzeptanzkriterien), [qualitaetsanforderungen.md](requirements/qualitaetsanforderungen.md), [use-cases.md](requirements/use-cases.md).

## REQ-01 – Modul anlegen und umbenennen

Priorität: **Must**, Rang 6. Die verbindliche Beschreibung und die vollständigen Akzeptanzkriterien stehen in [anforderungen.md](requirements/anforderungen.md#req-01-modul-anlegen-und-umbenennen). Die Regeln für Länge und Eindeutigkeit der Modulnamen stehen in E14 (vorher Annahme A4). Die Längengrenze von 50 Zeichen ist noch nicht umgesetzt (#8).

**Use Case:** REQ-01 hat keinen eigenen Use Case. In [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) wird ein vorhandenes Modul nur für Aktivitäten der Kategorie „Lernen“ gebraucht (Schritt 3, E4); Aktivitäten der anderen Kategorien werden ohne Modul eingetragen. Ob ein eigener Use Case nötig ist, wird nach der Rückmeldung des Professors entschieden (Frage F-03, #12).

**Architektur:** [ADR-002](architecture/adr-002-schichtenarchitektur.md) (Schichtenarchitektur), [ADR-003](architecture/adr-003-datenspeicherung.md) (Datenspeicherung), [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) (Verfeinerung der Schichten); Komponenten Anwendungslogik und Speicherung, Oberfläche geplant.

**Entwurf:** [Schnittstellenentwurf](design/schnittstellen.md#zuordnung-der-anforderungen), [Klassendiagramm](design/klassendiagramm.md) (bis 05.12.2026 Moduldiagramm), [Datenmodell, Tabelle `modul`](design/datenmodell.md#modul) mit der [Eindeutigkeitsregel](design/datenmodell.md#eindeutigkeit-der-modulnamen). REQ-01 hat kein eigenes Sequenzdiagramm. Geplant nach ADR-004: `ModulAnsicht`, `ModulService` (`anlegen`, `umbenennen`, `alle_laden`), `module.modulname_pruefen` und `ModulRepository` (`speichern`, `umbenennen`, `alle_laden`, `_name_verfuegbar_pruefen`). Die Spalte „Code“ nennt die heutigen Namen; welche Funktion welchem neuen Namen entspricht, zeigt die [Umbenennungstabelle](design/schnittstellen.md#umbenennung-gegenüber-dem-stand-vom-03122026) (Umbau in #49).

**Release:** Der vorhandene Teilstand soll mit `v0.3` erscheinen (Tag noch nicht gesetzt). Die vollständige Umsetzung einschließlich Oberfläche ist für `v0.9` geplant.

| REQ | AC | Quelle / Regel | Abhängigkeiten | Code (Datei: Funktion) | Testmethode (Stufe) | Status |
|---|---|---|---|---|---|---|
| REQ-01 | AC-01.1: Modul anlegen; es steht in der Modulliste und kann bei einer Lernaktivität ausgewählt werden | E4 | REQ-03 für die Auswahl; #25 für die Oberfläche | `src/anwendungslogik.py`: `modul_anlegen`, `module_laden`; `src/speicherung.py`: `modul_speichern`, `module_laden` | `TestModulliste.test_module_laden` (Integration) | **Teilweise geprüft:** Anlegen und Laden. Anzeige in der Modulliste und Auswahl bei einer Lernaktivität offen. |
| REQ-01 | AC-01.2: leeren Namen oder nur Leerzeichen ablehnen | E14 | #25 für die Meldung | `src/anwendungslogik.py`: `modulname_pruefen`, `modul_anlegen` | `TestModulname.test_leerer_name`, `TestModulname.test_nur_leerzeichen` (Unit) | **Teilweise geprüft:** Die Namensprüfung löst `ValueError` aus. Nicht geprüft: dass beim Anlegen kein Modul gespeichert wird, und die sichtbare Meldung. |
| REQ-01 | AC-01.3: doppelten Namen unabhängig von Groß- und Kleinschreibung ablehnen | E14 | #25 für die Meldung | `src/anwendungslogik.py`: `modul_anlegen`; `src/speicherung.py`: `modul_speichern`, `_modulname_verfuegbar_pruefen` | `TestModulAnlegen.test_doppelter_modulname` (Integration) | **Logik geprüft:** Ablehnung und unveränderte Modulliste. Sichtbare Meldung offen. |
| REQ-01 | AC-01.4: „Mathe“ in „Mathematik 1“ umbenennen; die Einträge mit zusammen 75 Minuten bleiben erhalten | REQ-01 | REQ-02/03 für Lernaktivitäten; REQ-05 für die Summe; #25 | `src/anwendungslogik.py`: `modul_umbenennen`; `src/speicherung.py`: `modulname_aendern`. Für die 75 Minuten geplant: `AktivitaetRepository.im_zeitraum_laden`, `AktivitaetRepository.lernzeit_je_modul` ([Schnittstellenentwurf](design/schnittstellen.md#klasse-aktivitaetrepository-speicherungaktivitaet_repositorypy)) | `TestModulUmbenennen.test_modul_umbenennen` (Integration) | **Teilweise geprüft:** nur das Umbenennen. Erhalt der Einträge und der 75 Minuten offen, weil Aktivitäten noch nicht umgesetzt sind. |
| REQ-01 | AC-01.5: Umbenennen in einen vorhandenen Namen ablehnen | E14 | #25 für die Meldung | `src/anwendungslogik.py`: `modul_umbenennen`; `src/speicherung.py`: `modulname_aendern`, `_modulname_verfuegbar_pruefen` | `TestModulUmbenennen.test_umbenennen_doppelter_name` (Integration) | **Logik geprüft:** Ablehnung, „BWL“ behält seinen Namen. Sichtbare Meldung offen. |
| REQ-01 | AC-01.6: Name mit genau 50 Zeichen wird angelegt | E14 | #8 | Die verbindliche Längenprüfung nach E14 ist noch nicht implementiert (`modulname_pruefen` prüft die Länge nicht; die CHECK-Bedingung ist nur im Datenmodell entworfen und dort in der [Schemaprüfung](testing/testlaeufe.md#schemaprüfung-des-datenbankentwurfs) geprüft: 50 Zeichen angenommen, 51 abgelehnt). Ob der vorhandene Code einen Namen mit 50 Zeichen annimmt, ist nicht geprüft. | keine; Grenzwert nicht getestet | **Offen** |
| REQ-01 | AC-01.7: Name mit 51 Zeichen wird abgelehnt | E14 | #8 | nicht umgesetzt: Der vorhandene Code enthält keine Längenprüfung nach E14; die Ablehnung ist weder implementiert noch getestet. | keine; Grenzwert nicht getestet | **Offen** |
| REQ-01 | AC-01.8: Umbenennen in einen Namen mit genau 50 Zeichen | E14 | #8 | Die verbindliche Längenprüfung nach E14 ist noch nicht implementiert. Ob der vorhandene Code das Umbenennen in einen Namen mit 50 Zeichen annimmt, ist nicht geprüft. | keine; Grenzwert nicht getestet | **Offen** |
| REQ-01 | AC-01.9: Umbenennen in einen Namen mit 51 Zeichen wird abgelehnt | E14 | #8 | nicht umgesetzt: Der vorhandene Code enthält keine Längenprüfung nach E14; die Ablehnung ist weder implementiert noch getestet. | keine; Grenzwert nicht getestet | **Offen** |
| REQ-01 | AC-01.10: „  Statistik  “ wird als „Statistik“ ohne äußere Leerzeichen angelegt | E14 | – | `src/anwendungslogik.py`: `modulname_pruefen`, `modul_anlegen` | `TestModulname.test_leerzeichen_entfernen` (Unit) | **Teilweise geprüft:** Der Test prüft nur, dass `modulname_pruefen` den Namen bereinigt (mit „Mathematik“ statt „Statistik“). Dass das Modul bereinigt gespeichert wird, ist nicht geprüft. |

### Ergänzender Test zu REQ-01

Dieser Test prüft eine Regel aus E14, für die es kein eigenes Akzeptanzkriterium gibt. Er wird nicht als neues Akzeptanzkriterium geführt.

| Regel / Bezug | Code | Testmethode | Stufe |
|---|---|---|---|
| REQ-01 / E14: leeren Namen auch beim Umbenennen ablehnen (wie AC-01.2 beim Anlegen) | `src/anwendungslogik.py`: `modul_umbenennen`, `modulname_pruefen` | `TestModulUmbenennen.test_umbenennen_leerer_name` | Integration |

**Abdeckung REQ-01:** 6 von 10 Akzeptanzkriterien haben mindestens einen automatisierten Test (AC-01.1 bis AC-01.5 und AC-01.10). Davon sind AC-01.1, AC-01.2, AC-01.4 und AC-01.10 nur teilweise geprüft, AC-01.3 und AC-01.5 auf Logik- und Speicherebene. AC-01.6 bis AC-01.9 sind offen. Kein Akzeptanzkriterium ist bisher durch einen Akzeptanztest nachgewiesen.

## REQ-02 bis REQ-07 – Übersicht

Die Zeilen je Akzeptanzkriterium werden mit der jeweiligen Implementierung und ihren Tests ergänzt (Paket 11). Alle Klassen, Methoden und Funktionen in der Spalte „Entwurf“ stammen aus dem [Klassendiagramm](design/klassendiagramm.md) und dem [Schnittstellenentwurf](design/schnittstellen.md#zuordnung-der-anforderungen) nach [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) und sind geplant, sofern nicht anders angegeben. Die Spalte „Code“ nennt den heutigen Stand. Die Release-Spalte nennt Planungen; erreichte Releases sind bisher nur `v0.1` und `v0.2`.

| REQ | Regeln | Use Case | ADR / Komponente | Entwurf | Code | Tests | Release | Status |
|---|---|---|---|---|---|---|---|---|
| [REQ-02](requirements/anforderungen.md#req-02-aktivität-eintragen) | E3, E12, E13 | [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) | ADR-002, ADR-003, ADR-004; alle drei Schichten | `AktivitaetAnsicht` (`_speichern_klicken`, `eintraege_anzeigen`), `Hauptfenster.woche_anzeigen`; `AktivitaetService.eintragen`, `aktivitaeten` (`KATEGORIEN`, `dauer_pruefen`, `datum_pruefen`), `kalenderwoche.wochenbeginn_bestimmen`; `AktivitaetRepository` (`speichern`, `im_zeitraum_laden`); [Datenmodell `aktivitaet`](design/datenmodell.md#aktivitaet); [Ablauf UC-01](design/ablauf-uc-01.md) | offen (#19) | keine (geplant, #19) | geplant `v0.9` | offen |
| [REQ-03](requirements/anforderungen.md#req-03-lernaktivität-einem-modul-zuordnen) | E4 | [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) (Schritt 3, andere Fälle) | ADR-002, ADR-003, ADR-004 | `AktivitaetAnsicht.module_aktualisieren`, `ModulService.alle_laden`; `AktivitaetService.eintragen` (Modulpflicht), `ModulRepository.alle_laden` (heute implementiert als `module_laden`), `AktivitaetRepository.speichern`; Fremdschlüssel im [Datenmodell](design/datenmodell.md#fremdschlüssel-nur-mit-pragma-foreign_keys--on); Entscheidung L-1 im [Ablauf UC-01](design/ablauf-uc-01.md) | offen (#20) | keine eigenen (geplant, #20) | geplant `v0.9` | offen |
| [REQ-04](requirements/anforderungen.md#req-04-wochenlernziel-festlegen-und-vergleichen) | E2, E9, E10, E11, E15, E16, E17 | [UC-02](requirements/use-cases.md#uc-02--wochenübersicht-anzeigen) nur für den Vergleich; Festlegen, Ändern und Löschen ohne Use Case (offen, #12) | ADR-002, ADR-003, ADR-004 | `WochenzielAnsicht` (`anzeigen`, `_speichern_klicken`, `_loeschen_klicken`), `WochenuebersichtAnsicht.anzeigen`, `dialoge.loeschen_bestaetigen`, `formatierung.stunden_text_erzeugen`; `WochenzielService` (`festlegen`, `loeschen`), `wochenziele.stunden_pruefen`, `WochenuebersichtService.berechnen`, `wochenauswertung.fehlende_minuten_berechnen`; `WochenzielRepository` (`speichern`, `laden`, `loeschen`); [Datenmodell `wochenziel`](design/datenmodell.md#wochenziel); [Ablauf UC-02](design/ablauf-uc-02.md) | offen (#21) | keine (geplant, #21) | geplant `v0.9` | offen |
| [REQ-05](requirements/anforderungen.md#req-05-wochenübersicht-anzeigen) | E10, E11 | [UC-02](requirements/use-cases.md#uc-02--wochenübersicht-anzeigen) | ADR-002, ADR-003, ADR-004 | `Hauptfenster` (`starten`, `woche_anzeigen`, `_woche_wechseln_klicken`), `WochenuebersichtAnsicht.anzeigen`; `WochenuebersichtService.berechnen`, `kalenderwoche` (`wochenbeginn_bestimmen`, `woche_wechseln`, `kalenderwoche_bestimmen`); `AktivitaetRepository` (`lernzeit_je_modul`, `zeit_je_kategorie`, `im_zeitraum_laden`); [Abfragen im Datenmodell](design/datenmodell.md#abfragen-für-die-wochenübersicht); [Ablauf UC-02](design/ablauf-uc-02.md) | offen (#22) | keine (geplant, #22) | geplant `v0.9` | offen |
| [REQ-06](requirements/anforderungen.md#req-06-daten-dauerhaft-speichern) | – | kein Use Case (Systemeigenschaft) | ADR-003; Speicherung; [Verteilung](architecture/verteilung.md) (Datei `lernzeit.db`) | `main.main`; `datenbank.verbindung_oeffnen`, `datenbank.tabellen_anlegen` (heute nur `modultabelle_anlegen` implementiert); alle Repositories; [Datenmodell](design/datenmodell.md#tabellendefinition-entwurf) | teilweise: nur Tabelle `modul` | keine eigenen; Speichertest mit Datei geplant (#23) | geplant `v0.9` | offen |
| [REQ-07](requirements/anforderungen.md#req-07-eintrag-löschen) | E6; Löschen nur nach Bestätigung | kein eigener Use Case (offen, #12) | ADR-002, ADR-003, ADR-004 | `AktivitaetAnsicht._loeschen_klicken`, `dialoge.loeschen_bestaetigen`; `AktivitaetService.loeschen`; `AktivitaetRepository.loeschen` | offen (#24) | keine (geplant, #24) | geplant `v0.9` | offen |

## Qualitätsanforderungen – Übersicht

Die Anforderungen und ihre Prüfmethoden stehen in [qualitaetsanforderungen.md](requirements/qualitaetsanforderungen.md). Priorität und Begründung stehen dort (ergänzt am 04.12.2026, #13). Die Offline-Nutzung, bis 04.12.2026 NFR-03, ist jetzt die funktionale Anforderung REQ-06.3 mit AC-06.5. Die Zuordnung zu den Architekturentscheidungen steht in der [Architekturübersicht](architecture/uebersicht.md#architekturentscheidungen-und-qualitätsanforderungen-ergänzt-am-03122026).

| NFR | Unterstützt durch | Geplante Prüfung | Ergebnis | Status |
|---|---|---|---|---|
| NFR-01 Bedienbarkeit | ADR-001 (indirekt), ADR-002 (indirekt) | Test mit drei Personen (#29) | noch nicht durchgeführt | offen |
| NFR-02 Antwortzeit | ADR-003 (direkt), ADR-002 (indirekt) | Messung mit 1.000 Einträgen (#29) | noch nicht durchgeführt | offen |
| NFR-04 Wiederherstellbarkeit | ADR-003 (direkt) | 5 Versuche: Prozess nach dem Speichern beenden, neu starten (#29) | noch nicht durchgeführt | offen |
| NFR-05 Modularität | ADR-002 (direkt), ADR-004 (direkt) | automatisierte Prüfung der Importe in `src/` | noch nicht durchgeführt | offen |

## Testnachweis und offene Zuordnungen

- Die acht Testmethoden bestanden zuletzt in [Lauf 4](testing/testlaeufe.md#lauf-4--kontrolllauf-auf-dem-stand-von-main-nach-pr-46) vom 03.12.2026 auf Commit `c3de902` (8/8, Python 3.9). Ruff meldete auf demselben Stand keine Befunde ([Ruff-Lauf 3](testing/testlaeufe.md#ruff-lauf-3--kontrolllauf-auf-dem-stand-von-main-nach-pr-46)). Frühere Läufe: [Lauf 1](testing/testlaeufe.md#lauf-1--projektstruktur-nach-dem-merge) (01.12.2026, `14b8baa`), [Lauf 2](testing/testlaeufe.md#lauf-2--kontrolllauf-vor-paket-3) (03.12.2026, `d4bc219`) und [Lauf 3](testing/testlaeufe.md#lauf-3--lokaler-testlauf-nach-der-überarbeitung-des-codes) (03.12.2026, vor dem Commit von PR #46).
- Die Tabellendefinition aus dem Datenmodell wurde am 03.12.2026 auf Commit `f81e6da` mit Python 3.9.1 und SQLite 3.33.0 geprüft: 75 von 75 Prüffällen wie erwartet ([Schemaprüfung 1](testing/testlaeufe.md#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc), Skript [`schema_pruefung.py`](testing/schema_pruefung.py)). Diese Prüffälle betreffen den **Entwurf** der Tabellen für REQ-01 bis REQ-06 und sind keine automatisierten Anwendungstests; sie werden in dieser Matrix nicht als Test eines Akzeptanzkriteriums gezählt. Für AC-04.11 wurde beim Löschen eines Wochenziels nur die Anzahl der Aktivitäten verglichen; das Akzeptanzkriterium ist damit nicht getestet.
- Die TC-IDs sind seit 06.12.2026 im [Testkonzept](testing/testkonzept.md) vergeben (#18); alle dort genannten Testfälle außer den acht bestehenden sind geplant, nicht ausgeführt.
- Der Detailentwurf ist mit dieser Matrix abgeglichen (#15, #16). Die Rückmeldung des Professors vom 04.12.2026 steht noch aus.
- Die Use-Case-Zuordnung für REQ-01, REQ-04 (Festlegen, Ändern, Löschen) und REQ-07 ist offen (#12).
- Die Zuordnung der Anforderungen zu einzelnen Interviewaussagen wird bei #10 ergänzt, soweit sie belegbar ist.
- REQ-01 / #8 ist noch offen. Issue #31 bleibt bis zur vollständigen und geprüften Rückverfolgbarkeit offen.

## Änderungen

- **01.12.2026:** Erste Fassung mit AC-01.1 bis AC-01.5 von REQ-01 (Ausgangsstand `fa3aefd`).
- **03.12.2026 (Konsistenzrunde vor `v0.3`):** A4 durch E14 ersetzt; AC-01.6 bis AC-01.10 ergänzt; `test_leerzeichen_entfernen` AC-01.10 zugeordnet; teilweise geprüfte Akzeptanzkriterien gekennzeichnet; Verweise auf Schnittstellenentwurf, Moduldiagramm und Datenmodell ergänzt; Übersichtszeilen für REQ-02 bis REQ-07 und NFR-01 bis NFR-03 ergänzt; Testnachweis auf Lauf 4 und Ruff-Lauf 3 (`c3de902`) aktualisiert.
- **03.12.2026 (abends):** Ergebnis der Schemaprüfung des Datenbankentwurfs ergänzt und von den automatisierten Tests abgegrenzt.
- **04.12.2026:** NFR-03 als REQ-06.3 mit AC-06.5 in die funktionalen Anforderungen verschoben; NFR-04 und NFR-05 ergänzt; Prioritäten der NFR eingetragen.
- **05.12.2026 (#16):** Spalte „Entwurf“ für REQ-01 bis REQ-07 auf die Klassen, Methoden und Funktionsmodule nach ADR-004 umgestellt; ADR-004 in die Architekturangaben aufgenommen; Verweis von AC-01.4 auf den neuen Abschnitt des Schnittstellenentwurfs korrigiert; ADR-004 als direkter Beitrag zu NFR-05 ergänzt, wie in der Zuordnung ADR → NFR der Architekturübersicht. Die Spalten „Code“ und „Tests“ sind unverändert, weil der Code noch die alten Namen hat (Umbau in #49).
- **06.12.2026 (#18):** Verweis auf die TC-IDs im Testkonzept ergänzt; die Spalten selbst sind unverändert.
