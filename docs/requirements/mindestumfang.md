# Mindestumfang der ersten Version

**Status:** Entwurf. Die Einzelheiten zu jeder Funktion stehen in
[anforderungen.md](anforderungen.md).

## Muss in die erste Version

| ID | Funktion | Priorität |
|---|---|---|
| REQ-01 | Modul anlegen und umbenennen | Must |
| REQ-02 | Aktivität mit Datum, Dauer und Kategorie nachträglich eintragen | Must |
| REQ-03 | Jede Lernaktivität einem vorhandenen Modul zuordnen | Must |
| REQ-04 | Ein Wochenlernziel insgesamt festlegen und mit der erfassten Lernzeit vergleichen | Must |
| REQ-05 | Wochenübersicht: Lernzeit je Modul und Zeit je Kategorie | Must |
| REQ-06 | Daten bleiben nach Schließen und Neustart erhalten | Must |
| REQ-07 | Falschen Eintrag löschen | Must |

## Entscheidungen und Annahmen

Alle Entscheidungen (E1 bis E7) und die noch offenen Annahmen stehen an einer Stelle:
[anforderungen.md](anforderungen.md). Die frühere Liste A1 bis A4 in dieser Datei ist
dadurch ersetzt.

Technische Entscheidung: Die Oberfläche wird mit WPF gebaut (Begründung folgt als ADR).

## Bewusst nicht in der ersten Version

Wochenziel je Modul, eigene Kategorien, Einträge bearbeiten, Module löschen, Timer,
Diagramme, Notizen, Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung.

Begründung: Die Aufgabenstellung verlangt keinen großen Funktionsumfang, sondern
zueinander passende Artefakte von der Anforderung bis zum Test.
