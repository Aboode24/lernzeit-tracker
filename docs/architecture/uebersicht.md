# Architekturübersicht

**Stand:** zuletzt aktualisiert am 03.12.2026 (Wochenziele je Kalenderwoche,
Aufrufrichtung, Tabelle ADR → NFR)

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

```mermaid
flowchart TB
    UI["Benutzeroberfläche"]
    LOGIK["Anwendungslogik"]
    DATEN["Lokale Datenspeicherung"]

    UI -->|"Eintrag übergeben · Woche wählen · Wochenübersicht abrufen"| LOGIK
    LOGIK -->|"Module, Aktivitäten und Wochenziele laden oder speichern"| DATEN
```

Beim Eintragen einer Aktivität übergibt die Oberfläche das Datum, die Dauer, die Kategorie und bei Lernaktivitäten das Modul. Die Anwendungslogik prüft die Eingaben und veranlasst bei gültigen Daten die Speicherung. Die Oberfläche zeigt anschließend das Ergebnis an.

## Geplante Python-Module

| Datei | Aufgabe |
|---|---|
| `main.py` | Startet den Lernzeit-Tracker und verbindet Oberfläche, Anwendungslogik und Speicherung. |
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
