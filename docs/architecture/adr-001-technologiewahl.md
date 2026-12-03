# ADR-001 – Python und Tkinter für die Desktop-App

**Status:** Angenommen; zuletzt aktualisiert am 03.12.2026

## Ausgangslage

Der Lernzeit-Tracker soll auf einem Windows-Rechner für eine einzelne Person laufen.
Aktivitäten erfassen und die Wochenübersicht ansehen soll auch ohne Internetverbindung
möglich sein (NFR-03).

*Ergänzt am 03.12.2026:* Ich entwickle die App allein bis zum 18.12.2026. Auf meinem
Rechner ist Python 3.9 installiert; mit dieser Version liefen die vorhandenen
automatisierten Tests zuletzt am 01.12.2026.

## Entscheidung

Ich verwende Python für die Anwendungslogik und Tkinter für die Benutzeroberfläche.
Als Alternative habe ich C# mit WPF betrachtet. Aus dem Studium kenne ich die
Grundlagen, müsste mich aber erneut in WPF einarbeiten. Für die verbleibende
Projektzeit schätze ich den Einstieg mit Python und Tkinter für mich als schneller ein.

## Folgen und Überprüfung

Für die Eingabe von Aktivitäten und die Wochenübersicht erstelle ich lokale Fenster.
Um NFR-03 zu prüfen, werde ich die App ohne Internetverbindung starten, eine
Lernaktivität eintragen und kontrollieren, ob sie in der Wochenübersicht erscheint.

## Konsequenzen (ergänzt am 03.12.2026)

**Positiv:**

- Tkinter gehört zur Standardinstallation von Python. Für die Oberfläche ist kein
  zusätzliches Paket nötig.
- Die App läuft vollständig lokal und braucht keinen Server. Das unterstützt NFR-03.
- Oberfläche, Anwendungslogik und Tests sind in derselben Sprache geschrieben.

**Negativ:**

- Tkinter bietet nur einfache Standard-Bedienelemente. Ob die Eingabe damit schnell
  genug bedienbar ist, zeigt erst die Prüfung von NFR-01.
- Wegen Python 3.9 stehen neuere Sprachmittel nicht zur Verfügung, zum Beispiel
  `int | None` in Typangaben. Ich schreibe stattdessen `Optional[int]`.

## Geplante Teststrategie (ergänzt am 03.12.2026)

Die Oberfläche prüfe ich mit manuellen Oberflächen- und Akzeptanztests. Anwendungslogik
und Speicherung teste ich zusätzlich automatisiert. Vorhanden sind bisher acht
automatisierte Tests für einen Teil der Modulverwaltung (REQ-01); die übrigen Tests sind
geplant.

## Bezug zu den Qualitätsanforderungen (ergänzt am 03.12.2026)

| NFR | Unterstützung durch diese Entscheidung | Nachweis |
|---|---|---|
| NFR-03 | direkt: Die App läuft lokal ohne Netzwerk. | Prüfung unter „Folgen und Überprüfung“; noch nicht durchgeführt |
| NFR-01 | indirekt: Tkinter ermöglicht ein einfaches lokales Eingabeformular. | Test mit drei Personen nach NFR-01; noch nicht durchgeführt |
