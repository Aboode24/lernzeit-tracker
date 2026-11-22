# Stakeholder und Nutzerrollen

**Status:** Entwurf vom 17.11.2026. Noch nicht durch Gespräche mit anderen Nutzern
überprüft.

**Bezug:** Aufgabenstellung S. 2 („Stakeholder und Nutzerrollen“); Kursbuch Kap. 2.6,
Abschnitt „Stakeholder Identification and Analysis“ (Rollen, Verantwortlichkeiten, Interessen).

## Begriffe

- **Stakeholder:** alle, die ein Interesse an der Anwendung haben oder sie beeinflussen,
  nicht nur die Nutzer.
- **Nutzerrolle:** eine Rolle, in der jemand die Anwendung selbst bedient. Nutzerrollen
  erscheinen später als Akteure im Use-Case-Diagramm.

## Stakeholder

Eine Person kann mehrere Rollen haben. Ich bin deshalb zweimal aufgeführt: als Nutzer
(STK-01) und als Entwickler (STK-04). Die Interessen dieser Rollen können sich
widersprechen, zum Beispiel viele Funktionen gegenüber begrenzter Zeit.

| ID | Stakeholder | Rolle im Projekt | Interessen und Erwartungen | Einfluss | Herkunft der Angabe |
|---|---|---|---|---|---|
| STK-01 | Ich als Studierender | Nutzer der Anwendung | Überblick, wie viel Zeit ich für welches Modul lerne und womit ich meine übrige Zeit verbringe; Wochenlernziel verfolgen | hoch (bestimmt die fachlichen Anforderungen) | von mir angegeben |
| STK-02 | Weitere Studierende | mögliche Nutzer; zwei davon als Gesprächspartner G-01 und G-02 geplant | Lernzeiten für verschiedene Module erfassen | mittel (über Nutzergespräche) | Rolle von mir angegeben; **Interessen sind eine Annahme**, noch nicht durch Gespräche überprüft |
| STK-03 | Professor (Lehrender des Moduls) | gibt die Aufgabenstellung vor und bewertet das Projekt | vollständige, zueinander passende Artefakte; jede Anforderung bis zum Test verfolgbar; Abgabe als Release v1.0 bis 18.12.2026 | hoch (Randbedingungen, Bewertung) | von mir angegeben; Erwartungen belegt in der Aufgabenstellung S. 1, 3, 5 |
| STK-04 | Ich als Entwickler | verantwortlich für Umsetzung und Dokumentation | Umfang muss bis 18.12.2026 allein umsetzbar sein; Umsetzung mit C# und WPF | hoch (entscheidet über Umsetzung) | von mir angegeben |

## Nutzerrollen

| Rolle | Beschreibung | Stakeholder |
|---|---|---|
| Lernende | Studierende/r; bedient die Anwendung: Module anlegen, Aktivitäten eintragen und löschen, Wochenziel festlegen, Wochenübersicht ansehen | STK-01, STK-02 |

Die erste Version kennt nur diese eine Rolle. Sie läuft lokal für eine einzelne Person
(siehe Abgrenzung in [vision.md](vision.md)). Eine Rolle wie Administrator gibt es nicht.

Der Professor (STK-03) bedient die Anwendung nicht als Nutzerrolle. Er ist deshalb
kein Akteur im Use-Case-Diagramm.

## Anforderungsquellen

| Quelle | Art | Wofür |
|---|---|---|
| STK-01 | Person | fachliche Anforderungen REQ-01 bis REQ-07, Entscheidungen E1 bis E7 |
| STK-02 | Person | geplante Nutzergespräche (noch nicht geführt) |
| Aufgabenstellung WS 2026/27 | Dokument (STK-03) | Randbedingungen: Abgabetermin, Artefakte, Bewertung |

## Stand der Erhebung

Am 20.11.2026 wurden zwei Nutzergespräche mit Studierenden geführt.

| Gespräch | Protokoll |
| --- | --- |
| G-01 | [Interviewprotokoll G-01](erhebung/interview-G-01.md) |
| G-02 | [Interviewprotokoll G-02](erhebung/interview-G-02.md) |

Der Vergleich beider Gespräche steht am Ende des Protokolls von G-02.
