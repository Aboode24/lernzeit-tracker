# ADR-001 – Python und Tkinter für die Desktop-App

## Ausgangslage

Der Lernzeit-Tracker soll auf einem Windows-Rechner für eine einzelne Person laufen.
Aktivitäten erfassen und die Wochenübersicht ansehen soll auch ohne Internetverbindung
möglich sein (NFR-03).

## Entscheidung

Ich verwende Python für die Anwendungslogik und Tkinter für die Benutzeroberfläche.
Als Alternative habe ich C# mit WPF betrachtet. Aus dem Studium kenne ich die
Grundlagen, müsste mich aber erneut in WPF einarbeiten. Für die verbleibende
Projektzeit schätze ich den Einstieg mit Python und Tkinter für mich als schneller ein.

## Folgen und Überprüfung

Für die Eingabe von Aktivitäten und die Wochenübersicht erstelle ich lokale Fenster.
Um NFR-03 zu prüfen, werde ich die App ohne Internetverbindung starten, eine
Lernaktivität eintragen und kontrollieren, ob sie in der Wochenübersicht erscheint.
