# Testbericht – Lernzeit-Tracker

**Stand:** 16.12.2026 (Issue #30). Der Bericht fasst die **tatsächlich ausgeführten**
Prüfungen zusammen. Einzelheiten mit Befehl, Konsolenausgabe, Datum und Programmstand
stehen in den Quelldokumenten:

- [testlaeufe.md](testlaeufe.md): automatisierte Läufe, Überdeckung, Ruff, Schemaprüfung,
  Qualitätsmessungen;
- [akzeptanztests.md](akzeptanztests.md): Abnahmeprotokoll der 65 Akzeptanzkriterien;
- [testkonzept.md](testkonzept.md): geplante Testfälle, Teststufen und Verfahren;
- [qualitaetsanforderungen.md](../requirements/qualitaetsanforderungen.md) und
  [traceability.md](../traceability.md).

Hier stehen keine geschätzten Werte. Wo ein Nachweis fehlt oder nur teilweise vorliegt,
steht das in [Abschnitt 10](#10-bekannte-einschränkungen-und-offene-nachweise).

## 1. Zusammenfassung

| Prüfung | Umfang | Ergebnis | Nachweis |
|---|---|---|---|
| Unit-Tests (TC-U) | 56 Testfälle | alle bestanden | [Abschnitt 4](#4-unit--und-integrationstests) |
| Integrationstests (TC-I), davon 82 Oberflächentests (TC-I-OBF) | 157 Testfälle | alle bestanden | [Abschnitt 4](#4-unit--und-integrationstests) |
| Automatisierte Tests gesamt | 213 Testmethoden | 213 von 213 bestanden, 0 fehlgeschlagen, 0 übersprungen (zuletzt am 16.12.2026 auf `63eb065`) | [Abschnitt 4.3](#43-kontrolllauf-für-diesen-bericht-16122026) |
| Architekturtests | 4 Testmethoden (in den 213 enthalten) | 4 von 4 bestanden, 0 Verstöße | [Abschnitt 4](#4-unit--und-integrationstests) |
| Überdeckung `logik/`, `speicherung/`, `datenobjekte.py` | 257 Anweisungen, 52 Zweige | C0 100 %, C1 100 % | [Abschnitt 5](#5-überdeckung) |
| Überdeckung alle Dateien in `src/` | 1077 Anweisungen, 156 Zweige | C0 1076/1077, C1 155/156 | [Abschnitt 5](#5-überdeckung) |
| Statische Prüfung mit Ruff 0.17.6 | 45 Dateien in `src/` und `tests/`, 3 Hilfsskripte | `All checks passed!` | [Abschnitt 6](#6-statische-prüfung-mit-ruff) |
| Abnahmetests (AT) | 65 Akzeptanzkriterien | 65 von 65 bestanden, 0 nicht bestanden | [Abschnitt 7](#7-abnahmetests) |
| Qualitätsmessungen (NT) | NFR-01, NFR-02, NFR-04, NFR-05 | alle vier erfüllt; NFR-03 entfällt | [Abschnitt 8](#8-qualitätsmessungen) |
| Gefundene Fehler | – | kein Fehler in Abnahme und Messung; Befunde während der Entwicklung im jeweiligen Issue behoben; kein Bug-Issue | [Abschnitt 9](#9-gefundene-fehler-und-befunde) |

## 2. Testgegenstand und Testumgebung

| Merkmal | Wert |
|---|---|
| Testgegenstand | Lernzeit-Tracker, Desktop-Anwendung mit Tkinter und SQLite |
| Programmstand der Abnahmetests | `cf575d9` (11. bis 14.12.2026) |
| Programmstand der Qualitätsmessungen | `f9fddde` (15. und 16.12.2026) |
| Programmstand des Kontrolllaufs für diesen Bericht | `63eb065` (`main` nach PR #79, 16.12.2026) |
| Änderungen am Programm zwischen diesen Ständen | keine: `git log cf575d9..63eb065 -- src tests` ist leer; dazwischen wurden nur Dokumentation und Hilfsskripte geändert |
| Release-Tag | `v0.9` und `v1.0` sind noch nicht gesetzt (#34); die Stände sind deshalb mit dem Commit angegeben. *Seit 16.12.2026:* `v0.9` ist auf `f2b54e7` gesetzt; `v1.0` ist für den Abgabestand vorgesehen (#34) |
| Rechner | Windows 11 Home 10.0.26300; Intel Core i5-1035G4, 7,8 GB RAM, SSD (Angaben aus der Messung zu #29) |
| Software | Python 3.9.1, Tk 8.6, SQLite 3.33.0, `unittest` (Standardbibliothek), coverage.py 7.10.7, Ruff 0.17.6 |
| Testdaten | automatisierte Tests: SQLite im Arbeitsspeicher (`":memory:"`) oder temporäre Dateien; Abnahme und Messungen: eigene Testkopien außerhalb des Projektordners mit eigener `lernzeit.db`. Die eigene `lernzeit.db` im Projektordner wurde für keine Prüfung benutzt (Zeitstempel 10.12.2026, 17:13:17, am 16.12.2026 unverändert). |

## 3. Wer hat was geprüft?

Die Prüfungen haben drei verschiedene Arten. Die Trennung gilt für den ganzen Bericht.

| Art | Bedeutung | Beispiele in diesem Bericht |
|---|---|---|
| **Automatisiert** | Prüfung durch Programme ohne menschliches Urteil: `unittest`, coverage.py, Ruff. Das Ergebnis ist die Konsolenausgabe. | 213 Tests, Überdeckung, Ruff |
| **KI-gestützt** | Claude Code hat auf meinem Windows-PC Befehle ausgeführt, Skripte geschrieben oder die App per Skript bedient und die Ausgabe protokolliert. Das ist **keine** Prüfung durch einen Menschen. | die meisten Läufe in `testlaeufe.md`, die technische Messung zu NFR-02, der Architekturtest zu NFR-05, die schreibgeschützte Kontrolle der Datenbank zu NFR-04, der Kontrolllauf in Abschnitt 4.3 |
| **Persönlich** | Ich selbst habe bedient, gemessen oder geprüft und das Urteil gefällt. Claude Code hat meine Angaben nur eingetragen; die Konsolenausgabe meiner eigenen Läufe ist nicht abgelegt. | alle 65 Abnahmetests, NFR-01 mit drei Testpersonen, Stoppuhr zu NFR-02, NFR-04, Konstruktor-Prüfung zu NFR-05, eigene Kontrollläufe |

ChatGPT hat bei mehreren Prüfungen Anleitungen gegeben und Ergebnisse mit mir
ausgewertet, aber selbst nichts ausgeführt (siehe [KI-Nutzung](../ki-nutzung.md)).

## 4. Unit- und Integrationstests

Alle automatisierten Tests stehen in `tests/` und laufen mit
`py -3.9 -m unittest discover -s tests -t . -v`. Sie wurden nach dem Test-First-Prinzip
je Issue geschrieben ([Testkonzept, Abschnitt 3](testkonzept.md#3-test-first-je-issue)).
Ausnahmen, bei denen ein Test erst nach dem Code entstand (zum Beispiel TC-I-OBF-53 und
TC-I-OBF-81), sind in den Testläufen einzeln genannt.

### 4.1 Unit-Tests (TC-U)

Reine Funktionen ohne Datenbank: 56 von 56 geplanten Testfällen ausgeführt und bestanden
([Testkonzept, Abschnitt 12](testkonzept.md#12-umfang-und-stand)).

| Gruppe | Testfälle | Prüfgegenstand |
|---|---|---|
| TC-U-NAM | 6 | Modulnamen (leer, Leerzeichen, Länge 50/51) |
| TC-U-DAU | 13 | Dauer (Grenzen 0, 1, 1440, 1441; Text, Kommazahl) |
| TC-U-DAT | 10 | Datum (Format TT.MM.JJJJ, Zukunft, ungültige Tage, Schaltjahr) |
| TC-U-KW | 8 | Kalenderwoche nach ISO 8601, KW 53 und Jahreswechsel |
| TC-U-KAT | 1 | genau vier Kategorien |
| TC-U-ZIE | 9 | Wochenziel in Stunden (1 bis 168) |
| TC-U-VGL | 3 | fehlende Minuten zum Ziel |
| TC-U-FMT | 6 | Formatierung der Anzeige |

### 4.2 Integrationstests (TC-I)

Services mit Repositories und echter SQLite-Datenbank, Datenbankschema, Architektur und
Oberfläche: 157 von 157 geplanten Testfällen ausgeführt und bestanden.

| Gruppe | Testfälle | Prüfgegenstand |
|---|---|---|
| TC-I-MOD | 11 | Modulverwaltung (REQ-01) |
| TC-I-AKT | 19 | Aktivitäten speichern und löschen (REQ-02, REQ-03, REQ-07) |
| TC-I-ZIE | 15 | Wochenziele (REQ-04) |
| TC-I-UEB | 17 | Wochenübersicht und Zielvergleich (REQ-04.3, REQ-05) |
| TC-I-DB | 11 | Schema, Bedingungen, Fremdschlüssel, Persistenz (REQ-06) |
| TC-I-ARC | 2 | Schichtenregeln (NFR-05) und keine Netzwerkmodule (REQ-06.3) |
| TC-I-OBF | 82 | Oberfläche und `main` mit Tkinter (ab #25) |

Die Oberflächentests prüfen messbare Eigenschaften (Inhalte, Zustände, Größen). Sie
weisen nicht nach, dass die Oberfläche gut aussieht oder gut zu bedienen ist; das prüfen
nur die persönlichen Prüfungen ([Testkonzept, Abschnitt 2](testkonzept.md#2-teststufen)).

### 4.3 Kontrolllauf für diesen Bericht (16.12.2026)

KI-gestützt: von Claude Code am 16.12.2026 zwischen 16:49 und 16:50 Uhr auf `63eb065`
(Branch `testbericht-30`, noch ohne Änderungen) ausgeführt.

```text
$ py -3.9 -m unittest discover -s tests -t . -v
...
----------------------------------------------------------------------
Ran 213 tests in 42.117s

OK

$ py -3.9 -m unittest tests.test_architektur -v
...
Ran 4 tests in 0.226s

OK
```

213 Zeilen enden mit `... ok`; keine endet mit `FAIL`, `ERROR` oder `skipped`. Die
Laufzeit ist länger als in früheren Läufen (zum Beispiel 23,452 s in Lauf 26); die Zahl
und das Ergebnis der Tests sind gleich.

| Testdatei | Testmethoden | | Testdatei | Testmethoden |
|---|---|---|---|---|
| `test_aktivitaeten` | 39 | | `test_kalenderwoche` | 8 |
| `test_wochenziele` | 24 | | `test_modul_ansicht` | 8 |
| `test_wochenauswertung` | 20 | | `test_navigation` | 8 |
| `test_aktivitaet_ansicht` | 19 | | `test_bausteine` | 7 |
| `test_module` | 19 | | `test_wochenziel_ansicht` | 7 |
| `test_wochenuebersicht_ansicht` | 13 | | `test_formatierung` | 6 |
| `test_datenbank` | 11 | | `test_gestaltung` | 6 |
| `test_hauptfenster` | 10 | | `test_architektur` | 4 |
| `test_dialoge` | 2 | | `test_main` | 2 |

Mehrere Testfälle sind in einer Methode zusammengefasst (zum Beispiel TC-I-AKT-08/09/10),
und die beiden Architekturtests haben je eine Selbstprüfung. Deshalb weicht die Zahl der
Methoden (213) von der Zahl der Testfälle ab.

**Frühere Gesamtläufe mit 213 Tests:** [Lauf 25](testlaeufe.md#lauf-25--korrektur-des-fortschrittsbalkens-und-abschlussprüfung-issue-74)
(10.12.2026, KI-gestützt), [Lauf 26](testlaeufe.md#lauf-26--readme-prüfung-issue-27)
(10.12.2026, KI-gestützt: frische Kopie, frische virtuelle Umgebung und Projekt) und mein
eigener Kontrolllauf zu #27 am 10.12.2026 (persönlich, 213 von 213 in 20,299 s).

### 4.4 Abschlusskontrolle vor v1.0 (16.12.2026, #34)

Auf `f2b54e7` (Tag `v0.9`, `src/` und `tests/` unverändert seit `cf575d9`): 213 von 213
Tests in 28,181 s, `OK`, nichts übersprungen; Ruff für `src tests` und die drei Skripte in
`werkzeuge/` ohne Befunde; keine Leerzeichenfehler; 782 Links und Anker ohne Fehler. Der
Lauf ist von Claude Code ausgeführt ([Lauf 27](testlaeufe.md#lauf-27--abschlusskontrolle-vor-v10-issue-34)). Bewertung und
Einschränkungen in Abschnitt 10 und 11 bleiben unverändert.

## 5. Überdeckung

coverage.py 7.10.7, Befehle nach [Testkonzept, Abschnitt 9](testkonzept.md#9-white-box-tests-und-überdeckung).
KI-gestützt gemessen am 16.12.2026 ab 16:50 Uhr auf `63eb065` (`Ran 213 tests`, `OK`):

| Bereich | C0 (Anweisungen) | C1 (Zweige) |
|---|---|---|
| Logik, Speicherung, Datenobjekte | 257 von 257 = 100 % | 52 von 52 = 100 % |
| Oberfläche und `main` | 819 von 820 = 99,88 % | 103 von 104 = 99,04 % |
| alle Dateien in `src/` | 1076 von 1077 = 99,91 % | 155 von 156 = 99,36 % |

Die Werte sind gleich wie in Lauf 24 und Lauf 25 (10.12.2026). Die Messdaten liegen nicht
im Repository.

**Nicht ausgeführte Stelle:** nur `src/main.py`, Zeile 65: der Aufruf `main()` unter
`if __name__ == "__main__":` und der zugehörige Zweig. Diese Zeile läuft nur beim echten
Start der Anwendung; die Tests rufen `main()` direkt auf. Beim echten Start ist sie in den
Abnahmetests und bei der README-Prüfung ausgeführt worden.

**Grenzen:** 100 % Überdeckung zeigen nur, dass jede Anweisung und jeder Zweig mindestens
einmal ausgeführt wurde, nicht, dass jede Eingabe richtig behandelt wird. Die Testfälle
dafür stammen aus Äquivalenzklassen und Grenzwerten
([Testkonzept, Abschnitt 4](testkonzept.md#4-äquivalenzklassen-und-grenzwerte)).

**Manuelle Kontrollflussanalyse:** Für `dauer_pruefen` und `AktivitaetService.eintragen`
sind Kontrollflussgraph, C0, C1 und die Mehrfachbedingung „Lernen ohne Modul“ am
07.12.2026 dokumentiert
([Testläufe](testlaeufe.md#kontrollflussanalyse-manuell-testkonzept-abschnitt-9)). Die
Graphen habe ich mit ChatGPT erarbeitet; die dokumentierte Fassung hat Claude Code aus dem
Code abgeleitet. Mein eigener Abgleich ist noch offen (Abschnitt 10).

## 6. Statische Prüfung mit Ruff

Ruff 0.17.6 mit den Einstellungen aus `ruff.toml` (Regeln E, F, I, W; Zeilenlänge 79).
KI-gestützt am 16.12.2026 auf `63eb065`:

| Befehl | Geprüfte Dateien | Ergebnis |
|---|---|---|
| `py -3.9 -m ruff check src tests` | 45 | `All checks passed!` |
| `py -3.9 -m ruff check werkzeuge/bilder_erzeugen.py werkzeuge/nfr02_testdaten.py werkzeuge/nfr02_messung.py` | 3 | `All checks passed!` |

Die Hilfsskripte in `werkzeuge/` gehören nicht zur Anwendung; Ruff prüft sie nur, wenn
sie ausdrücklich genannt werden. Seit dem ersten Lauf (5 Befunde zur Formatierung,
[Ruff-Lauf 1](testlaeufe.md#ruff-lauf-1--erster-lauf-auf-dem-vorhandenen-code)) ist jeder
Befund vor dem Pull Request korrigiert worden; die 26 Ruff-Läufe stehen im Abschnitt
[Statische Prüfung mit Ruff](testlaeufe.md#statische-prüfung-mit-ruff).

Code-Reviews durch Claude Code (KI-gestützt) sind für #52, #25, #26 und #74 in den
Testläufen protokolliert (Lauf 20 bis 24); für #74 ausdrücklich mit der Checkliste aus dem
[Coding-Standard](../coding-standard.md), Abschnitt 13. Ein vollständiges persönliches
Code-Review habe ich nicht vorgenommen (Abschnitt 10).

## 7. Abnahmetests

Persönlich durchgeführt vom 11. bis 14.12.2026 auf `cf575d9` in einer eigenen Testkopie
(Protokoll: [akzeptanztests.md](akzeptanztests.md)). Je Akzeptanzkriterium gibt es genau
einen Abnahmetest. Feste Daten wie „Heute ist der 02.12.2026“ wurden gleichwertig auf das
echte Datum umgerechnet; die Umrechnung steht im Protokoll (Abschnitt 2.2).

| Anforderung | Akzeptanzkriterien | bestanden | nicht bestanden |
|---|---|---|---|
| REQ-01 Module | 12 | 12 | 0 |
| REQ-02 Aktivitäten | 12 | 12 | 0 |
| REQ-03 Modulzuordnung | 4 | 4 | 0 |
| REQ-04 Wochenziel | 22 | 22 | 0 |
| REQ-05 Wochenübersicht | 8 | 8 | 0 |
| REQ-06 Speicherung und Offline-Nutzung | 5 | 5 | 0 |
| REQ-07 Eintrag löschen | 2 | 2 | 0 |
| **gesamt** | **65** | **65** | **0** |

- AC-04.3 war zunächst aus einer früheren persönlichen Prüfung übernommen und wurde am
  14.12.2026 nachgetestet; seitdem ist kein Ergebnis mehr übernommen.
- AT-AC-03.3 wurde nach einer versehentlich falschen Eingabe (Dauer 45 statt 30) mit der
  vorgeschriebenen Eingabe wiederholt; gewertet ist der korrekte Durchlauf.
- AC-06.5 (Offline-Nutzung) ist automatisiert nur indirekt abgedeckt (TC-I-ARC-02); die
  Abnahme erfolgte mit ausgeschaltetem Netzwerk.
- Da kein Test fehlschlug, waren keine Bug-Issues und keine Wiederholungen nach einer
  Korrektur nötig.

## 8. Qualitätsmessungen

Gemessen am 15. und 16.12.2026 auf `f9fddde` in vier Testkopien (Protokoll:
[Testläufe, Messung der Qualitätsanforderungen](testlaeufe.md#messung-der-qualitätsanforderungen-issue-29);
Anforderungen: [qualitaetsanforderungen.md](../requirements/qualitaetsanforderungen.md)).
Die Urteile habe ich selbst gefällt.

| NT | NFR | erfüllt, wenn | Gemessen | Art | Urteil |
|---|---|---|---|---|---|
| NT-01 | NFR-01 Bedienbarkeit | alle drei Personen ≤ 60 s | P1 5,30 s, P2 6,30 s, P3 6,71 s | persönlich | erfüllt |
| NT-02 | NFR-02 Antwortzeit | jede Messung ≤ 2 s | technisch höchstens 0,239 s (A) und 0,029 s (B); Stoppuhr A alle unter 1,0 s, B alle deutlich unter 2,0 s | KI-gestützt und persönlich | erfüllt |
| NT-04 | NFR-04 Wiederherstellbarkeit | 5 von 5 Einträgen vorhanden | 5 von 5 | persönlich; Kontrolle der Datenbank KI-gestützt | erfüllt |
| NT-05 | NFR-05 Modularität | 0 Verstöße | TC-I-ARC-01 0 Verstöße; Konstruktor-Prüfung K1 bis K7 ohne Abweichung | KI-gestützt und persönlich | erfüllt |
| – | NFR-03 | – | entfällt; die Offline-Nutzung ist REQ-06.3 und mit AT-AC-06.5 abgenommen | – | – |

### 8.1 NT-01 – drei Testpersonen

Drei anonyme Testpersonen nach einer kurzen Einführung; das Modul „Mathematik“ war vorab
über eine vorbereitete Datenbank (`vorlage.db`) angelegt. Stoppuhr ab dem Klick auf
„Aktivität eintragen“ bis zum sichtbaren Eintrag in der Liste. Alle drei Versuche gelangen
ohne Probleme.

### 8.2 NT-02 – Antwortzeit mit 1.000 Einträgen

Testdaten mit `werkzeuge/nfr02_testdaten.py`: genau 1.000 Einträge über den echten
`AktivitaetService.eintragen`. Variante A: alle in KW 50 (ungünstigster Fall, 30.460
Minuten in einer Woche). Variante B: verteilt über 52 Wochen, davon 19 in KW 50.
Gemessen wurde mit `werkzeuge/nfr02_messung.py` der Wochenwechsel KW 51 → KW 50 bei
geöffneter Wochenübersicht, vom Auslösen des Knopfs bis Tk alles gezeichnet hat.

Einzelwerte in Sekunden (gültige Läufe vom 15.12.2026):

| Messung | Variante | 1 | 2 | 3 | 4 | 5 | höchstens |
|---|---|---|---|---|---|---|---|
| **Wochenwechsel KW 51 → KW 50** | A | 0,239 | 0,139 | 0,145 | 0,141 | 0,118 | **0,239** |
| | B | 0,022 | 0,022 | 0,029 | 0,025 | 0,029 | **0,029** |
| Zusatz: Start bis gezeichnetes Fenster | A | 0,544 | 0,682 | 0,575 | 0,638 | 0,594 | 0,682 |
| | B | 0,452 | 0,448 | 0,347 | 0,365 | 0,347 | 0,452 |
| Zusatz: Reiterwechsel zur Wochenübersicht | A | 0,160 | 0,149 | 0,148 | 0,155 | 0,137 | 0,160 |
| | B | 0,072 | 0,075 | 0,064 | 0,068 | 0,072 | 0,075 |

**Verworfene Läufe** (als ungültig aufbewahrt, nicht gewertet):

| Lauf | Grund | Folge |
|---|---|---|
| 15.12.2026, 20:43 (A und B) | Fehler im Messskript: gemessen wurde KW 52 → KW 51 zwischen zwei leeren Wochen; erkannt an der eingebauten Kontrolle | Skript korrigiert und neu gemessen. Die Startmessung dieses Laufs war nicht betroffen; der erste Start nach dem Anlegen der Testkopie dauerte 2,470 s. Der Start gehört nicht zu NFR-02. |
| 15.12.2026, 20:44:23 (B) | Fehler in den Testdaten: jede Woche hatte nur eine Kategorie | Testdatenskript korrigiert, B neu erzeugt und gemessen |

**Stoppuhr-Gegenprobe** (persönlich, je 5 Durchläufe): Variante A am 15.12.2026 alle
unter 1,0 s, Variante B am 16.12.2026 alle deutlich unter 2,0 s. Einzelwerte mit
Nachkommastellen habe ich nicht notiert.

**Entscheidung T-3** (15.12.2026, von mir): Auf einen Index für `aktivitaet.datum` wird
vorerst verzichtet, weil alle gültigen Hauptmessungen deutlich unter 2 s liegen
([Datenmodell](../design/datenmodell.md#technische-entscheidungen)).

### 8.3 NT-04 – Prozessabbruch nach dem Speichern

Fünf Versuche (Dauer 11 bis 15 Minuten): Eintrag gespeichert, Prozess im
Windows-Task-Manager beendet, App neu gestartet. Alle fünf Einträge waren vorhanden und
unverändert. Eine schreibgeschützte Kontrolle der Datenbank fand genau diese fünf Einträge;
`PRAGMA integrity_check` ergab `ok`.

### 8.4 NT-05 – Modularität

TC-I-ARC-01 meldet 0 Verstöße gegen die Importregeln. Die Konstruktor-Prüfung nach der
Review-Checkliste und ADR-004 (K1 bis K7) habe ich am 16.12.2026 selbst durchgeführt:
alle erfüllt, keine Abweichungen.

### 8.5 Grenzen der Messung

- Alle Messungen fanden auf einem Rechner statt; andere Rechner sind nicht gemessen.
- Die Stoppuhr ist etwa auf ±0,3 s genau; für die Grenze von 2 s reicht das.
- NT-01 misst drei Personen; Alter, Vorwissen und Wortlaut der Einführung sind nicht
  protokolliert.
- NT-04 prüft nur den Abbruch über den Task-Manager, nicht Stromausfall oder Fehler des
  Datenträgers (so in NFR-04 festgelegt).
- Rohdaten, Testdatenbanken und die gemessenen Skriptfassungen liegen mit
  SHA-256-Prüfsummen in einer Sicherung außerhalb des Repositorys.

## 9. Gefundene Fehler und Befunde

**In den Abnahmetests und Qualitätsmessungen wurde kein Fehler gefunden.** Deshalb gibt
es kein Issue mit dem Label `bug`.

Während der Entwicklung haben Tests, Ruff, Reviews und Sichtprüfungen Befunde
aufgedeckt. Sie wurden im jeweiligen Issue vor dem Merge behoben; ein eigenes Bug-Issue
war dafür nicht nötig. Die wichtigsten Befunde (Spalte „Behoben in“ mit Link auf das
GitHub-Issue):

| Befund | Gefunden durch | Behoben in | Nachweis |
|---|---|---|---|
| 5 Formatierungs- und Importbefunde im ersten Code | Ruff-Lauf 1 | [#17](https://github.com/Aboode24/lernzeit-tracker/issues/17) | [Ruff-Lauf 1](testlaeufe.md#ruff-lauf-1--erster-lauf-auf-dem-vorhandenen-code) |
| Docstring entsprach nicht dem Standard | Ruff | [#24](https://github.com/Aboode24/lernzeit-tracker/issues/24) | [Ruff-Lauf 11](testlaeufe.md#ruff-lauf-11--aktivität-löschen-issue-24) |
| Testverbindung wurde bei einem Testabbruch nicht geschlossen (Testcode) | Review | [#22](https://github.com/Aboode24/lernzeit-tracker/issues/22) | [Lauf 18](testlaeufe.md#lauf-18--gesamtlauf-nach-der-review-korrektur-in-test_datenbankpy-issue-22) |
| Spaltenkopf „Modulname“ hob sich kaum ab | grafische Prüfung (KI-gestützt) | [#25](https://github.com/Aboode24/lernzeit-tracker/issues/25) | [Lauf 21](testlaeufe.md#lauf-21--oberfläche-für-module-und-aktivitäten-issue-25) |
| Importreihenfolge und zu lange Zeilen | Ruff | [#26](https://github.com/Aboode24/lernzeit-tracker/issues/26) | [Ruff-Lauf 21](testlaeufe.md#ruff-lauf-21--oberfläche-für-wochenübersicht-wochenziel-und-löschen-issue-26) |
| Abgeschnittene Texte und Listen ohne sichtbare Zeile in der Mindestgröße | Sichtprüfung der Bildschirmfotos; danach Test TC-I-OBF-79 | [#74](https://github.com/Aboode24/lernzeit-tracker/issues/74) | [Lauf 24](testlaeufe.md#lauf-24--professionelles-und-modernes-ui-design-issue-74) |
| Ungenutzter Zweig, fehlende Docstring-Abschnitte, Zahlen ohne Konstante | Code-Review mit Checkliste (KI-gestützt) | [#74](https://github.com/Aboode24/lernzeit-tracker/issues/74) | [Lauf 24](testlaeufe.md#lauf-24--professionelles-und-modernes-ui-design-issue-74) |
| Fortschrittsbalken nur 240 Pixel lang, wenn die Übersicht im Hintergrund aktualisiert wurde | meine Prüfung der Bildschirmfotos; danach Test TC-I-OBF-82 | [#74](https://github.com/Aboode24/lernzeit-tracker/issues/74) | [Lauf 25](testlaeufe.md#lauf-25--korrektur-des-fortschrittsbalkens-und-abschlussprüfung-issue-74) |
| Zwei Fehler im Messwerkzeug (falsche Wochenrichtung, nur eine Kategorie je Woche) | eingebaute Kontrollen der Skripte | [#29](https://github.com/Aboode24/lernzeit-tracker/issues/29) | [Abschnitt 8.2](#82-nt-02--antwortzeit-mit-1000-einträgen) |

Die erwarteten roten Läufe beim Test-First-Vorgehen (Red) sind keine Fehler im Programm
und sind hier nicht aufgeführt; sie stehen in den Testläufen.

## 10. Bekannte Einschränkungen und offene Nachweise

**Offene Nachweise** (nicht erledigt):

| Punkt | Stand | Issue |
|---|---|---|
| Systemtests ST-01 bis ST-10 als eigene Abläufe | Nicht als eigene Abläufe protokolliert. Alle Akzeptanzkriterien, die sie enthalten, sind in den Abnahmetests geprüft (Zuordnung in [akzeptanztests.md](akzeptanztests.md), Abschnitt 2.3). Das weicht von [Testkonzept, Abschnitt 7](testkonzept.md#7-system--und-abnahmetests-manuell) ab. | [#28](https://github.com/Aboode24/lernzeit-tracker/issues/28) |
| Prüfung des README durch eine fremde Person | offen (AK 8). *Seit 16.12.2026:* erster Fremdtest mit T1 nicht uneingeschränkt bestanden (Start erst nach einem Hinweis); README für den ZIP-Weg verbessert; Wiederholungstest offen ([Testläufe](testlaeufe.md#persönlicher-ruff-lauf-und-erster-fremdtest-zu-27-16122026-nach-meinen-angaben)). *Erledigt am 16.12.2026:* zweiter Fremdtest mit T2 ohne Hilfe bestanden ([Testläufe](testlaeufe.md#zweiter-fremdtest-zu-27-16122026-nach-meinen-angaben)) | [#27](https://github.com/Aboode24/lernzeit-tracker/issues/27) |
| Bestätigung der Testfälle TC-U-FMT-05, 06 und TC-I-OBF-54 bis 82 und der Abweichungen im Schnittstellenentwurf durch mich | *erledigt am 16.12.2026* (bis dahin offen; [Testläufe](testlaeufe.md#persönliche-sicht--und-bedienprüfung-und-bestätigungen-zu-74-16122026-nach-meinen-angaben)) | [#74](https://github.com/Aboode24/lernzeit-tracker/issues/74) |
| Eigener Abgleich der Kontrollflussanalyse mit dem Werkzeugbericht | offen | [#19](https://github.com/Aboode24/lernzeit-tracker/issues/19) |
| Bestätigung der abschließenden Bewertung (Abschnitt 11) durch mich | *erledigt am 16.12.2026* (bis dahin offen) | [#30](https://github.com/Aboode24/lernzeit-tracker/issues/30) |

**Bekannte Einschränkungen:**

- Alle Prüfungen fanden auf einem Windows-11-Rechner mit Python 3.9.1 statt. Andere
  Betriebssysteme, Python-Versionen und Rechner sind nicht geprüft.
- `src/main.py`, Zeile 65, wird von den automatisierten Tests nicht ausgeführt
  (Abschnitt 5).
- Eine Datenbankdatei, deren Tabelle `modul` vor #23 ohne CHECK-Bedingung angelegt wurde,
  erhält diese Bedingung nicht nachträglich (Entscheidung zu T-1; keine Migration im
  Mindestumfang).
- SQLite wandelt einen Text wie `'60'` beim Speichern automatisch in die Zahl 60 um;
  TC-I-DB-11 prüft das nicht (bekannte technische Eigenschaft).
- Die App hat keine Funktion zum Verstellen des Datums. Abnahmetests mit festen Daten
  wurden auf das echte Datum umgerechnet.
- Ein vollständiges persönliches Code-Review ist nicht dokumentiert; protokolliert sind
  nur die Code-Reviews durch Claude Code (Abschnitt 6).
- Ergebnisse meiner persönlichen Prüfungen stehen nach meinen Angaben in den Protokollen;
  die Konsolenausgabe meiner eigenen Läufe ist nicht abgelegt.

## 11. Abschließende Bewertung der Softwarequalität

*Persönlich geprüft und bestätigt am 16.12.2026:* Ich habe den vollständigen Testbericht
gelesen und bestätige diese Bewertung einschließlich der dokumentierten Einschränkungen
(Abschnitt 10). Formuliert hat sie Claude Code auf Grundlage der Nachweise in diesem
Bericht. *Bis 16.12.2026* stand hier: „Entwurf von Claude Code auf Grundlage der
Nachweise in diesem Bericht; meine Bestätigung ist offen.“

- **Funktionale Eignung:** Alle 65 Akzeptanzkriterien der Anforderungen REQ-01 bis REQ-07
  sind persönlich abgenommen; kein Test ist fehlgeschlagen. Die Anwendung erfüllt damit
  den vereinbarten Mindestumfang.
- **Zuverlässigkeit der Logik:** 213 automatisierte Tests bestehen. Logik, Speicherung und
  Datenobjekte haben 100 % Anweisungs- und Zweigüberdeckung; die Testfälle stammen aus
  Äquivalenzklassen und Grenzwerten. Die Datenbank sichert die Eingaberegeln zusätzlich
  mit CHECK-Bedingungen und einem Fremdschlüssel ab.
- **Qualitätsanforderungen:** NFR-01, NFR-02, NFR-04 und NFR-05 sind erfüllt, mit großem
  Abstand zu den Grenzwerten (höchstens 6,71 s statt 60 s; höchstens 0,239 s statt 2 s).
- **Wartbarkeit:** Die Schichtenregeln sind automatisch geprüft (0 Verstöße), Ruff meldet
  keine Befunde, und die Konstruktoren entsprechen ADR-004 (K1 bis K7). Code-Reviews sind
  nur KI-gestützt protokolliert.
- **Einschränkungen der Aussage:** Die Prüfungen fanden auf einem Rechner und mit wenigen
  Testpersonen statt; die Prüfung durch eine fremde Person nach dem README und die
  Systemtests als eigene Abläufe fehlen (Abschnitt 10). *Stand 16.12.2026 (#27):* Die
  Prüfung durch eine fremde Person ist inzwischen bestanden (T2); als eigene Abläufe
  fehlen nur noch die Systemtests.

**Gesamturteil:** Für den vereinbarten Mindestumfang ist die Software nach den
vorliegenden Nachweisen funktional vollständig und stabil. Es sind keine offenen Fehler
bekannt. Die offenen Nachweise in Abschnitt 10 betreffen die Breite der Prüfung, nicht
bekannte Fehler.

## Änderungen

- **16.12.2026 (Issue #30):** Erste Fassung. Grundlage sind die Testläufe, das
  Abnahmeprotokoll und die Qualitätsmessungen sowie ein neuer Kontrolllauf, eine neue
  Überdeckungsmessung und ein neuer Ruff-Lauf auf `63eb065` (KI-gestützt). Entwurf von
  Claude Code; meine Prüfung des Berichts und meine Bestätigung der Bewertung sind offen.
- **16.12.2026 (Issue #30, persönliche Prüfung):** Ich habe den vollständigen Bericht
  gelesen und die abschließende Bewertung einschließlich der dokumentierten Einschränkungen
  bestätigt. Abschnitt 11 ist deshalb nicht mehr als Entwurf gekennzeichnet (bisheriger
  Wortlaut als Verlauf erhalten), der Punkt in Abschnitt 10 ist erledigt. Inhalt,
  Messwerte und Einschränkungen sind unverändert.
- **16.12.2026 (#74, #27):** In Abschnitt 10 die Bestätigung der Testfälle und des
  Schnittstellenentwurfs zu #74 als erledigt und den ersten Fremdtest zu #27 (AK 8 nicht
  uneingeschränkt bestanden) vermerkt. Abschnitt 11, Messwerte und übrige Einschränkungen
  sind unverändert.
- **16.12.2026 (#27, zweiter Fremdtest):** In Abschnitt 10 die Prüfung durch eine fremde
  Person als erledigt und in Abschnitt 11 einen datierten Vermerk dazu ergänzt; der
  bisherige Wortlaut bleibt. Bewertung, Messwerte und übrige Einschränkungen unverändert.
- **16.12.2026 (#34):** Abschnitt 4.4 mit der Abschlusskontrolle vor v1.0 (Lauf 27) ergänzt;
  beim Release-Tag vermerkt, dass `v0.9` gesetzt ist. Bewertung unverändert.
