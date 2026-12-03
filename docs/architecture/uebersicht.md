# Architekturübersicht

**Stand:** zuletzt aktualisiert am 03.12.2026 (Wochenziele je Kalenderwoche,
Aufrufrichtung, Tabelle ADR → NFR; UML-Komponentendiagramm mit Schnittstellen statt
des bisherigen Flussdiagramms)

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
[UML-Moduldiagramm](../design/moduldiagramm.md) mit allen Funktionssignaturen.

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

| ADR | Unterstützte NFR | Begründung | Nachweis (Stand 03.12.2026) |
|---|---|---|---|
| [ADR-001](adr-001-technologiewahl.md) Python und Tkinter | NFR-03 direkt, NFR-01 indirekt | Die App läuft lokal ohne Server und Netzwerk. Tkinter ermöglicht ein einfaches lokales Eingabeformular. | NFR-03: Start und Eintrag ohne Netzwerk; NFR-01: Test mit drei Personen. Beide noch nicht durchgeführt. |
| [ADR-002](adr-002-schichtenarchitektur.md) Drei Schichten | NFR-01 und NFR-02 nur indirekt | Die Oberfläche lässt sich ändern, ohne die Logik anzufassen. Zielvergleich und Wochenabfragen sind einzeln testbar. Die Trennung dient vor allem der Testbarkeit. | NFR-02 misst die gesamte Antwortzeit; der Mehraufwand der Schichten wird nicht einzeln gemessen. Messung noch nicht durchgeführt. |
| [ADR-003](adr-003-datenspeicherung.md) SQLite | NFR-02 und NFR-03 direkt | Die Einträge einer Woche lassen sich in der Datenbank effizient filtern und summieren. Die Datenbank ist eine lokale Datei; es ist kein Netzwerk nötig. | NFR-02: Messung mit 1.000 Einträgen; NFR-03: Prüfung ohne Netzwerk. Beide noch nicht durchgeführt; die Zwei-Sekunden-Grenze ist nicht nachgewiesen. |
