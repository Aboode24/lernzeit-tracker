# Stakeholder und Nutzerrollen

**Status:** Entwurf vom 17.11.2026, aktualisiert am 03.12.2026: Gespräche G-01 und G-02
vom 20.11.2026 eingearbeitet (STK-02, Anforderungsquellen), Technik nach ADR-001 und
ADR-003 (STK-04), Nutzerrolle an E9 bis E11 angepasst, methodische Grenzen der Erhebung
ergänzt. Bis dahin: „Noch nicht durch Gespräche mit anderen Nutzern überprüft.“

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
| STK-02 | Weitere Studierende | mögliche Nutzer; zwei davon am 20.11.2026 befragt (G-01, G-02) | Lernzeit für mehrere Module erfassen (beide, F1); mit wenig Aufwand direkt nach dem Lernen eintragen (G-02, F3–F5); Lernzeit mit einem Ziel vergleichen (G-01, F9); vor allem die aktuelle Woche sehen (beide, F10); Daten sollen nicht verloren gehen (G-01, F12), Speicherort ist wichtig (G-02, F12). Außerhalb des Umfangs: erledigten und offenen Lernstoff sehen (G-02, F9; V-2) | mittel (über Nutzergespräche) | Rolle von mir angegeben; Interessen aus den Protokollen von G-01 und G-02. Sie sind Hinweise von zwei Personen und nicht repräsentativ (siehe Methodische Grenzen der Erhebung) |
| STK-03 | Professor (Lehrender des Moduls) | gibt die Aufgabenstellung vor und bewertet das Projekt | vollständige, zueinander passende Artefakte; jede Anforderung bis zum Test verfolgbar; Abgabe als Release v1.0 bis 18.12.2026 | hoch (Randbedingungen, Bewertung) | von mir angegeben; Erwartungen belegt in der Aufgabenstellung S. 1, 3, 5 |
| STK-04 | Ich als Entwickler | verantwortlich für Umsetzung und Dokumentation | Umfang muss bis 18.12.2026 allein umsetzbar sein; Umsetzung mit Python und Tkinter, Speicherung mit SQLite | hoch (entscheidet über Umsetzung) | von mir angegeben; Technik begründet in [ADR-001](../architecture/adr-001-technologiewahl.md) und [ADR-003](../architecture/adr-003-datenspeicherung.md) |

## Nutzerrollen

| Rolle | Beschreibung | Stakeholder |
|---|---|---|
| Lernende | Studierende/r; bedient die Anwendung: Module anlegen und umbenennen, Aktivitäten eintragen und löschen, Wochenziele je Kalenderwoche festlegen, ändern und löschen, Wochenübersichten ansehen und zwischen Wochen wechseln | STK-01, STK-02 |

Die erste Version kennt nur diese eine Rolle. Sie läuft lokal für eine einzelne Person
(siehe Abgrenzung in [vision.md](vision.md)). Eine Rolle wie Administrator gibt es nicht.

Der Professor (STK-03) bedient die Anwendung nicht als Nutzerrolle. Er ist deshalb
kein Akteur im Use-Case-Diagramm.

## Anforderungsquellen

