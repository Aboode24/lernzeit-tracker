# Mindestumfang der ersten Version

**Status:** Entwurf vom 12.11.2026. Die IDs sind vorläufig und werden bei der
Ausarbeitung der Anforderungen übernommen.

## Entscheidungen (von mir getroffen am 12.11.2026)

- Erfasst werden Lernzeiten **und** andere Aktivitäten.
- Die Oberfläche wird mit WPF gebaut.

## Muss in die erste Version

| ID | Funktion |
|---|---|
| REQ-01 | Modul anlegen und umbenennen |
| REQ-02 | Aktivität mit Datum, Dauer und Kategorie nachträglich eintragen |
| REQ-03 | Eine Lernaktivität einem vorhandenen Modul zuordnen |
| REQ-04 | Wochenlernziel festlegen und mit der erfassten Lernzeit vergleichen |
| REQ-05 | Wochenübersicht: Lernzeit je Modul und Zeit je Kategorie |
| REQ-06 | Daten bleiben nach Schließen und Neustart erhalten |
| REQ-07 | Falschen Eintrag löschen |

## Annahmen (noch zu entscheiden)

- A1: Feste Kategorien: Lernen, Arbeit, Freizeit, Sonstiges.
- A2: Ein Modul ist nur bei der Kategorie „Lernen“ Pflicht.
- A3: Eine Woche geht von Montag bis Sonntag.
- A4: Es gibt ein Wochenlernziel insgesamt, nicht je Modul.

## Bewusst nicht in der ersten Version

Timer, Diagramme, Notizen, Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung.

Begründung: Die Aufgabenstellung verlangt keinen großen Funktionsumfang, sondern
zueinander passende Artefakte von der Anforderung bis zum Test.
