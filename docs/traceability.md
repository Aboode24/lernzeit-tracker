# Traceability-Matrix – Lernzeit-Tracker

**Stand:** 01.12.2026  
**Bezug:** Issue #31 (fortlaufend), REQ-01 / Issue #8  
**Ausgangsstand:** `fa3aefd` (`main` beim Anlegen des Branches `traceability`)

## Zweck und Pflege

Die Matrix verbindet Anforderungen und Akzeptanzkriterien mit ihrer Quelle, Abhängigkeiten, Use Cases, Architektur, Detailentwurf, Implementierung, Tests und Release. Sie wird bei jeder betroffenen Änderung fortgeschrieben. Ein bestandener automatisierter Test ist nicht automatisch ein bestandener vollständiger Akzeptanztest.

## REQ-01 – Modul anlegen und umbenennen

Priorität: **Must**. Die verbindliche Beschreibung und die vollständigen Akzeptanzkriterien stehen in [anforderungen.md](requirements/anforderungen.md#req-01-modul-anlegen-und-umbenennen). Die Annahme A4 ist noch offen; die darin vorgeschlagene maximale Namenslänge ist noch nicht umgesetzt bzw. nachgewiesen.

**Architekturbezug:** ADR-002 (Schichtenarchitektur), ADR-003 (Datenspeicherung), Anwendungslogik und Speicherung; Oberfläche noch offen. Siehe [ADR-002](architecture/adr-002-schichtenarchitektur.md) und [ADR-003](architecture/adr-003-datenspeicherung.md). Die konkrete Schnittstellen- und Use-Case-Zuordnung wird mit #14–#16 bzw. #12 vervollständigt.

| REQ | AC | Quelle | Abhängigkeiten | UC | ADR / Komponente | Entwurf | Code (Datei: Funktion) | TC / vorhandene Testmethode | Release | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | AC-01.1: Modul anlegen, auflisten und bei Lernaktivität auswählen | anforderungen.md, E4, A4 | REQ-03 für Auswahl bei Lernaktivität; #25 für GUI | Zuordnung offen (#12) | ADR-002/003; Logik, Speicherung; GUI offen | Datenmodell: Modul; Schnittstellenentwurf offen | `src/anwendungslogik.py`: `modul_anlegen`, `module_laden`; `src/speicherung.py`: `modul_speichern`, `module_laden` | `TestModulliste.test_module_laden` (Integration, bestanden); TC-ID und GUI-Akzeptanztest offen | v0.9 geplant | Teilweise: Anlegen und Laden auf Logikebene; Anzeige und Auswahl offen |
| REQ-01 | AC-01.2: leere Namen oder Leerzeichen ablehnen | anforderungen.md, A4 | #25 für sichtbare Fehlermeldung | Zuordnung offen (#12) | ADR-002; Logik; GUI offen | Namensprüfung; Schnittstellenentwurf offen | `src/anwendungslogik.py`: `modulname_pruefen`, `modul_anlegen` | `TestModulname.test_leerer_name`, `TestModulname.test_nur_leerzeichen` (Unit, bestanden); TC-IDs offen | v0.9 geplant | Namensprüfung getestet; sichtbare Meldung und vollständiger Nachweis, dass kein Modul gespeichert wird, offen |
| REQ-01 | AC-01.3: doppelten Namen unabhängig von Groß-/Kleinschreibung ablehnen | anforderungen.md, A4 | #25 für Meldung und Liste | Zuordnung offen (#12) | ADR-002/003; Logik, Speicherung; GUI offen | Datenmodell: Modul; Eindeutigkeitsregel; Schnittstellenentwurf offen | `src/anwendungslogik.py`: `modul_anlegen`; `src/speicherung.py`: `modul_speichern`, `_modulname_verfuegbar_pruefen` | `TestModulAnlegen.test_doppelter_modulname` (Integration, bestanden); TC-ID offen | v0.9 geplant | Duplikatprüfung getestet; vollständiger Akzeptanztest einschließlich Meldung und unveränderter Liste offen |
| REQ-01 | AC-01.4: Mathe in Mathematik 1 umbenennen, 75 Minuten erhalten | anforderungen.md, REQ-01 | REQ-02/03 für Lernaktivitäten; REQ-05 für Summe; #25 für GUI | Zuordnung offen (#12) | ADR-002/003; Logik, Speicherung; GUI offen | Datenmodell: Modul-ID und Bezug zu Aktivitäten; Detailentwurf abgleichen (#16) | `src/anwendungslogik.py`: `modul_umbenennen`; `src/speicherung.py`: `modulname_aendern`; Aktivitäten und Summen noch offen | `TestModulUmbenennen.test_modul_umbenennen` (Integration, bestanden); TC-ID und 75-Minuten-Test offen | v0.9 geplant | Teilweise: Umbenennen getestet; Erhalt der Einträge, Summe und Anzeige offen |
| REQ-01 | AC-01.5: Umbenennen in vorhandenen Namen ablehnen | anforderungen.md, A4 | #25 für Meldung und Liste | Zuordnung offen (#12) | ADR-002/003; Logik, Speicherung; GUI offen | Datenmodell: Modul; Eindeutigkeitsregel; Schnittstellenentwurf offen | `src/anwendungslogik.py`: `modul_umbenennen`; `src/speicherung.py`: `modulname_aendern`, `_modulname_verfuegbar_pruefen` | `TestModulUmbenennen.test_umbenennen_doppelter_name` (Integration, bestanden); TC-ID offen | v0.9 geplant | Duplikatprüfung beim Umbenennen getestet; vollständiger Akzeptanztest mit Meldung und unverändertem Namen offen |

## Ergänzende Tests zu REQ-01

Diese Tests betreffen die Namensregeln (A4) bzw. deren Anwendung beim Umbenennen. Sie werden nicht als zusätzliche, neu erfundene Akzeptanzkriterien geführt.

| Regel / Bezug | Code | Testmethode | Stufe | Ergebnis |
|---|---|---|---|---|
| A4: äußere Leerzeichen entfernen | `src/anwendungslogik.py`: `modulname_pruefen` | `TestModulname.test_leerzeichen_entfernen` | Unit | Bestanden |
| REQ-01 / A4: leeren Namen auch beim Umbenennen ablehnen | `src/anwendungslogik.py`: `modul_umbenennen`, `modulname_pruefen` | `TestModulUmbenennen.test_umbenennen_leerer_name` | Integration | Bestanden |

## Testnachweis und offene Zuordnungen

- Alle acht aufgeführten Testmethoden stehen in `tests/test_anwendungslogik.py`.
- Tatsächlicher Testlauf: 01.12.2026, Commit `14b8baa`, Python 3.9, 8/8 bestanden (3 Unit- und 5 Integrationstests), 0,031 Sekunden. Siehe [Testläufe – Lauf 1](testing/testlaeufe.md#lauf-1--projektstruktur-nach-dem-merge).
- Die Zuordnungen beruhen auf den vorhandenen Anforderungen, den bekannten Funktionen und der dokumentierten Testausgabe. Die vollständigen Testmethoden, insbesondere ihre konkreten Assertions, werden bei #18 nochmals abgeglichen. Die TC-IDs werden dort vergeben; bis dahin dienen die Methodennamen als vorläufige Referenzen.
- Die Anforderungen stammen aus dem Anforderungsentwurf; eine detaillierte Zuordnung zu Interviewquellen wird bei #10 nachgetragen, soweit sie belegbar ist.
- Die aktuellen Use Cases und Detailentwurfsdokumente werden bei #12 und #15–#16 abgeglichen. Es werden keine noch nicht vorhandenen UC- oder TC-IDs erfunden.
- `v0.9` ist ein geplanter Release, kein bereits erreichter Funktionsstand. REQ-01 / #8 ist noch offen.

## Erweiterung der Matrix

REQ-02 bis REQ-07 werden im weiteren Projektverlauf mit ihren jeweiligen Akzeptanzkriterien ergänzt. Nichtfunktionale Anforderungen werden ebenfalls mit ihren Prüfnachweisen verknüpft. Issue #31 bleibt bis zur vollständigen und geprüften Rückverfolgbarkeit offen.