| Quelle | Art | Wofür |
|---|---|---|
| STK-01 | Person | fachliche Anforderungen REQ-01 bis REQ-07, Entscheidungen E1 bis E23 (*korrigiert am 08.12.2026, vorher „E1 bis E17“*) |
| STK-02 | Person | Gespräche G-01 und G-02 vom 20.11.2026: Begründungshinweise für E9 bis E11, die Priorisierung sowie V-1 bis V-3 (siehe [anforderungen.md](anforderungen.md)). *Ergänzt am 08.12.2026:* für E12 nur, dass 15 bis 60 Minuten zulässig sein müssen (F6a) |
| Aufgabenstellung WS 2026/27 | Dokument (STK-03) | Randbedingungen: Abgabetermin, Artefakte, Bewertung |
| Professorenfeedback vom 04.12.2026 | mündliches Feedback von STK-03 | *Ergänzt am 08.12.2026:* Anlass für Teilanforderungen, Vor- und Nachbedingungen, Eingaberegeln, E18 bis E23 und REQ-06.3 (siehe [Quellenabgleich](anforderungen.md#quellenabgleich-08122026-10)). Ein Original liegt im Repository nicht vor. |

*Ergänzt am 08.12.2026:* Die Spalte „Quelle“ nennt die Quelle, die STK-Nummer den
Stakeholder, von dem sie stammt. Aufgabenstellung und Professorenfeedback sind zwei
verschiedene Quellen desselben Stakeholders STK-03 (Professor); eine eigene STK-Nummer für
das Feedback gibt es deshalb nicht.

## Stand der Erhebung

Am 20.11.2026 wurden zwei Nutzergespräche mit Studierenden geführt.

| Gespräch | Protokoll |
| --- | --- |
| G-01 | [Interviewprotokoll G-01](erhebung/interview-G-01.md) |
| G-02 | [Interviewprotokoll G-02](erhebung/interview-G-02.md) |

Der Vergleich beider Gespräche steht am Ende des Protokolls von G-02. Die Einordnung der
Unterschiede als Konflikt oder vereinbare Bedürfnisse steht in
[anforderungen.md](anforderungen.md#unterschiede-zwischen-den-gesprächen-konfliktanalyse).

### Methodische Grenzen der Erhebung

In den Anforderungen heißen beide Erhebungen zusammenfassend „Gespräche G-01 und G-02“.
Methodisch unterscheiden sie sich:

| | G-01 | G-02 |
|---|---|---|
| Form | Die Fragenliste wurde selbstständig als Sprachaufnahme beantwortet. Nachfragen sind für diesen Teil nicht dokumentiert. F6a wurde später in einem zusätzlichen Gespräch beantwortet. | Telefoninterview ohne Aufzeichnung |
| Dauer | ursprüngliche Sprachaufnahme 11 Minuten; Dauer des zusätzlichen Gesprächs zu F6a nicht dokumentiert | 14 Minuten |
| Missverstandene Fragen | F3, F4, F5, F8 | keine dokumentiert |
| Member Checking | nicht dokumentiert | nicht dokumentiert |

Übergreifende Grenzen:

- **Kleine, einheitliche Stichprobe:** zwei Personen, beide Wirtschaftsinformatik im
  3. Semester. Studierende anderer Studiengänge und Semester sind nicht vertreten.
- **Erhebung durch den Entwickler selbst:** Ich habe die Erhebung allein durchgeführt und
  entwickle die App selbst. Dadurch besteht die Gefahr, Antworten im Sinn der eigenen Idee
  zu deuten. Der [Leitfaden](erhebung/interviewleitfaden.md) sah als Gegenmaßnahme vor,
  zuerst offene Fragen zu stellen und die App-Idee erst am Ende vorzustellen.
- **Member Checking nicht dokumentiert:** Ob die befragten Personen die Zusammenfassungen
  und Auswertungen geprüft oder bestätigt haben, ist nicht dokumentiert.
- **Kürzer als geplant:** Die ursprüngliche Sprachaufnahme von G-01 dauerte 11 Minuten,
  das Telefoninterview mit G-02 14 Minuten, statt der geplanten 25–30 Minuten. Die Dauer
  des zusätzlichen Gesprächs zu F6a ist nicht dokumentiert. Das kann die Möglichkeit
  eingeschränkt haben, einzelne Themen zu vertiefen.

**Aussagekraft:** Die Ergebnisse sind qualitative, erkundende Hinweise. Sie sind nicht
repräsentativ und erlauben keine Aussagen über „die Studierenden“ allgemein. Die
Entscheidungen in [anforderungen.md](anforderungen.md) sind meine eigenen Entscheidungen;
die Gespräche liefern dafür Begründungshinweise, keinen Nachweis.
