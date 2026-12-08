# Mindestumfang der ersten Version

**Status:** Entwurf, aktualisiert am 03.12.2026: Wochenziel je Kalenderwoche (E9),
Wochenwechsel (E11), Verweise auf E1 bis E17, Technik nach ADR-001 und ADR-003. Die
Einzelheiten zu jeder Funktion stehen in [anforderungen.md](anforderungen.md).

## Muss in die erste Version

Alle sieben Anforderungen sind Must. Der Rang zeigt die fachliche Bedeutung (siehe
Abschnitt „Priorisierung“ in [anforderungen.md](anforderungen.md)).

| ID | Funktion | Priorität |
|---|---|---|
| REQ-01 | Modul anlegen und umbenennen | Must, Rang 6 |
| REQ-02 | Aktivität mit Datum, Dauer und Kategorie nachträglich eintragen | Must, Rang 3 |
| REQ-03 | Jede Lernaktivität einem vorhandenen Modul zuordnen | Must, Rang 5 |
| REQ-04 | Für jede Kalenderwoche höchstens ein Wochenlernziel insgesamt festlegen, ändern oder löschen und mit der erfassten Lernzeit dieser Woche vergleichen | Must, Rang 1 |
| REQ-05 | Wochenübersicht: Lernzeit je Modul und Zeit je Kategorie; Wechsel zu vergangenen, zur aktuellen und zu künftigen Wochen, beim Start die aktuelle Woche | Must, Rang 2 |
| REQ-06 | Module, Einträge und Wochenziele bleiben nach Schließen und Neustart erhalten | Must, Rang 4 |
| REQ-07 | Falschen Eintrag löschen | Must, Rang 7 |

## Entscheidungen und Annahmen

Alle Entscheidungen (E1 bis E23; *korrigiert am 08.12.2026, vorher „E1 bis E17“*) stehen an einer Stelle:
[anforderungen.md](anforderungen.md). Offene Annahmen gibt es nicht mehr. Die frühere
Liste A1 bis A4 in dieser Datei ist dadurch ersetzt.

E5 (ein einziges Wochenziel für alle Wochen) ist durch E9 abgelöst: Jede Kalenderwoche
kann höchstens ein eigenes Ziel haben. Eine neue Woche erhält kein automatisch
übernommenes Ziel. Welche Wochen angezeigt werden und was dort mit Zielen möglich ist,
regelt E11.

Technische Entscheidung: Die Anwendung wird mit Python und Tkinter gebaut
([ADR-001](../architecture/adr-001-technologiewahl.md)). Die Daten werden lokal mit
SQLite gespeichert ([ADR-003](../architecture/adr-003-datenspeicherung.md)).
*Aktualisiert am 03.12.2026; vorher: „Die Oberfläche wird mit WPF gebaut (Begründung
folgt als ADR).“*

## Optional, nicht Teil des Mindestumfangs

V-1 (Could): visuelle Hervorhebung eines noch nicht erreichten Wochenziels, z. B. in Rot.
Wird nur umgesetzt, wenn nach allen Must-Anforderungen Zeit bleibt.

## Bewusst nicht in der ersten Version

Wochenziel je Modul, automatische Übernahme des Wochenziels aus der Vorwoche (E9),
eigene Kategorien, Einträge bearbeiten, Module löschen, Timer, Diagramme, Notizen,
Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung. Außerdem
Lernstoffplanung (V-2) sowie Ernährung und Gewicht (V-3).
*Ergänzt am 08.12.2026 nach der Won't-Liste in [anforderungen.md](anforderungen.md)
(dort seit 04.12.2026):* Datum mit dem heutigen Tag vorbelegen.

Begründung: Die Aufgabenstellung verlangt keinen großen Funktionsumfang, sondern
zueinander passende Artefakte von der Anforderung bis zum Test.
