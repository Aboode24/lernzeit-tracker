# UML-Klassendiagramm

**Stand:** 05.12.2026 (Issue #15; Entwurfsstand). *Am 05.12.2026:* **Geplant, noch nicht
implementiert.** *Seit 06.12.2026 (#49) ist ein Teil davon implementiert; was im Code
steht, zeigt [Umgesetzt und geplant](#umgesetzt-und-geplant).* *Stand 08.12.2026:*
Anwendungslogik und Datenspeicherung sind bis auf den Zielvergleich (#52) implementiert;
die Oberfläche und `main` sind geplant (#25, #26). *Seit #52 (09.12.2026)* sind
Anwendungslogik und Datenspeicherung vollständig implementiert; geplant sind nur noch die
Oberfläche und `main`. *Seit #25 (09.12.2026)* sind auch `main` und die Teile der
Oberfläche für Module und das Eintragen implementiert; geplant sind nur noch die Teile für
#26 (siehe [Umgesetzt und geplant](#umgesetzt-und-geplant)). Das Diagramm zeigt weiterhin
die Zielarchitektur. *Seit #26 (09.12.2026)* ist alles aus dem Diagramm implementiert; das
Diagramm ist an zwei Stellen an den Code angepasst (siehe „Seit Issue #26“). *Seit #74
(10.12.2026)* zeigt es auch die Gestaltung der Oberfläche: `Navigation`, `gestaltung`,
`bausteine`, `Tabelle` und `Fortschrittsbalken` (siehe „Seit Issue #74“). Grundlage ist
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

*Hinweis (08.12.2026):* Die Tabelle beschreibt die vorgesehene **Zielarchitektur** nach
ADR-004, nicht den Implementierungsstand. Noch nicht implementiert sind `main`, alle
Elemente der Oberfläche (`Hauptfenster`, die vier Ansichten, `dialoge`, `formatierung`;
#25, #26), `wochenauswertung.fehlende_minuten_berechnen`, beim `WochenuebersichtService`
das Laden des Ziels und der Zielvergleich und bei `Wochenuebersicht` die Felder
`ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` (#52). Bis #52 erhält der
`WochenuebersichtService` nur das `AktivitaetRepository`. *Seit #52 (09.12.2026)* sind
der Zielvergleich, `fehlende_minuten_berechnen` und die drei Felder implementiert; noch
nicht implementiert sind nur `main` und die Oberfläche. *Seit #25 (09.12.2026)* sind
`main`, `Hauptfenster`, `ModulAnsicht`, `AktivitaetAnsicht`, `dialoge.meldung_zeigen` und
`formatierung.datum_text_erzeugen` implementiert, teils noch ohne die Teile für #26.
*Seit #26 (09.12.2026)* sind alle Elemente der Tabelle implementiert. Den
Stand je Element zeigt [Umgesetzt und geplant](#umgesetzt-und-geplant).

| Element | Datei | Verantwortung | REQ / Regeln |
|---|---|---|---|
| `main` | `src/main.py` | Öffnet die Datenbank im Projektstammverzeichnis (S-5), legt fehlende Tabellen an, erzeugt Repositories, Services und Hauptfenster und verbindet sie. | REQ-06 |
| `Hauptfenster` | `oberflaeche/hauptfenster.py` | Fenster, angezeigte Woche und Wochenwechsel. Holt die `Wochenuebersicht` und gibt sie an die Ansichten weiter. `woche_anzeigen(datum)` bestimmt mit `kalenderwoche.wochenbeginn_bestimmen` den Montag der Woche, zu der das Datum gehört, und zeigt diese Woche. | REQ-05; E10, E11, E23 |
| `ModulAnsicht` | `oberflaeche/modul_ansicht.py` | Module anlegen, umbenennen und anzeigen; meldet Änderungen an das Hauptfenster. | REQ-01 |
| `AktivitaetAnsicht` | `oberflaeche/aktivitaet_ansicht.py` | Eingabe einer Aktivität, Liste der Einträge der Woche, Löschen nach Sicherheitsabfrage. Nach dem Speichern meldet sie das Datum an das Hauptfenster. | REQ-02, REQ-03, REQ-07; E23 |
| `WochenzielAnsicht` | `oberflaeche/wochenziel_ansicht.py` | Wochenziel der angezeigten Woche festlegen, ändern und nach Sicherheitsabfrage löschen. | REQ-04; E17 |
| `WochenuebersichtAnsicht` | `oberflaeche/wochenuebersicht_ansicht.py` | Zeigt KW, Datumsbereich, Summen je Modul und Kategorie und den Zielvergleich. | REQ-04, REQ-05 |
| `dialoge` | `oberflaeche/dialoge.py` | Meldungen und Sicherheitsabfrage vor dem Löschen. | REQ-07; E17 |
| `formatierung` | `oberflaeche/formatierung.py` | Minuten als Stunden und Minuten, Datum als `TT.MM.JJJJ` für die Anzeige. *Seit #26* auch Wochenziel in ganzen Stunden und Wochenzeile mit KW und Datumsbereich. *Seit #74* auch Kennzahlen („1:35 h“, ohne Wert „–“) und der Prozentwert für den Fortschrittsbalken. | REQ-04, REQ-05 |
| `Navigation` (*seit #74*) | `oberflaeche/navigation.py` | Linke Leiste mit Logo und den drei Bereichen; markiert den aktiven Bereich, auch nach einem Wechsel per Tastatur. | #74 |
| `gestaltung` (*seit #74*) | `oberflaeche/gestaltung.py` | Farben, Schriften, Abstände und ttk-Stile an einer Stelle; Bilder laden, Anwendungsicon setzen. | #74; E3 (Farbmarken) |
| `bausteine`, `Tabelle`, `Fortschrittsbalken` (*seit #74*) | `oberflaeche/bausteine.py` | Wiederverwendbare Karten, Kennzahlen, Tabellen mit Scrollleisten und Leerhinweis und der Fortschrittsbalken; zeigen nur übergebene Werte an. | REQ-04, REQ-05; E14, E20 |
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
`ModulRepository`, `Modul` und `datenbank.tabellen_anlegen` (damals nur Tabelle `modul`;
alle drei Tabellen seit #23).
Vorher lag dieser Teil als Funktionen in `src/anwendungslogik.py` und
`src/speicherung.py`. Alle anderen Elemente waren damals (Stand 06.12.2026) geplant; was
seitdem implementiert ist, zeigen die folgenden Absätze und die Zusammenfassung „Stand
08.12.2026“ am Ende dieses Abschnitts.

*Seit Issue #8:* `module.modulname_pruefen` lehnt auch Namen mit mehr als 50 Zeichen ab.
Die Grenze steht als Konstante `MAX_MODULNAME_LAENGE` in `logik/module.py`. Sie wird nur
dort verwendet und ist deshalb, anders als `aktivitaeten.KATEGORIEN`, nicht eingezeichnet.
Das Diagramm selbst ist unverändert.

*Seit Issue #23:* Das Funktionsmodul `datenbank` ist vollständig implementiert
(`verbindung_oeffnen`, `tabellen_anlegen` für alle drei Tabellen), mit den Signaturen aus
dem Diagramm. Das Diagramm selbst ist unverändert.

*Seit Issue #50:* Im Funktionsmodul `aktivitaeten` sind `dauer_pruefen` und
`datum_pruefen` mit den Signaturen aus dem Diagramm implementiert. `KATEGORIEN` und der
`AktivitaetService` waren damals noch geplant (#19); *seit #19* sind `KATEGORIEN` und
`AktivitaetService.eintragen` implementiert (siehe unten). Die Grenzen 1 und 1440 Minuten stehen als
Konstanten in `logik/aktivitaeten.py` und sind, wie `MAX_MODULNAME_LAENGE`, nicht
eingezeichnet. Das Diagramm selbst ist unverändert.

*Seit Issue #51:* Das Funktionsmodul `kalenderwoche` ist vollständig implementiert
(`wochenbeginn_bestimmen`, `woche_wechseln`, `kalenderwoche_bestimmen`), mit den
Signaturen aus dem Diagramm. Das Diagramm selbst ist unverändert.

*Seit Issue #19:* `aktivitaeten.KATEGORIEN`, `AktivitaetService` mit `eintragen` und
`AktivitaetRepository` mit `speichern` sind mit den Signaturen aus dem Diagramm
implementiert. `AktivitaetService.loeschen` (#24), die lesenden Methoden des
`AktivitaetRepository` und `Aktivitaet` (#22) waren damals geplant; *seit #24* ist
`loeschen`, *seit #22* sind die lesenden Methoden und `Aktivitaet` implementiert (siehe
unten). Die Konstante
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

*Seit Issue #22:* `Aktivitaet`, `Wochenuebersicht`, die Methoden `im_zeitraum_laden`,
`lernzeit_je_modul` und `zeit_je_kategorie` des `AktivitaetRepository` und
`WochenuebersichtService.berechnen` sind implementiert. Abweichend vom Diagramm erhält der
`WochenuebersichtService` bis #52 nur das `AktivitaetRepository`, und `Wochenuebersicht`
hat noch keine Felder für den Zielvergleich; beides ergänzt #52 (Abgrenzung am 08.12.2026
bestätigt; siehe
[Schnittstellenentwurf](schnittstellen.md)). Der Service nutzt `kalenderwoche` wie im
Diagramm. Er nutzt außerdem `aktivitaeten.KATEGORIEN` und `aktivitaeten.KATEGORIE_LERNEN`;
diese Abhängigkeit `WochenuebersichtService` → `aktivitaeten` innerhalb der Schicht
`logik` ist im Diagramm nicht eingezeichnet (*seit #52, 09.12.2026, eingezeichnet*, siehe
unten). *Bis 08.12.2026 stand hier:* „Der Service
nutzt `kalenderwoche` und `aktivitaeten.KATEGORIEN` wie im Diagramm.“ Das traf für
`KATEGORIEN` nicht zu. Die «use»-Abhängigkeit zu `wochenauswertung` gehört zur
Zielarchitektur, weil `fehlende_minuten_berechnen` erst mit #52 kommt. Die Konstante
`TAGE_BIS_SONNTAG` ist nicht eingezeichnet. Das Diagramm selbst ist unverändert.

*Stand 08.12.2026 (Zusammenfassung, am Code geprüft):* Implementiert sind in `logik`
`ModulService`, `module`, `AktivitaetService` (`eintragen`, `loeschen`), `aktivitaeten`,
`WochenzielService` (`festlegen`, `loeschen`), `wochenziele`, `WochenuebersichtService`
(`berechnen` ohne Zielvergleich) und `kalenderwoche`; in `speicherung` `ModulRepository`,
`AktivitaetRepository` (`speichern`, `loeschen`, `im_zeitraum_laden`, `lernzeit_je_modul`,
`zeit_je_kategorie`), `WochenzielRepository` (`speichern`, `laden`, `loeschen`) und
`datenbank`; außerdem die Datenobjekte `Modul`, `Aktivitaet` und `Wochenuebersicht`. Ihre
Signaturen stimmen mit dem Diagramm überein, bis auf `WochenuebersichtService.__init__`
(nur `aktivitaet_repository`) und die fehlenden Felder des Zielvergleichs in
`Wochenuebersicht`. Nur **Zielarchitektur** sind: das Paket `oberflaeche` (`Hauptfenster`,
`ModulAnsicht`, `AktivitaetAnsicht`, `WochenzielAnsicht`, `WochenuebersichtAnsicht`,
`dialoge`, `formatierung`; #25, #26), `main`, `wochenauswertung.fehlende_minuten_berechnen`,
die Assoziation `WochenuebersichtService` → `WochenzielRepository` und die Felder
`ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` (#52).

*Seit Issue #52 (09.12.2026):* `wochenauswertung.fehlende_minuten_berechnen`, die
Assoziation `WochenuebersichtService` → `WochenzielRepository` (Attribut
`_wochenziel_repository`, Parameter `wochenziel_repository` von `__init__`) und die Felder
`ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` von `Wochenuebersicht` sind mit den
Signaturen aus dem Diagramm implementiert. Damit stimmen `WochenuebersichtService`,
`wochenauswertung` und `Wochenuebersicht` mit dem Diagramm überein; die vorläufige
Abweichung bis #52 (siehe „Seit Issue #22“) besteht nicht mehr. Die «use»-Abhängigkeit zu
`wochenauswertung` ist umgesetzt: `fehlende_minuten_berechnen` steht als Funktion in
derselben Datei `logik/wochenauswertung.py` wie der Service. Zunächst war die Abhängigkeit
`WochenuebersichtService` → `aktivitaeten` (`KATEGORIEN`, `KATEGORIE_LERNEN`; siehe „Seit
Issue #22“) weiterhin nicht eingezeichnet. *Am 09.12.2026 von mir entschieden und
ergänzt:* Sie steht jetzt als «use»-Abhängigkeit (gestrichelt, offene Pfeilspitze bei
`aktivitaeten`) links im Paket `logik` am Stapel vorbei, weil rechts schon die beiden
Linien zu `kalenderwoche` mit ihren Beschriftungen liegen. Dafür steht die Beschriftung der
Abhängigkeit `AktivitaetAnsicht` → `aktivitaeten` jetzt direkt rechts der Ansicht, wie bei
`Hauptfenster` → `kalenderwoche`. Die Konstante `KATEGORIE_LERNEN` ist, wie die übrigen
Konstanten außer `KATEGORIEN`, nicht im Element `aktivitaeten` eingetragen. Sonst ist das
Diagramm unverändert; Komponenten- und Verteilungsdiagramm sind beim Neuerzeugen
gleich geblieben.

*Stand 09.12.2026 (Zusammenfassung, am Code geprüft):* Alle Elemente der Pakete `logik`
und `speicherung` und alle drei Datenobjekte sind mit den Signaturen aus dem Diagramm
implementiert. Nur **Zielarchitektur** sind noch das Paket `oberflaeche` (#25, #26) und
`main`.

*Seit Issue #25 (09.12.2026):* `main` (mit `DATENBANKDATEI`), `Hauptfenster`,
`ModulAnsicht`, `AktivitaetAnsicht`, `dialoge.meldung_zeigen` und
`formatierung.datum_text_erzeugen` sind implementiert. Mit dem Diagramm überein stimmen
`ModulAnsicht` (Konstruktor, `aktualisieren`, `_anlegen_klicken`, `_umbenennen_klicken`,
die Attribute `_modul_service` und `_bei_aenderung`), `dialoge.meldung_zeigen`,
`formatierung.datum_text_erzeugen` und `main.main`. Bis #26 weichen ab:

- `Hauptfenster.__init__` hat noch keine Parameter `wochenziel_service` und
  `wochenuebersicht_service` und erzeugt nur `AktivitaetAnsicht` und `ModulAnsicht`;
  `woche_anzeigen`, `_woche_wechseln_klicken` und die Attribute `_wochenziel_ansicht`,
  `_uebersicht_ansicht`, `_wochenuebersicht_service`, `_heute_liefern` und
  `_angezeigter_montag` fehlen. `starten` ruft nur die Ereignisschleife auf,
  `module_geaendert` nur `AktivitaetAnsicht.module_aktualisieren`.
- `AktivitaetAnsicht.__init__` hat noch keinen Parameter `woche_anzeigen` (und kein
  Attribut `_woche_anzeigen`); `eintraege_anzeigen` und `_loeschen_klicken` fehlen.
- `main` erzeugt nur `ModulRepository`, `AktivitaetRepository`, `ModulService` und
  `AktivitaetService`.
- Es fehlen `WochenzielAnsicht`, `WochenuebersichtAnsicht`, `dialoge.loeschen_bestaetigen`
  und `formatierung.stunden_text_erzeugen`.

Nicht eingezeichnet sind, wie die Konstanten und Hilfsmethoden der anderen Pakete, die
Widget-Attribute der Ansichten (z. B. `_rahmen`, `_status`, `_liste`), ihre internen
Aufbau- und Hilfsmethoden, die Konstanten für Größen, Farben und Abstände sowie
`dialoge.FENSTERTITEL` und `main.PROJEKTORDNER`. Das `Hauptfenster` nutzt
`dialoge.FENSTERTITEL` für den Fenstertitel; diese Abhängigkeit innerhalb der Schicht ist,
wie die der Ansichten zu `dialoge`, nicht gezeichnet. Einzelheiten stehen im
[Schnittstellenentwurf](schnittstellen.md) unter „Stand seit #25“. Das Diagramm selbst,
`diagramme_erzeugen.py` und die SVG-Dateien sind unverändert, weil sie die
Zielarchitektur zeigen.

*Seit Issue #26 (09.12.2026):* Die Abweichungen bis #26 aus dem vorigen Absatz bestehen
nicht mehr. Implementiert sind `WochenzielAnsicht`, `WochenuebersichtAnsicht`,
`dialoge.loeschen_bestaetigen`, `formatierung.stunden_text_erzeugen`, beim `Hauptfenster`
die Parameter `wochenziel_service` und `wochenuebersicht_service`, `woche_anzeigen`,
`_woche_wechseln_klicken` und die Attribute `_wochenziel_ansicht`, `_uebersicht_ansicht`,
`_wochenuebersicht_service` und `_angezeigter_montag`, bei der `AktivitaetAnsicht` der
Parameter `woche_anzeigen`, `eintraege_anzeigen` und `_loeschen_klicken`, und `main`
erzeugt alle drei Repositories und alle vier Services. Damit ist alles aus dem Diagramm
implementiert. Zwei Stellen weichen vom bisherigen Diagramm ab; dafür sind
`diagramme_erzeugen.py` und `klassendiagramm.svg` dieses Mal angepasst:

- Das `Hauptfenster` hat kein Attribut `_heute_liefern`. `heute_liefern` wird nur im
  Konstruktor gebraucht: Er gibt es an die `AktivitaetAnsicht` weiter und zeigt am Ende
  mit `woche_anzeigen(heute_liefern())` die aktuelle Woche. Das Attribut ist aus dem
  Diagramm entfernt. `starten` ruft nur noch die Ereignisschleife auf.
- `formatierung` hat zwei weitere Funktionen: `ziel_text_erzeugen(stunden)` für ein
  Wochenziel in ganzen Stunden („1 Stunde“, „3 Stunden“) und
  `woche_text_erzeugen(kw_nummer, montag, sonntag)` für die Wochenzeile
  („KW 50: 07.12.2026 – 13.12.2026“). Beide sind im Diagramm ergänzt.

Neu nicht eingezeichnet ist die Nutzung der Konstante `MINUTEN_JE_STUNDE` aus
`logik.wochenziele` durch `formatierung` und `WochenzielAnsicht`; sie steht in der
Legende. Wie bisher nicht eingezeichnet sind die Widget-Attribute (z. B. `_liste`,
`_zielvergleich`, `_modul_summen`), die internen Hilfsmethoden (z. B.
`_wochenleiste_aufbauen`, `_loeschfrage`, `_zielvergleich_text`) und die Konstanten für
Größen und Abstände. Einzelheiten stehen im [Schnittstellenentwurf](schnittstellen.md)
unter „Stand seit #26“. Die Überschrift des Diagramms lautet jetzt „implementiert, Stand
#26“ statt „geplant, noch nicht implementiert“. Komponenten- und Verteilungsdiagramm sind
beim Neuerzeugen gleich geblieben.

### Seit Issue #74 (10.12.2026)

- Neu im Paket `oberflaeche`: die Klasse `Navigation` (Komposition: das `Hauptfenster`
  erzeugt und besitzt sie, Attribut `_navigation`), die Funktionsmodule `gestaltung` und
  `bausteine` und die Klassen `Tabelle` und `Fortschrittsbalken` aus `bausteine`. Die
  Klassen haben Zustand (Widgets, Bilder, Prozentwert) und sind deshalb Klassen (ADR-004,
  Regel 2); es gibt keine Vererbung.
- `formatierung` hat zwei weitere Funktionen: `kennzahl_text_erzeugen` und
  `fortschritt_prozent_berechnen`. `WochenuebersichtAnsicht` hat die Methode
  `zielbereich()`, in die das `Hauptfenster` die `WochenzielAnsicht` setzt.
- Nicht eingezeichnet sind die Nutzungen von `gestaltung` und `bausteine` durch die
  Ansichten, das `Hauptfenster` und die `Navigation`; sie stehen in der Legende. Die
  Überschrift lautet „implementiert, Stand #74“.
- Das Verteilungsdiagramm nennt die drei neuen Dateien im Paket `oberflaeche`; das
  Komponentendiagramm ist beim Neuerzeugen gleich geblieben, weil sich Komponenten und
  Schnittstellen nicht ändern.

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
- **08.12.2026 (Issue #22):** Unter „Umgesetzt und geplant“ ergänzt, dass die
  Wochenübersicht ohne Zielvergleich implementiert ist, und die vorläufige Abweichung bis
  #52 vermerkt. Das Diagramm ist unverändert. Danach im Kopf einen Verweis auf „Umgesetzt
  und geplant“ ergänzt, weil „Geplant, noch nicht implementiert“ allein seit #49 nicht
  mehr zutrifft; der alte Wortlaut bleibt stehen. Danach am Code geprüft und
  nachgezogen: Kopf um den Stand vom 08.12.2026 ergänzt und der Entwurfsstand vom
  05.12.2026 als solcher gekennzeichnet; vor der Tabelle „Verantwortung der Elemente“ ein
  Hinweis, dass sie die Zielarchitektur beschreibt; in „Umgesetzt und geplant“ die
  Aussagen „Alle anderen Elemente sind geplant“ (#49), „noch geplant (#19)“ (#50) und
  „sind geplant“ (#19) als damaliger Stand gekennzeichnet und um den späteren Stand
  ergänzt; im Absatz zu #22 die unzutreffende Aussage korrigiert, die Abhängigkeit zu
  `aktivitaeten.KATEGORIEN` sei eingezeichnet (alter Wortlaut erhalten); Zusammenfassung
  „Stand 08.12.2026“ ergänzt. Diagramm, `diagramme_erzeugen.py` und SVG sind unverändert.
- **09.12.2026 (Issue #52):** Unter „Umgesetzt und geplant“ ergänzt, dass der Zielvergleich
  implementiert ist und die vorläufige Abweichung bis #52 nicht mehr besteht; die
  weiterhin nicht eingezeichnete Abhängigkeit zu `aktivitaeten` vermerkt; Zusammenfassung
  „Stand 09.12.2026“ ergänzt. Kopf und Hinweis vor der Tabelle um den Stand seit #52
  ergänzt; der bisherige Wortlaut bleibt stehen. Diagramm, `diagramme_erzeugen.py` und SVG
  sind unverändert. Am selben Tag auf meine Entscheidung die Abhängigkeit
  `WochenuebersichtService` → `aktivitaeten` («use») in `diagramme_erzeugen.py` ergänzt, die
  Beschriftung von `AktivitaetAnsicht` → `aktivitaeten` an die Ansicht verschoben und
  `klassendiagramm.svg` neu erzeugt; Komponenten- und Verteilungsdiagramm sind dabei
  unverändert geblieben.
- **09.12.2026 (Issue #25):** Absatz „Seit Issue #25“ ergänzt: implementierte Elemente der
  Oberfläche und `main`, Abweichungen bis #26 und nicht eingezeichnete Einzelheiten. Kopf
  um den Stand seit #25 ergänzt; der bisherige Wortlaut bleibt stehen. Diagramm,
  `diagramme_erzeugen.py` und SVG-Dateien sind unverändert.
- **09.12.2026 (Issue #26):** Absatz „Seit Issue #26“ ergänzt; Kopf und Hinweis zur
  Tabelle um den Stand seit #26 ergänzt. In `diagramme_erzeugen.py` das Attribut
  `_heute_liefern` beim `Hauptfenster` entfernt, `ziel_text_erzeugen` und
  `woche_text_erzeugen` bei `formatierung` ergänzt, die Überschrift auf „implementiert,
  Stand #26“ geändert und die Legende um `MINUTEN_JE_STUNDE` ergänzt;
  `klassendiagramm.svg` neu erzeugt. Komponenten- und Verteilungsdiagramm sind unverändert
  geblieben.
- **10.12.2026 (Issue #74):** Absatz „Seit Issue #74“, Kopf und Tabelle „Verantwortung der
  Elemente“ ergänzt. In `diagramme_erzeugen.py` `Navigation`, `gestaltung`, `bausteine`,
  `Tabelle` und `Fortschrittsbalken` ergänzt, `Hauptfenster._navigation`,
  `WochenuebersichtAnsicht.zielbereich` und zwei Funktionen in `formatierung` ergänzt,
  Überschrift „Stand #74“, Legende ergänzt; `klassendiagramm.svg` und
  `verteilungsdiagramm.svg` (Dateiliste von `oberflaeche`) neu erzeugt,
  `komponentendiagramm.svg` unverändert.
