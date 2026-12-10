# Architekturübersicht

**Stand:** zuletzt aktualisiert am 09.12.2026 (Implementierungsstand nach der
Oberfläche für Wochenübersicht, Wochenziel und Löschen, Issue #26); am selben Tag davor
(Implementierungsstand nach `main` und der
Oberfläche für Module und das Eintragen, Issue #25); am selben Tag davor
(Implementierungsstand nach dem
Zielvergleich, Issue #52); davor am 08.12.2026 (nach der Wochenübersicht ohne
Zielvergleich, Issue #22); davor am 07.12.2026 (nach dem Speichern
und Löschen von Aktivitäten, Issues #19 und #24, und nach den Wochenzielen, Issue #21);
davor am 06.12.2026 (Implementierungsstand nach dem Umbau der
Modulverwaltung, Issue #49, nach der Längengrenze, Issue #8, nach der Datenbank,
Issue #23, nach der Prüfung von Dauer und Datum, Issue #50, und nach den Kalenderwochen,
Issue #51); davor am 05.12.2026 (Verfeinerung der Schichten nach
[ADR-004](adr-004-verfeinerung-der-schichten.md), Issue #47); davor am 03.12.2026 (Wochenziele je Kalenderwoche,
Aufrufrichtung, Tabelle ADR → NFR; UML-Komponentendiagramm mit Schnittstellen statt
des bisherigen Flussdiagramms; Zuordnung der Artefakte zu den 4+1-Sichten, Prozesssicht
am selben Tag präzisiert)

Der Lernzeit-Tracker ist als lokale Windows-App geplant. Der Entwurf teilt die App in drei Bereiche auf:

| Bereich | Aufgabe |
|---|---|
| Benutzeroberfläche | Nimmt Eingaben entgegen, wechselt zwischen Kalenderwochen und zeigt Einträge, Fehlermeldungen, Sicherheitsabfragen vor dem Löschen und die Wochenübersicht an. |
| Anwendungslogik | Prüft Eingaben, bestimmt die Kalenderwoche, fordert die Wochensummen bei der Datenspeicherung an und vergleicht die Lernzeit mit dem Wochenziel dieser Woche. Rechnet das Wochenziel von Stunden in Minuten um. |
| Datenspeicherung | Speichert und lädt Module, Aktivitäten und die Wochenziele je Kalenderwoche lokal in SQLite. Liefert die Summen einer Woche je Modul und je Kategorie. |

*Ergänzt am 03.12.2026:* Die Oberfläche ruft nur die Anwendungslogik auf, die
Anwendungslogik ruft die Datenspeicherung auf. Die Oberfläche greift nie direkt auf die
Speicherung zu ([ADR-002](adr-002-schichtenarchitektur.md)).

*Ergänzt am 05.12.2026 (geplant, noch nicht implementiert):* Jede Schicht ist ein Paket. Darin hat jede Ansicht, jeder Service
und jedes Repository genau eine fachliche Aufgabe
([ADR-004](adr-004-verfeinerung-der-schichten.md)):

| Aufgabe | Oberfläche (`src/oberflaeche/`) | Anwendungslogik (`src/logik/`) | Datenspeicherung (`src/speicherung/`) |
|---|---|---|---|
| Module verwalten (REQ-01) | `ModulAnsicht` | `ModulService` | `ModulRepository` |
| Aktivitäten erfassen, Modul zuordnen, löschen (REQ-02, REQ-03, REQ-07) | `AktivitaetAnsicht` | `AktivitaetService` | `AktivitaetRepository` |
| Wochenziel festlegen, ändern, löschen (REQ-04) | `WochenzielAnsicht` | `WochenzielService` | `WochenzielRepository` |
| Wochenübersicht und Zielvergleich (REQ-05; Vergleich aus REQ-04) | `WochenuebersichtAnsicht` | `WochenuebersichtService` | nutzt `AktivitaetRepository` und `WochenzielRepository` |
| Fenster und Wochenwechsel | `Hauptfenster` | `kalenderwoche` (Funktionen) | – |
| Hilfsaufgaben | `dialoge`, `formatierung` (Funktionen) | – | `datenbank` (Funktionen) |
| *seit #74:* Gestaltung und Navigation | `gestaltung` (Funktionen und Konstanten), `bausteine` (Funktionen, `Tabelle`, `Fortschrittsbalken`), `Navigation` | – | – |

Das Startmodul `src/main.py` erzeugt und verbindet alle Teile. Die Datenobjekte `Modul`,
`Aktivitaet` und `Wochenuebersicht` liegen im neutralen Modul `src/datenobjekte.py`, das
alle Schichten nutzen dürfen. Die dauerhafte Speicherung (REQ-06) übernehmen alle drei
Repositories.

*Implementierungsstand 06.12.2026 (#49):* Umgesetzt ist nur die Zeile „Module verwalten“
in Anwendungslogik und Datenspeicherung: `ModulService` und `ModulRepository`, dazu
`datenbank.tabellen_anlegen` (bisher nur Tabelle `modul`) und das Datenobjekt `Modul`. Die
Oberfläche, `main.py` und alle anderen Teile sind geplant.
*Ergänzt nach #23:* `datenbank.verbindung_oeffnen` und `datenbank.tabellen_anlegen` sind
vollständig; die Datenspeicherung legt damit alle drei Tabellen an. Die Repositories für
Aktivitäten und Wochenziele sind weiter geplant.
*Ergänzt nach #50:* Aus der Zeile „Aktivitäten erfassen“ sind in der Anwendungslogik nur
die Prüffunktionen `aktivitaeten.dauer_pruefen` und `aktivitaeten.datum_pruefen` umgesetzt;
`AktivitaetService`, `AktivitaetRepository` und die Ansicht sind geplant.
*Ergänzt nach #51:* Aus der Zeile „Fenster und Wochenwechsel“ ist das Funktionsmodul
`kalenderwoche` umgesetzt; das `Hauptfenster` ist geplant.
*Ergänzt nach #19:* Aus der Zeile „Aktivitäten erfassen“ sind jetzt auch
`AktivitaetService.eintragen` und `AktivitaetRepository.speichern` umgesetzt; Lesen,
Summen (#22), Löschen (#24) und die Ansicht sind geplant.
*Ergänzt nach #24:* Das Löschen (`AktivitaetService.loeschen`,
`AktivitaetRepository.loeschen`) ist umgesetzt; Lesen, Summen (#22) und die Ansicht sind
geplant.
*Ergänzt nach #21:* Aus der Zeile „Wochenziel festlegen, ändern, löschen“ sind `WochenzielService` mit `festlegen`
und `loeschen`, `wochenziele.stunden_pruefen` und `WochenzielRepository` umgesetzt; die
Ansicht (#26), die Wochenübersicht (#22) und der Zielvergleich (#52) sind geplant.
*Ergänzt nach #22:* Aus der Zeile „Wochenübersicht und Zielvergleich“ ist der
`WochenuebersichtService` ohne Zielvergleich umgesetzt, dazu Lesen und Summen im
`AktivitaetRepository`; der Zielvergleich (#52) und die Ansicht (#26) sind geplant. Bis
#52 nutzt der `WochenuebersichtService` nur das `AktivitaetRepository`; die Nutzung des
`WochenzielRepository` in dieser Zeile gehört zum Zielvergleich und ist geplant.
*Ergänzt nach #52:* Der Zielvergleich ist umgesetzt. Der `WochenuebersichtService` nutzt
jetzt wie in dieser Zeile `AktivitaetRepository` und `WochenzielRepository`; geplant ist
aus der Zeile nur noch die Ansicht (#26).
*Ergänzt nach #25:* `src/main.py` ist umgesetzt und verbindet die Teile für Module und
Aktivitäten. In der Oberfläche sind `ModulAnsicht` (Zeile „Module verwalten“),
`AktivitaetAnsicht` ohne Liste der Einträge und ohne Löschen (Zeile „Aktivitäten
erfassen“) und das `Hauptfenster` ohne angezeigte Woche und Wochenwechsel umgesetzt, dazu
aus den Hilfsaufgaben `dialoge.meldung_zeigen` und `formatierung.datum_text_erzeugen`.
Geplant (#26) sind `WochenzielAnsicht`, `WochenuebersichtAnsicht`, Liste und Löschen in der
`AktivitaetAnsicht`, Woche und Wochenwechsel im `Hauptfenster`,
`dialoge.loeschen_bestaetigen` und `formatierung.stunden_text_erzeugen`.
*Ergänzt nach #26:* Die gesamte Oberfläche ist umgesetzt: `WochenzielAnsicht` und
`WochenuebersichtAnsicht` (Zeilen „Wochenziel festlegen“ und „Wochenübersicht anzeigen“),
Liste und Löschen in der `AktivitaetAnsicht`, Woche und Wochenwechsel im `Hauptfenster`,
`dialoge.loeschen_bestaetigen` und `formatierung.stunden_text_erzeugen`. Neu, aber nicht
in der Tabelle, sind die Hilfsfunktionen `formatierung.ziel_text_erzeugen` und
`formatierung.woche_text_erzeugen`. Aus der Tabelle ist nichts mehr geplant.

## Beispiel: UC-01 – Aktivität eintragen

*Ab 05.12.2026 (ADR-004):* Die `AktivitaetAnsicht` gibt den Eintrag an den
`AktivitaetService` weiter. Er prüft die Eingaben und übergibt einen gültigen Eintrag an
das `AktivitaetRepository`. Der folgende Text beschreibt denselben Ablauf auf Ebene der
Schichten.

Die Benutzeroberfläche gibt den Eintrag an die Anwendungslogik weiter. Bei gültigen Eingaben speichert die App den Eintrag und zeigt ihn in der Liste an. Bei einem Fehler zeigt die Oberfläche einen Hinweis an.

Durch diese Aufteilung kann die Anwendungslogik unabhängig von der Oberfläche getestet werden.

## Komponentendiagramm

*Am 03.12.2026 ersetzt dieses UML-Komponentendiagramm das bisherige Mermaid-Flussdiagramm.
Am 05.12.2026 nach [ADR-004](adr-004-verfeinerung-der-schichten.md) verfeinert.*

![UML-Komponentendiagramm des Lernzeit-Trackers](komponentendiagramm.svg)

*Erläuterung, Stand 05.12.2026:*

- Die drei äußeren Komponenten sind die drei Schichten aus
  [ADR-002](adr-002-schichtenarchitektur.md). Jede enthält als innere Teile ihre Ansichten,
  Services oder Repositories und Hilfsmodule ([ADR-004](adr-004-verfeinerung-der-schichten.md)).
- Ansicht, Service und Repository einer Aufgabe stehen in einer Zeile, damit die
  Verantwortung von links nach rechts ablesbar ist.
- **Schnittstellen:** Die Anwendungslogik bietet fünf Schnittstellen an (Kalenderwoche,
  Modulverwaltung, Aktivitaetserfassung, Wochenuebersicht, Wochenziele), die
  Datenspeicherung drei (Moduldaten, Aktivitaetsdaten, Wochenzieldaten). Lollipop =
  angeboten, Halbkreis = benötigt (Kursbuch Kap. 3.4.1).
- **Ports:** Die Verbindungen führen von einem inneren Teil über den Rand der umschließenden
  Komponente. Diese Übergänge sind als Ports gezeichnet, wie in der Musterlösung zu Übung 3,
  Aufgabe 4a am Rand der umschließenden Komponente.
- **«use»-Pfeile:** Nutzt ein Teil eine Schnittstelle aus einer anderen Zeile, zeigt ein
  gestrichelter Pfeil vom Nutzer zur Schnittstelle, zum Beispiel der
  `WochenuebersichtService` zu Aktivitaetsdaten und Wochenzieldaten. Die Schnittstelle
  Wochenuebersicht nutzt das `Hauptfenster`; es gibt das Ergebnis an die
  `WochenuebersichtAnsicht` weiter.
- Nicht im Diagramm: Abhängigkeiten innerhalb einer Schicht (zum Beispiel Ansichten →
  `dialoge`) zeigt das Klassendiagramm. `main.py` ist keine Komponente; es erzeugt und
  verbindet alle Teile.
- *Bis 08.12.2026 stand hier:* „Die Klassen sind geplant; seit 06.12.2026 (#49) sind
  `ModulService` und `ModulRepository` implementiert.“ *Stand 08.12.2026:* Implementiert
  sind in der Anwendungslogik `ModulService` (#49), `AktivitaetService` mit `eintragen`
  (#19) und `loeschen` (#24), `WochenzielService` mit `festlegen` und `loeschen` (#21) und
  `WochenuebersichtService` mit `berechnen` ohne Zielvergleich (#22), dazu das
  Funktionsmodul `kalenderwoche` (#51); in der Datenspeicherung `ModulRepository`,
  `AktivitaetRepository`, `WochenzielRepository` und `datenbank`; außerdem die
  Datenobjekte `Modul`, `Aktivitaet` und `Wochenuebersicht` (ohne die Felder des
  Zielvergleichs). Geplant sind die gesamte Oberfläche (#25, #26), `main.py` und der
  Zielvergleich (#52). Der «use»-Pfeil vom `WochenuebersichtService` zu Wochenzieldaten
  zeigt die Zielarchitektur; bis #52 nutzt der implementierte Service nur
  Aktivitaetsdaten. *Stand 09.12.2026 (#52):* Auch der Zielvergleich ist implementiert;
  der «use»-Pfeil vom `WochenuebersichtService` zu Wochenzieldaten entspricht jetzt dem
  Code, und `Wochenuebersicht` hat alle Felder. Geplant sind nur noch die Oberfläche
  (#25, #26) und `main.py`. *Stand 09.12.2026 (#25):* `main.py` ist implementiert; die
  `ModulAnsicht` nutzt die Schnittstelle Modulverwaltung, die `AktivitaetAnsicht` die
  Schnittstellen Aktivitaetserfassung und Modulverwaltung. Geplant sind noch die übrigen
  Teile der Oberfläche (#26). *Stand 09.12.2026 (#26):* Die gesamte Oberfläche ist
  implementiert; die `WochenzielAnsicht` nutzt die Schnittstelle Wochenzielverwaltung,
  die `WochenuebersichtAnsicht` erhält die `Wochenuebersicht` vom `Hauptfenster`, das die
  Schnittstelle Wochenauswertung nutzt. Nichts aus dem Diagramm ist mehr geplant. Das
  Diagramm selbst ist unverändert. Alle Klassen stehen im
  [UML-Klassendiagramm](../design/klassendiagramm.md) (Issue #15, ersetzt das Moduldiagramm).
  Welche Methoden zu jeder Schnittstelle gehören, steht seit 05.12.2026 (#16) im
  [Schnittstellenentwurf](../design/schnittstellen.md#schnittstellen-im-komponentendiagramm).
- Quelle des Bildes: [`diagramme_erzeugen.py`](../design/diagramme_erzeugen.py).

*Bisherige Erläuterung, Stand 03.12.2026 (abgelöst durch ADR-004; die Aussage „Kein Port“
gilt nicht mehr, weil die Komponenten jetzt innere Teile haben):*

- Die drei Komponenten entsprechen den drei Schichten aus
  [ADR-002](adr-002-schichtenarchitektur.md) und je einer Python-Datei.
- **Angebotene Schnittstelle (Lollipop):** Kreis an der anbietenden Komponente.
  **Benötigte Schnittstelle (Socket):** Halbkreis an der nutzenden Komponente. Wo eine
  Komponente die Schnittstelle der anderen nutzt, steckt der Socket auf dem Lollipop
  (Kursbuch Kap. 3.4.1).
- Die gestrichelten Pfeile «use» zeigen von der nutzenden zur genutzten Komponente. Es
  gibt nur Abhängigkeiten von oben nach unten.
- Welche Funktionen zu jeder Schnittstelle gehören, steht im
  [Schnittstellenentwurf](../design/schnittstellen.md#schnittstellen-im-komponentendiagramm).
- Nicht im Diagramm: Das Startmodul `main.py` gehört zu keiner der drei Schichten und ist
  deshalb keine Komponente. Es ruft beim Start direkt die Datenbankfunktionen
  `verbindung_oeffnen` und `tabellen_anlegen` aus `speicherung.py` auf und startet danach
  die Oberfläche. Das zeigte das UML-Moduldiagramm (seit 05.12.2026
  [Klassendiagramm](../design/klassendiagramm.md)).
- **Kein Port:** Nach Kursbuch Kap. 3.4.1 ist ein Port ein ausdrücklicher
  Interaktionspunkt am Rand einer Komponente. Dort werden angebotene und benötigte
  Schnittstellen gebündelt. In der Musterlösung zu Übung 3, Aufgabe 4a sitzt der Port am
  Rand des Backends, für die Verbindung zu einem externen System (Zahlungsdienstleister
  oder App). Der Lernzeit-Tracker hat keine solche Systemgrenze: Alle drei Komponenten
  laufen in einem Python-Prozess auf einem Rechner. Es gibt weder ein externes System noch
  eine umschließende Komponente. Die acht Schnittstellen sind direkt als Lollipop und
  Socket verbunden. Ein Port würde deshalb keine zusätzliche Information zeigen.
- Quelle des Bildes: [`diagramme_erzeugen.py`](../design/diagramme_erzeugen.py).

Beim Eintragen einer Aktivität übergibt die Oberfläche das Datum, die Dauer, die Kategorie und bei Lernaktivitäten das Modul. Die Anwendungslogik prüft die Eingaben und veranlasst bei gültigen Daten die Speicherung. Die Oberfläche zeigt anschließend das Ergebnis an.

Weitere Diagramme: [Verteilungsdiagramm](verteilung.md) und
[UML-Klassendiagramm](../design/klassendiagramm.md) nach ADR-004 (ersetzt am 05.12.2026
das Moduldiagramm; *bis 08.12.2026 stand hier* „geplant, implementiert bisher nur die
Modulverwaltung“; *Stand 08.12.2026:* Anwendungslogik und Datenspeicherung bis auf den
Zielvergleich (#52) implementiert, Oberfläche geplant; *seit 09.12.2026 (#52)*
Anwendungslogik und Datenspeicherung vollständig implementiert; *seit #25* auch `main`
und die Oberfläche für Module und das Eintragen; *seit #26* vollständig implementiert).
Welche
Sicht welches Diagramm abdeckt, zeigt der Abschnitt
[Einordnung in das 4+1-Sichtenmodell](#einordnung-in-das-41-sichtenmodell-ergänzt-am-03122026).

## Geplante Python-Module

*Ab 05.12.2026 (ADR-004, geplant, noch nicht implementiert):* Die Programmdateien liegen in drei Paketen. Je Paket gibt es
zusätzlich eine `__init__.py`.

| Datei | Aufgabe |
|---|---|
| `main.py` | Startmodul: öffnet die Datenbank, legt fehlende Tabellen an, erzeugt Repositories, Services und Hauptfenster und verbindet sie. |
| `datenobjekte.py` | Unveränderliche Datenobjekte `Modul`, `Aktivitaet`, `Wochenuebersicht` für alle Schichten. |
| `oberflaeche/hauptfenster.py` | Fenster, angezeigte Woche und Wochenwechsel; aktualisiert die Ansichten. |
| `oberflaeche/modul_ansicht.py` | Module anlegen, umbenennen und anzeigen. |
| `oberflaeche/aktivitaet_ansicht.py` | Aktivität eingeben und löschen; Liste der Einträge der Woche. |
| `oberflaeche/wochenziel_ansicht.py` | Wochenziel festlegen, ändern und löschen. |
| `oberflaeche/wochenuebersicht_ansicht.py` | Summen je Modul und Kategorie und Zielvergleich anzeigen. |
| `oberflaeche/dialoge.py` | Meldungen und Sicherheitsabfrage vor dem Löschen. |
| `oberflaeche/formatierung.py` | Minuten als Stunden und Minuten anzeigen. |
| *seit #74* `oberflaeche/gestaltung.py` | Farben, Schriften, Abstände und ttk-Stile an einer Stelle; Bilder laden, Anwendungsicon setzen. |
| *seit #74* `oberflaeche/bausteine.py` | Wiederverwendbare Gestaltungselemente: Karte, Kennzahl, Tabelle mit Scrollleisten und Leerhinweis, Fortschrittsbalken. |
| *seit #74* `oberflaeche/navigation.py` | `Navigation`: linke Leiste mit Logo und den drei Bereichen. |
| *seit #74* `oberflaeche/bilder/` | Anwendungsicon (16, 32, 48, 256 Pixel) und drei Navigationssymbole als PNG; keine Python-Datei. |
| `logik/module.py` | `ModulService`: Modulnamen prüfen, Module anlegen, umbenennen, laden. |
| `logik/aktivitaeten.py` | `AktivitaetService`: Datum, Dauer, Kategorie und Modul prüfen; eintragen und löschen. |
| `logik/wochenziele.py` | `WochenzielService`: Stunden prüfen, in Minuten umrechnen; Ziel festlegen und löschen. |
| `logik/wochenauswertung.py` | `WochenuebersichtService`: Wochenübersicht und fehlende Minuten berechnen. |
| `logik/kalenderwoche.py` | Montag und Kalenderwoche eines Datums bestimmen, Woche wechseln. |
| `speicherung/datenbank.py` | Verbindung öffnen, Tabellen anlegen. |
| `speicherung/modul_repository.py` | `ModulRepository`: Tabelle der Module. |
| `speicherung/aktivitaet_repository.py` | `AktivitaetRepository`: Tabelle der Aktivitäten, Summen einer Woche. |
| `speicherung/wochenziel_repository.py` | `WochenzielRepository`: Tabelle der Wochenziele. |

*Implementierungsstand 09.12.2026 (zuerst am 06.12.2026 nach #49; ergänzt nach #8, #23, #50, #51, #19, #24, #21, #22, #52, #25 und #26):* Vorhanden sind:

- `datenobjekte.py`, *bis #22* nur mit `Modul`, *seit #22* auch mit `Aktivitaet` und
  `Wochenuebersicht` (ohne die Felder des Zielvergleichs, #52); *seit #52* hat
  `Wochenuebersicht` alle Felder;
- `logik/module.py`, seit #8 mit der Längengrenze nach E14;
- `logik/aktivitaeten.py`, seit #50 mit `dauer_pruefen` und `datum_pruefen`
  (*bis #19:* `KATEGORIEN` und `AktivitaetService` geplant); seit #19 auch mit
  `KATEGORIEN` und `AktivitaetService.eintragen` (`loeschen` geplant, #24; *seit #24*
  umgesetzt);
- `logik/kalenderwoche.py`, seit #51 vollständig;
- `logik/wochenziele.py`, seit #21 mit `stunden_pruefen` und `WochenzielService`
  (`festlegen`, `loeschen`);
- `logik/wochenauswertung.py`, seit #22 mit `WochenuebersichtService.berechnen` ohne
  Zielvergleich (`fehlende_minuten_berechnen` folgt mit #52); *seit #52* mit dem
  Zielvergleich und `fehlende_minuten_berechnen`;
- `speicherung/modul_repository.py`;
- `speicherung/aktivitaet_repository.py`, seit #19 nur mit `speichern` (lesende Methoden
  #22, `loeschen` #24); *seit #24* auch mit `loeschen`; *seit #22* auch mit
  `im_zeitraum_laden`, `lernzeit_je_modul` und `zeit_je_kategorie`;
- `speicherung/wochenziel_repository.py`, seit #21 mit `speichern`, `laden` und `loeschen`;
- `speicherung/datenbank.py`, seit #23 mit `verbindung_oeffnen` und `tabellen_anlegen`
  für alle drei Tabellen (*bis #23* nur `tabellen_anlegen` für die Tabelle `modul`);
- die `__init__.py` von `logik/` und `speicherung/`;
- *seit #25* `main.py`, `oberflaeche/__init__.py`, `oberflaeche/hauptfenster.py`,
  `oberflaeche/modul_ansicht.py`, `oberflaeche/aktivitaet_ansicht.py` (ohne Liste und
  Löschen), `oberflaeche/dialoge.py` (nur `meldung_zeigen`) und
  `oberflaeche/formatierung.py` (nur `datum_text_erzeugen`); *seit #26* ist
  `aktivitaet_ansicht.py` mit Liste und Löschen vollständig, `hauptfenster.py` mit
  angezeigter Woche und Wochenwechsel, `dialoge.py` auch mit `loeschen_bestaetigen` und
  `formatierung.py` auch mit `stunden_text_erzeugen`, `ziel_text_erzeugen` und
  `woche_text_erzeugen`;
- *seit #26* `oberflaeche/wochenziel_ansicht.py` und
  `oberflaeche/wochenuebersicht_ansicht.py`.

Alle anderen Dateien der Tabelle sind geplant. *Seit #25* sind das nur noch
`oberflaeche/wochenziel_ansicht.py` und `oberflaeche/wochenuebersicht_ansicht.py` (#26). *Seit #26*
ist keine Datei der Tabelle mehr geplant. `anwendungslogik.py` und `speicherung.py`
gibt es seit #49 nicht mehr.

*Seit #74 (10.12.2026):* Die Oberfläche hat eine einheitliche Gestaltung
([Gestaltungskonzept](../design/gestaltungskonzept.md)). Neu in `src/oberflaeche/` sind
`gestaltung.py`, `bausteine.py`, `navigation.py` und der Ordner `bilder/`; geändert sind
die vier Ansichten, `hauptfenster.py` und `formatierung.py` (`kennzahl_text_erzeugen`,
`fortschritt_prozent_berechnen`). Die Schichten und Importrichtungen bleiben gleich: Die
neuen Dateien importieren nur aus `oberflaeche` und der Standardbibliothek (`tkinter`,
`pathlib`, `typing`); `logik`, `speicherung`, `datenobjekte.py` und `main.py` sind
unverändert. Der Prozentwert des Fortschrittsbalkens ist ein reiner Anzeigewert; ob das
Ziel erreicht ist, entscheidet weiter der `WochenuebersichtService` (E20). Das
Entwicklungsskript `werkzeuge/bilder_erzeugen.py`, das die Bilder erzeugt, gehört nicht
zur Anwendung und wird von ihr nicht importiert.

*Bisherige Planung, Stand 03.12.2026 (abgelöst durch ADR-004):*

| Datei | Aufgabe |
|---|---|
| `main.py` | Startet den Lernzeit-Tracker: öffnet über `speicherung.py` die Datenbank `lernzeit.db` im Projektstammverzeichnis, legt fehlende Tabellen an und startet `oberflaeche.py`. |
| `oberflaeche.py` | Zeigt die Tkinter-Fenster für die Eingabe und die Wochenübersicht. Übergibt Eingaben an die Anwendungslogik und zeigt das Ergebnis an. Zeigt vor dem Löschen eine Sicherheitsabfrage. |
| `anwendungslogik.py` | Prüft die Eingaben, bestimmt die Kalenderwoche eines Datums, rechnet das Wochenziel von Stunden in Minuten um und berechnet aus der Lernzeit und dem Wochenziel der gewählten Woche die noch fehlenden Minuten. |
| `speicherung.py` | Speichert Module, Aktivitäten und die Wochenziele je Kalenderwoche in SQLite. Liefert für die ausgewählte Woche die Summen je Modul und Kategorie. |

*Stand am 03.12.2026:* Vorhanden sind `anwendungslogik.py` und `speicherung.py` mit
Funktionen für einen Teil der Modulverwaltung (REQ-01). `main.py`, `oberflaeche.py` und
die übrigen Funktionen sind geplant.

### Beispiel für die Aufteilung

Bei UC-01 prüft `anwendungslogik.py`, ob für die Kategorie „Lernen“ ein
Modul ausgewählt wurde. Fehlt das Modul, zeigt `oberflaeche.py` einen
Hinweis. Ist der Eintrag gültig, übergibt die Logik ihn an `speicherung.py`.
So lässt sich die Regel zur Modulpflicht auch ohne geöffnetes Fenster testen.
*(Stand 03.12.2026; ab 05.12.2026 übernehmen `AktivitaetService`, `AktivitaetAnsicht` und
`AktivitaetRepository` diese Aufgaben.)*

## Architekturentscheidungen und Qualitätsanforderungen (ergänzt am 03.12.2026)

Eine Architekturentscheidung kann eine Qualitätsanforderung unterstützen. Ob die
Anforderung erfüllt ist, zeigt erst ihre Prüfung.

| ADR | Unterstützte NFR | Begründung | Nachweis (Stand 04.12.2026) |
|---|---|---|---|
| [ADR-001](adr-001-technologiewahl.md) Python und Tkinter | NFR-01 indirekt; außerdem die funktionale Anforderung REQ-06.3 (Offline-Nutzung, bis 04.12.2026 NFR-03) | Die App läuft lokal ohne Server und Netzwerk. Tkinter ermöglicht ein einfaches lokales Eingabeformular. | REQ-06.3: AC-06.5 (Start und Eintrag ohne Netzwerk); NFR-01: Test mit drei Personen. Beide noch nicht durchgeführt. |
| [ADR-002](adr-002-schichtenarchitektur.md) Drei Schichten | NFR-05 direkt; NFR-01 und NFR-02 nur indirekt | Die Oberfläche lässt sich ändern, ohne die Logik anzufassen. Zielvergleich und Wochenabfragen sind einzeln testbar. Die Trennung dient vor allem der Testbarkeit. Abhängigkeiten verlaufen nur von oben nach unten (NFR-05). | NFR-05: automatisierte Importprüfung, noch nicht durchgeführt. NFR-02 misst die gesamte Antwortzeit; der Mehraufwand der Schichten wird nicht einzeln gemessen. Messung noch nicht durchgeführt. |
| [ADR-004](adr-004-verfeinerung-der-schichten.md) Verfeinerung der Schichten (ergänzt am 05.12.2026) | NFR-05 direkt; NFR-01, NFR-02 und NFR-04 nicht berührt | Jede Schicht ist ein eigenes Paket; die Oberfläche importiert weder Speicherung noch `sqlite3`, die Speicherung nicht die Logik. | NFR-05: *ergänzt am 06.12.2026:* automatisierte Importprüfung TC-I-ARC-01 mit 0 Verstößen auf dem Stand nach #49 ([Lauf 5](../testing/testlaeufe.md#lauf-5--modulverwaltung-nach-adr-004-issue-49)); bei jeder weiteren Implementierung erneut auszuführen. Die Nachweise für NFR-01, NFR-02 und NFR-04 stehen weiterhin aus. |
| [ADR-003](adr-003-datenspeicherung.md) SQLite | NFR-02 und NFR-04 direkt; außerdem REQ-06.3 (bis 04.12.2026 NFR-03) | Die Einträge einer Woche lassen sich in der Datenbank effizient filtern und summieren. Jede Änderung wird als abgeschlossene Transaktion in die Datenbankdatei geschrieben. Die Datenbank ist eine lokale Datei; es ist kein Netzwerk nötig. | NFR-02: Messung mit 1.000 Einträgen; NFR-04: 5 Versuche mit beendetem Prozess; REQ-06.3: AC-06.5. Alle noch nicht durchgeführt; die Zwei-Sekunden-Grenze ist nicht nachgewiesen. |

## Einordnung in das 4+1-Sichtenmodell (ergänzt am 03.12.2026)

Das 4+1-Sichtenmodell nach Kruchten ordnet die Architekturbeschreibung in vier Sichten,
die durch Szenarien verbunden sind (Kursbuch Kap. 3.4.2, S. 113–116). Die Tabelle ordnet
die vorhandenen Dokumente den Sichten zu. Sie beschreibt nur, was es gibt; fehlende oder
eingeschränkte Teile sind ausdrücklich genannt.

| Sicht | Inhalt nach Kursbuch | Dokumente im Projekt | Begründung und Stand |
|---|---|---|---|
| Logische Sicht | Funktionale Anforderungen; Klassen, Objekte und ihre Beziehungen; für Endnutzer und Fachexperten | [Datenmodell](../design/datenmodell.md) mit ER-Diagramm der fachlichen Begriffe Modul, Aktivität und Wochenziel; [Glossar](../requirements/anforderungen.md#glossar); fachliche Wertemenge «enumeration» Kategorie im Moduldiagramm (bis 05.12.2026; seit dem Konstante `KATEGORIEN` im [Klassendiagramm](../design/klassendiagramm.md)) | *Historischer Entwurfsstand vom 03.12.2026:* **Eingeschränkt:** Der Lernzeit-Tracker hat keine Klassen (ADR-002). Es gibt deshalb kein Klassen- oder Objektdiagramm der Fachobjekte. Die fachlichen Begriffe und ihre Beziehungen zeigt stattdessen das ER-Diagramm. *Ab 05.12.2026:* Mit [ADR-004](adr-004-verfeinerung-der-schichten.md) sind Klassen geplant; seit 06.12.2026 (#49) ist davon das Datenobjekt `Modul` implementiert; Klassendiagramm (Issue #15): [klassendiagramm.md](../design/klassendiagramm.md). *Stand 08.12.2026:* Implementiert sind die Datenobjekte `Modul` (#49) sowie `Aktivitaet` und `Wochenuebersicht` (#22; `Wochenuebersicht` ohne die Felder des Zielvergleichs, die mit #52 folgen) und die Klassen `ModulService` und `ModulRepository` (#49), `AktivitaetService` und `AktivitaetRepository` (Speichern #19, Löschen #24, Lesen und Summen #22), `WochenzielService` und `WochenzielRepository` (#21) sowie `WochenuebersichtService` (#22, ohne Zielvergleich). *Seit #52 (09.12.2026)* hat `Wochenuebersicht` alle Felder, und der `WochenuebersichtService` vergleicht die Lernzeit mit dem Wochenziel. Die Klassen der Oberfläche sind geplant (#25, #26). *Seit #25 (09.12.2026)* sind `Hauptfenster`, `ModulAnsicht` und `AktivitaetAnsicht` implementiert; `WochenzielAnsicht` und `WochenuebersichtAnsicht` sind geplant (#26). *Seit #26 (09.12.2026)* sind alle Klassen der Oberfläche implementiert. |
| Entwicklungssicht | Statische Softwarestruktur: Module, Schichten, Komponenten und ihre Schnittstellen; für Entwickler | [Komponentendiagramm](#komponentendiagramm) und [geplante Python-Module](#geplante-python-module) in diesem Dokument; [UML-Klassendiagramm](../design/klassendiagramm.md) (bis 05.12.2026 Moduldiagramm); [Schnittstellenentwurf](../design/schnittstellen.md); [ADR-002](adr-002-schichtenarchitektur.md); [Entwurfsprinzipien](../design/entwurfsprinzipien.md); [Coding-Standard](../coding-standard.md) | Am vollständigsten dokumentierte Sicht. *Historischer Entwurfsstand vom 03.12.2026:* Entworfen sind alle vier Module; im Code vorhanden sind `anwendungslogik.py` und `speicherung.py` mit einem Teil der Modulverwaltung. *Ab 05.12.2026:* Paketstruktur und Klassen nach [ADR-004](adr-004-verfeinerung-der-schichten.md) geplant. *Seit 06.12.2026 (#49):* Pakete `logik` und `speicherung` mit `ModulService`, `ModulRepository`, `datenbank.tabellen_anlegen` und `Modul` implementiert; die Importrichtung prüft der Architekturtest TC-I-ARC-01. *Seit #8:* `logik/module.py` mit der Längengrenze nach E14. *Seit #23:* `speicherung/datenbank.py` mit `verbindung_oeffnen` und `tabellen_anlegen` für alle drei Tabellen. *Seit #50:* dazu `aktivitaeten.dauer_pruefen` und `aktivitaeten.datum_pruefen`, *seit #51* das Funktionsmodul `kalenderwoche`. *Seit #19 und #24:* `AktivitaetService` mit `eintragen` und `loeschen` und `AktivitaetRepository` mit `speichern` und `loeschen`; *seit #21:* `logik/wochenziele.py` mit `WochenzielService` und `speicherung/wochenziel_repository.py`; *seit #22:* `logik/wochenauswertung.py` mit `WochenuebersichtService.berechnen` ohne Zielvergleich, die Lesemethoden des `AktivitaetRepository` und die Datenobjekte `Aktivitaet` und `Wochenuebersicht`. Der `WochenuebersichtService` nutzt bis #52 nur die Schnittstelle Aktivitaetsdaten. Geplant sind das Paket `oberflaeche` und `main.py` (#25, #26) und der Zielvergleich (#52). *Seit #52 (09.12.2026)* ist der Zielvergleich implementiert und nutzt die Schnittstelle Wochenzieldaten; geplant sind nur noch `oberflaeche` und `main.py`. *Seit #25:* `main.py` und das Paket `oberflaeche` mit `hauptfenster.py`, `modul_ansicht.py`, `aktivitaet_ansicht.py`, `dialoge.py` und `formatierung.py`; geplant sind `wochenziel_ansicht.py` und `wochenuebersicht_ansicht.py` (#26). *Seit #26* sind auch diese beiden Dateien implementiert; das Klassendiagramm ist an den Stand angepasst. Das Klassendiagramm ist seit 05.12.2026 angepasst (#15), ebenso Schnittstellenentwurf, Sequenzdiagramme, Entwurfsprinzipien und die Namen im Datenmodell (#16). |
| Prozesssicht | Verhalten zur Laufzeit: Nebenläufigkeit, Synchronisation, Performance; Prozesse und Threads | [Ablauf UC-01](../design/ablauf-uc-01.md) und [Ablauf UC-02](../design/ablauf-uc-02.md) als Sequenzdiagramme; NFR-02 in den [Qualitätsanforderungen](../requirements/qualitaetsanforderungen.md) | **Eingeschränkt relevant:** Die App läuft als ein Python-Prozess mit der Tkinter-Ereignisschleife. Der Entwurf sieht keine zusätzlichen Threads oder Prozesse vor; ein eigenes Prozess- oder Thread-Diagramm gibt es deshalb nicht. Die Sequenzdiagramme zeigen den Ablauf der Aufrufe zur Laufzeit. Die Transaktion `BEGIN IMMEDIATE` beim Speichern und Umbenennen von Modulen sichert Schreibtransaktionen in der Datenbank ab: Die Prüfung auf Doppelnamen und das Schreiben laufen ohne Schreibzugriffe anderer Verbindungen dazwischen. Sie ist kein Nachweis einer implementierten parallelen Prozessarchitektur; eine solche gibt es nicht. Die Antwortzeit (NFR-02) ist noch nicht gemessen. *Seit #25* ist die Ereignisschleife umgesetzt (`Hauptfenster.starten`); es gibt weiterhin keine weiteren Threads. *Seit #26* läuft auch das Löschen mit Bestätigungsdialog (modaler `askyesno`-Dialog) in derselben Ereignisschleife; es gibt weiterhin keine weiteren Threads. |
| Physische Sicht | Verteilung der Software auf Hardware: Knoten und darauf installierte Artefakte | [Verteilungsdiagramm](verteilung.md); [ADR-001](adr-001-technologiewahl.md); [ADR-003](adr-003-datenspeicherung.md) | Ein einziger Knoten (Windows-PC) mit Python 3.9 und der Datei `lernzeit.db`. Es gibt keine Kommunikationspfade, weil kein Server beteiligt ist (REQ-06.3; bis 04.12.2026 NFR-03). |
| Szenarien (+1) | Use Cases und Abläufe, die die anderen Sichten verbinden; für alle Stakeholder | [Anwendungsfälle](../requirements/use-cases.md) mit [Use-Case-Diagramm](../requirements/use-case-diagramm-vorschau.png); Akzeptanzkriterien in den [Anforderungen](../requirements/anforderungen.md); die beiden Sequenzdiagramme | Die Sequenzdiagramme verbinden die Szenarien UC-01 und UC-02 mit den Modulen der Entwicklungssicht. *Ab 05.12.2026:* acht Use Cases UC-01 bis UC-08; der Link zeigt auf das neue Use-Case-Diagramm. |

## Änderungen

- **05.12.2026 (Issue #47):** Verfeinerung der Schichten nach
  [ADR-004](adr-004-verfeinerung-der-schichten.md) ergänzt: Zuordnung der Aufgaben zu
  Ansichten, Services und Repositories, neue Erläuterung des Komponentendiagramms mit Ports,
  geplante Dateien je Paket, Zeile ADR-004 in der Tabelle ADR → NFR, Hinweise in den
  4+1-Sichten; Aussagen vom 03.12.2026 als historischer Entwurfsstand gekennzeichnet;
  Moduldiagramm und Schnittstellenentwurf als noch anzupassen markiert (#15, #16). Link auf das Use-Case-Diagramm an die neue Datei angepasst. Die bisherigen
  Erläuterungen und die bisherige Modulplanung bleiben als Stand vom 03.12.2026 erhalten.
- **05.12.2026 (Issue #15):** Verweise auf das Moduldiagramm auf das neue
  [Klassendiagramm](../design/klassendiagramm.md) umgestellt.
- **05.12.2026 (Issue #16):** Komponentendiagramm an das Klassendiagramm angeglichen: Die
  Schnittstelle Wochenuebersicht nutzt jetzt das `Hauptfenster` («use»-Pfeil), nicht mehr die
  `WochenuebersichtAnsicht`. Verweis auf die Methoden je Schnittstelle im
  Schnittstellenentwurf ergänzt; Stand der Entwicklungssicht aktualisiert; beim
  `WochenzielService` das nicht vorgesehene „laden“ entfernt.
- **06.12.2026 (Issue #49):** Implementierungsstand nach dem Umbau der Modulverwaltung
  ergänzt: Hinweise unter der Aufgabentabelle und unter den geplanten Python-Modulen,
  Erläuterung des Komponentendiagramms, Nachweis für NFR-05 bei ADR-004, logische Sicht
  und Entwicklungssicht. Die Angaben vom 03.12.2026 und 05.12.2026 bleiben als
  historischer Stand erhalten.
- **06.12.2026 (Issue #8):** Hinweis zu `logik/module.py` in der Entwicklungssicht
  aktualisiert: Die Längengrenze nach E14 ist umgesetzt.
- **06.12.2026 (Issue #23):** Implementierungsstand unter der Aufgabentabelle und in der
  Entwicklungssicht ergänzt: `datenbank` ist vollständig.
- **06.12.2026 (Issue #50):** Implementierungsstand unter der Aufgabentabelle, bei den
  geplanten Python-Modulen und in der Entwicklungssicht ergänzt: In `logik/aktivitaeten.py`
  sind `dauer_pruefen` und `datum_pruefen` umgesetzt.
- **06.12.2026 (Issue #51):** Implementierungsstand an denselben drei Stellen ergänzt:
  `logik/kalenderwoche.py` ist umgesetzt.
- **07.12.2026 (Issue #19):** Implementierungsstand unter der Aufgabentabelle und bei den
  geplanten Python-Modulen ergänzt: `AktivitaetService.eintragen` und
  `speicherung/aktivitaet_repository.py` mit `speichern` sind umgesetzt.
- **07.12.2026 (Issue #24):** Implementierungsstand an denselben zwei Stellen ergänzt:
  Die beiden Methoden `loeschen` sind umgesetzt.
- **07.12.2026 (Issue #21):** Implementierungsstand an denselben zwei Stellen ergänzt:
  `logik/wochenziele.py` und `speicherung/wochenziel_repository.py` sind umgesetzt.
- **08.12.2026 (Issue #22):** Implementierungsstand an denselben zwei Stellen ergänzt:
  `logik/wochenauswertung.py` ohne Zielvergleich, die Lesemethoden des
  `AktivitaetRepository` und die Datenobjekte `Aktivitaet` und `Wochenuebersicht`. Danach
  veraltete Angaben nachgezogen: Stand im Kopf auf 08.12.2026 (mit 07.12.2026 als
  Zwischenstand); Erläuterung des Komponentendiagramms und Verweis auf das Klassendiagramm
  auf den implementierten Stand gebracht (alter Wortlaut als „bis 08.12.2026“ erhalten);
  Datum des Implementierungsstands bei den geplanten Python-Modulen auf 08.12.2026; logische
  Sicht und Entwicklungssicht um #19, #21, #22 und #24 ergänzt, die Entwicklungssicht
  außerdem um #8 und #23 (wie im Implementierungsstand bei den Python-Modulen). Überall klargestellt, dass
  der `WochenuebersichtService` bis #52 nur das `AktivitaetRepository` nutzt und
  Zielvergleich (#52) und Oberfläche (#25, #26) geplant sind; dazu ein Satz im Hinweis
  „Ergänzt nach #22“ unter der Aufgabentabelle. Der historische Stand nach #49 unter der
  Aufgabentabelle, die Aufgabentabelle selbst und die Diagramme sind unverändert.
- **09.12.2026 (Issue #52):** Implementierungsstand nach dem Zielvergleich ergänzt: im
  Kopf, im Hinweis „Ergänzt nach #52“ unter der Aufgabentabelle, in der Erläuterung des
  Komponentendiagramms, beim Verweis auf das Klassendiagramm, bei den geplanten
  Python-Modulen (`datenobjekte.py`, `logik/wochenauswertung.py`) und in der logischen
  Sicht und der Entwicklungssicht. Der bisherige Wortlaut bleibt als damaliger Stand
  stehen. Aufgabentabelle und Diagramme sind unverändert.
- **09.12.2026 (Issue #25):** Implementierungsstand nach `main` und der Oberfläche für
  Module und das Eintragen nachgetragen: im Kopf, im Hinweis „Ergänzt nach #25“ unter der
  Aufgabentabelle, in der Erläuterung des Komponentendiagramms, beim Verweis auf das
  Klassendiagramm, bei den geplanten Python-Modulen und in der logischen Sicht, der
  Entwicklungssicht und der Prozesssicht. Der bisherige Wortlaut bleibt als damaliger
  Stand stehen. Aufgabentabelle und Diagramme sind unverändert.
- **09.12.2026 (Issue #26):** Implementierungsstand nach der Oberfläche für
  Wochenübersicht, Wochenziel und Löschen nachgetragen: im Kopf, im Hinweis „Ergänzt nach
  #26“ unter der Aufgabentabelle, in der Erläuterung des Komponentendiagramms, beim
  Verweis auf das Klassendiagramm, bei den geplanten Python-Modulen und in der logischen
  Sicht, der Entwicklungssicht und der Prozesssicht. Der bisherige Wortlaut bleibt als
  damaliger Stand stehen. Aufgabentabelle und Komponentendiagramm sind unverändert.
