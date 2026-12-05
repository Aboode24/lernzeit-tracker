# Architekturübersicht

**Stand:** zuletzt aktualisiert am 03.12.2026 (Wochenziele je Kalenderwoche,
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

## Beispiel: UC-01 – Aktivität eintragen

Die Benutzeroberfläche gibt den Eintrag an die Anwendungslogik weiter. Bei gültigen Eingaben speichert die App den Eintrag und zeigt ihn in der Liste an. Bei einem Fehler zeigt die Oberfläche einen Hinweis an.

Durch diese Aufteilung kann die Anwendungslogik unabhängig von der Oberfläche getestet werden.

## Komponentendiagramm

*Am 03.12.2026 ersetzt dieses UML-Komponentendiagramm das bisherige Mermaid-Flussdiagramm.*

![UML-Komponentendiagramm des Lernzeit-Trackers](komponentendiagramm.svg)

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
  die Oberfläche. Das zeigt das [UML-Moduldiagramm](../design/moduldiagramm.md).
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
[UML-Moduldiagramm](../design/moduldiagramm.md) mit allen Funktionssignaturen. Welche
Sicht welches Diagramm abdeckt, zeigt der Abschnitt
[Einordnung in das 4+1-Sichtenmodell](#einordnung-in-das-41-sichtenmodell-ergänzt-am-03122026).

## Geplante Python-Module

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

## Architekturentscheidungen und Qualitätsanforderungen (ergänzt am 03.12.2026)

Eine Architekturentscheidung kann eine Qualitätsanforderung unterstützen. Ob die
Anforderung erfüllt ist, zeigt erst ihre Prüfung.

| ADR | Unterstützte NFR | Begründung | Nachweis (Stand 04.12.2026) |
|---|---|---|---|
| [ADR-001](adr-001-technologiewahl.md) Python und Tkinter | NFR-01 indirekt; außerdem die funktionale Anforderung REQ-06.3 (Offline-Nutzung, bis 04.12.2026 NFR-03) | Die App läuft lokal ohne Server und Netzwerk. Tkinter ermöglicht ein einfaches lokales Eingabeformular. | REQ-06.3: AC-06.5 (Start und Eintrag ohne Netzwerk); NFR-01: Test mit drei Personen. Beide noch nicht durchgeführt. |
| [ADR-002](adr-002-schichtenarchitektur.md) Drei Schichten | NFR-05 direkt; NFR-01 und NFR-02 nur indirekt | Die Oberfläche lässt sich ändern, ohne die Logik anzufassen. Zielvergleich und Wochenabfragen sind einzeln testbar. Die Trennung dient vor allem der Testbarkeit. Abhängigkeiten verlaufen nur von oben nach unten (NFR-05). | NFR-05: automatisierte Importprüfung, noch nicht durchgeführt. NFR-02 misst die gesamte Antwortzeit; der Mehraufwand der Schichten wird nicht einzeln gemessen. Messung noch nicht durchgeführt. |
| [ADR-003](adr-003-datenspeicherung.md) SQLite | NFR-02 und NFR-04 direkt; außerdem REQ-06.3 (bis 04.12.2026 NFR-03) | Die Einträge einer Woche lassen sich in der Datenbank effizient filtern und summieren. Jede Änderung wird als abgeschlossene Transaktion in die Datenbankdatei geschrieben. Die Datenbank ist eine lokale Datei; es ist kein Netzwerk nötig. | NFR-02: Messung mit 1.000 Einträgen; NFR-04: 5 Versuche mit beendetem Prozess; REQ-06.3: AC-06.5. Alle noch nicht durchgeführt; die Zwei-Sekunden-Grenze ist nicht nachgewiesen. |

## Einordnung in das 4+1-Sichtenmodell (ergänzt am 03.12.2026)

Das 4+1-Sichtenmodell nach Kruchten ordnet die Architekturbeschreibung in vier Sichten,
die durch Szenarien verbunden sind (Kursbuch Kap. 3.4.2, S. 113–116). Die Tabelle ordnet
die vorhandenen Dokumente den Sichten zu. Sie beschreibt nur, was es gibt; fehlende oder
eingeschränkte Teile sind ausdrücklich genannt.

| Sicht | Inhalt nach Kursbuch | Dokumente im Projekt | Begründung und Stand |
|---|---|---|---|
| Logische Sicht | Funktionale Anforderungen; Klassen, Objekte und ihre Beziehungen; für Endnutzer und Fachexperten | [Datenmodell](../design/datenmodell.md) mit ER-Diagramm der fachlichen Begriffe Modul, Aktivität und Wochenziel; [Glossar](../requirements/anforderungen.md#glossar); fachliche Wertemenge «enumeration» Kategorie im [Moduldiagramm](../design/moduldiagramm.md) | **Eingeschränkt:** Der Lernzeit-Tracker hat keine Klassen (ADR-002). Es gibt deshalb kein Klassen- oder Objektdiagramm der Fachobjekte. Die fachlichen Begriffe und ihre Beziehungen zeigt stattdessen das ER-Diagramm. |
| Entwicklungssicht | Statische Softwarestruktur: Module, Schichten, Komponenten und ihre Schnittstellen; für Entwickler | [Komponentendiagramm](#komponentendiagramm) und [geplante Python-Module](#geplante-python-module) in diesem Dokument; [UML-Moduldiagramm](../design/moduldiagramm.md); [Schnittstellenentwurf](../design/schnittstellen.md); [ADR-002](adr-002-schichtenarchitektur.md); [Entwurfsprinzipien](../design/entwurfsprinzipien.md); [Coding-Standard](../coding-standard.md) | Am vollständigsten dokumentierte Sicht. Entworfen sind alle vier Module; im Code vorhanden sind `anwendungslogik.py` und `speicherung.py` mit einem Teil der Modulverwaltung. |
| Prozesssicht | Verhalten zur Laufzeit: Nebenläufigkeit, Synchronisation, Performance; Prozesse und Threads | [Ablauf UC-01](../design/ablauf-uc-01.md) und [Ablauf UC-02](../design/ablauf-uc-02.md) als Sequenzdiagramme; NFR-02 in den [Qualitätsanforderungen](../requirements/qualitaetsanforderungen.md) | **Eingeschränkt relevant:** Die App läuft als ein Python-Prozess mit der Tkinter-Ereignisschleife. Der Entwurf sieht keine zusätzlichen Threads oder Prozesse vor; ein eigenes Prozess- oder Thread-Diagramm gibt es deshalb nicht. Die Sequenzdiagramme zeigen den Ablauf der Aufrufe zur Laufzeit. Die Transaktion `BEGIN IMMEDIATE` beim Speichern und Umbenennen von Modulen sichert Schreibtransaktionen in der Datenbank ab: Die Prüfung auf Doppelnamen und das Schreiben laufen ohne Schreibzugriffe anderer Verbindungen dazwischen. Sie ist kein Nachweis einer implementierten parallelen Prozessarchitektur; eine solche gibt es nicht. Die Antwortzeit (NFR-02) ist noch nicht gemessen. |
| Physische Sicht | Verteilung der Software auf Hardware: Knoten und darauf installierte Artefakte | [Verteilungsdiagramm](verteilung.md); [ADR-001](adr-001-technologiewahl.md); [ADR-003](adr-003-datenspeicherung.md) | Ein einziger Knoten (Windows-PC) mit Python 3.9 und der Datei `lernzeit.db`. Es gibt keine Kommunikationspfade, weil kein Server beteiligt ist (REQ-06.3; bis 04.12.2026 NFR-03). |
| Szenarien (+1) | Use Cases und Abläufe, die die anderen Sichten verbinden; für alle Stakeholder | [Anwendungsfälle](../requirements/use-cases.md) mit [Use-Case-Diagramm](../requirements/use-case-diagramm.svg); Akzeptanzkriterien in den [Anforderungen](../requirements/anforderungen.md); die beiden Sequenzdiagramme | Die Sequenzdiagramme verbinden die Szenarien UC-01 und UC-02 mit den Modulen der Entwicklungssicht. In `use-cases.md` verweist UC-02 noch auf die frühere Annahme A7; sie ist inzwischen als E11 entschieden. |
