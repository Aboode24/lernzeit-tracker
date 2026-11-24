# Architekturübersicht

Der Lernzeit-Tracker ist als lokale Windows-App geplant. Der Entwurf teilt die App in drei Bereiche auf:

| Bereich | Aufgabe |
|---|---|
| Benutzeroberfläche | Nimmt Eingaben entgegen und zeigt Einträge, Fehlermeldungen und die Wochenübersicht an. |
| Anwendungslogik | Prüft Eingaben, berechnet die Lernzeit einer Woche und vergleicht sie mit dem Wochenziel. |
| Datenspeicherung | Speichert und lädt Module, Aktivitäten und das Wochenziel lokal auf dem Rechner. |

## Beispiel: UC-01 – Aktivität eintragen

Die Benutzeroberfläche gibt den Eintrag an die Anwendungslogik weiter. Bei gültigen Eingaben speichert die App den Eintrag und zeigt ihn in der Liste an. Bei einem Fehler zeigt die Oberfläche einen Hinweis an.

Durch diese Aufteilung kann die Anwendungslogik unabhängig von der Oberfläche getestet werden.

## Komponentendiagramm

```mermaid
flowchart TB
    UI["Benutzeroberfläche"]
    LOGIK["Anwendungslogik"]
    DATEN["Lokale Datenspeicherung"]

    UI -->|"Eintrag übergeben · Wochenübersicht abrufen"| LOGIK
    LOGIK -->|"Aktivitäten, Module und Wochenziel laden oder speichern"| DATEN
```

Beim Eintragen einer Aktivität übergibt die Oberfläche das Datum, die Dauer, die Kategorie und bei Lernaktivitäten das Modul. Die Anwendungslogik prüft die Eingaben und veranlasst bei gültigen Daten die Speicherung. Die Oberfläche zeigt anschließend das Ergebnis an.

## Geplante Python-Module

| Datei | Aufgabe |
|---|---|
| `main.py` | Startet den Lernzeit-Tracker und verbindet Oberfläche, Anwendungslogik und Speicherung. |
| `oberflaeche.py` | Zeigt die Tkinter-Fenster für die Eingabe und die Wochenübersicht. Übergibt Eingaben an die Anwendungslogik und zeigt das Ergebnis an. |
| `anwendungslogik.py` | Prüft die Eingaben und berechnet aus der Lernzeit und dem Wochenziel die noch fehlenden Minuten. |
| `speicherung.py` | Speichert Module, Aktivitäten und Wochenziel in SQLite. Liefert für die ausgewählte Woche die Summen je Modul und Kategorie. |

### Beispiel für die Aufteilung

Bei UC-01 prüft `anwendungslogik.py`, ob für die Kategorie „Lernen“ ein
Modul ausgewählt wurde. Fehlt das Modul, zeigt `oberflaeche.py` einen
Hinweis. Ist der Eintrag gültig, übergibt die Logik ihn an `speicherung.py`.
So lässt sich die Regel zur Modulpflicht auch ohne geöffnetes Fenster testen.
