# Verteilung

**Stand:** 03.12.2026 (Paket 3, Issue #14); aktualisiert am 05.12.2026 (Paketstruktur nach
[ADR-004](adr-004-verfeinerung-der-schichten.md), Issue #47)

Der Lernzeit-Tracker läuft vollständig auf einem einzigen Windows-PC (ADR-001). Die Anwendung
benötigt keine Netzwerkverbindung; es gibt keinen Server und keinen Cloud-Dienst; die Daten liegen in einer
lokalen SQLite-Datei (ADR-003).

![UML-Verteilungsdiagramm des Lernzeit-Trackers](verteilungsdiagramm.svg)

## Elemente

| Element | UML-Notation | Bedeutung |
|---|---|---|
| Windows-PC | Knoten «device» (3D-Quader) | Der Rechner der Lernenden |
| Python 3.9 (mit Tkinter und sqlite3) | Knoten «executionEnvironment» im PC | Ausführungsumgebung. Tkinter und `sqlite3` gehören zur Python-Standardinstallation; es sind keine weiteren Pakete nötig (ADR-001, ADR-003). |
| `main.py`, `datenobjekte.py` | «artifact» in der Ausführungsumgebung | Programmdateien direkt im Ordner `src/`: das Startmodul und das neutrale Modul mit den Datenobjekten (ADR-004) |
| `oberflaeche/`, `logik/`, `speicherung/` | je ein «artifact» mit der Liste seiner Programmdateien | Pakete der drei Schichten in `src/` (ADR-004). Ein Paket-Artefakt ist eine vereinfachte Gruppierung der Programmdateien dieses Ordners. Jedes Paket enthält zusätzlich eine `__init__.py`. |
| `lernzeit.db` | «artifact» auf dem PC | SQLite-Datenbankdatei mit Modulen, Aktivitäten und Wochenzielen. Sie liegt im Projektstammverzeichnis, unabhängig vom aktuellen Arbeitsverzeichnis (Entscheidung S-5). |
| gestrichelter Pfeil «use» | Abhängigkeit | Das Paket `speicherung/` liest und schreibt die Datenbankdatei |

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
  ausgelieferten Anwendung und sind deshalb nicht dargestellt. *Seit #74* gilt das auch
  für `werkzeuge/bilder_erzeugen.py`, das die Bilder der Oberfläche erzeugt.
- *Seit #74 (10.12.2026):* Das Paket `oberflaeche/` enthält zusätzlich `gestaltung.py`,
  `bausteine.py`, `navigation.py` und den Ordner `bilder/` mit dem Anwendungsicon und den
  Navigationssymbolen (PNG). Der Bildordner wird über den Pfad von `gestaltung.py`
  gefunden, unabhängig vom Arbeitsverzeichnis; er ist im Diagramm nicht einzeln
  dargestellt. Es kommen keine weiteren Pakete hinzu.

## Quelle

Das Bild `verteilungsdiagramm.svg` wird mit dem Skript
[`diagramme_erzeugen.py`](../design/diagramme_erzeugen.py) erzeugt; dieses Skript ist die
bearbeitbare Quelle.

## Änderungen

- **05.12.2026 (Issue #47):** Die Artefakte folgen der Paketstruktur aus
  [ADR-004](adr-004-verfeinerung-der-schichten.md). Bis dahin zeigte das Diagramm die vier
  Dateien `main.py`, `oberflaeche.py`, `anwendungslogik.py` und `speicherung.py`. Knoten,
  Datenbankdatei und Speicherort sind unverändert.
- **10.12.2026 (Issue #74):** Dateiliste des Artefakts `oberflaeche/` um `gestaltung.py`,
  `bausteine.py` und `navigation.py` ergänzt (Diagramm neu erzeugt); Hinweis zum Ordner
  `bilder/` und zu `werkzeuge/` ergänzt. Knoten, Datenbankdatei und Speicherort sind
  unverändert.
