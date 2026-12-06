# Traceability-Matrix – Lernzeit-Tracker

- **Stand:** 06.12.2026 (Längengrenze und vollständige Modultests, #8; davor Umbau der Modulverwaltung nach ADR-004, #49; erste Fassung vom 01.12.2026)
- **Bezug:** Issue #31 (fortlaufend), REQ-01 / Issue #8, Issue #49
- **Ausgangsstand:** `f3849d6` (`main` nach dem Merge von PR #60, #49) mit den noch nicht committeten Änderungen von #8

## Zweck und Pflege

Die Matrix verbindet Anforderungen und Akzeptanzkriterien mit ihrer Quelle, Abhängigkeiten, Use Cases, Architektur, Detailentwurf, Implementierung, Tests und Release. Sie wird bei jeder betroffenen Änderung fortgeschrieben. Ein bestandener automatisierter Test ist nicht automatisch ein bestandener vollständiger Akzeptanztest.

**Begriffe in der Spalte „Status“:**

- **Logik geprüft:** Ein automatisierter Test prüft das Verhalten in Anwendungslogik und Speicherung. Die sichtbare Meldung oder Anzeige in der Oberfläche ist noch nicht geprüft, weil es die Oberfläche noch nicht gibt.
- **Teilweise geprüft:** Ein automatisierter Test prüft nur einen Teil des Akzeptanzkriteriums. Was fehlt, steht in der Zeile.
- **Offen:** Weder umgesetzt noch getestet.

*Bis 06.12.2026:* Es gab noch keine TC-IDs; die Namen der Testmethoden dienten als Referenz. *Seit 06.12.2026:* Die TC-IDs stehen im [Testkonzept](testing/testkonzept.md) (#18); die acht bestehenden Testmethoden sind dort TC-U-NAM-01 bis 03 und TC-I-MOD-01 bis 05 zugeordnet. *Seit dem Umbau (#49):* Die Spalte „Testfall“ bei REQ-01 nennt die TC-ID und die Testmethode. Alle Testmethoden zu REQ-01 stehen in `tests/test_module.py` (vorher `tests/test_anwendungslogik.py`), der Architekturtest in `tests/test_architektur.py`. Use-Case-IDs werden nur genannt, wenn der Use Case existiert.

## Übersicht

| Anforderung | Priorität | Akzeptanzkriterien | Use Case | Code | Automatisierte Tests | Status |
|---|---|---|---|---|---|---|
| REQ-01 Modul anlegen und umbenennen | Must, Rang 6 | AC-01.1 bis AC-01.12 | kein eigener; Modulauswahl bei Lernaktivitäten in UC-01 (siehe unten) | Logik und Speicherung umgesetzt (#49, #8); Oberfläche offen (#25) | 19 | teilweise; Details im nächsten Abschnitt |
| REQ-02 Aktivität eintragen | Must, Rang 3 | AC-02.1 bis AC-02.9 | UC-01 | offen | keine | offen |
| REQ-03 Lernaktivität einem Modul zuordnen | Must, Rang 5 | AC-03.1 bis AC-03.4 | UC-01 | offen (nur `ModulService.alle_laden` aus REQ-01 vorhanden) | keine eigenen | offen |
| REQ-04 Wochenlernziel festlegen und vergleichen | Must, Rang 1 | AC-04.1 bis AC-04.21 | UC-02 (nur Vergleich) | offen | keine | offen |
| REQ-05 Wochenübersicht anzeigen | Must, Rang 2 | AC-05.1 bis AC-05.6 | UC-02 | offen | keine | offen |
| REQ-06 Daten dauerhaft speichern | Must, Rang 4 | AC-06.1 bis AC-06.5 (AC-06.5 Offline-Nutzung, bis 04.12.2026 NFR-03) | kein Use Case (Systemeigenschaft) | teilweise (nur Tabelle `modul`) | keine eigenen | offen |
| REQ-07 Eintrag löschen | Must, Rang 7 | AC-07.1 bis AC-07.2 | kein eigener (siehe unten) | offen | keine | offen |
| NFR-01 Bedienbarkeit | Must | – | – | – | – | offen |
| NFR-02 Antwortzeit | Should | – | – | – | – | offen |
| NFR-04 Wiederherstellbarkeit | Should | – | – | – | – | offen |
| NFR-05 Modularität | Must | – | – | `src/logik/`, `src/speicherung/`, `src/datenobjekte.py` (#49) | TC-I-ARC-01 (`tests/test_architektur.py`) | 0 Verstöße auf dem heutigen Stand; Konstruktoren im Review geprüft (#49) |

Quellen: [anforderungen.md](requirements/anforderungen.md) (Prioritäten und Akzeptanzkriterien), [qualitaetsanforderungen.md](requirements/qualitaetsanforderungen.md), [use-cases.md](requirements/use-cases.md).

## REQ-01 – Modul anlegen und umbenennen

Priorität: **Must**, Rang 6. Die verbindliche Beschreibung und die vollständigen Akzeptanzkriterien stehen in [anforderungen.md](requirements/anforderungen.md#req-01-modul-anlegen-und-umbenennen). Die Regeln für Länge und Eindeutigkeit der Modulnamen stehen in E14 (vorher Annahme A4). Die Längengrenze von 50 Zeichen prüft seit #8 `modulname_pruefen` (Konstante `MAX_MODULNAME_LAENGE`); die zusätzliche CHECK-Bedingung in der Datenbank folgt mit #23 (TC-I-DB-06). *Bis #8* wurden Namen mit 51 Zeichen noch nicht abgelehnt.

**Use Case:** REQ-01 hat keinen eigenen Use Case. In [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) wird ein vorhandenes Modul nur für Aktivitäten der Kategorie „Lernen“ gebraucht (Schritt 3, E4); Aktivitäten der anderen Kategorien werden ohne Modul eingetragen. Ob ein eigener Use Case nötig ist, wird nach der Rückmeldung des Professors entschieden (Frage F-03, #12).

**Architektur:** [ADR-002](architecture/adr-002-schichtenarchitektur.md) (Schichtenarchitektur), [ADR-003](architecture/adr-003-datenspeicherung.md) (Datenspeicherung), [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) (Verfeinerung der Schichten); Komponenten Anwendungslogik und Speicherung, Oberfläche geplant.

**Entwurf:** [Schnittstellenentwurf](design/schnittstellen.md#zuordnung-der-anforderungen), [Klassendiagramm](design/klassendiagramm.md) (bis 05.12.2026 Moduldiagramm), [Datenmodell, Tabelle `modul`](design/datenmodell.md#modul) mit der [Eindeutigkeitsregel](design/datenmodell.md#eindeutigkeit-der-modulnamen). REQ-01 hat kein eigenes Sequenzdiagramm. Nach ADR-004 implementiert (#49): `ModulService` (`anlegen`, `umbenennen`, `alle_laden`) und `modulname_pruefen` in `src/logik/module.py`, `ModulRepository` (`speichern`, `umbenennen`, `alle_laden`, `_name_verfuegbar_pruefen`) in `src/speicherung/modul_repository.py`, Datenobjekt `Modul` in `src/datenobjekte.py`, Tabelle `modul` über `tabellen_anlegen` in `src/speicherung/datenbank.py`. Geplant: `ModulAnsicht` (#25). Die früheren Namen zeigt die [Umbenennungstabelle](design/schnittstellen.md#umbenennung-gegenüber-dem-stand-vom-03122026).

**Release:** Der vorhandene Teilstand soll mit `v0.3` erscheinen (Tag noch nicht gesetzt). Die vollständige Umsetzung einschließlich Oberfläche ist für `v0.9` geplant.

Abkürzungen in der Spalte „Code“: **M** = `src/logik/module.py`, **R** = `src/speicherung/modul_repository.py` (Klasse `ModulRepository`).

| REQ | AC | Quelle / Regel | Abhängigkeiten | Code (Datei: Klasse/Funktion) | Testfall: Testmethode (Stufe) | Status |
|---|---|---|---|---|---|---|
| REQ-01 | AC-01.1: Modul anlegen; es steht in der Modulliste und kann bei einer Lernaktivität ausgewählt werden | E4, E22 | REQ-03 für die Auswahl; #25 für die Oberfläche | M: `ModulService.anlegen`, `ModulService.alle_laden`; R: `speichern`, `alle_laden`; `Modul` in `src/datenobjekte.py` | TC-I-MOD-05: `TestModulliste.test_module_laden` (Integration) | **Teilweise geprüft:** Anlegen und Laden von drei Modulen in der Reihenfolge des Anlegens (E22). Anzeige in der Modulliste und Auswahl bei einer Lernaktivität offen (#20, #25). |
| REQ-01 | AC-01.2: leeren Namen oder nur Leerzeichen ablehnen | E14 | #25 für die Meldung | M: `modulname_pruefen`, `ModulService.anlegen` | TC-U-NAM-01: `TestModulname.test_leerer_name`, TC-U-NAM-02: `TestModulname.test_nur_leerzeichen` (Unit); TC-I-MOD-11: `TestModulAnlegen.test_leeren_namen_nicht_anlegen` (Integration) | **Logik geprüft:** `ValueError` mit Meldung, kein Modul gespeichert. Sichtbare Meldung offen. |
| REQ-01 | AC-01.3: doppelten Namen unabhängig von Groß- und Kleinschreibung ablehnen | E14 | #25 für die Meldung | M: `ModulService.anlegen`; R: `speichern`, `_name_verfuegbar_pruefen` | TC-I-MOD-01: `TestModulAnlegen.test_doppelter_modulname` (Integration) | **Logik geprüft:** Ablehnung und unveränderte Modulliste. Sichtbare Meldung offen. |
| REQ-01 | AC-01.4: „Mathe“ in „Mathematik 1“ umbenennen; die Einträge mit zusammen 75 Minuten bleiben erhalten | REQ-01 | REQ-02/03 für Lernaktivitäten; REQ-05 für die Summe; #25 | M: `ModulService.umbenennen`; R: `umbenennen`. Für die 75 Minuten geplant: `AktivitaetRepository.im_zeitraum_laden`, `AktivitaetRepository.lernzeit_je_modul` ([Schnittstellenentwurf](design/schnittstellen.md#klasse-aktivitaetrepository-speicherungaktivitaet_repositorypy)) | TC-I-MOD-02: `TestModulUmbenennen.test_modul_umbenennen` (Integration); TC-I-AKT-16 geplant | **Teilweise geprüft:** nur das Umbenennen. Erhalt der Einträge und der 75 Minuten offen, weil Aktivitäten noch nicht umgesetzt sind. |
| REQ-01 | AC-01.5: Umbenennen in einen vorhandenen Namen ablehnen | E14 | #25 für die Meldung | M: `ModulService.umbenennen`; R: `umbenennen`, `_name_verfuegbar_pruefen` | TC-I-MOD-03: `TestModulUmbenennen.test_umbenennen_doppelter_name` (Integration) | **Logik geprüft:** Ablehnung, „BWL“ behält seinen Namen. Sichtbare Meldung offen. |
| REQ-01 | AC-01.6: Name mit genau 50 Zeichen wird angelegt | E14 | #23 für die CHECK-Bedingung | M: `modulname_pruefen` (`MAX_MODULNAME_LAENGE`), `ModulService.anlegen`; R: `speichern`. Die CHECK-Bedingung ist nur im Datenmodell entworfen (#23) und in der [Schemaprüfung](testing/testlaeufe.md#schemaprüfung-des-datenbankentwurfs) geprüft. | TC-U-NAM-04: `TestModulname.test_gueltige_laengen` (Unit); TC-I-MOD-08: `TestModulAnlegen.test_name_mit_50_zeichen_anlegen` (Integration) | **Logik geprüft:** Namen mit 1, 2, 49 und 50 Zeichen werden angenommen und gespeichert, auch mit der Längenprüfung aus #8 ([Lauf 6](testing/testlaeufe.md#lauf-6--längengrenze-und-vollständige-modultests-issue-8)). |
| REQ-01 | AC-01.7: Name mit 51 Zeichen wird abgelehnt | E14 | #25 für die Meldung; #23 für die CHECK-Bedingung | M: `modulname_pruefen` (`MAX_MODULNAME_LAENGE`), `ModulService.anlegen` | TC-U-NAM-05: `TestModulname.test_name_mit_51_zeichen` (Unit); TC-I-MOD-09: `TestModulAnlegen.test_name_mit_51_zeichen_nicht_anlegen` (Integration) | **Logik geprüft:** `ValueError` mit Meldung, kein Modul gespeichert. Sichtbare Meldung offen. |
| REQ-01 | AC-01.8: Umbenennen in einen Namen mit genau 50 Zeichen | E14 | #23 für die CHECK-Bedingung | M: `ModulService.umbenennen`; R: `umbenennen` | TC-I-MOD-08: `TestModulUmbenennen.test_umbenennen_in_50_zeichen` (Integration) | **Logik geprüft:** wie AC-01.6, auch mit der Längenprüfung aus #8. |
| REQ-01 | AC-01.9: Umbenennen in einen Namen mit 51 Zeichen wird abgelehnt | E14 | #25 für die Meldung; #23 für die CHECK-Bedingung | M: `modulname_pruefen`, `ModulService.umbenennen` | TC-I-MOD-09: `TestModulUmbenennen.test_umbenennen_in_51_zeichen` (Integration) | **Logik geprüft:** `ValueError` mit Meldung, „BWL“ behält seinen Namen. Sichtbare Meldung offen. |
| REQ-01 | AC-01.10: „  Statistik  “ wird als „Statistik“ ohne äußere Leerzeichen angelegt | E14, E19 | – | M: `modulname_pruefen`, `ModulService.anlegen` | TC-U-NAM-03: `TestModulname.test_leerzeichen_entfernen`; TC-U-NAM-06: `TestModulname.test_randleerzeichen_zaehlen_nicht` (Unit); TC-I-MOD-10: `TestModulAnlegen.test_name_ohne_randleerzeichen_speichern` (Integration) | **Logik geprüft:** „  Statistik  “ wird als „Statistik“ gespeichert. Anzeige offen. |
| REQ-01 | AC-01.11: Umbenennen in einen leeren Namen oder nur Leerzeichen ablehnen | E14 | #25 für die Meldung | M: `modulname_pruefen`, `ModulService.umbenennen` | TC-I-MOD-04: `TestModulUmbenennen.test_umbenennen_leerer_name` (Integration) | **Logik geprüft:** Ablehnung, „BWL“ behält seinen Namen. Sichtbare Meldung offen. |
| REQ-01 | AC-01.12: „Mathe“ in „MATHE“ umbenennen | E14 | – | R: `umbenennen`, `_name_verfuegbar_pruefen` (eigenes Modul zählt nicht mit) | TC-I-MOD-06: `TestModulUmbenennen.test_eigenen_namen_anders_schreiben` (Integration) | **Logik geprüft.** Anzeige offen. |

### Ergänzender Test zu REQ-01

Dieser Test prüft eine Regel aus dem Schnittstellenentwurf, für die es kein eigenes Akzeptanzkriterium gibt. Er wird nicht als neues Akzeptanzkriterium geführt.

| Regel / Bezug | Code | Testfall: Testmethode | Stufe |
|---|---|---|---|
| REQ-01 / Schnittstellenentwurf: Umbenennen eines nicht vorhandenen Moduls ablehnen (UMB-U4) | R: `umbenennen` | TC-I-MOD-07: `TestModulUmbenennen.test_unbekannte_modul_id` | Integration |

*Bis 06.12.2026* stand hier `test_umbenennen_leerer_name`; diese Regel hat seit dem 04.12.2026 das eigene Akzeptanzkriterium AC-01.11.

**Abdeckung REQ-01 (seit #8):** Alle 12 Akzeptanzkriterien haben mindestens einen automatisierten Test. AC-01.1 (Anzeige und Auswahl bei einer Lernaktivität) und AC-01.4 (Erhalt der 75 Minuten, TC-I-AKT-16) sind nur teilweise geprüft, die übrigen zehn auf Logik- und Speicherebene. Offen sind überall die sichtbaren Meldungen und die Anzeige in der Oberfläche (#25). Kein Akzeptanzkriterium ist bisher durch einen Akzeptanztest nachgewiesen.

*Bis #8:* 10 von 12 Akzeptanzkriterien hatten einen automatisierten Test; AC-01.7 und AC-01.9 waren offen, AC-01.2 und AC-01.10 nur teilweise geprüft.

## REQ-02 bis REQ-07 – Übersicht

Die Zeilen je Akzeptanzkriterium werden mit der jeweiligen Implementierung und ihren Tests ergänzt (Paket 11). Alle Klassen, Methoden und Funktionen in der Spalte „Entwurf“ stammen aus dem [Klassendiagramm](design/klassendiagramm.md) und dem [Schnittstellenentwurf](design/schnittstellen.md#zuordnung-der-anforderungen) nach [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) und sind geplant, sofern nicht anders angegeben. Die Spalte „Code“ nennt den heutigen Stand. Die Release-Spalte nennt Planungen; erreichte Releases sind bisher nur `v0.1` und `v0.2`.

| REQ | Regeln | Use Case | ADR / Komponente | Entwurf | Code | Tests | Release | Status |
|---|---|---|---|---|---|---|---|---|
| [REQ-02](requirements/anforderungen.md#req-02-aktivität-eintragen) | E3, E12, E13 | [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) | ADR-002, ADR-003, ADR-004; alle drei Schichten | `AktivitaetAnsicht` (`_speichern_klicken`, `eintraege_anzeigen`), `Hauptfenster.woche_anzeigen`; `AktivitaetService.eintragen`, `aktivitaeten` (`KATEGORIEN`, `dauer_pruefen`, `datum_pruefen`), `kalenderwoche.wochenbeginn_bestimmen`; `AktivitaetRepository` (`speichern`, `im_zeitraum_laden`); [Datenmodell `aktivitaet`](design/datenmodell.md#aktivitaet); [Ablauf UC-01](design/ablauf-uc-01.md) | offen (#19) | keine (geplant, #19) | geplant `v0.9` | offen |
| [REQ-03](requirements/anforderungen.md#req-03-lernaktivität-einem-modul-zuordnen) | E4 | [UC-01](requirements/use-cases.md#uc-01--aktivität-eintragen) (Schritt 3, andere Fälle) | ADR-002, ADR-003, ADR-004 | `AktivitaetAnsicht.module_aktualisieren`, `ModulService.alle_laden`; `AktivitaetService.eintragen` (Modulpflicht), `ModulRepository.alle_laden` (implementiert, #49), `AktivitaetRepository.speichern`; Fremdschlüssel im [Datenmodell](design/datenmodell.md#fremdschlüssel-nur-mit-pragma-foreign_keys--on); Entscheidung L-1 im [Ablauf UC-01](design/ablauf-uc-01.md) | offen (#20) | keine eigenen (geplant, #20) | geplant `v0.9` | offen |
| [REQ-04](requirements/anforderungen.md#req-04-wochenlernziel-festlegen-und-vergleichen) | E2, E9, E10, E11, E15, E16, E17 | [UC-02](requirements/use-cases.md#uc-02--wochenübersicht-anzeigen) nur für den Vergleich; Festlegen, Ändern und Löschen ohne Use Case (offen, #12) | ADR-002, ADR-003, ADR-004 | `WochenzielAnsicht` (`anzeigen`, `_speichern_klicken`, `_loeschen_klicken`), `WochenuebersichtAnsicht.anzeigen`, `dialoge.loeschen_bestaetigen`, `formatierung.stunden_text_erzeugen`; `WochenzielService` (`festlegen`, `loeschen`), `wochenziele.stunden_pruefen`, `WochenuebersichtService.berechnen`, `wochenauswertung.fehlende_minuten_berechnen`; `WochenzielRepository` (`speichern`, `laden`, `loeschen`); [Datenmodell `wochenziel`](design/datenmodell.md#wochenziel); [Ablauf UC-02](design/ablauf-uc-02.md) | offen (#21) | keine (geplant, #21) | geplant `v0.9` | offen |
| [REQ-05](requirements/anforderungen.md#req-05-wochenübersicht-anzeigen) | E10, E11 | [UC-02](requirements/use-cases.md#uc-02--wochenübersicht-anzeigen) | ADR-002, ADR-003, ADR-004 | `Hauptfenster` (`starten`, `woche_anzeigen`, `_woche_wechseln_klicken`), `WochenuebersichtAnsicht.anzeigen`; `WochenuebersichtService.berechnen`, `kalenderwoche` (`wochenbeginn_bestimmen`, `woche_wechseln`, `kalenderwoche_bestimmen`); `AktivitaetRepository` (`lernzeit_je_modul`, `zeit_je_kategorie`, `im_zeitraum_laden`); [Abfragen im Datenmodell](design/datenmodell.md#abfragen-für-die-wochenübersicht); [Ablauf UC-02](design/ablauf-uc-02.md) | offen (#22) | keine (geplant, #22) | geplant `v0.9` | offen |
| [REQ-06](requirements/anforderungen.md#req-06-daten-dauerhaft-speichern) | – | kein Use Case (Systemeigenschaft) | ADR-003; Speicherung; [Verteilung](architecture/verteilung.md) (Datei `lernzeit.db`) | `main.main`; `datenbank.verbindung_oeffnen`, `datenbank.tabellen_anlegen` (seit #49 implementiert, legt aber bisher nur die Tabelle `modul` ohne CHECK-Bedingungen an; Rest in #23); alle Repositories; [Datenmodell](design/datenmodell.md#tabellendefinition-entwurf) | teilweise: nur Tabelle `modul` | keine eigenen; Speichertest mit Datei geplant (#23) | geplant `v0.9` | offen |
| [REQ-07](requirements/anforderungen.md#req-07-eintrag-löschen) | E6; Löschen nur nach Bestätigung | kein eigener Use Case (offen, #12) | ADR-002, ADR-003, ADR-004 | `AktivitaetAnsicht._loeschen_klicken`, `dialoge.loeschen_bestaetigen`; `AktivitaetService.loeschen`; `AktivitaetRepository.loeschen` | offen (#24) | keine (geplant, #24) | geplant `v0.9` | offen |

## Qualitätsanforderungen – Übersicht

Die Anforderungen und ihre Prüfmethoden stehen in [qualitaetsanforderungen.md](requirements/qualitaetsanforderungen.md). Priorität und Begründung stehen dort (ergänzt am 04.12.2026, #13). Die Offline-Nutzung, bis 04.12.2026 NFR-03, ist jetzt die funktionale Anforderung REQ-06.3 mit AC-06.5. Die Zuordnung zu den Architekturentscheidungen steht in der [Architekturübersicht](architecture/uebersicht.md#architekturentscheidungen-und-qualitätsanforderungen-ergänzt-am-03122026).

| NFR | Unterstützt durch | Geplante Prüfung | Ergebnis | Status |
|---|---|---|---|---|
| NFR-01 Bedienbarkeit | ADR-001 (indirekt), ADR-002 (indirekt) | Test mit drei Personen (#29) | noch nicht durchgeführt | offen |
| NFR-02 Antwortzeit | ADR-003 (direkt), ADR-002 (indirekt) | Messung mit 1.000 Einträgen (#29) | noch nicht durchgeführt | offen |
| NFR-04 Wiederherstellbarkeit | ADR-003 (direkt) | 5 Versuche: Prozess nach dem Speichern beenden, neu starten (#29) | noch nicht durchgeführt | offen |
| NFR-05 Modularität | ADR-002 (direkt), ADR-004 (direkt) | automatisierte Prüfung der Importe in `src/` (TC-I-ARC-01) | 0 Verstöße in [Lauf 5](testing/testlaeufe.md#lauf-5--modulverwaltung-nach-adr-004-issue-49) und [Lauf 6](testing/testlaeufe.md#lauf-6--längengrenze-und-vollständige-modultests-issue-8) (06.12.2026, jeweils vor dem Commit) | auf dem heutigen Stand erfüllt; bei jedem weiteren Paket erneut zu prüfen |

## Testnachweis und offene Zuordnungen

- *Seit #8 (06.12.2026):* Alle 21 Testmethoden (19 zu REQ-01, 2 zum Architekturtest) bestehen in [Lauf 6](testing/testlaeufe.md#lauf-6--längengrenze-und-vollständige-modultests-issue-8) (Python 3.9.1, Arbeitsstand vor dem Commit auf `f3849d6`); Ruff meldet keine Befunde ([Ruff-Lauf 5](testing/testlaeufe.md#ruff-lauf-5--längengrenze-issue-8)). Ein Kontrolllauf nach dem Commit steht aus.
- *Seit 06.12.2026 (#49):* Nach dem Umbau bestehen alle 16 Testmethoden (14 zu REQ-01, 2 zum Architekturtest) in [Lauf 5](testing/testlaeufe.md#lauf-5--modulverwaltung-nach-adr-004-issue-49) (Python 3.9.1, Arbeitsstand vor dem Commit auf `ff19ef4`); Ruff meldet keine Befunde ([Ruff-Lauf 4](testing/testlaeufe.md#ruff-lauf-4--modulverwaltung-nach-adr-004-issue-49)). Ein Kontrolllauf nach dem Commit steht aus.
- Vor dem Umbau bestanden die acht Testmethoden zuletzt in [Lauf 4](testing/testlaeufe.md#lauf-4--kontrolllauf-auf-dem-stand-von-main-nach-pr-46) vom 03.12.2026 auf Commit `c3de902` (8/8, Python 3.9). Ruff meldete auf demselben Stand keine Befunde ([Ruff-Lauf 3](testing/testlaeufe.md#ruff-lauf-3--kontrolllauf-auf-dem-stand-von-main-nach-pr-46)). Frühere Läufe: [Lauf 1](testing/testlaeufe.md#lauf-1--projektstruktur-nach-dem-merge) (01.12.2026, `14b8baa`), [Lauf 2](testing/testlaeufe.md#lauf-2--kontrolllauf-vor-paket-3) (03.12.2026, `d4bc219`) und [Lauf 3](testing/testlaeufe.md#lauf-3--lokaler-testlauf-nach-der-überarbeitung-des-codes) (03.12.2026, vor dem Commit von PR #46).
- Die Tabellendefinition aus dem Datenmodell wurde am 03.12.2026 auf Commit `f81e6da` mit Python 3.9.1 und SQLite 3.33.0 geprüft: 75 von 75 Prüffällen wie erwartet ([Schemaprüfung 1](testing/testlaeufe.md#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc), Skript [`schema_pruefung.py`](testing/schema_pruefung.py)). Diese Prüffälle betreffen den **Entwurf** der Tabellen für REQ-01 bis REQ-06 und sind keine automatisierten Anwendungstests; sie werden in dieser Matrix nicht als Test eines Akzeptanzkriteriums gezählt. Für AC-04.11 wurde beim Löschen eines Wochenziels nur die Anzahl der Aktivitäten verglichen; das Akzeptanzkriterium ist damit nicht getestet.
- Die TC-IDs sind seit 06.12.2026 im [Testkonzept](testing/testkonzept.md) vergeben (#18); alle dort genannten Testfälle außer den acht bestehenden sind geplant, nicht ausgeführt. *Seit #49 und #8* sind zusätzlich die übrigen Testfälle der Modulverwaltung (TC-U-NAM, TC-I-MOD) und TC-I-ARC-01 ausgeführt ([Testkonzept, Abschnitt 12](testing/testkonzept.md#12-umfang-und-stand)).
- Der Detailentwurf ist mit dieser Matrix abgeglichen (#15, #16). Die Rückmeldung des Professors vom 04.12.2026 steht noch aus.
- Die Use-Case-Zuordnung für REQ-01, REQ-04 (Festlegen, Ändern, Löschen) und REQ-07 ist offen (#12).
- Die Zuordnung der Anforderungen zu einzelnen Interviewaussagen wird bei #10 ergänzt, soweit sie belegbar ist.
- REQ-01 / #8: Logik und Speicherung sind umgesetzt und getestet. Offen sind die Oberfläche (#25), der Erhalt der Lernzeit beim Umbenennen (TC-I-AKT-16, #19/#20) und die CHECK-Bedingung in der Datenbank (TC-I-DB-06, #23). Issue #31 bleibt bis zur vollständigen und geprüften Rückverfolgbarkeit offen.

## Änderungen

- **01.12.2026:** Erste Fassung mit AC-01.1 bis AC-01.5 von REQ-01 (Ausgangsstand `fa3aefd`).
- **03.12.2026 (Konsistenzrunde vor `v0.3`):** A4 durch E14 ersetzt; AC-01.6 bis AC-01.10 ergänzt; `test_leerzeichen_entfernen` AC-01.10 zugeordnet; teilweise geprüfte Akzeptanzkriterien gekennzeichnet; Verweise auf Schnittstellenentwurf, Moduldiagramm und Datenmodell ergänzt; Übersichtszeilen für REQ-02 bis REQ-07 und NFR-01 bis NFR-03 ergänzt; Testnachweis auf Lauf 4 und Ruff-Lauf 3 (`c3de902`) aktualisiert.
- **03.12.2026 (abends):** Ergebnis der Schemaprüfung des Datenbankentwurfs ergänzt und von den automatisierten Tests abgegrenzt.
- **04.12.2026:** NFR-03 als REQ-06.3 mit AC-06.5 in die funktionalen Anforderungen verschoben; NFR-04 und NFR-05 ergänzt; Prioritäten der NFR eingetragen.
- **05.12.2026 (#16):** Spalte „Entwurf“ für REQ-01 bis REQ-07 auf die Klassen, Methoden und Funktionsmodule nach ADR-004 umgestellt; ADR-004 in die Architekturangaben aufgenommen; Verweis von AC-01.4 auf den neuen Abschnitt des Schnittstellenentwurfs korrigiert; ADR-004 als direkter Beitrag zu NFR-05 ergänzt, wie in der Zuordnung ADR → NFR der Architekturübersicht. Die Spalten „Code“ und „Tests“ sind unverändert, weil der Code noch die alten Namen hat (Umbau in #49).
- **06.12.2026 (#18):** Verweis auf die TC-IDs im Testkonzept ergänzt; die Spalten selbst sind unverändert.
- **06.12.2026 (#49):** Nach dem Umbau der Modulverwaltung Spalten „Code“ und „Testfall“ von REQ-01 auf Klassen, Methoden und TC-IDs umgestellt; AC-01.11 und AC-01.12 ergänzt; AC-01.6 und AC-01.8 auf Logikebene geprüft; ergänzender Test jetzt TC-I-MOD-07; teilweise Abdeckung von TC-U-NAM-03 und TC-I-MOD-05 gekennzeichnet; Übersichtszeilen REQ-01, REQ-03, REQ-06 und NFR-05 sowie der Testnachweis (Lauf 5, Ruff-Lauf 4) aktualisiert.
- **06.12.2026 (#8):** AC-01.7 und AC-01.9 mit TC-U-NAM-05 und TC-I-MOD-09 als auf Logikebene geprüft eingetragen; AC-01.2 und AC-01.10 um TC-I-MOD-11 und TC-I-MOD-10 ergänzt; vollständige Fassung von TC-U-NAM-03 und TC-I-MOD-05 eingetragen; Abhängigkeit „#8“ bei AC-01.6 bis AC-01.9 durch #23 (CHECK) und #25 (Meldung) ersetzt; Übersichtszeile REQ-01, NFR-05, Abdeckung und Testnachweis (Lauf 6, Ruff-Lauf 5) aktualisiert.
