# ADR-001 – Python und Tkinter für die Desktop-App

**Status:** Angenommen; zuletzt aktualisiert am 04.12.2026 (Verweis NFR-03 → REQ-06.3)

## Ausgangslage

Der Lernzeit-Tracker soll auf einem Windows-Rechner für eine einzelne Person laufen.
Aktivitäten erfassen und die Wochenübersicht ansehen soll auch ohne Internetverbindung
möglich sein (REQ-06.3; bis 04.12.2026 als NFR-03 geführt).

*Ergänzt am 03.12.2026:* Ich entwickle die App allein bis zum 18.12.2026. Auf meinem
Rechner ist Python 3.9 (3.9.1) installiert. Die Testläufe mit dieser Version stehen in
den [Testläufen](../testing/testlaeufe.md).

## Entscheidung

Ich verwende Python für die Anwendungslogik und Tkinter für die Benutzeroberfläche.
Als Alternative habe ich C# mit WPF betrachtet. Aus dem Studium kenne ich die
Grundlagen, müsste mich aber erneut in WPF einarbeiten. Für die verbleibende
Projektzeit schätze ich den Einstieg mit Python und Tkinter für mich als schneller ein.
Für die Eingabe von Aktivitäten und die Wochenübersicht erstelle ich lokale Fenster.

## Konsequenzen (ergänzt am 03.12.2026)

**Positiv:**

- Tkinter gehört zur Standardinstallation von Python. Für die Oberfläche ist kein
  zusätzliches Paket nötig.
- Die App läuft vollständig lokal und braucht keinen Server. Das unterstützt REQ-06.3 (bis 04.12.2026 NFR-03).
- Oberfläche, Anwendungslogik und Tests sind in derselben Sprache geschrieben.

**Negativ:**

- Tkinter bietet nur einfache Standard-Bedienelemente. Ob die Eingabe damit schnell
  genug bedienbar ist, zeigt erst die Prüfung von NFR-01.
- Wegen Python 3.9 stehen neuere Sprachmittel nicht zur Verfügung, zum Beispiel
  `int | None` in Typangaben. Ich schreibe stattdessen `Optional[int]`.

## Überprüfung

Um die Offline-Nutzung (REQ-06.3, AC-06.5; bis 04.12.2026 NFR-03) zu prüfen, werde ich die App ohne Internetverbindung starten, eine
Lernaktivität eintragen und kontrollieren, ob sie in der Wochenübersicht erscheint.
ADR-003 plant zusätzlich eine Prüfung der dauerhaften Speicherung nach einem Neustart; beide
Prüfungen werden im Testkonzept zusammengeführt, ohne die beiden Prüfziele zu vermischen.

## Geplante Teststrategie (ergänzt am 03.12.2026)

Die Oberfläche prüfe ich mit manuellen Oberflächen- und Akzeptanztests. Anwendungslogik
und Speicherung teste ich zusätzlich automatisiert. Welche automatisierten Tests es gibt
und mit welchem Ergebnis sie zuletzt liefen, steht in den
[Testläufen](../testing/testlaeufe.md).

## Bezug zu den Qualitätsanforderungen (ergänzt am 03.12.2026)

| NFR | Unterstützung durch diese Entscheidung | Nachweis |
|---|---|---|
| REQ-06.3 (bis 04.12.2026 NFR-03; jetzt funktionale Anforderung) | direkt: Die App läuft lokal ohne Netzwerk. | Prüfung unter „Überprüfung“; noch nicht durchgeführt |
| NFR-01 | indirekt: Tkinter ermöglicht ein einfaches lokales Eingabeformular. | Test mit drei Personen nach NFR-01; noch nicht durchgeführt |

## Änderungen

- **03.12.2026 (Konsistenzrunde vor `v0.3`):** Veralteten Teststand (Testlauf vom
  01.12.2026) und die Zahl der vorhandenen Tests durch Verweise auf die Testläufe ersetzt.
  Abschnitt „Folgen und Überprüfung“ in „Überprüfung“ umbenannt und hinter die Konsequenzen
  gestellt; der Satz zu den lokalen Fenstern steht jetzt bei der Entscheidung. Die
  Entscheidung selbst ist unverändert.
- **04.12.2026:** Die Offline-Nutzung ist nach dem Professorenfeedback keine
  Qualitätsanforderung mehr, sondern REQ-06.3 mit AC-06.5. Die Verweise auf NFR-03 sind
  entsprechend angepasst. Die Entscheidung ist unverändert.
