# UML-Klassendiagramm

**Stand:** 05.12.2026 (Issue #15). **Geplant, noch nicht implementiert.** Grundlage ist
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md). Dieses Dokument ersetzt
das bisherige UML-Moduldiagramm (`moduldiagramm.md`, Stand 03.12.2026; siehe
[Änderungen](#änderungen)).

![UML-Klassendiagramm des Lernzeit-Trackers](klassendiagramm.svg)

## Was das Diagramm zeigt

- **Pakete:** `oberflaeche`, `logik` und `speicherung` sind die drei Schichten aus
  [ADR-002](../architecture/adr-002-schichtenarchitektur.md). `datenobjekte` ist das
  neutrale Modul `src/datenobjekte.py`, das alle Schichten nutzen dürfen (ADR-004,
  Regel 5).
- **Zeilen:** Ansicht, Service und Repository einer fachlichen Aufgabe stehen in einer
  Zeile. Die Verantwortung ist so von links nach rechts ablesbar.
- **Drei Arten von Elementen:**
  - **Klassen** (ohne Stereotyp): Ansichten, Services und Repositories. Sie haben Zustand
    oder Abhängigkeiten (ADR-004, Regel 2).
  - **«utility»:** ein Python-Modul mit Funktionen, keine Klasse. Dabei gibt es zwei
    Gruppen:
    - **reine fachliche Funktionen** ohne Zustand, ohne Datenbank und ohne Fenster
      testbar: `module`, `aktivitaeten`, `wochenziele`, `wochenauswertung`,
      `kalenderwoche` sowie `formatierung` für die Anzeige;
    - **technische Hilfsfunktionen**, die eine Datenbank, den Programmstart oder ein
      Fenster brauchen: `datenbank` (SQLite), `main` (Start) und `dialoge` (Tkinter).
  - **«dataclass»:** unveränderliche Datenobjekte (`@dataclass(frozen=True)`) ohne
    Verhalten. Sie werden zwischen den Schichten übergeben.
- **Sichtbarkeit:** `+` öffentlich, `-` intern. In Python beginnen interne Namen mit einem
  Unterstrich (`_name`). Alle Attribute der Klassen sind intern (Information Hiding); die
  Felder der Datenobjekte sind öffentlich, aber nicht änderbar.
- **Operationen** in der Form `name(parameter: Typ): Rückgabetyp`. Der Konstruktor
  `__init__` zeigt, welche Abhängigkeiten eine Klasse erhält. Lange Signaturen sind
  eingerückt umbrochen.
- **Typen** nach Python 3.9: `Optional[int]`, `List[...]`, `Tuple[...]`, `Dict[...]`,
  `Callable[...]` aus `typing`. `date` = `datetime.date`, `Connection` =
  `sqlite3.Connection`, `Tk`, `Widget` und `Frame` aus `tkinter`.

## Beziehungen

| Beziehung | Notation | Im Entwurf |
|---|---|---|
| Gerichtete Assoziation | durchgezogene Linie mit offener Pfeilspitze | Eine Klasse hält ein Objekt der anderen als internes Attribut, z. B. `ModulService._modul_repository`. Die Linie zeigt dasselbe wie das Attribut. |
| Komposition | gefüllte Raute am Ganzen | Das `Hauptfenster` erzeugt die vier Ansichten und besitzt sie; ohne Hauptfenster gibt es keine Ansicht. |
| Abhängigkeit «use» | gestrichelte Linie mit offener Pfeilspitze | Nutzung eines Funktionsmoduls oder eines Pakets, ohne Attribut |

Zwischen den Schichten zeigen alle Pfeile nur von oben nach unten:
`oberflaeche` → `logik` → `speicherung`, dazu jede Schicht → `datenobjekte` (NFR-05).
Innerhalb einer Schicht nutzen sich die Teile gegenseitig, zum Beispiel Hauptfenster →
Ansichten oder Service → Funktionsmodul derselben Schicht.
Es gibt keine Vererbung, keine Interfaces und keine abstrakten Klassen (ADR-004,
Regel 3).

**Nicht gezeichnet**, damit sich keine Linien kreuzen:

- Die Ansichten nutzen `dialoge` (`ModulAnsicht`, `AktivitaetAnsicht`,
  `WochenzielAnsicht`) und `formatierung` (`AktivitaetAnsicht`, `WochenzielAnsicht`,
  `WochenuebersichtAnsicht`).
- Das `Hauptfenster` erhält `ModulService`, `AktivitaetService` und `WochenzielService` nur
  im Konstruktor und gibt sie an die Ansichten weiter. Es hält sie nicht als Attribut.

## Verantwortung der Elemente

| Element | Datei | Verantwortung | REQ / Regeln |
|---|---|---|---|
| `main` | `src/main.py` | Öffnet die Datenbank im Projektstammverzeichnis (S-5), legt fehlende Tabellen an, erzeugt Repositories, Services und Hauptfenster und verbindet sie. | REQ-06 |
| `Hauptfenster` | `oberflaeche/hauptfenster.py` | Fenster, angezeigte Woche und Wochenwechsel. Holt die `Wochenuebersicht` und gibt sie an die Ansichten weiter. `woche_anzeigen(datum)` bestimmt mit `kalenderwoche.wochenbeginn_bestimmen` den Montag der Woche, zu der das Datum gehört, und zeigt diese Woche. | REQ-05; E10, E11, E23 |
| `ModulAnsicht` | `oberflaeche/modul_ansicht.py` | Module anlegen, umbenennen und anzeigen; meldet Änderungen an das Hauptfenster. | REQ-01 |
| `AktivitaetAnsicht` | `oberflaeche/aktivitaet_ansicht.py` | Eingabe einer Aktivität, Liste der Einträge der Woche, Löschen nach Sicherheitsabfrage. Nach dem Speichern meldet sie das Datum an das Hauptfenster. | REQ-02, REQ-03, REQ-07; E23 |
| `WochenzielAnsicht` | `oberflaeche/wochenziel_ansicht.py` | Wochenziel der angezeigten Woche festlegen, ändern und nach Sicherheitsabfrage löschen. | REQ-04; E17 |
| `WochenuebersichtAnsicht` | `oberflaeche/wochenuebersicht_ansicht.py` | Zeigt KW, Datumsbereich, Summen je Modul und Kategorie und den Zielvergleich. | REQ-04, REQ-05 |
| `dialoge` | `oberflaeche/dialoge.py` | Meldungen und Sicherheitsabfrage vor dem Löschen. | REQ-07; E17 |
| `formatierung` | `oberflaeche/formatierung.py` | Minuten als Stunden und Minuten, Datum als `TT.MM.JJJJ` für die Anzeige. | REQ-04, REQ-05 |
| `ModulService` | `logik/module.py` | Modulnamen prüfen lassen, Module anlegen, umbenennen und laden. | REQ-01; E14, E22 |
| `module` | `logik/module.py` | `modulname_pruefen`: Randleerzeichen entfernen, leer und mehr als 50 Zeichen ablehnen. | REQ-01; E14, E19 |
| `AktivitaetService` | `logik/aktivitaeten.py` | Datum, Dauer, Kategorie und Modul prüfen, Aktivität speichern und löschen. Bei „Lernen“ ist ein Modul Pflicht; mit dem `ModulRepository` unterscheidet er fehlende Auswahl und leere Modulliste (L-1). Gibt das geprüfte Datum zurück (L-2). | REQ-02, REQ-03, REQ-07; E3, E4, E12, E13 |
| `aktivitaeten` | `logik/aktivitaeten.py` | `KATEGORIEN` (E3), `dauer_pruefen` (1 bis 1440 Minuten), `datum_pruefen` (`TT.MM.JJJJ`, kein künftiger Tag). | REQ-02; E12, E13, E18, E19 |
| `WochenzielService` | `logik/wochenziele.py` | Wochenziel festlegen, ändern und löschen; Stunden in Minuten umrechnen; prüft, dass `montag` ein Montag ist. | REQ-04; E9, E15, E16 |
| `wochenziele` | `logik/wochenziele.py` | `stunden_pruefen`: ganze Zahl von 1 bis 168. | REQ-04; E15, E19 |
| `WochenuebersichtService` | `logik/wochenauswertung.py` | Bestimmt mit `kalenderwoche` Sonntag und KW, lädt Summen, Einträge und Ziel der Woche, ergänzt fehlende Kategorien mit 0 und berechnet den Zielvergleich. | REQ-04, REQ-05; E10, E20 |
| `wochenauswertung` | `logik/wochenauswertung.py` | `fehlende_minuten_berechnen`: fehlende Minuten bis zum Ziel, mindestens 0. | REQ-04 |
| `kalenderwoche` | `logik/kalenderwoche.py` | Montag einer Woche, Wochenwechsel und Kalenderwoche nach ISO 8601. | REQ-05; E10, E11 |
| `ModulRepository` | `speicherung/modul_repository.py` | Tabelle der Module; doppelte Namen unabhängig von Groß- und Kleinschreibung ablehnen; Module in der Reihenfolge des Anlegens laden. | REQ-01, REQ-06; E14, E22 |
| `AktivitaetRepository` | `speicherung/aktivitaet_repository.py` | Tabelle der Aktivitäten; Einträge eines Zeitraums sortiert nach Datum und Reihenfolge des Eintragens; Summen je Modul (nur Module mit Lernzeit) und je Kategorie. | REQ-02, REQ-05, REQ-06, REQ-07; E21, E22 |
| `WochenzielRepository` | `speicherung/wochenziel_repository.py` | Tabelle der Wochenziele; höchstens ein Ziel je Woche. | REQ-04, REQ-06; E9, E16 |
| `datenbank` | `speicherung/datenbank.py` | Verbindung öffnen, alle Tabellen nach dem [Datenmodell](datenmodell.md) anlegen. | REQ-06 |
| `Modul`, `Aktivitaet`, `Wochenuebersicht` | `src/datenobjekte.py` | Unveränderliche Datenobjekte für die Übergabe zwischen den Schichten. `Wochenuebersicht.eintraege` enthält die Aktivitäten der Woche. Ohne Ziel sind `ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` `None`. | REQ-04, REQ-05 |

Die bisherigen Entwurfsentscheidungen S-1 (Verbindung als Parameter durch alle
Schichten), S-4 (Wochenübersicht als `dict`) und S-6 (Zustand in Modulvariablen) sind durch
ADR-004 abgelöst: Repositories erhalten die Verbindung im Konstruktor, die Wochenübersicht
ist ein Datenobjekt und der Zustand liegt in internen Attributen. Der
[Schnittstellenentwurf](schnittstellen.md) ist seit 05.12.2026 an dieses Klassendiagramm
angepasst (Issue #16); er nennt zusätzlich die Ausnahmen jeder Methode.

## Umgesetzt und geplant

*Seit 06.12.2026 (Issue #49):* Implementiert sind `ModulService`, `module`,
`ModulRepository`, `Modul` und `datenbank.tabellen_anlegen` (bisher nur Tabelle `modul`).
Vorher lag dieser Teil als Funktionen in `src/anwendungslogik.py` und
`src/speicherung.py`. Alle anderen Elemente sind geplant.

*Seit Issue #8:* `module.modulname_pruefen` lehnt auch Namen mit mehr als 50 Zeichen ab.
Die Grenze steht als Konstante `MAX_MODULNAME_LAENGE` in `logik/module.py`. Sie wird nur
dort verwendet und ist deshalb, anders als `aktivitaeten.KATEGORIEN`, nicht eingezeichnet.
Das Diagramm selbst ist unverändert.

*Seit Issue #23:* Das Funktionsmodul `datenbank` ist vollständig implementiert
(`verbindung_oeffnen`, `tabellen_anlegen` für alle drei Tabellen), mit den Signaturen aus
dem Diagramm. Das Diagramm selbst ist unverändert.

*Seit Issue #50:* Im Funktionsmodul `aktivitaeten` sind `dauer_pruefen` und
`datum_pruefen` mit den Signaturen aus dem Diagramm implementiert. `KATEGORIEN` und der
`AktivitaetService` sind noch geplant (#19). Die Grenzen 1 und 1440 Minuten stehen als
Konstanten in `logik/aktivitaeten.py` und sind, wie `MAX_MODULNAME_LAENGE`, nicht
eingezeichnet. Das Diagramm selbst ist unverändert.

*Seit Issue #51:* Das Funktionsmodul `kalenderwoche` ist vollständig implementiert
(`wochenbeginn_bestimmen`, `woche_wechseln`, `kalenderwoche_bestimmen`), mit den
Signaturen aus dem Diagramm. Das Diagramm selbst ist unverändert.

*Seit Issue #19:* `aktivitaeten.KATEGORIEN`, `AktivitaetService` mit `eintragen` und
`AktivitaetRepository` mit `speichern` sind mit den Signaturen aus dem Diagramm
implementiert. `AktivitaetService.loeschen` (#24), die lesenden Methoden des
`AktivitaetRepository` und `Aktivitaet` (#22) sind geplant. Die Konstante
`KATEGORIE_LERNEN` und die privaten Hilfsmethoden `_modul_pruefen` und
`_modul_vorhanden_pruefen` sind, wie die Grenzwert-Konstanten, nicht eingezeichnet. Das
Diagramm selbst ist unverändert.

*Seit Issue #24:* `AktivitaetService.loeschen` und `AktivitaetRepository.loeschen` sind
mit den Signaturen aus dem Diagramm implementiert. Das Diagramm selbst ist unverändert.

*Seit Issue #21:* `WochenzielService` (`festlegen`, `loeschen`), `wochenziele.stunden_pruefen`
und `WochenzielRepository` (`speichern`, `laden`, `loeschen`) sind mit den Signaturen aus
dem Diagramm implementiert. Die Konstanten und die private Funktion `_montag_pruefen` sind,
wie die übrigen Grenzwert-Konstanten und Hilfsmethoden, nicht eingezeichnet.
`_montag_pruefen` nutzt `kalenderwoche.wochenbeginn_bestimmen`. *Bis #21* fehlte die
Abhängigkeit `WochenzielService` → `kalenderwoche` («use») im Diagramm. *Seit #21*
(entschieden am 07.12.2026) ist sie eingezeichnet: als gestrichelter Pfeil rechts an der
Spalte `logik` vorbei; die Ergänzung ist am selben Tag bestätigt. Sonst ist das Diagramm
unverändert.

## Quelle

Das Bild `klassendiagramm.svg` wird mit dem Skript
[`diagramme_erzeugen.py`](diagramme_erzeugen.py) erzeugt. Das Skript ist die bearbeitbare
Quelle und erzeugt auch das Komponenten- und das Verteilungsdiagramm. Es nutzt nur die
Python-Standardbibliothek und gehört nicht zur Anwendung.

```powershell
py -3.9 docs/design/diagramme_erzeugen.py
```

## Änderungen

- **03.12.2026:** UML-Moduldiagramm (`moduldiagramm.md`, `moduldiagramm.svg`) mit vier
  Modulen und Funktionen nach ADR-002; am selben Tag Rückgabetyp von `aktivitaet_eintragen`
  auf `date` geändert (L-2).
- **05.12.2026 (Issue #15):** Nach dem Feedback vom 04.12.2026 und
  [ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md) durch dieses
  Klassendiagramm ersetzt. Die Datei heißt jetzt `klassendiagramm.md`; das alte Bild ist
  entfernt und in der Git-Historie erhalten. Die Funktionen des Moduldiagramms sind den
  Klassen und Funktionsmodulen zugeordnet; die «enumeration» `Kategorie` entfällt, die
  Kategorien stehen als Konstante `aktivitaeten.KATEGORIEN`.
- **06.12.2026 (Issue #50):** Unter „Umgesetzt und geplant“ ergänzt, dass
  `aktivitaeten.dauer_pruefen` und `aktivitaeten.datum_pruefen` implementiert sind. Das
  Diagramm ist unverändert.
- **06.12.2026 (Issue #51):** Unter „Umgesetzt und geplant“ ergänzt, dass das
  Funktionsmodul `kalenderwoche` implementiert ist. Das Diagramm ist unverändert.
- **07.12.2026 (Issue #19):** Unter „Umgesetzt und geplant“ ergänzt, dass `KATEGORIEN`,
  `AktivitaetService.eintragen` und `AktivitaetRepository.speichern` implementiert sind.
  Das Diagramm ist unverändert.
- **07.12.2026 (Issue #24):** Unter „Umgesetzt und geplant“ ergänzt, dass die beiden
  Methoden `loeschen` implementiert sind. Das Diagramm ist unverändert.
- **07.12.2026 (Issue #21):** Unter „Umgesetzt und geplant“ ergänzt, dass
  `WochenzielService`, `stunden_pruefen` und `WochenzielRepository` implementiert sind, und
  die im Diagramm fehlende Abhängigkeit zu `kalenderwoche` vermerkt. Das Diagramm ist
  unverändert. Am selben Tag die Abhängigkeit `WochenzielService` → `kalenderwoche`
  («use») in `diagramme_erzeugen.py` ergänzt und `klassendiagramm.svg` neu erzeugt;
  Komponenten- und Verteilungsdiagramm sind dabei unverändert geblieben. Die Ergänzung
  ist danach von mir bestätigt.
