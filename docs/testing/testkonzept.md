# Testkonzept – Lernzeit-Tracker

**Stand:** 16.12.2026 (Bestätigung der Testfälle zu #74; davor Issue #30; erste Fassung 06.12.2026, Issue #18). **Die
Testfälle in diesem Dokument sind geplant.** Welche davon bisher ausgeführt sind, zeigt
Abschnitt 12; die Läufe stehen in [testlaeufe.md](testlaeufe.md). Ergebnisse stehen nie hier,
sondern nur in `testlaeufe.md` und später im Testbericht (Abschnitt 11).
*Bis 08.12.2026* lautete der Kopf: „Stand: 06.12.2026 (Issue #18; Ausführungsstand nach
#49, #8 und #23 ergänzt). … Ausgeführt sind bisher nur die Testfälle der Modulverwaltung
aus den Issues #49 und #8, die Datenbanktests aus #23 und die Architekturtests.“
*Bis 09.12.2026* begann der Kopf mit „Stand: 08.12.2026 (Issue #22; …)“.
*Bis #25* begann er mit „Stand: 09.12.2026 (Issue #52; …)“.
*Bis #26* begann er mit „Stand: 09.12.2026 (Issue #25; …)“.
*Bis #74* begann er mit „Stand: 09.12.2026 (Issue #26; …)“.
*Bis #30* begann er mit „Stand: 10.12.2026 (Issue #74; …)“.
*Bis zur Bestätigung der Testfälle zu #74* begann er mit „Stand: 16.12.2026 (Issue #30; …)“.

Grundlagen:

- Projektaufgabe: automatisierte Unit-Tests der Kernlogik, Integrations- oder Systemtests,
  Akzeptanztests aus den Akzeptanzkriterien mit Eingabe und erwartetem Ergebnis, Testbericht.
- Feedback vom 04.12.2026: Tests vor der Implementierung planen, Werte aus den Regeln
  herleiten (Äquivalenzklassen und Grenzwerte wie in der Testübung).
- Folien Qualitätssicherung I (06-1) und II (06-2), Folien Scrum/XP (07) zu Test-First;
  Übungsblatt 6.2.
- [Anforderungen](../requirements/anforderungen.md) mit 65 Akzeptanzkriterien und dem
  Abschnitt „Eingaberegeln und Äquivalenzklassen“,
  [Qualitätsanforderungen](../requirements/qualitaetsanforderungen.md),
  [Use Cases](../requirements/use-cases.md),
  [Klassendiagramm](../design/klassendiagramm.md) und
  [Schnittstellenentwurf](../design/schnittstellen.md).

## 1. Kursgrundlagen und Anwendung

| Verfahren | Folien | Übung | Abschnitt |
|---|---|---|---|
| Teststufen Unit, Integration, System, Abnahme | 06-1, Folien 55–59 | Ü 6.1 | 2 |
| Testorakel: erwartetes Ergebnis aus Spezifikation | 06-1, Folie 50 | Ü 6.1 | 6 (Spalte Erwartung) |
| Äquivalenzklassen mit IDs, höchstens eine ungültige Klasse je Testfall | 06-2, Folien 6–13 | Ü 6.2, A1 | 4 |
| Grenzwertanalyse mit direkten Nachbarn | 06-2, Folien 15–17 | Ü 6.2, A2 | 4.2 |
| Kombinationsstrategien (All Combinations, Each Choice, Base Choice) | 06-2, Folien 19–23 | Ü 6.2, A3 | 5 |
| Kontrollflussgraph, Anweisungs- und Zweigüberdeckung (C0, C1) | 06-2, Folien 29–38 | Ü 6.2, A5, A6 | 9 |
| Bedingungsüberdeckung | 06-2, Folien 40–50 | Ü 6.2, A7 | 9 |
| Test-First (Red, Green, Refactor) | 07, Folien 52–58 | – | 3 |

**Black-Box** (Abschnitte 4 bis 8): Testfälle allein aus Anforderungen, AC und
Eingaberegeln. **White-Box** (Abschnitt 9): Überdeckung der Kernfunktionen nach der
Implementierung messen und Lücken gezielt schließen.

## 2. Teststufen

| Stufe | Testobjekt | Datenbank | Werkzeug, Ort | Orakel |
|---|---|---|---|---|
| **Unit** | reine Funktionen: `module.modulname_pruefen`, `aktivitaeten` (`dauer_pruefen`, `datum_pruefen`), `wochenziele.stunden_pruefen`, `wochenauswertung.fehlende_minuten_berechnen`, `kalenderwoche`, `formatierung` | keine | `unittest`, `tests/test_<modul>.py` | Eingaberegeln, E-Regeln, AC |
| **Integration** | Services mit ihren Repositories; Repositories; `datenbank`; Architekturtest | SQLite im Arbeitsspeicher (`":memory:"`); für REQ-06 eine temporäre Datei | `unittest` | AC, Schnittstellenentwurf |
| **System** | ganze App mit Oberfläche, gestartet nach README | eigene Testkopie mit eigener `lernzeit.db` | manuell, Protokoll im Testbericht | Use-Case-Abläufe |
| **Abnahme** | jedes AC in Given-When-Then-Form | wie System | manuell, `docs/testing/akzeptanztests.md` (#28) | AC wörtlich |
| **Qualität** | NFR-01, NFR-02, NFR-04, NFR-05 | wie System; NFR-05 automatisch | Abschnitt 8 | Messgröße der NFR |

- **Integrations- statt Unit-Tests für Services:** Ein Service ohne Datenbank bräuchte ein
  nachgebautes Repository. Die echte SQLite-Datenbank im Arbeitsspeicher ist schnell und
  prüft zusätzlich die Schnittstelle zwischen Logik und Speicherung (06-1, Folie 58;
  ADR-004, Konsequenzen).
- **Die Oberfläche** wird nicht automatisiert getestet, sondern im System- und
  Abnahmetest. Das wird im Testbericht offen genannt. *Seit #25 (09.12.2026), auf
  Auftrag von mir:* Das Zusammenspiel von Ansichten, Services und Datenbank wird
  zusätzlich automatisiert geprüft (TC-I-OBF, [Abschnitt 6.2a](#62a-oberflächentests-mit-tkinter-ergänzt-mit-25)).
  Diese Tests ersetzen System- und Abnahmetest nicht: Aussehen, Lesbarkeit, echte
  Meldungsfenster, Bedienung mit Maus und Tastatur und NFR-01 prüfen weiterhin nur ST, AT
  und NT.
- **System- und Abnahmetest unterscheiden sich:** Der Systemtest folgt einem Use Case von
  Anfang bis Ende, der Abnahmetest prüft je ein AC (06-1, Folie 59).
- **Feste Datumsangaben in AC** (z. B. „Heute ist der 13.11.2026“): Automatisierte Tests
  übergeben genau dieses Datum als `heute` (S-3). Im manuellen Abnahmetest wird
  gleichwertig mit dem echten Datum geprüft (z. B. „morgen“ statt 14.11.2026); die
  Umrechnung steht im Protokoll. Eine Funktion zum Verstellen des Datums in der App gibt es
  nicht.

## 3. Test-First je Issue

Für jedes Code-Issue (#49 bis #26):

1. Testfälle des Issues aus Abschnitt 6 auswählen; fehlt einer, zuerst hier ergänzen.
2. **Red:** Testmethoden schreiben; sie schlagen fehl, weil der Code fehlt.
3. **Green:** nur so viel Code, dass alle Tests grün sind.
4. **Refactor:** nur bei grünen Tests.
5. Gesamte Testsuite, Ruff und Code-Review-Checkliste ([Coding-Standard](../coding-standard.md),
   Abschnitt 13).
6. Lauf in `testlaeufe.md` festhalten, dann Pull Request.

**Kennzeichnung im Code:** Über jeder Testmethode steht ein Kommentar mit TC-ID, AC und
Klasse, z. B. `# TC-U-DAU-06 · AC-02.4 · DAU-U4`. Mehrere Werte einer Grenzwertreihe stehen
in einer Methode mit je einem `self.subTest(...)`, damit jeder Wert im Lauf sichtbar ist.

## 4. Äquivalenzklassen und Grenzwerte

### 4.1 Klassen

Die Klassen der Eingaben sind in den
[Anforderungen](../requirements/anforderungen.md#eingaberegeln-und-äquivalenzklassen)
festgelegt und werden hier nur verwendet: **NAME**, **DAU**, **DAT**, **MOD**, **ZIEL**,
**VGL**. Geprüft wird die Eingabe ohne Leerzeichen am Anfang und Ende (E19).

Für Abläufe, die nicht aus einer Eingabe bestehen, leite ich hier weitere Klassen aus den
genannten Regeln ab. Sie enthalten keine neue fachliche Entscheidung:

| Merkmal | Gültig | Ungültig | Quelle |
|---|---|---|---|
| Umbenennen eines Moduls | UMB-G1: freier Name; UMB-G2: eigener Name in anderer Schreibweise | UMB-U1 bis U3 wie NAME-U1 bis U3 (U3: Name eines *anderen* Moduls); UMB-U4: Modul-ID existiert nicht | E14; AC-01.5, 01.11, 01.12; Schnittstellenentwurf |
| Kategorie und Modul, Logikebene | – | MOD-U3: Arbeit, Freizeit oder Sonstiges mit Modul; MOD-U4: Lernen mit nicht vorhandener Modul-ID | E4; AC-03.4; T-4 |
| Kategorie, Logikebene | KAT-G1: einer der vier Werte aus `KATEGORIEN` | KAT-U1: anderer Text, z. B. „Sport“; KAT-U2: anderes Groß-/Kleinschreiben, z. B. „lernen“; KAT-U3: leer | E3; AC-02.6 |
| Wochenart zu heute | WO-G1: vergangen; WO-G2: aktuell; WO-G3: künftig | – (alle erlaubt) | E11, E16 |
| Wochenziel vorhanden | ZV-G1: kein Ziel; ZV-G2: Ziel vorhanden | – | E9 |
| Parameter `montag` | MON-G1: Montag | MON-U1: anderer Wochentag (Programmierfehler) | Schnittstellenentwurf |
| Eintrag löschen | LOE-G1: vorhanden | LOE-U1: ID existiert nicht | REQ-07 |

MOD-U3, MOD-U4 und KAT-U1 bis U3 sind über die Oberfläche nicht erreichbar (AC-02.6,
AC-03.4); die Logik prüft sie trotzdem, damit die Regel ohne Fenster testbar ist.

**Unterfälle von DAU-U2 und ZIEL-U2** („keine ganze Zahl aus Ziffern“, E19): Jeder Unterfall
bekommt einen eigenen Testfall, weil die naheliegende Umsetzung mit `int()` einige davon
fälschlich annimmt.

| Unterfall | Dauer | Wochenziel | Warum prüfen |
|---|---|---|---|
| a Text | `"abc"` | `"abc"` | AC-02.2, AC-04.2 |
| b Dezimalzahl | `"2,5"`, `"2.5"` | `"2,5"` | AC-02.8, AC-04.2 |
| c Vorzeichen | `"-5"`, `"+45"` | `"-3"`, `"+20"` | `int("+45")` ergibt 45 |
| d Trennzeichen | `"1_000"`, `"4 5"` | `"2 0"` | `int("1_000")` ergibt 1000 |
| e andere Ziffernzeichen | `"٤٥"` (arabisch-indische Ziffern) | – | `int("٤٥")` ergibt 45 |
| f Exponent | `"1e3"` | `"2e1"` | – |

**Unterfälle von DAT-U2** (nicht `TT.MM.JJJJ`, E18): `"2026-11-12"`, `"1.2.2026"`,
`"12.11.26"`, `"12/11/2026"`, `"heute"`. `datetime.strptime` nimmt `"1.2.2026"` mit
`"%d.%m.%Y"` an; deshalb wird das Format zusätzlich geprüft.

### 4.2 Grenzwerte mit direkten Nachbarn

| Merkmal | Testwerte | erwartete Klasse | Quelle |
|---|---|---|---|
| Modulname (Zeichen nach Bereinigung) | 0 · 1 · 2 · 49 · 50 · 51 | NAME-U1 · G1 · G1 · G1 · G1 · U2 | E14; AC-01.6, 01.7 |
| Modulname, Sonderfall | 49 Zeichen mit je einem Leerzeichen am Anfang und Ende | NAME-G1 (49 Zeichen) | E19 |
| Dauer (Minuten) | 0 · 1 · 2 · 1439 · 1440 · 1441 | DAU-U3 · G1 · G1 · G1 · G1 · U4 | E12; AC-02.2, 02.3, 02.4, 02.7 |
| Wochenziel (Stunden) | 0 · 1 · 2 · 167 · 168 · 169 | ZIEL-U3 · G1 · G1 · G1 · G1 · U4 | E15; AC-04.2, 04.16, 04.17 |
| Datum (heute = 13.11.2026) | 12.11. · 13.11. · 14.11.2026 | DAT-G1 · G2 · U4 | E13; AC-02.5, 02.9 |
| Datum, Kalender | 28.02.2026 · 29.02.2026 · 29.02.2024 · 30.09.2026 · 31.09.2026 · 00.11.2026 · 12.13.2026 · 31.02.2026 | G1 · U3 · G1 · G1 · U3 · U3 · U3 · U3 | E18; AC-02.10 |
| Wochenbeginn | Mo 09.11. · Fr 13.11. · So 15.11. · Mo 16.11.2026 | Montag 09.11. · 09.11. · 09.11. · 16.11. | E10; AC-05.3 |
| Jahreswechsel | Do 31.12.2026 · So 03.01.2027 · Mo 04.01.2027 | Montag 28.12.2026 (KW 53/2026) · 28.12.2026 · 04.01.2027 (KW 1/2027) | E10; AC-05.6, 05.7 |
| Lernzeit gegen Ziel 180 Minuten | 179 · 180 · 181 | VGL-1 (offen 1) · VGL-2 (erreicht, offen 0) · VGL-3 (erreicht, offen 0) | E20; AC-04.22 |

Die Werte zum Jahreswechsel sind mit `date.isocalendar()` nachgerechnet.

## 5. Kombinationsstrategie

**Aktivität eintragen** (Datum, Dauer, Kategorie, Modul):

| Teil | Strategie (06-2, Folien 19–23) | Begründung |
|---|---|---|
| Kategorie × Modul | **All Combinations** auf diesem Paar | Die beiden Merkmale hängen fachlich zusammen (E4). Fehler entstehen im Zusammenspiel. Die Menge ist klein: 4 Kategorien × {mit Modul, ohne Modul}, dazu Lernen ohne Modul bei leerer Modulliste und Lernen mit unbekanntem Modul = 10 Testfälle. |
| Datum, Dauer | **Base Choice** | Datum und Dauer sind von den anderen Merkmalen unabhängig. Je Testfall wird ein Merkmal von der Basis abgewichen; alle anderen Werte bleiben auf der Basis. |
| Basis | Lernen, Modul „Mathematik“, Datum = heute, Dauer 45 | häufigster Fall: direkt nach dem Lernen eintragen (G-02; Begründung von NFR-01) |
| Ungültige Klassen | je ein Testfall mit genau einer ungültigen Klasse | 06-2, Folie 13 |

All Combinations über alle vier Merkmale wäre mit den ungültigen Datums- und
Dauerklassen sehr groß, ohne eine weitere Wechselwirkung zu prüfen.

**Wochenziel:** All Combinations aus Wochenart (WO-G1 bis G3) × Aktion (festlegen bei
ZV-G1, ändern und löschen bei ZV-G2) = 9 Testfälle. Alle neun sind schon als AC vorhanden
(AC-04.1, 04.7, 04.8, 04.10 bis 04.14, 04.19). Sie zeigen, dass die Logik nicht nach
Wochenart unterscheidet (E11, E16).

**Wochenübersicht:** Each Choice über Einträge (keine / nur Lernen / gemischt) × Ziel
(keins / unter / gleich / über), ergänzt um die Grenzwerte 179, 180 und 181. Die einzige
Wechselwirkung („nur Lernen zählt“, AC-04.5) bekommt einen eigenen Testfall.

## 6. Testfallkatalog (automatisiert)

ID-Schema: `TC-U-…` Unit, `TC-I-…` Integration, `ST-…` Systemtest, `AT-<AC-ID>`
Abnahmetest, `NT-…` Qualitätsanforderung. **VE** = `ValueError` mit Meldung
(`assertRaisesRegex`). „bestehend“ = einer der acht vorhandenen Tests.

### 6.1 Unit-Tests ohne Datenbank

**`module.modulname_pruefen`** (`tests/test_module.py`)

| TC | Eingabe | Erwartung | Klasse / GW | AC |
|---|---|---|---|---|
| TC-U-NAM-01 | `""` | VE | NAME-U1 | AC-01.2 (bestehend: `test_leerer_name`) |
| TC-U-NAM-02 | `"   "` | VE | NAME-U1 | AC-01.2 (bestehend: `test_nur_leerzeichen`) |
| TC-U-NAM-03 | `"  Statistik  "` | `"Statistik"` | NAME-G1 | AC-01.10 (bestehend: `test_leerzeichen_entfernen`; bis #8 nur teilweise abgedeckt mit `"  Mathematik  "`, seit #8 mit der Eingabe aus AC-01.10) |
| TC-U-NAM-04 | 1, 2, 49, 50 Zeichen | unverändert zurück | GW | AC-01.6 |
| TC-U-NAM-05 | 51 Zeichen | VE | NAME-U2, GW | AC-01.7 |
| TC-U-NAM-06 | 49 Zeichen mit je einem Randleerzeichen | 49 Zeichen | GW-Sonderfall | – |

**`aktivitaeten.dauer_pruefen`** (`tests/test_aktivitaeten.py`)

| TC | Eingabe | Erwartung | Klasse / GW | AC |
|---|---|---|---|---|
| TC-U-DAU-01 | `"45"` | 45 | DAU-G1 (Basis) | AC-03.1 |
| TC-U-DAU-02 | `" 45 "` | 45 | DAU-G1 | AC-02.11 |
| TC-U-DAU-03 | `"045"` | 45 | DAU-G1 | E19 |
| TC-U-DAU-04 | `"1"`, `"2"`, `"1439"`, `"1440"` | Wert | GW | AC-02.7, AC-02.3 |
| TC-U-DAU-05 | `"0"` | VE | DAU-U3, GW | AC-02.2 |
| TC-U-DAU-06 | `"1441"` | VE | DAU-U4, GW | AC-02.4 |
| TC-U-DAU-07 | `""`, `"   "` | VE | DAU-U1 | AC-02.2 |
| TC-U-DAU-08 | `"abc"` | VE | DAU-U2a | AC-02.2 |
| TC-U-DAU-09 | `"2,5"`, `"2.5"` | VE | DAU-U2b | AC-02.8 |
| TC-U-DAU-10 | `"-5"`, `"+45"` | VE | DAU-U2c | AC-02.2 |
| TC-U-DAU-11 | `"1_000"`, `"4 5"` | VE | DAU-U2d | E19 |
| TC-U-DAU-12 | `"٤٥"` | VE | DAU-U2e | E19 |
| TC-U-DAU-13 | `"1e3"` | VE | DAU-U2f | E19 |

**`aktivitaeten.KATEGORIEN`** (ergänzt mit #19)

| TC | Prüfung | Erwartung | Klasse | AC |
|---|---|---|---|---|
| TC-U-KAT-01 | Inhalt und Reihenfolge der Konstante | `("Lernen", "Arbeit", "Freizeit", "Sonstiges")` | KAT-G1 | AC-02.6 (Logikebene), E3 |

**`aktivitaeten.datum_pruefen`** (`heute = date(2026, 11, 13)`)

| TC | Eingabe | Erwartung | Klasse / GW | AC |
|---|---|---|---|---|
| TC-U-DAT-01 | `"13.11.2026"` | 13.11.2026 | DAT-G2, GW | AC-02.9 |
| TC-U-DAT-02 | `"12.11.2026"` | 12.11.2026 | DAT-G1, GW | AC-02.1 |
| TC-U-DAT-03 | `"14.11.2026"` | VE | DAT-U4, GW | AC-02.5 |
| TC-U-DAT-04 | `" 12.11.2026 "` | 12.11.2026 | DAT-G1 | E19 |
| TC-U-DAT-05 | `""` | VE mit Format TT.MM.JJJJ | DAT-U1 | AC-02.10 |
| TC-U-DAT-06 | `"2026-11-12"`, `"1.2.2026"` | VE mit Format TT.MM.JJJJ | DAT-U2 | AC-02.10 |
| TC-U-DAT-07 | `"12.11.26"`, `"12/11/2026"`, `"heute"` | VE | DAT-U2 | E18 |
| TC-U-DAT-08 | `"31.02.2026"` | VE mit Format TT.MM.JJJJ | DAT-U3 | AC-02.10 |
| TC-U-DAT-09 | `"29.02.2026"`, `"31.09.2026"`, `"00.11.2026"`, `"12.13.2026"` | VE | DAT-U3, GW | E18 |
| TC-U-DAT-10 | `"28.02.2026"`, `"29.02.2024"`, `"30.09.2026"` | Datum | DAT-G1, GW | E18 |

**`wochenziele.stunden_pruefen`** (`tests/test_wochenziele.py`)

| TC | Eingabe | Erwartung | Klasse / GW | AC |
|---|---|---|---|---|
| TC-U-ZIE-01 | `"20"` | 20 | ZIEL-G1 | AC-04.1 |
| TC-U-ZIE-02 | `" 20 "` | 20 | ZIEL-G1 | AC-04.18 |
| TC-U-ZIE-03 | `"1"`, `"2"`, `"167"`, `"168"` | Wert | GW | AC-04.16, AC-04.17 |
| TC-U-ZIE-04 | `"0"` | VE | ZIEL-U3, GW | AC-04.2 |
| TC-U-ZIE-05 | `"169"` | VE | ZIEL-U4, GW | AC-04.2 |
| TC-U-ZIE-06 | `""` | VE | ZIEL-U1 | AC-04.2 |
| TC-U-ZIE-07 | `"abc"`, `"2,5"`, `"-3"` | VE | ZIEL-U2a–c | AC-04.2 |
| TC-U-ZIE-08 | `"+20"`, `"2 0"`, `"2e1"` | VE | ZIEL-U2c, d, f | E19 |
| TC-U-ZIE-09 | `"020"` (ergänzt mit #21) | 20 | ZIEL-G1 (führende Null) | E19 |

**`kalenderwoche`** (`tests/test_kalenderwoche.py`)

| TC | Aufruf | Erwartung | AC |
|---|---|---|---|
| TC-U-KW-01 | `wochenbeginn_bestimmen` für Mo 09.11., Fr 13.11., So 15.11.2026 | 09.11.2026 | AC-05.3 |
| TC-U-KW-02 | `wochenbeginn_bestimmen(16.11.2026)` | 16.11.2026 | AC-05.3 |
| TC-U-KW-03 | `wochenbeginn_bestimmen` für 31.12.2026 und 03.01.2027 | 28.12.2026 | AC-05.6 |
| TC-U-KW-04 | `woche_wechseln(28.12.2026, +1)`; danach `(04.01.2027, −2)` | 04.01.2027; 21.12.2026 | AC-05.7 |
| TC-U-KW-05 | `kalenderwoche_bestimmen` für 28.12.2026, 04.01.2027, 30.11.2026 | (2026, 53), (2027, 1), (2026, 49) | AC-05.6, AC-05.7, E10 |
| TC-U-KW-06 | `wochenbeginn_bestimmen(07.12.2026)`, danach `kalenderwoche_bestimmen` (ergänzt mit #51) | 07.12.2026; (2026, 50) | AC-04.9 (nur Bestimmung der Woche) |
| TC-U-KW-07 | `kalenderwoche_bestimmen(21.12.2026)` (ergänzt mit #51) | (2026, 52) | AC-05.7, E10 |
| TC-U-KW-08 | `wochenbeginn_bestimmen` für Sa 31.10.2026, Do 29.02.2024, Di 31.12.2024; `woche_wechseln(26.02.2024, +1)`; `kalenderwoche_bestimmen(30.12.2024)` (ergänzt mit #51) | 26.10.2026, 26.02.2024, 30.12.2024; 04.03.2024; (2025, 1) | E10 |

**`wochenauswertung.fehlende_minuten_berechnen`** (`tests/test_wochenauswertung.py`) und
**`formatierung`** (`tests/test_formatierung.py`)

| TC | Aufruf | Erwartung | AC |
|---|---|---|---|
| TC-U-VGL-01 | `(75, 180)` | 105 | AC-04.3 |
| TC-U-VGL-02 | `(179, 180)`, `(180, 180)`, `(181, 180)` | 1, 0, 0 | AC-04.22, E20 |
| TC-U-VGL-03 | `(200, 180)` | 0 (nie negativ) | AC-04.4 |
| TC-U-FMT-01 | `stunden_text_erzeugen` für 75, 105, 180, 0, 59, 60, 10080 | `"1:15"`, `"1:45"`, `"3:00"`, `"0:00"`, `"0:59"`, `"1:00"`, `"168:00"` | AC-04.3 |
| TC-U-FMT-02 | `datum_text_erzeugen` für 12.11.2026 und 01.02.2026 | `"12.11.2026"`, `"01.02.2026"` | E18 |
| TC-U-FMT-03 (*ergänzt mit #26*) | `ziel_text_erzeugen` für 1, 2, 20, 168 | `"1 Stunde"`, `"2 Stunden"`, `"20 Stunden"`, `"168 Stunden"` | AC-04.1, 04.16, 04.17 |
| TC-U-FMT-04 (*ergänzt mit #26*) | `woche_text_erzeugen` für KW 46 (09.–15.11.2026), KW 53 (28.12.2026–03.01.2027), KW 1 (04.–10.01.2027) | `"KW 46: 09.11.2026 – 15.11.2026"`, `"KW 53: 28.12.2026 – 03.01.2027"`, `"KW 1: 04.01.2027 – 10.01.2027"` | E10, E11, AC-05.6 |
| TC-U-FMT-05 (*ergänzt mit #74*) | `kennzahl_text_erzeugen` für 95, 180, 0, 10080 und `None` | `"1:35 h"`, `"3:00 h"`, `"0:00 h"`, `"168:00 h"`, `"–"` | AC-04.3, AC-04.6 |
| TC-U-FMT-06 (*ergänzt mit #74*) | `fortschritt_prozent_berechnen` für (Lernzeit, Ziel): (0, 180), (95, 180), (90, 180), (1, 200), (3, 200), (1, 10080), (179, 180), (1799, 1800), (180, 180), (200, 180), (10080, 60) | 0, 53, 50, 1, 2, 1, 99, 99, 100, 111, 16800 (kaufmännisch gerundet; unter dem Ziel höchstens 99, mit Lernzeit mindestens 1) | E20; VGL-G1 bis G3 |

### 6.2 Integrationstests mit SQLite

**Module** (`ModulService` mit `ModulRepository`, `":memory:"`; `tests/test_module.py`)

| TC | Ablauf | Erwartung | Klasse | AC |
|---|---|---|---|---|
| TC-I-MOD-01 | „Mathematik“ anlegen, dann „mathematik“ | VE; Liste unverändert | NAME-U3 | AC-01.3 (bestehend: `test_doppelter_modulname`) |
| TC-I-MOD-02 | „Mathe“ → „Mathematik 1“ | neuer Name | UMB-G1 | AC-01.4 (bestehend: `test_modul_umbenennen`) |
| TC-I-MOD-03 | „BWL“ → „Mathematik“ (vergeben) | VE; „BWL“ bleibt | UMB-U3 | AC-01.5 (bestehend: `test_umbenennen_doppelter_name`) |
| TC-I-MOD-04 | „BWL“ → `"   "` | VE; „BWL“ bleibt | UMB-U1 | AC-01.11 (bestehend: `test_umbenennen_leerer_name`) |
| TC-I-MOD-05 | drei Module anlegen, laden | Reihenfolge des Anlegens | – | AC-01.1, E22 (bestehend: `test_module_laden`; bis #8 nur teilweise abgedeckt mit zwei Modulen, seit #8 mit „Mathematik“, „BWL“, „Statistik“, also nicht alphabetisch) |
| TC-I-MOD-06 | „Mathe“ → „MATHE“ (dasselbe Modul) | erlaubt | UMB-G2 | AC-01.12 |
| TC-I-MOD-07 | Modul-ID 99 umbenennen | VE | UMB-U4 | – |
| TC-I-MOD-08 | 50 Zeichen anlegen; „BWL“ in 50 Zeichen umbenennen | gespeichert | GW | AC-01.6, AC-01.8 |
| TC-I-MOD-09 | 51 Zeichen anlegen; „BWL“ in 51 Zeichen umbenennen | VE; nichts geändert | NAME-U2, GW | AC-01.7, AC-01.9 |
| TC-I-MOD-10 | „  Statistik  “ anlegen (ergänzt mit #8) | gespeichert als „Statistik“ | NAME-G1 | AC-01.10 |
| TC-I-MOD-11 | `""` und `"   "` anlegen (ergänzt mit #8) | VE; kein Modul gespeichert | NAME-U1 | AC-01.2 |

**Aktivitäten** (`AktivitaetService` mit Repositories; `heute = 13.11.2026`; Modul
„Mathematik“ mit ID 1; Basis nach Abschnitt 5; `tests/test_aktivitaeten.py`)

| TC | Abweichung von der Basis | Erwartung | Klasse | AC |
|---|---|---|---|---|
| TC-I-AKT-01 | – (Lernen, ID 1, `"13.11.2026"`, `"45"`) | gespeichert; Rückgabe 13.11.2026; Eintrag mit Modulname | MOD-G1, Basis | AC-03.1 |
| TC-I-AKT-02 | Arbeit ohne Modul, `"12.11.2026"`, `"120"` | gespeichert mit genau diesen Werten | MOD-G2, DAT-G1 | AC-02.1 |
| TC-I-AKT-03/04 | Freizeit / Sonstiges ohne Modul | gespeichert, `modul_id` `None` | MOD-G2 | AC-03.4 |
| TC-I-AKT-05 | Lernen ohne Modul, Module vorhanden | VE „Modul wählen“; nichts gespeichert | MOD-U1 | AC-03.2 |
| TC-I-AKT-06 | Lernen ohne Modul, keine Module | VE „zuerst ein Modul anlegen“ | MOD-U2 | AC-03.3 |
| TC-I-AKT-07 | Lernen, Modul-ID 99 | VE; nichts gespeichert | MOD-U4 | – (T-4) |
| TC-I-AKT-08/09/10 | Arbeit / Freizeit / Sonstiges **mit** Modul 1 | VE; nichts gespeichert | MOD-U3 | AC-03.4 |
| TC-I-AKT-11/12/13 | Kategorie `"Sport"` / `"lernen"` / `""` | VE | KAT-U1/U2/U3 | AC-02.6 |
| TC-I-AKT-14 | Datum `"14.11.2026"`; einzeln Dauer `"0"`. *Ergänzt am 07.12.2026 (#19):* je ein Vertreter der übrigen ungültigen Klassen mit der Eingabe aus den Unit-Tests: Datum `""`, `"2026-11-12"`, `"31.02.2026"`; Dauer `"1441"`, `""`, `"abc"` | VE; **keine Zeile** in `aktivitaet` | DAT-U4 / DAU-U3; ergänzt DAT-U1, U2, U3, DAU-U4, U1, U2a | AC-02.5, AC-02.2; ergänzt AC-02.10, AC-02.4 |
| TC-I-AKT-15 | Dauer `"1440"` bzw. `"1"` | gespeichert | GW | AC-02.3, AC-02.7 |
| TC-I-AKT-16 | 75 Min. zu „Mathe“, dann „Mathe“ → „Mathematik 1“ | Einträge zeigen den neuen Namen; Summe 75 | – | AC-01.4 (Rest) |
| TC-I-AKT-17 | Eintrag mit 30 Min. löschen (45 und 30 vorhanden) | nur 45 bleibt | LOE-G1 | AC-07.1 |
| TC-I-AKT-18 | ID 99 löschen. *Konkretisiert mit #24:* zweiter Vertreter derselben Klasse ist die ID eines eben gelöschten Eintrags (zweimal löschen) | VE; übrige Einträge unverändert | LOE-U1 | – (Schnittstellenentwurf) |
| TC-I-AKT-19 | Arbeit 120 Min. ohne Modul löschen (Lernen 45 und 30 vorhanden) (ergänzt mit #24) | nur die beiden Lerneinträge bleiben; Summe Mathematik 75 | LOE-G1, MOD-G2 | REQ-07; E4 |

**Wochenziele** (`WochenzielService` mit `WochenzielRepository`; KW 47 = 16.11., KW 48 =
23.11., KW 49 = 30.11., KW 50 = 07.12.2026; `tests/test_wochenziele.py`)

| TC | Ablauf | Erwartung | Klassen | AC |
|---|---|---|---|---|
| TC-I-ZIE-01 | KW 49 ohne Ziel, `"20"` festlegen | 1200 Minuten gespeichert | WO-G2, ZV-G1 | AC-04.1 |
| TC-I-ZIE-02 | KW 49 25 → 30; KW 48 hat 20 | KW 49 = 30 h, KW 48 = 20 h | WO-G2, ZV-G2 | AC-04.7 |
| TC-I-ZIE-03 | KW 50 festlegen 30; KW 49 hat 25 | nur KW 50 neu | WO-G3, ZV-G1 | AC-04.8 |
| TC-I-ZIE-04 | KW 48 ändern auf 15 | nur KW 48 | WO-G1, ZV-G2 | AC-04.10 |
| TC-I-ZIE-05 | KW 49 löschen; zwei Einträge vorhanden | kein Ziel; Einträge bleiben | WO-G2 | AC-04.11 |
| TC-I-ZIE-06 | KW 48 löschen | nur KW 48 ohne Ziel | WO-G1 | AC-04.12 |
| TC-I-ZIE-07/08 | KW 50 ändern auf 35 / löschen | nur KW 50 betroffen | WO-G3 | AC-04.13, AC-04.14 |
| TC-I-ZIE-09 | KW 47 (nie Ziel) auf 10 festlegen | 10 h; KW 48 bleibt 20 | WO-G1, ZV-G1 | AC-04.19 |
| TC-I-ZIE-10 | KW 48 gelöscht, dann 18 festlegen | 18 h | WO-G1 | AC-04.20 |
| TC-I-ZIE-11 | KW 49 hat 20; je eine ungültige Eingabe aus ZIEL-U1 bis U4. *Konkretisiert mit #21:* alle sechs Eingaben aus AC-04.2 (`"0"`, `"-3"`, `"169"`, `"2,5"`, `"abc"`, `""`) | Ziel bleibt 20 | ZIEL-U1–U4 | AC-04.2 |
| TC-I-ZIE-12 | Löschen ohne vorhandenes Ziel | kein Fehler, nichts geändert | – | Schnittstellenentwurf |
| TC-I-ZIE-13 | Dienstag als `montag` bei `festlegen` und `loeschen` | VE | MON-U1 | – |
| TC-I-ZIE-14 | KW 48 = 20 h, KW 50 = 30 h; eine Lernaktivität eintragen und über den `AktivitaetService` löschen (ergänzt mit #21) | Aktivität gelöscht; beide Ziele unverändert | LOE-G1, ZV-G2 | REQ-07, E9; Klarstellung aus #24 (nicht TC-I-DB-03) |
| TC-I-ZIE-15 | KW 53/2026 (28.12.2026) = 10 h, KW 1/2027 (04.01.2027) = 12 h; KW 53 auf 15 ändern, KW 1 löschen (ergänzt mit #21) | KW 53 = 15 h; KW 1 ohne Ziel | ZV-G2 | E9, E10 (Jahreswechsel) |

**Wochenübersicht** (`WochenuebersichtService` mit Repositories; `tests/test_wochenauswertung.py`)

| TC | Daten | Erwartung | AC |
|---|---|---|---|
| TC-I-UEB-01 | Mathematik 45 + 30, BWL 60 | Mathematik 75, BWL 60, Lernzeit 135 | AC-05.1 |
| TC-I-UEB-02 | zusätzlich Arbeit 120, Freizeit 90 | Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0, in der Reihenfolge von `KATEGORIEN` | AC-05.2 |
| TC-I-UEB-03 | So 15.11. 30 Min., Mo 16.11. 40 Min. | Woche 09.11.: 30; Woche 16.11.: 40 | AC-05.3 |
| TC-I-UEB-04 | leere Woche | alle Summen 0, kein Fehler | AC-05.4 |
| TC-I-UEB-05 | Ziel 3 h, Lernen 75 | fehlend 105, nicht erreicht | AC-04.3 |
| TC-I-UEB-06 | Ziel 3 h, Lernen 179 / 180 / 181 / 200 | fehlend 1 / 0 / 0 / 0; erreicht nein / ja / ja / ja | AC-04.22, AC-04.4; E20 |
| TC-I-UEB-07 | Ziel 3 h, Lernen 75, Arbeit 120 | Vergleich weiter 75 | AC-04.5 |
| TC-I-UEB-08 | kein Ziel, Einträge vorhanden; KW 48 hat Ziel | `ziel_minuten`, `fehlende_minuten`, `ziel_erreicht` `None`; Summen da; *ergänzt mit #52:* KW 48 behält ihr Ziel (1200 Minuten) | AC-04.6; E9 |
| TC-I-UEB-09 | Ziel 5 h, Mathematik 45, BWL 30 | Lernzeit 75, fehlend 225 | AC-04.15 |
| TC-I-UEB-10 | ein Modul ohne Lernzeit in der Woche | nicht in `lernzeit_je_modul` | E22 |
| TC-I-UEB-11 | Montag 28.12.2026 | KW 53/2026, Sonntag 03.01.2027 | AC-05.6 |
| TC-I-UEB-12 | Reihenfolge des Eintragens wie AC-05.8 | `eintraege`: 10.11. Arbeit; 12.11. Lernen; 12.11. Freizeit | AC-05.8; E21 |
| TC-I-UEB-13 | Dienstag als `montag` | VE | MON-U1 |
| TC-I-UEB-14 | KW 47: Mathematik 45 + 30 berechnen; dann 20 Min. Mathematik für heute über den `AktivitaetService` eintragen und erneut berechnen (ergänzt mit #22) | zuerst Mathematik 75, danach 95 | AC-05.5 (Logik) |
| TC-I-UEB-15 | Lernen am So 27.12.2026 (5), Do 31.12.2026 (10), So 03.01.2027 (25), Mo 04.01.2027 (50) (ergänzt mit #22) | Woche 28.12.2026: 35, Einträge 31.12. und 03.01.; Woche 04.01.2027: 50, KW 1/2027 | E10 (Jahreswechsel) |
| TC-I-UEB-16 | KW 46: Mathematik 45 (12.11.) und 30 (13.11.) berechnen; den Eintrag mit 30 Min. über den `AktivitaetService` löschen und erneut berechnen (ergänzt mit #22) | zuerst Mathematik 75, Lernen 75, zwei Einträge; danach Mathematik 45, Lernen 45, nur der Eintrag vom 12.11.; die gelöschte ID fehlt | AC-07.1 (Logik) |
| TC-I-UEB-17 | KW 46: Mathematik 45 (12.11.) berechnen; das Modul über den `ModulService` in „Mathematik 1“ umbenennen und erneut berechnen (ergänzt mit #22) | zuerst Mathematik 45, Eintrag mit Modulname „Mathematik“; danach Mathematik 1 45, Lernzeit 45, Lernen 45, derselbe Eintrag mit Modulname „Mathematik 1“ | AC-01.4 (Logik, Teil „Einträge unter dem neuen Namen“) |

**Datenbank und Persistenz** (REQ-06; temporäre Datei, nie `lernzeit.db`; `tests/test_datenbank.py`)

| TC | Ablauf | Erwartung | AC |
|---|---|---|---|
| TC-I-DB-01 | `verbindung_oeffnen` auf eine nicht vorhandene Datei, `tabellen_anlegen` | Datei angelegt; `PRAGMA foreign_keys` = 1; alle Listen leer | AC-06.2 |
| TC-I-DB-02 | `tabellen_anlegen` zweimal, dazwischen Daten speichern | kein Fehler; Daten bleiben | AC-06.2 |
| TC-I-DB-03 | 2 Module, 3 Einträge, Ziele KW 48 = 20 h und KW 50 = 30 h; schließen, neu öffnen | alles unverändert | AC-06.1 |
| TC-I-DB-04 | Eintrag löschen; schließen, neu öffnen | bleibt gelöscht | AC-06.3 |
| TC-I-DB-05 | Ziel KW 49 löschen; schließen, neu öffnen | bleibt gelöscht | AC-06.4 |
| TC-I-DB-06 | direkt per SQL: Name mit 51 Zeichen; Dauer 0; Lernen ohne Modul | jeweils `sqlite3.IntegrityError` | Datenmodell (T-1) |
| TC-I-DB-07 | 2 Module anlegen, eins umbenennen; schließen, neu öffnen, `tabellen_anlegen` (ergänzt mit #23) | beide Module mit IDs und neuem Namen unverändert | AC-06.1 (nur Module), REQ-06.1 |
| TC-I-DB-08 | direkt per SQL: Lernen mit Modul 1 (vorhanden), dann mit Modul 99 (ergänzt mit #23) | erster Eintrag gespeichert; zweiter `sqlite3.IntegrityError` | Datenmodell (Fremdschlüssel), REQ-03 |
| TC-I-DB-09 | 2 Module, 3 Einträge über den `AktivitaetService`; schließen, neu öffnen, `tabellen_anlegen` (ergänzt mit #19) | Module und Einträge unverändert | AC-06.1 (Module und Einträge), REQ-06.1 |
| TC-I-DB-10 | Ziele KW 48 = 20 h und KW 50 = 30 h über den `WochenzielService`, KW 50 auf 35 h ändern; schließen, neu öffnen, `tabellen_anlegen` (ergänzt mit #21) | KW 48 = 20 h, KW 50 = 35 h | AC-06.1 (nur Ziele), REQ-06.1 |
| TC-I-DB-11 | direkt per SQL in `wochenziel`: Gegenprobe Montag mit 60 und 10080 Minuten; dann 59, 10140, 90, 60.5 Minuten, Dienstag 01.12.2026, 30.02.2026, Format `07.12.2026`, zweites Ziel derselben Woche (ergänzt mit #21) | Gegenprobe gespeichert; jeder andere Fall `sqlite3.IntegrityError`; nur die zwei Zeilen der Gegenprobe in der Tabelle | Datenmodell (`wochenziel`), E9, E10, E15 |

**Architektur** (`tests/test_architektur.py`)

| TC | Ablauf | Erwartung | NFR |
|---|---|---|---|
| TC-I-ARC-01 | Alle Dateien unter `src/` mit `ast` einlesen und die Importe gegen die Regeln von NFR-05 prüfen | 0 Verstöße; sonst Liste der Verstöße als Fehlermeldung | NFR-05 |
| TC-I-ARC-02 | Alle Dateien unter `src/` mit `ast` einlesen und Importe von Netzwerkmodulen der Standardbibliothek suchen, z. B. `socket`, `urllib`, `http` (ergänzt mit #23) | keine Funde; sonst Liste als Fehlermeldung | REQ-06.3 (Offline-Nutzung; Spalte NFR hier: bis 04.12.2026 NFR-03) |

### 6.2a Oberflächentests mit Tkinter (ergänzt mit #25)

Die Tests laufen mit `unittest` in einem unsichtbaren Tk-Fenster (`withdraw()`), mit den
echten Services und einer SQLite-Datenbank im Arbeitsspeicher. Sie bedienen die Ansichten
wie die Lernende: Text in Eingabefelder schreiben, Auswahl setzen, Schaltfläche mit
`invoke()` auslösen. Die Widgets finden sie über ihren Tk-Namen (z. B. `name_eingabe`),
nicht über interne Attribute. `dialoge.meldung_zeigen` wird mit `unittest.mock` ersetzt,
damit kein Fenster den Lauf anhält; geprüft wird der übergebene Text. Gespeicherte Daten
werden wie in den Integrationstests mit SQL im Test geprüft. Kann Tk kein Fenster öffnen,
wird der Test übersprungen; das steht dann in der Ausgabe (`skipped`). Gemeinsame Hilfen
stehen in `tests/oberflaeche_hilfen.py`; „heute“ ist fest der 13.11.2026 (S-3).

| ID | Eingabe / Ablauf | Erwartung | Bezug |
|---|---|---|---|
| TC-I-OBF-01 | Modul „Mathematik“, „  Statistik  “ und ein Name aus 50 Zeichen anlegen | je am Ende der Liste ohne Randleerzeichen; Eingabefeld leer; Erfolgszeile nennt den Namen; `bei_aenderung` dreimal; keine Meldung | AC-01.1, 01.6, 01.10; NAME-G1 |
| TC-I-OBF-02 | „Mathematik“ existiert; anlegen: leer, „   “, „mathematik“, 51 Zeichen | je genau eine Meldung mit dem Text der Logik; Liste unverändert; Eingabe bleibt stehen; Erfolgszeile leer; `bei_aenderung` nie | AC-01.2, 01.3, 01.7; NAME-U1 bis U3 |
| TC-I-OBF-03 | Ansicht mit drei vorhandenen Modulen öffnen | Liste in der Reihenfolge des Anlegens | E22; #25 „Vorhandene Module werden angezeigt“ |
| TC-I-OBF-04 | „Mathe“ → „Mathematik 1“ → „MATHEMATIK 1“; „BWL“ → 50 Zeichen | neuer Name in der Liste, alter nicht; Reihenfolge bleibt; Erfolgszeile; `bei_aenderung` dreimal | AC-01.4 (Oberflächenteil), 01.8, 01.12 |
| TC-I-OBF-05 | „BWL“ umbenennen in „Mathematik“, leer, „   “, 51 Zeichen | je eine Meldung der Logik; Liste unverändert; `bei_aenderung` nie | AC-01.5, 01.9, 01.11 |
| TC-I-OBF-06 | „Umbenennen“ ohne ausgewähltes Modul | Meldung, ein Modul zu wählen; nichts geändert | REQ-01.2 |
| TC-I-OBF-07 | Modul „BWL“ in der Liste auswählen | Feld „Neuer Name“ enthält „BWL“ | UC-05, Schritte 1–2 |
| TC-I-OBF-08 | Kategorieauswahl ansehen | genau `KATEGORIEN`, schreibgeschützt | AC-02.6; KAT-G1 |
| TC-I-OBF-09 | Ansicht öffnen | Datum mit „13.11.2026“ vorbelegt | E18 |
| TC-I-OBF-10 | Lernen, Mathematik, 13.11.2026, „ 45 “ speichern | gespeichert (2026-11-13, 45, Lernen, Modul-ID); Erfolgszeile mit Datum und Modul; Dauer geleert, Datum bleibt | AC-03.1, 02.9, 02.11; MOD-G1, DAT-G2 |
| TC-I-OBF-11 | Arbeit 120, Freizeit 1440, Sonstiges 1 Minute am 12.11.2026 | drei Einträge ohne Modul | AC-02.1 (Speichern), 02.3, 02.7, 03.4; MOD-G2 |
| TC-I-OBF-12 | Kategorie wechseln: Lernen → Arbeit/Freizeit/Sonstiges → Lernen | Modulauswahl nur bei Lernen wählbar, sonst gesperrt und leer | AC-03.4 |
| TC-I-OBF-13 | Dauer 0, −5, leer, „abc“, „2,5“, „2.5“, 1441 | je eine Meldung zur Dauer; nichts gespeichert; Eingabe bleibt; Erfolgszeile leer | AC-02.2, 02.4, 02.8; DAU-U1 bis U4 |
| TC-I-OBF-14 | Datum 14.11.2026, leer, „31.02.2026“, „2026-11-12“, „1.2.2026“ | je eine Meldung zum Datum; nichts gespeichert | AC-02.5, 02.10; DAT-U1 bis U4 |
| TC-I-OBF-15 | Datum leer, „31.02.2026“, „2026-11-12“, „1.2.2026“ | Meldung enthält „TT.MM.JJJJ“ | AC-02.10 |
| TC-I-OBF-16 | Lernen ohne Modul, Modul vorhanden | Meldung „Bitte wähle ein Modul für die Lernaktivität.“; nichts gespeichert | AC-03.2; MOD-U1 |
| TC-I-OBF-17 | Lernen, kein Modul vorhanden | Modulauswahl leer; Meldung „… zuerst ein Modul an …“; nichts gespeichert | AC-03.3; MOD-U2 |
| TC-I-OBF-18 | Module anlegen und umbenennen, danach `module_aktualisieren` | Auswahl zeigt neue und umbenannte Namen; gewähltes Modul bleibt gewählt; Speichern mit diesem Modul | REQ-03; AC-01.1, 01.4 |
| TC-I-OBF-19 | `Hauptfenster` erzeugen | Titel „Lernzeit-Tracker“, Mindestgröße gesetzt, Bereiche „Aktivität eintragen“ (Start) und „Module“; *seit #26:* drei Bereiche „Aktivität eintragen“ (Start), „Wochenübersicht“, „Module“ und die Knöpfe „◀ Vorherige Woche“ und „Nächste Woche ▶“ | #25 „main.py startet ein Tkinter-Fenster“; #26 |
| TC-I-OBF-20 | Im Bereich „Module“ „Mathematik“ anlegen | „Mathematik“ ist in der Modulauswahl beim Eintragen | AC-01.1 |
| TC-I-OBF-21 | `Hauptfenster.starten` (Ereignisschleife ersetzt) | `mainloop` genau einmal aufgerufen | #25 |
| TC-I-OBF-22 | `main()` mit temporärem Projektordner; `Tk` und `Hauptfenster` ersetzt | `lernzeit.db` dort geöffnet, drei Tabellen angelegt; `Hauptfenster` mit `ModulService`, `AktivitaetService`, `date.today` (*seit #26:* zusätzlich `WochenzielService` und `WochenuebersichtService`, sechs Argumente); `starten` einmal; Verbindung danach geschlossen | S-3, S-5, S-7; AC-06.2 (Start) |
| TC-I-OBF-23 | `starten` endet mit einem Fehler | Fehler wird weitergegeben; Verbindung trotzdem geschlossen | REQ-06 |
| TC-I-OBF-24 | `dialoge.meldung_zeigen(text)` (`messagebox.showerror` ersetzt) | Fenster mit Titel „Lernzeit-Tracker“ und genau diesem Text | AC-01.2, AC-02.2 u. a. |

*Ergänzt mit #26 (09.12.2026):* TC-I-OBF-25 bis 52 für Wochenübersicht, Wochenwechsel,
Wochenziel und Löschen. Sie nutzen dieselben Hilfen. Zusätzlich ersetzen sie
`dialoge.loeschen_bestaetigen` mit `unittest.mock` durch eine feste Antwort (`True` für
„Ja“, `False` für „Nein“) und erzeugen das ganze `Hauptfenster` mit allen Ansichten
(`fenster_erzeugen`). Die Ansichten liegen im selben Fenster, deshalb prüfen die Tests
nach einer Aktion auch die anderen Ansichten (z. B. Zielvergleich nach dem Löschen eines
Eintrags). „Heute“ ist weiterhin der 13.11.2026 (KW 46), wenn ein Test nichts anderes
angibt. Die Testfälle hat Claude Code vorgeschlagen und umgesetzt; *bis 09.12.2026:* die
Bestätigung durch mich ist offen; *am 09.12.2026 von mir akzeptiert* (TC-U-FMT-01, 03, 04
und TC-I-OBF-25 bis 52, also die 31 neuen Testmethoden von #26).

| ID | Eingabe / Ablauf | Erwartung | Bezug |
|---|---|---|---|
| TC-I-OBF-25 | Start mit leerer Datenbank | Wochenzeile „KW 46: 09.11.2026 – 15.11.2026“; Liste der Einträge und Lernzeit je Modul leer; alle vier Kategorien mit 0; Hinweis „Für diese Woche ist kein Wochenziel festgelegt.“; keine Meldung | AC-06.2, AC-05.4, AC-04.6; E11 |
| TC-I-OBF-26 | Mathematik 45 + 30, BWL 60 Lernen; Arbeit 120; Freizeit 90; Modul „Statistik“ ohne Eintrag | Modul: Mathematik 75, BWL 60 (Statistik fehlt); Kategorie: Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0 | AC-05.1, AC-05.2; E22 |
| TC-I-OBF-27 | vier Einträge in ungeordneter Reihenfolge (10.11. und dreimal 12.11.) | Liste nach Datum, bei gleichem Datum in der Reihenfolge des Speicherns; Modul nur bei Lernen | AC-05.8, AC-02.1; E21 |
| TC-I-OBF-28 | Lernen am So 15.11. (30) und Mo 16.11. (40); „Nächste Woche“ | KW 46 zeigt 30, KW 47 („KW 47: 16.11.2026 – 22.11.2026“) zeigt 40 und nur den Eintrag vom 16.11. | AC-05.3; E10 |
| TC-I-OBF-29 | Ziel 3 h, Lernen 75; danach Arbeit 120 und Woche neu anzeigen | „Gelernt 1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden.“, vor und nach der Arbeit gleich | AC-04.3, AC-04.5 |
| TC-I-OBF-30 | Ziel 3 h; Lernen 180, dann +20 | „Ziel erreicht: gelernt 3:00 … noch offen 0:00 Stunden.“, dann „Ziel erreicht: gelernt 3:20 … noch offen 0:00 Stunden.“ | AC-04.22, AC-04.4; E20; VGL-G2, G3 |
| TC-I-OBF-31 | Ziel 5 h; Mathematik 45, BWL 30 | „Gelernt 1:15 Stunden von 5:00 Stunden, noch offen 3:45 Stunden.“ | AC-04.15 |
| TC-I-OBF-32 | Ziel in KW 46; Arbeit 120 in KW 47; „Nächste Woche“ | Hinweis ohne Ziel; Arbeit 120 trotzdem in den Summen | AC-04.6; E9 |
| TC-I-OBF-33 | heute 31.12.2026; „Nächste Woche“, zweimal „Vorherige Woche“ | „KW 53: 28.12.2026 – 03.01.2027“, „KW 1: 04.01.2027 – 10.01.2027“, „KW 52: 21.12.2026 – 27.12.2026“ | AC-05.6, AC-05.7; E10, E11 |
| TC-I-OBF-34 | heute 20.11.2026, KW 46 angezeigt; Arbeit 120 am 20.11. speichern | Anzeige wechselt zu KW 47 mit genau diesem Eintrag | AC-02.12; E23, L-2 |
| TC-I-OBF-35 | Ziel 2 h; über die Oberfläche Mathematik 45 und 30, dann 20 speichern | Lernzeit je Modul 75, dann 95; drei Einträge; „Gelernt 1:35 Stunden von 2:00 Stunden, noch offen 0:25 Stunden.“, ohne Neustart | AC-05.5 |
| TC-I-OBF-36 | KW 47 angezeigt; Dauer 0 speichern | eine Meldung; angezeigte Woche unverändert | UC-01, L-2 |
| TC-I-OBF-37 | „Mathe“ mit 45 und 30; umbenennen in „Mathematik 1“ | Lernzeit je Modul „Mathematik 1“ 75; beide Einträge mit dem neuen Namen | AC-01.4 |
| TC-I-OBF-38 | Datei-Datenbank: zwei Module, vier Einträge, Ziele in KW 46, 47, 48; Ziel KW 48 und Eintrag vom 12.11. löschen; Verbindung schließen und neu starten | Module in Reihenfolge; drei Einträge; Ziel KW 46 = 20, KW 47 = 30, KW 48 leer; keine Meldung | AC-06.1, AC-06.3, AC-06.4 |
| TC-I-OBF-39 | Ziel 20, 1, 168, „ 20 “ speichern | Feld und Zeile „Wochenziel dieser Woche: 20 Stunden“ / „1 Stunde“ / „168 Stunden“; gespeichert 1200, 60, 10080, 1200 Minuten; keine Meldung | AC-04.1, AC-04.16 bis 04.18; ZIEL-G1 bis G4 |
| TC-I-OBF-40 | Ziel 20 vorhanden; 0, -3, 169, 2,5, 2.5, abc, leer | je genau die Meldung von `stunden_pruefen`; Ziel bleibt 1200 Minuten und angezeigt | AC-04.2; ZIEL-U1 bis U5 |
| TC-I-OBF-41 | Ziel KW 46 = 25; KW 47 = 30, KW 46 auf 35 ändern, KW 45 = 10 | gespeichert KW 45 = 600, KW 46 = 2100, KW 47 = 1800; jede Woche zeigt ihr eigenes Ziel | AC-04.7, 04.8, 04.10, 04.13, 04.19; E9, E11 |
| TC-I-OBF-42 | Ziel in KW 46; zur KW 47 wechseln und zurück | KW 47: Feld leer, „Noch kein Wochenziel festgelegt.“, „Ziel löschen“ gesperrt; KW 46: wieder bedienbar | AC-04.6; E9 |
| TC-I-OBF-43 | Ziele KW 45, 46, 47; zwei Einträge in KW 46; Ziel löschen, „Ja“ | Frage nennt das Wochenziel; KW 46 ohne Ziel (Hinweis); Ziele KW 45 und 47 bleiben; Einträge und Summen bleiben | AC-04.11, 04.12, 04.14; E17 |
| TC-I-OBF-44 | Ziel KW 46 = 25; Ziel löschen, „Nein“ | Ziel bleibt 1500 Minuten und angezeigt | AC-04.21; E17 |
| TC-I-OBF-45 | Ziel 20 löschen („Ja“), danach 18 festlegen | gespeichert 1080 Minuten; „Gelernt 0:00 Stunden von 18:00 Stunden, noch offen 18:00 Stunden.“ | AC-04.20; E16 |
| TC-I-OBF-46 | `AktivitaetAnsicht` allein, `woche_anzeigen` ersetzt; gültiger Eintrag am 03.11., dann Dauer 0 | `woche_anzeigen` genau einmal mit 03.11.2026 | AC-02.12; E23, L-2 |
| TC-I-OBF-47 | Ziel 2 h; Lernen 45, 30, 30 in KW 46 und 50 in KW 45; zweiten Eintrag löschen, „Ja“ | Frage nennt 10.11.2026 und 30 Minuten; Liste ohne ihn; Mathematik 75; Zielvergleich von 1:45 auf 1:15 von 2:00; Eintrag der Vorwoche und Ziel bleiben | AC-07.1; REQ-07 |
| TC-I-OBF-48 | zwei Einträge; Löschen, „Nein“ | beide Einträge gespeichert und angezeigt | AC-07.2 |
| TC-I-OBF-49 | ein Eintrag, keine Auswahl; Löschen | Meldung „Bitte wähle zuerst in der Liste den Eintrag aus, …“; keine Frage; nichts gelöscht | REQ-07 (Vorbedingung) |
| TC-I-OBF-50 | einziger Eintrag der Woche (Arbeit 120) löschen, „Ja“ | Liste leer; alle Kategorien 0; Tabelle leer | AC-07.1, AC-05.4 |
| TC-I-OBF-51 | `dialoge.loeschen_bestaetigen(frage)` mit Antwort Ja und Nein (`messagebox.askyesno` ersetzt) | `askyesno` mit Titel „Lernzeit-Tracker“, der Frage, Warnsymbol und „Nein“ vorgewählt; Rückgabe `True` bzw. `False` | E17; REQ-07 |
| TC-I-OBF-52 | Eintrag wird nach dem Anzeigen schon gelöscht; dann in der Oberfläche löschen, „Ja“ | genau die Meldung der Anwendungslogik; Liste neu angezeigt und leer; Erfolgszeile leer | REQ-07, Fehlerbehandlung |
| TC-I-OBF-53 (*ergänzt nach der Prüfung von #26, nach der Implementierung*) | Datei-Datenbank; Start am 02.12.2026 (KW 49): Ziel 25, nächste Woche (KW 50) Ziel 30; Verbindung schließen; Neustart am 07.12.2026 | Anzeige „KW 50: 07.12.2026 – 13.12.2026“, Ziel 30 im Feld und „Wochenziel dieser Woche: 30 Stunden“, Zielvergleich „Gelernt 0:00 Stunden von 30:00 Stunden, noch offen 30:00 Stunden.“; zurück zu KW 49 zeigt 25; gespeichert KW 49 = 1500, KW 50 = 1800 Minuten; keine Meldung | AC-04.9; E9, E11 |

*Ergänzt mit #74 (10.12.2026):* TC-I-OBF-54 bis 81 (dazu später TC-I-OBF-82) für Gestaltung, Navigation,
Dashboard, Tabellen, Erreichbarkeit in der Mindestgröße und Tastatur. Sie nutzen dieselben
Hilfen; neu ist `fenster_darstellen` in `tests/oberflaeche_hilfen.py`. Es zeigt das Fenster
kurz in einer festen Größe, weil Tk Fokus, Scrollleisten und Größen nur für dargestellte
Fenster berechnet. Die Tests prüfen messbare Eigenschaften (Stile, Farben, Kontrast nach
WCAG, Texte, Füllung des Balkens, Sichtbarkeit und Größe von Elementen, Tastenwirkung).
**Sie sind kein Nachweis für die gestalterische Qualität und ersetzen keine Bedienprüfung
durch einen Menschen.** Die Testfälle hat Claude Code vorgeschlagen und umgesetzt; die
Bestätigung durch mich ist offen.

*Bestätigt am 16.12.2026:* Ich habe TC-U-FMT-05, 06 und TC-I-OBF-54 bis 82 persönlich geprüft und fachlich bestätigt; Änderungswünsche habe ich nicht ([Testläufe](testlaeufe.md#persönliche-sicht--und-bedienprüfung-und-bestätigungen-zu-74-16122026-nach-meinen-angaben)). TC-I-OBF-79 und 81 sind nach der ersten grünen Fassung, TC-I-OBF-82 nach dem Befund zum Fortschrittsbalken entstanden.

| ID | Eingabe / Ablauf | Erwartung | Bezug |
|---|---|---|---|
| TC-I-OBF-54 | `gestaltung.stile_einrichten` | Design `clam`; Standardschrift = gewählte Familie in `SCHRIFT_NORMAL`; Stile `Primaer.TButton` (Akzent), `Gefahr.TButton` (Fehlerfarbe), `Karte.TFrame`, Zeilenhöhe der Tabellen; Reiterleiste `Seiten.TNotebook.Tab` ohne Layout | #74 AK 5, AK 6 |
| TC-I-OBF-55 | Kontrast aller Paare aus Textfarbe und Hintergrund | jeweils mindestens 4,5 : 1 (WCAG 2.1, Stufe AA) | #74 AK 6 |
| TC-I-OBF-56 | `kategorie_farbe` für die vier Kategorien | vier verschiedene Farben | #74; E3 |
| TC-I-OBF-57 | Bilder laden mit einem anderen Arbeitsverzeichnis | Icon (16 und 256 px) und drei Navigationssymbole (20 px) werden in der richtigen Größe gefunden | #74 AK 7 |
| TC-I-OBF-58 | `anwendungsicon_setzen` (`iconphoto` ersetzt) | genau ein Aufruf mit den Größen 16, 32, 48 und 256 px, als Standard auch für weitere Fenster | #74 AK 7 |
| TC-I-OBF-59 | `Tabelle` leer, dann mit Zeilen | Hinweistext nur bei leerer Liste sichtbar | #74; AC-05.4 |
| TC-I-OBF-60 | `Tabelle.zeilen_setzen` mit Werten und Zeilenkennung | Werte und Kennung unverändert; Zeilen abwechselnd hinterlegt | #74 AK 5 |
| TC-I-OBF-61 | Name mit 50 Zeichen in der Namensspalte | Mindestbreite der Spalte größer als die gemessene Textbreite | #74 AK 8; E14, NAME-G1 |
| TC-I-OBF-62 | Liste mit 1 Zeile, dann mit 31 Zeilen und einem Namen mit 50 Zeichen | Scrollleisten erst bei Bedarf; letzte Zeile über die Scrollleiste erreichbar | #74 AK 8, AK 9 |
| TC-I-OBF-63 | `Fortschrittsbalken.anzeigen` ohne Ziel, 0 %, 53 %, 100 %, 111 % | leer, leer, 53 % gefüllt (Akzent), voll (Erfolgsfarbe), voll (nie über 100 %) | #74 AK 4; E20, VGL-G1 bis G3 |
| TC-I-OBF-64 | `karte_erzeugen` und `kennzahl_erzeugen` | Karte mit genau einem Titel; Kennzahl mit Wert und Erklärung | #74 AK 1, AK 3 |
| TC-I-OBF-65 | `Hauptfenster` erzeugen | Logo und Titel; drei Navigationsknöpfe mit Text, Symbol und unterstrichenem Anfangsbuchstaben; Start im Bereich „Aktivität eintragen“, nur dieser hervorgehoben; Wochenübersicht schon gefüllt | #74 AK 2; NFR-01 |
| TC-I-OBF-66 | Navigationsknöpfe der Reihe nach anklicken | Bereich wechselt; genau der aktive Bereich ist hervorgehoben | #74 AK 2 |
| TC-I-OBF-67 | Alt+W, Alt+M, Alt+A, Strg+Tab, Strg+Umschalt+Tab | erwarteter Bereich; Navigation folgt | #74 AK 10 |
| TC-I-OBF-68 | Eingabetaste in den Feldern Modulname, Dauer und Wochenziel | Modul angelegt, Eintrag gespeichert, Ziel 3:00 h; keine Meldung | #74 AK 10, AK 11 |
| TC-I-OBF-69 | Fenstergröße nach dem Start | Mindestgröße 720 × 560, Startgröße 980 × 680; Notizbuch mit Stil `Seiten.TNotebook` | #74 AK 9 |
| TC-I-OBF-70 | Mindestgröße 720 × 560 mit vielen langen Modulen und vielen Einträgen; jeden Bereich öffnen | alle Knöpfe, Felder, Auswahlen und Listen dargestellt und ganz im Fenster; Wochenzeile nicht abgeschnitten | #74 AK 8, AK 9; E11 |
| TC-I-OBF-71 | `Hauptfenster` erzeugen (`iconphoto` ersetzt) | eigenes Anwendungsicon gesetzt | #74 AK 7 |
| TC-I-OBF-72 | Woche ohne Ziel; danach Woche mit Ziel 3 h ohne Lernzeit | „0:45 h“, „–“, „–“, „–“ und leerer Balken, Hinweis „Kein Wochenziel festgelegt“; danach „0:00 h“, „3:00 h“, „3:00 h“, „0 %“, Balken leer | #74 AK 3, AK 4; AC-04.6 |
| TC-I-OBF-73 | Ziel 3 h; Lernzeit 95, dann +85, dann +20 Minuten | „53 %“ (Balken 53 %); „✓ 100 %“ und „Ziel erreicht“; „✓ 111 %“ und „Ziel erreicht“, Balken voll | #74 AK 4; AC-04.3, 04.4, 04.22; E20 |
| TC-I-OBF-74 | über die Oberfläche speichern, Eintrag löschen („Ja“), Ziel auf 2 ändern, Ziel löschen („Ja“) | „✓ 100 %“; wieder „53 %“; „79 %“ bei 2:00 h; danach „–“ und leerer Balken, Hinweis ohne Ziel; keine Meldung | #74 AK 4, AK 11; AC-05.5, 07.1, 04.13, 04.11 |
| TC-I-OBF-75 | 31 Module mit Lernzeit, eines mit 50 Zeichen | alle in der Reihenfolge des Anlegens; Namensspalte breiter als der längste Name; alle vier Kategorien mit Farbmarke | #74 AK 8; AC-05.2, 05.4; E22, E14 |
| TC-I-OBF-76 | leere Woche, dann 40 Einträge mit einem Modulnamen aus 50 Zeichen | Hinweis „Für diese Woche sind noch keine Einträge vorhanden.“, danach ausgeblendet; alle 40 Einträge nach Datum sortiert; Modulspalte breiter als der Name | #74 AK 8, AK 11; E21, AC-05.4, E14 |
| TC-I-OBF-77 | Tab-Reihenfolge im Bereich „Aktivität eintragen“ | Datum → Dauer → Kategorie → Modul → Speichern; Speichern mit Stil `Primaer`, Löschen mit Stil `Gefahr` | #74 AK 5, AK 10 |
| TC-I-OBF-78 | Modulbereich ohne Module, dann 60 Module mit je 50 Zeichen anlegen | „Noch keine Module“ und Hinweis „Noch keine Module angelegt.“; nach dem ersten „1 Modul“, am Ende „60 Module“; alle in der Reihenfolge des Anlegens, Namensspalte breiter als der Name, letztes Modul sichtbar, Scrollleiste vorhanden; Anlegen mit Stil `Primaer` | #74 AK 8; E22, E14 |
| TC-I-OBF-79 (*ergänzt nach der Sichtprüfung der Bildschirmfotos*) | Mindestgröße 720 × 560 mit vielen Daten und dem längsten Zielsatz („Ziel erreicht …“) | keine Beschriftung abgeschnitten (auch Navigation); sichtbare Zeilen: Einträge ≥ 3, Lernzeit je Modul ≥ 3, alle 4 Kategorien, Module ≥ 3; Kategorieliste ohne waagerechte Scrollleiste | #74 AK 3, AK 8, AK 9 |
| TC-I-OBF-80 | `kopf_ergaenzen` und `umbrechen` in einer schmalen Karte | Element rechts in der Titelzeile; langer Satz bricht an der Breite um | #74 AK 5, AK 9 |
| TC-I-OBF-81 | `font.families` ohne Segoe UI (ersetzt); unbekannte Kategorie | Standardschrift von Tk; neutrale graue Marke | #74 AK 6 |
| TC-I-OBF-82 (*ergänzt nach dem Befund in den Bildschirmfotos, vor der Korrektur*) | Fenster 980 × 680; Ziel 3 h speichern; im Bereich „Aktivität eintragen“ 180 Minuten Lernen speichern, zurück zur Wochenübersicht; Fenster auf 1100 × 700; Ziel auf 6 h ändern | Spur jeweils so lang wie die Leinwand (> 300 px); bei ✓ 100 % auch die Füllung; bei 6 h Füllung halb so lang, „50 %“ | #74 AK 4; E20 |

### 6.3 Zuordnung zu den Issues

| Issue | Testfälle (zuerst schreiben) |
|---|---|
| #49 Refactoring Module | TC-U-NAM-01 bis 04, TC-U-NAM-06, TC-I-MOD-01 bis 08, TC-I-ARC-01 (bestehendes Verhalten, keine Verhaltensänderung) |
| #8 REQ-01, Längengrenze nach E14 | TC-U-NAM-05, TC-I-MOD-09 (neues Verhalten: 51 Zeichen ablehnen); dazu TC-I-MOD-10 und 11 sowie die vollständige Fassung von TC-U-NAM-03 und TC-I-MOD-05 |
| #23 Datenbank | TC-I-DB-01, 02, 06; dazu TC-I-DB-07, TC-I-DB-08 und TC-I-ARC-02 (ergänzt mit #23) |
| #50 Datum und Dauer | TC-U-DAU-01 bis 13, TC-U-DAT-01 bis 10 |
| #51 Kalenderwoche | TC-U-KW-01 bis 05; dazu TC-U-KW-06 bis 08 (ergänzt mit #51) |
| #19, #20 Aktivität, Modulzuordnung | TC-I-AKT-01 bis 16; dazu TC-U-KAT-01 und TC-I-DB-09 (ergänzt mit #19). *Seit #19* alle ausgeführt. |
| #24 Eintrag löschen | TC-I-AKT-17, 18, TC-I-DB-04; dazu TC-I-AKT-19 (ergänzt mit #24). *Seit #24* alle ausgeführt. |
| #21 Wochenziel | TC-U-ZIE-01 bis 08, TC-I-ZIE-01 bis 13, TC-I-DB-05; dazu TC-U-ZIE-09, TC-I-ZIE-14, 15, TC-I-DB-10 und 11 (ergänzt mit #21). *Seit #21* alle ausgeführt. |
| #52 Zielvergleich | TC-U-VGL-01 bis 03, TC-I-UEB-05 bis 09. *Seit #52* alle ausgeführt. |
| #22 Wochenübersicht | TC-I-UEB-01 bis 04, 10 bis 13, TC-I-DB-03; dazu TC-I-UEB-14 bis 17 (ergänzt mit #22; *vor TC-I-UEB-17:* 14 bis 16). *Seit #22* alle ausgeführt. |
| #25, #26 Oberfläche | TC-U-FMT-01, 02; Systemtests ST-01 bis ST-10. *Seit #25:* für #25 TC-U-FMT-02 und TC-I-OBF-01 bis 24 (ergänzt mit #25), alle ausgeführt; TC-U-FMT-01 gehört zu #26; die Systemtests sind noch nicht ausgeführt. *Seit #26:* für #26 TC-U-FMT-01, dazu TC-U-FMT-03, 04 und TC-I-OBF-25 bis 52 (ergänzt mit #26) und TC-I-OBF-53 (ergänzt nach der Prüfung von #26), alle ausgeführt; TC-I-OBF-19 und 22 angepasst. Die Systemtests sind noch nicht ausgeführt (#28). |
| #74 Gestaltung der Oberfläche | TC-U-FMT-05, 06 und TC-I-OBF-54 bis 81 (ergänzt mit #74) und TC-I-OBF-82 (ergänzt nach dem Befund zum Fortschrittsbalken), alle ausgeführt; TC-I-OBF-79 und 81 sind nach der ersten grünen Fassung entstanden, TC-I-OBF-82 nach dem Befund zum Fortschrittsbalken (siehe Testläufe). Die übrigen TC-I-OBF müssen unverändert bestehen (#74 AK 11). Sichtprüfung und Bedienprüfung durch mich sind offen. *Seit 16.12.2026:* Sichtprüfung (Bilder 01 bis 07) und Bedienprüfung zu AK 8 und 9 durch mich erfolgt; alle 31 Testfälle von mir fachlich bestätigt, ohne Änderung ([Testläufe](testlaeufe.md#persönliche-sicht--und-bedienprüfung-und-bestätigungen-zu-74-16122026-nach-meinen-angaben)). |

## 7. System- und Abnahmetests (manuell)

**Systemtests** (`ST-…`, ab `v0.9`): Testkopie des Projektordners mit eigener
`lernzeit.db`, gestartet nach README. Protokoll je Schritt: Erwartung, Ergebnis, Datum,
Commit.

| ST | Ablauf | enthält |
|---|---|---|
| ST-01 | Erststart ohne Datenbank | AC-06.2 |
| ST-02 | UC-04 Modul anlegen mit Fehlerfällen | AC-01.1–01.3, 01.6, 01.7, 01.10 |
| ST-03 | UC-05 Modul umbenennen mit Fehlerfällen | AC-01.4, 01.5, 01.8, 01.9, 01.11, 01.12 |
| ST-04 | UC-01 Lernaktivität eintragen, während eine andere Woche angezeigt ist | AC-03.1, AC-02.12, AC-05.5 |
| ST-05 | UC-01 Alternativen: ungültige Dauer, ungültiges Datum, Lernen ohne Modul, kein Modul vorhanden, andere Kategorie | AC-02.2, 02.5, 02.10, 03.2–03.4 |
| ST-06 | UC-02 und UC-03 Übersicht und Wochenwechsel über den Jahreswechsel | AC-05.1–05.8 |
| ST-07 | UC-06 Ziel festlegen und ändern in vergangener, aktueller und künftiger Woche | AC-04.1, 04.7, 04.8, 04.10 |
| ST-08 | UC-07 Ziel löschen, einmal bestätigt, einmal abgebrochen | AC-04.11, AC-04.21 |
| ST-09 | UC-08 Eintrag löschen, bestätigt und abgebrochen | AC-07.1, AC-07.2 |
| ST-10 | Neustart nach ST-02 bis ST-09 (auch in einer späteren Woche); Offline-Start | AC-04.9, AC-06.1, 06.3, 06.4, 06.5 |

**Abnahmetests** (`AT-<AC-ID>`, #28): Datei `docs/testing/akzeptanztests.md` mit **einer
Zeile je AC (65)**: Vorbedingung (wie hergestellt), Eingabe, erwartetes Ergebnis (aus dem
AC), tatsächliches Ergebnis, Urteil, Datum, Commit/Tag, Issue bei Fehler. AC mit festem
Datum werden gleichwertig mit dem echten Datum umgerechnet (Abschnitt 2). Fehler werden als
Issue mit Label `bug` angelegt.

## 8. Messung der Qualitätsanforderungen

| NT | NFR | Durchführung | erfüllt, wenn |
|---|---|---|---|
| NT-01 | NFR-01 | Drei Testpersonen (anonym P1 bis P3) nach einer kurzen Einführung; ein Modul existiert. Stoppuhr vom Öffnen des Eingabeformulars bis zur Anzeige des gespeicherten Eintrags. | alle drei ≤ 60 s |
| NT-02 | NFR-02 | Testkopie mit 1.000 vorbereiteten Einträgen (Hilfsskript in #29). Zwei Varianten: alle in der angezeigten Woche (ungünstigster Fall) und verteilt über 52 Wochen. Je 5 Messungen vom Öffnen der Übersicht bis zur Anzeige der Summen; Rechner und Python-Version notieren. | jede Messung ≤ 2 s; danach Entscheidung T-3 (Index) |
| NT-04 | NFR-04 | 5 Versuche: Eintrag speichern, sobald er in der Liste steht den Prozess im Task-Manager beenden, neu starten. | in 5 von 5 Versuchen vorhanden |
| NT-05 | NFR-05 | TC-I-ARC-01 grün; Konstruktoren im Review mit der Checkliste geprüft | 0 Verstöße |

NFR-03 gibt es nicht mehr; die Offline-Nutzung ist REQ-06.3 und wird mit AT-AC-06.5 und
ST-10 geprüft.

## 9. White-Box-Tests und Überdeckung

**Werkzeug:** `coverage.py`, nur Entwicklungswerkzeug wie Ruff. Installation durch mich:
`py -3.9 -m pip install coverage`; die Version wird im Testbericht festgehalten.

```powershell
py -3.9 -m coverage run --branch --source=src -m unittest discover -s tests -t .
py -3.9 -m coverage report --show-missing --omit="src/oberflaeche/*,src/main.py"
```

- Die Spalten `Stmts`/`Miss` entsprechen der **Anweisungsüberdeckung C0**, die Angaben
  mit `--branch` der **Zweigüberdeckung C1** (06-2, Folien 35–37).
- Die Oberfläche und `main.py` sind ausgenommen, weil sie im System- und Abnahmetest
  geprüft werden. Das steht so im Testbericht. *Seit #25* wird ihre Überdeckung durch
  TC-I-OBF zusätzlich **getrennt** ausgewiesen, mit demselben Messlauf und
  `py -3.9 -m coverage report --show-missing --include="src/oberflaeche/*,src/main.py"`.
  Die 100 % des ersten Berichts gelten nur für `logik/`, `speicherung/` und
  `datenobjekte.py`, nicht für die ganze Anwendung. *Seit #26* weise ich zusätzlich
  einen dritten Bericht über alle Dateien in `src/` aus (`--include="src/*"`); die
  Ergebnisse stehen in den [Testläufen](testlaeufe.md#lauf-22--oberfläche-für-wochenübersicht-wochenziel-und-löschen-issue-26).
- **Ziel:** Jeder erreichbare Zweig in `logik/`, `speicherung/` und `datenobjekte.py` wird
  von einem Test ausgeführt. Jede nicht ausgeführte Zeile wird im Testbericht einzeln
  begründet oder durch einen Test geschlossen. Eine Prozentquote ist nicht vorgegeben; MC/DC
  ist nur für kritische Software nötig (06-2, Folie 50).
- **Manuelle Analyse** wie in Ü 6.2 (A5–A7): Für `aktivitaeten.dauer_pruefen` und
  `AktivitaetService.eintragen` zeichne ich den Kontrollflussgraphen, leite Testfälle für
  C0 und C1 ab und vergleiche sie mit dem Werkzeugbericht. Für die Bedingung „Lernen ohne
  Modul“ (Kategorie = Lernen *und* keine Modul-ID) prüfe ich die minimale
  Mehrfachbedingungsüberdeckung (06-2, Folie 43). *Durchgeführt am 07.12.2026 (#19):*
  Ergebnis in den [Testläufen](testlaeufe.md#kontrollflussanalyse-manuell-testkonzept-abschnitt-9).
  Die Graphen habe ich mit ChatGPT erarbeitet; die dort dokumentierte Fassung hat Claude
  Code aus dem Code abgeleitet und mit coverage.py verglichen (Abgleich durch mich offen).
- **Falls die Installation nicht klappt:** Modul `trace` der Standardbibliothek für C0;
  C1 dann nur manuell. Das wird im Testbericht vermerkt.

## 10. Statische Prüfung

Ruff vor jedem Pull Request; jeder Befund wird einzeln bewertet
([Coding-Standard](../coding-standard.md), Abschnitt 11). Code-Review mit der Checkliste
(Abschnitt 13).

## 11. Testbericht und Traceability

- **Ausgeführte Läufe** stehen mit Befehl, Konsolenausgabe, Datum und Commit in
  [testlaeufe.md](testlaeufe.md).
- **Testbericht** `docs/testing/testbericht.md` (#30): Testgegenstand (Tag, Commit,
  Python 3.9.1, SQLite 3.33.0, Windows), Ergebnisse je Stufe, Abnahme (x von 65 AC),
  NFR-Messwerte, Überdeckung mit Begründung der Lücken, Ruff, gefundene Fehler mit Issue,
  bekannte Einschränkungen. Nur tatsächlich ausgeführte Tests; keine geschätzten Werte.
- **Traceability** ([traceability.md](../traceability.md), #31): je REQ die AC, die
  Klassen und Methoden, die TC-IDs aus diesem Dokument, ST/AT und das Ergebnis mit Lauf.
  Testfälle werden nur hier definiert, Ergebnisse nur im Testbericht; die Matrix verweist.
- *Seit 16.12.2026 (#30):* Der Testbericht liegt vor:
  [testbericht.md](testbericht.md).

## 12. Umfang und Stand

| Stufe | geplant | ausgeführt (Stand 10.12.2026; *bis #74:* 09.12.2026; Zeilen System, Abnahme und Qualität am 16.12.2026 ergänzt, #30) |
|---|---|---|
| Unit (TC-U) | 52 Testfälle, viele mit mehreren Werten (47 in der ersten Fassung; TC-U-KW-06 bis 08 mit #51, TC-U-KAT-01 mit #19, TC-U-ZIE-09 mit #21 ergänzt) | 51 (TC-U-NAM-01 bis 06, TC-U-DAU-01 bis 13, TC-U-DAT-01 bis 10, TC-U-KW-01 bis 08, TC-U-KAT-01, TC-U-ZIE-01 bis 09, TC-U-VGL-01 bis 03, TC-U-FMT-02); *bis #52:* 47; *bis #25:* 50. *Seit #26:* TC-U-FMT-03 und 04 ergänzt, also 54 geplant; TC-U-FMT-01, 03 und 04 ausgeführt, also 54 ausgeführt. *Seit #74:* TC-U-FMT-05 und 06 ergänzt und ausgeführt, also 56 geplant und 56 ausgeführt |
| Integration (TC-I) | 75 Testfälle (60 in der ersten Fassung; TC-I-MOD-10 und 11 mit #8, TC-I-DB-07, TC-I-DB-08 und TC-I-ARC-02 mit #23, TC-I-DB-09 mit #19, TC-I-AKT-19 mit #24, TC-I-ZIE-14, 15, TC-I-DB-10 und 11 mit #21, TC-I-UEB-14 bis 17 mit #22 ergänzt; *vor TC-I-UEB-16:* 73; *vor TC-I-UEB-17:* 74) | 75 (TC-I-MOD-01 bis 11, TC-I-AKT-01 bis 19, TC-I-ZIE-01 bis 15, TC-I-UEB-01 bis 17, TC-I-DB-01 bis 11, TC-I-ARC-01 und 02); *bis #22:* 57; *vor TC-I-UEB-16:* 68; *vor TC-I-UEB-17:* 69; *bis #52:* 70. *Seit #25:* zusätzlich TC-I-OBF-01 bis 24 geplant und ausgeführt (Oberfläche, `main`), also 99 geplant und 99 ausgeführt. *Seit #26:* zusätzlich TC-I-OBF-25 bis 52, also 127 geplant und 127 ausgeführt; nach der Prüfung von #26 zusätzlich TC-I-OBF-53, also 128 geplant und 128 ausgeführt. *Seit #74:* zusätzlich TC-I-OBF-54 bis 81, also 156 geplant und 156 ausgeführt; nach dem Befund zum Fortschrittsbalken zusätzlich TC-I-OBF-82, also 157 geplant und 157 ausgeführt |
| System (ST) | 10 | 0. *Stand 16.12.2026 (#30):* nicht als eigene Abläufe protokolliert; alle enthaltenen AC sind in den Abnahmetests geprüft ([akzeptanztests.md](akzeptanztests.md), Abschnitt 2.3; [Testbericht, Abschnitt 10](testbericht.md#10-bekannte-einschränkungen-und-offene-nachweise)) |
| Abnahme (AT) | 65 | 0. *Seit #28 (14.12.2026):* 65 durchgeführt, alle bestanden ([akzeptanztests.md](akzeptanztests.md)) |
| Qualität (NT) | 4 | 0. *Seit #29 (16.12.2026):* 4 durchgeführt (NT-01, 02, 04, 05), alle erfüllt ([Testläufe](testlaeufe.md#messung-der-qualitätsanforderungen-issue-29)) |

*Bis 06.12.2026 (vor #49):* ausgeführt waren nur die acht bestehenden Tests (TC-U-NAM-01
bis 03, TC-I-MOD-01 bis 05).

*Seit #49:* Die acht bestehenden Tests stehen mit unveränderten fachlichen Erwartungen in
`tests/test_module.py` und tragen die TC-IDs aus Abschnitt 6. Zwei von ihnen decken ihren
Testfall nur teilweise ab, weil ihre bisherigen Eingaben erhalten bleiben:

- TC-U-NAM-03 prüft `"  Mathematik  "` statt `"  Statistik  "`.
- TC-I-MOD-05 prüft zwei statt drei Module.

Die vollständige Fassung beider Testfälle war bis #8 offen. Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-5--modulverwaltung-nach-adr-004-issue-49).

*Seit #8:* TC-U-NAM-05 und TC-I-MOD-09 prüfen die Längengrenze (neues Verhalten).
TC-U-NAM-03 und TC-I-MOD-05 sind vollständig abgedeckt. TC-I-MOD-10 und TC-I-MOD-11 sind
neu: Sie prüfen für AC-01.10 und AC-01.2 den Zustand der Datenbank, den die Unit-Tests
nicht erfassen. Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-6--längengrenze-und-vollständige-modultests-issue-8).

*Seit #23:* TC-I-DB-01, 02 und 06 sind ausgeführt. Neu ergänzt sind TC-I-DB-07
(Persistenz der Module nach Schließen und erneutem Öffnen, verlangt in Issue #23),
TC-I-DB-08 (der Fremdschlüssel wirkt, nicht nur `PRAGMA foreign_keys` = 1) und
TC-I-ARC-02 (keine Netzwerkmodule, verlangt in Issue #23 für REQ-06.3). TC-I-DB-03 bis 05
bleiben bei #19, #21, #22 und #24. Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-7--datenbank-schema-und-persistenz-issue-23).

*Seit #50:* TC-U-DAU-01 bis 13 und TC-U-DAT-01 bis 10 sind unverändert aus Abschnitt 6.1
in `tests/test_aktivitaeten.py` umgesetzt und ausgeführt. Es wurden keine Testfälle
ergänzt. Dass bei ungültiger Dauer oder ungültigem Datum nichts gespeichert wird, prüft
erst TC-I-AKT-14 (#19). Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-8--prüfung-von-dauer-und-datum-issue-50).

*Seit #51:* TC-U-KW-01 bis 05 sind unverändert in `tests/test_kalenderwoche.py` umgesetzt
und ausgeführt. Neu ergänzt sind TC-U-KW-06 (AC-04.9 ist #51 zugeordnet, hatte aber keinen
Unit-Test), TC-U-KW-07 (die KW 52 aus AC-05.7 prüfte kein Testfall als Nummer) und
TC-U-KW-08 (Monatswechsel, Schaltjahr und ein 31.12., der zur KW 1 des Folgejahres
gehört; in #51 ausdrücklich verlangt). Sie verwenden nur die Regel E10 und enthalten keine
neue fachliche Entscheidung. Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-9--kalenderwochen-issue-51).

*Seit #19:* TC-I-AKT-01 bis 16 sind in `tests/test_aktivitaeten.py` umgesetzt und
ausgeführt. TC-I-AKT-01 und 16 prüfen den Modulnamen und die Summe von 75 Minuten per SQL,
weil die Lesemethoden des `AktivitaetRepository` erst mit #22 kommen. Neu ergänzt sind
TC-U-KAT-01 (die Konstante `KATEGORIEN` hatte keinen eigenen Testfall) und TC-I-DB-09
(Persistenz der Einträge, in #19 ausdrücklich verlangt; TC-I-DB-03 braucht zusätzlich
Wochenziele und bleibt bei #22). Die erste Überdeckungsmessung nach Abschnitt 9 steht in
[testlaeufe.md](testlaeufe.md#lauf-10--aktivität-speichern-issue-19).

*Seit #24:* TC-I-AKT-17, 18 und TC-I-DB-04 sind umgesetzt und ausgeführt. TC-I-AKT-17 prüft
die Summe von 45 Minuten per SQL (Lesemethoden mit #22). TC-I-AKT-18 ist mit einem zweiten
Vertreter von LOE-U1 konkretisiert (denselben Eintrag zweimal löschen). Neu ergänzt ist
TC-I-AKT-19: TC-I-AKT-17 löscht nur eine Lernaktivität mit Modul; TC-I-AKT-19 deckt das
Löschen eines Eintrags ohne Modul ab (Kombination LOE-G1 × MOD-G2 nach Abschnitt 5).
Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-12--aktivität-löschen-issue-24).

*Seit #21:* TC-U-ZIE-01 bis 08, TC-I-ZIE-01 bis 13 und TC-I-DB-05 sind in
`tests/test_wochenziele.py` und `tests/test_datenbank.py` umgesetzt und ausgeführt. Die
neun Kombinationen aus Wochenart und Aktion (Abschnitt 5) sind damit alle getestet.
TC-I-ZIE-11 verwendet alle sechs Eingaben aus AC-04.2. Neu ergänzt sind:

- TC-U-ZIE-09: ZIEL-G1 erlaubt führende Nullen (E19), aber kein Testfall prüfte das; wie
  TC-U-DAU-03 für die Dauer.
- TC-I-ZIE-14: die Klarstellung aus #24, dass das Löschen einer Aktivität die
  Wochenziele nicht verändert. Er ist vom vollständigen Persistenztest TC-I-DB-03 zu
  unterscheiden, der bei #22 bleibt.
- TC-I-ZIE-15: Wochen über den Jahreswechsel (KW 53/2026 und KW 1/2027, E10), in #21
  ausdrücklich verlangt.
- TC-I-DB-10: Persistenz nur der Ziele (AC-06.1, Teil Ziele, in #21 verlangt); wie
  TC-I-DB-07 und 09. TC-I-DB-03 prüft Module, Einträge und Ziele gemeinsam und bleibt
  bei #22.
- TC-I-DB-11: die CHECK-Bedingungen und der Primärschlüssel der Tabelle `wochenziel` am
  tatsächlich implementierten Schema, wie TC-I-DB-06 für `modul` und `aktivitaet`. Bisher
  waren sie nur in der Schemaprüfung 1 am Entwurf geprüft. Jeder Fall hat einen eigenen
  Montag, damit nicht der Primärschlüssel einen Fehler einer CHECK-Bedingung verdeckt.

*Entschieden am 07.12.2026:* TC-U-ZIE-09, TC-I-ZIE-14, TC-I-ZIE-15 und TC-I-DB-10 sowie
die Konkretisierung von TC-I-ZIE-11 sind bestätigt. TC-I-DB-03 bleibt bei #22. TC-I-DB-11
wurde danach auf meinen Auftrag ergänzt und ist mit seiner Gegenprobe (Lauf 14) am selben
Tag bestätigt. Die automatische Typumwandlung von SQLite (Text `'60'` wird als Zahl 60
gespeichert) prüft TC-I-DB-11 nicht; sie ist als bekannte technische Eigenschaft
übernommen.

Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-13--wochenziele-issue-21).

*Seit #22:* TC-I-UEB-01 bis 04, 10 bis 13 und TC-I-DB-03 sind in
`tests/test_wochenauswertung.py` und `tests/test_datenbank.py` umgesetzt und ausgeführt.
TC-I-UEB-04 prüft die leere Woche einmal ohne Einträge und einmal mit Einträgen direkt an
beiden Wochengrenzen der Nachbarwochen (So 08.11., Mo 16.11.). TC-I-UEB-13 prüft neben
dem Dienstag auch den Sonntag. TC-I-DB-03 prüft Module, Einträge und Ziele gemeinsam;
dabei liest es die Einträge mit `im_zeitraum_laden` und berechnet einmal die Übersicht,
nach der die Ziele unverändert sind. Neu ergänzt sind (Vorschlag von Claude Code,
*am 08.12.2026 von mir bestätigt*):

- TC-I-UEB-14: AC-05.5 ist #22 zugeordnet, hatte aber nur den Systemtest ST-04. Der
  Testfall prüft den Teil der Logik: Ein neuer Eintrag zählt bei der nächsten Berechnung
  mit, ohne die Verbindung neu zu öffnen. Die Anzeige ohne Neustart bleibt bei ST-04 (#26).
- TC-I-UEB-15: Einträge um den Jahreswechsel (E10), im Auftrag zu #22 ausdrücklich
  verlangt. TC-I-UEB-11 prüft nur KW und Sonntag, keine Einträge.
- TC-I-UEB-16 (*am 08.12.2026 auf meinen Auftrag ergänzt*): AC-07.1 verlangt nach dem
  Löschen „Übersicht Mathematik 45“. TC-I-AKT-17 prüft das nur per SQL; TC-I-UEB-16 prüft
  die Neuberechnung über `WochenuebersichtService` nach `AktivitaetService.loeschen`. Die
  ID des Eintrags stammt aus der Übersicht selbst. Bestätigung und Anzeige bleiben bei
  #26. Der Test bestand beim ersten Lauf, weil das Löschen seit #24 umgesetzt ist; die
  Gegenprobe steht in [testlaeufe.md](testlaeufe.md#lauf-16--neuberechnung-nach-dem-löschen-issue-22).
- TC-I-UEB-17 (*am 08.12.2026 auf meinen Auftrag ergänzt*): AC-01.4 verlangt nach dem
  Umbenennen, dass die bisherigen Einträge unter dem neuen Namen erscheinen. TC-I-AKT-16
  prüft das nur per SQL; TC-I-UEB-17 prüft es über `WochenuebersichtService` nach
  `ModulService.umbenennen`, bei der Lernzeit je Modul und beim Eintrag. Die Werte
  weichen bewusst von AC-01.4 ab („Mathematik“ mit 45 statt „Mathe“ mit 75 Minuten),
  weil der Test das Modul aus `setUp` nutzt; geprüft wird dieselbe Regel. Die Anzeige
  bleibt bei #25 und #26. Der Test bestand beim ersten Lauf; die Gegenproben stehen in
  [testlaeufe.md](testlaeufe.md#lauf-17--aktueller-modulname-nach-dem-umbenennen-issue-22).

Unit-Tests kommen mit #22 nicht hinzu, weil `berechnen` keine reine Funktion ist;
`fehlende_minuten_berechnen` (TC-U-VGL) gehört zu #52. Ergebnisse stehen in
[testlaeufe.md](testlaeufe.md#lauf-15--wochenübersicht-issue-22).

*Seit #52:* TC-U-VGL-01 bis 03 und TC-I-UEB-05 bis 09 sind in
`tests/test_wochenauswertung.py` umgesetzt und ausgeführt, ohne neue TC-ID. Die
Ziele werden über `WochenzielService.festlegen` in Stunden festgelegt. TC-I-UEB-06 lässt
die Lernzeit einer Woche schrittweise auf 179, 180, 181 und 200 Minuten wachsen.
TC-I-UEB-07 berechnet vor und nach dem Eintragen der Arbeit, wie es AC-04.5 beschreibt.
TC-I-UEB-08 prüft zusätzlich, dass KW 48 ihr eigenes Ziel behält (E9; Vorschlag von
Claude Code, *am 09.12.2026 von mir bestätigt*). Die Ergänzung entspricht AC-04.6 („Das
Ziel von KW 48 wird nicht übernommen“) und der Vorbedingung dieser Zeile („KW 48 hat
Ziel“); die Prüfungen für KW 49 bleiben unverändert. Geprüft wird in Minuten; die Anzeige („1:15
von 3:00“, „Ziel erreicht“, Hinweis ohne Ziel) bleibt bei TC-U-FMT-01 und den
Systemtests (#26). Ergebnisse und Gegenproben stehen in
[testlaeufe.md](testlaeufe.md#lauf-19--zielvergleich-issue-52).

## Änderungen

- **06.12.2026 (Issue #18):** Erste Fassung nach dem Feedback vom 04.12.2026, auf
  Grundlage der Testplanung vom 04.12.2026 und abgeglichen mit dem aktuellen Stand:
  Klassen aus `anforderungen.md` (NAME, DAU, DAT, MOD, ZIEL, VGL), 65 AC, Klassen und
  Methoden nach ADR-004, NFR-03 als REQ-06.3.
- **06.12.2026 (Issue #49):** TC-U-NAM-05 und TC-I-MOD-09 (Längengrenze, neues Verhalten)
  in der Issue-Zuordnung von #49 zu #8 verschoben, weil #49 das Verhalten nicht ändert.
  Teilweise Abdeckung von TC-U-NAM-03 und TC-I-MOD-05 durch die bestehenden Tests
  vermerkt. Stand der Ausführung in Abschnitt 12 aktualisiert.
- **06.12.2026 (Issue #8):** TC-I-MOD-10 (AC-01.10) und TC-I-MOD-11 (AC-01.2) ergänzt,
  weil für beide AC kein Test den gespeicherten Zustand prüfte. Kennzeichnung „nur
  teilweise“ bei TC-U-NAM-03 und TC-I-MOD-05 aufgehoben; Issue-Zuordnung von #8 und
  Abschnitt 12 aktualisiert.
- **06.12.2026 (Issue #23):** TC-I-DB-07, TC-I-DB-08 und TC-I-ARC-02 ergänzt, weil Issue
  #23 einen Persistenztest mit Modulen und einen automatischen Test auf Netzwerkimporte
  verlangt und TC-I-DB-01 nur den Schalter `PRAGMA foreign_keys`, nicht seine Wirkung
  prüft. Issue-Zuordnung von #23 und Abschnitt 12 aktualisiert.
- **06.12.2026 (Issue #50):** Stand der Ausführung in Abschnitt 12 aktualisiert
  (TC-U-DAU-01 bis 13, TC-U-DAT-01 bis 10). Die Testfälle selbst sind unverändert.
- **06.12.2026 (Issue #51):** TC-U-KW-06 bis 08 ergänzt (AC-04.9, KW 52, Monatswechsel,
  Schaltjahr, 31.12. in KW 1); Issue-Zuordnung von #51 und Abschnitt 12 aktualisiert.
- **07.12.2026 (Issue #19):** TC-U-KAT-01 und TC-I-DB-09 ergänzt; Issue-Zuordnung von
  #19 und Abschnitt 12 aktualisiert. TC-U-KAT-01 und TC-I-DB-09 am selben Tag von mir
  bestätigt. TC-I-AKT-14 um je einen Vertreter der übrigen sechs ungültigen Klassen von
  Datum und Dauer erweitert (keine neue TC-ID). Hinweis auf die durchgeführte
  Kontrollflussanalyse in Abschnitt 9 ergänzt.
- **07.12.2026 (Issue #24):** TC-I-AKT-19 ergänzt; TC-I-AKT-18 um einen zweiten Vertreter
  von LOE-U1 konkretisiert; Issue-Zuordnung von #24 und Abschnitt 12 aktualisiert.
- **07.12.2026 (Issue #21):** TC-U-ZIE-09, TC-I-ZIE-14, TC-I-ZIE-15 und TC-I-DB-10
  ergänzt; TC-I-ZIE-11 mit den Eingaben aus AC-04.2 konkretisiert; Issue-Zuordnung von #21
  und Abschnitt 12 aktualisiert. Am selben Tag die neuen Testfälle von mir bestätigt und
  TC-I-DB-11 (CHECK-Bedingungen der Tabelle `wochenziel`) ergänzt; TC-I-DB-11 danach
  ebenfalls bestätigt.
- **08.12.2026 (Issue #22):** TC-I-UEB-14 (AC-05.5, Logik) und TC-I-UEB-15 (Jahreswechsel)
  als Vorschlag ergänzt; Issue-Zuordnung von #22 und Abschnitt 12 aktualisiert. Am selben
  Tag TC-I-UEB-14 und 15 von mir bestätigt und TC-I-UEB-16 (AC-07.1, Neuberechnung nach
  dem Löschen) auf meinen Auftrag ergänzt. Danach den veralteten Kopf („Stand 06.12.2026“)
  auf 08.12.2026 aktualisiert, mit Verweis auf Abschnitt 12 statt einer Aufzählung (alter
  Wortlaut als historischer Stand erhalten), und den überholten Vermerk „Bestätigung steht
  aus“ bei TC-I-UEB-14 und 15 entfernt. Testfälle und Zahlen in Abschnitt 12 unverändert
  (geprüft: Unit 52/47, Integration 74/69, System 10/0, Abnahme 65/0). Danach auf meinen
  Auftrag TC-I-UEB-17 (AC-01.4, aktueller Modulname nach dem Umbenennen) ergänzt;
  Issue-Zuordnung von #22 und Abschnitt 12 aktualisiert (Integration 75 geplant,
  70 ausgeführt).
- **09.12.2026 (Issue #52):** TC-U-VGL-01 bis 03 und TC-I-UEB-05 bis 09 umgesetzt und
  ausgeführt; TC-I-UEB-08 um die Prüfung ergänzt, dass KW 48 ihr Ziel behält
  (Vorschlag). Kopf, Issue-Zuordnung von #52 und Abschnitt 12 aktualisiert
  (Unit 52 geplant, 50 ausgeführt; Integration 75 geplant, 75 ausgeführt). Keine neue
  TC-ID. Am selben Tag die Ergänzung von TC-I-UEB-08 von mir bestätigt; den Vermerk
  „Bestätigung steht aus“ entfernt.
- **09.12.2026 (Issue #25):** Auf meinen Auftrag Oberflächentests ergänzt: Abschnitt 6.2a
  mit TC-I-OBF-01 bis 24 (Ansichten, `Hauptfenster`, `main`, `dialoge`), Hinweis in
  Abschnitt 2, dass sie System- und Abnahmetest nicht ersetzen, getrennter
  Überdeckungsbericht für Oberfläche und `main` in Abschnitt 9, Issue-Zuordnung von #25
  und Abschnitt 12 aktualisiert. TC-U-FMT-02 ist ausgeführt. Die Testfälle hat Claude Code
  vorgeschlagen und umgesetzt; *am 09.12.2026 von mir akzeptiert*. Der bisherige
  Wortlaut bleibt stehen.
- **09.12.2026 (Issue #25, persönliche Prüfung):** Die Testfälle TC-I-OBF-01 bis 24 und
  TC-U-FMT-02 von mir akzeptiert; den Vermerk „ihre Bestätigung durch mich ist offen“
  im Eintrag darüber entsprechend ersetzt. Meine Bedienprüfung mit elf Prüfpunkten steht
  in den [Testläufen, Lauf 21](testlaeufe.md#eigener-kontrolllauf-und-persönliche-bedienprüfung-09122026-nach-meinen-angaben);
  sie ersetzt die System- und Abnahmetests (Abschnitt 2) nicht.
- **09.12.2026 (Issue #26):** TC-U-FMT-01 ausgeführt; TC-U-FMT-03 und 04 und
  TC-I-OBF-25 bis 52 (Wochenübersicht, Wochenwechsel, Wochenziel, Löschen) ergänzt und
  ausgeführt; TC-I-OBF-19 (drei Bereiche, Wochenknöpfe) und TC-I-OBF-22 (vier Services)
  an #26 angepasst, der bisherige Wortlaut bleibt stehen. Kopf, Issue-Zuordnung von #25
  und #26, dritter Überdeckungsbericht in Abschnitt 9 und Abschnitt 12 aktualisiert
  (Unit 54 geplant, 54 ausgeführt; Integration 127 geplant, 127 ausgeführt). Die
  Testfälle hat Claude Code vorgeschlagen und umgesetzt; die Bestätigung durch mich ist
  offen. TC-I-OBF-52 ist nach der Implementierung ergänzt worden (siehe Testläufe).
- **09.12.2026 (Issue #26, nach der Prüfung durch ChatGPT und mich):** Die 31 neuen
  Testmethoden von #26 von mir akzeptiert; den Vermerk „Bestätigung durch mich ist offen“
  in Abschnitt 6.2a als früheren Stand gekennzeichnet. Auf meinen Auftrag TC-I-OBF-53
  für AC-04.9 ergänzt (Ziel einer künftigen Woche beim späteren Start, Ziel der Vorwoche
  bleibt); er ist **nach** der Implementierung entstanden und bestand sofort, eine
  Gegenprobe steht in den Testläufen (Lauf 23). Abschnitt 12: Integration 128 geplant,
  128 ausgeführt.
- **10.12.2026 (Issue #74):** TC-U-FMT-05 und 06 (Abschnitt 6.1) und TC-I-OBF-54 bis 81
  (Abschnitt 6.2a) ergänzt und ausgeführt; Hinweis, dass diese Tests keine gestalterische
  Qualität und keine Bedienprüfung nachweisen. TC-I-OBF-79 ist nach der Sichtprüfung der
  Bildschirmfotos entstanden, TC-I-OBF-81 nach der Überdeckungsmessung (siehe Testläufe).
  Kopf, Issue-Zuordnung (#74) und Abschnitt 12 aktualisiert (Unit 56 geplant,
  56 ausgeführt; Integration 156 geplant, 156 ausgeführt). Kein bestehender Testfall
  geändert. Die Testfälle hat Claude Code vorgeschlagen und umgesetzt; die Bestätigung
  durch mich ist offen.
- **10.12.2026 (Issue #74, Fortschrittsbalken):** TC-I-OBF-82 ergänzt: Der Balken war nach
  einer Aktualisierung in einem anderen Bereich nur 240 Pixel lang (Befund aus der
  Prüfung der Bildschirmfotos). Der Test entstand vor der Korrektur und schlug zuerst fehl
  (siehe Testläufe, Lauf 25). Issue-Zuordnung (#74) und Abschnitt 12 aktualisiert
  (Integration 157 geplant, 157 ausgeführt). Vorschlag von Claude Code; die Bestätigung
  durch mich ist offen.
- **16.12.2026 (Issue #30):** Ausführungsstand in Abschnitt 12 nachgetragen: Abnahme 65
  von 65 (#28), Qualität 4 von 4 (#29); Systemtests nicht als eigene Abläufe
  protokolliert, ihre AC in den Abnahmetests geprüft. Die bisherigen Werte „0“ bleiben als
  Verlauf stehen. Verweis auf den Testbericht in Abschnitt 11; Kopf aktualisiert
  (bisheriger Wortlaut als Verlauf erhalten). Testfälle unverändert.
- **16.12.2026 (#74, Bestätigung):** Meine fachliche Bestätigung von TC-U-FMT-05, 06 und
  TC-I-OBF-54 bis 82 (ohne Änderung) unter der Einleitung der Testfälle zu #74 und in
  Abschnitt 12 vermerkt; Kopf aktualisiert (bisheriger Wortlaut als Verlauf erhalten).
  Testfälle unverändert.
