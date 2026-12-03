# Verteilung

**Stand:** 03.12.2026 (Paket 3, Issue #14)

Der Lernzeit-Tracker läuft vollständig auf einem einzigen Windows-PC (ADR-001). Es gibt
keinen Server, keine Netzwerkverbindung und keinen Cloud-Dienst; die Daten liegen in einer
lokalen SQLite-Datei (ADR-003).

![UML-Verteilungsdiagramm des Lernzeit-Trackers](verteilungsdiagramm.svg)

## Elemente

| Element | UML-Notation | Bedeutung |
|---|---|---|
| Windows-PC | Knoten «device» (3D-Quader) | Der Rechner der Lernenden |
| Python 3.9 (mit Tkinter und sqlite3) | Knoten «executionEnvironment» im PC | Ausführungsumgebung. Tkinter und `sqlite3` gehören zur Python-Standardinstallation; es sind keine weiteren Pakete nötig (ADR-001, ADR-003). |
| `main.py`, `oberflaeche.py`, `anwendungslogik.py`, `speicherung.py` | «artifact» in der Ausführungsumgebung | Programmdateien im Ordner `src/`, die Python ausführt |
| `lernzeit.db` | «artifact» auf dem PC | SQLite-Datenbankdatei mit Modulen, Aktivitäten und Wochenzielen. Sie liegt im Projektstammverzeichnis, unabhängig vom aktuellen Arbeitsverzeichnis (Entscheidung S-5). |
| gestrichelter Pfeil «use» | Abhängigkeit | `speicherung.py` liest und schreibt die Datenbankdatei |

Kommunikationspfade zwischen Knoten gibt es nicht, weil nur ein Rechner beteiligt ist.

## Hinweise

- Notation nach Kursbuch Kap. 3.4.1:
  - Knoten sind Hardware oder Ausführungsumgebungen und werden als 3D-Quader gezeichnet.
  - Artefakte sind Dateien, die auf einem Knoten liegen.
  - Softwarekomponenten wie „Anwendungslogik“ sind keine Knoten. Sie stehen im
    Komponentendiagramm der [Architekturübersicht](uebersicht.md).
- **Speicherort der Datenbank (Entscheidung S-5, bestätigt am 03.12.2026):** `lernzeit.db`
  im Projektstammverzeichnis. `src/main.py` bestimmt den Pfad aus seinem eigenen
  Speicherort, nicht aus dem aktuellen Arbeitsverzeichnis (siehe
  [Schnittstellenentwurf](../design/schnittstellen.md)). Wie das Programm gestartet wird,
  beschreibt später das README (Paket 13).
- Die Tests in `tests/` und das Hilfsskript für die Diagramme gehören nicht zur
  ausgelieferten Anwendung und sind deshalb nicht dargestellt.

## Quelle

Das Bild `verteilungsdiagramm.svg` wird mit dem Skript
[`diagramme_erzeugen.py`](../design/diagramme_erzeugen.py) erzeugt; dieses Skript ist die
bearbeitbare Quelle.
