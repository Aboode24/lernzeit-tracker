# ADR-003 – Lokale Datenspeicherung mit SQLite

## Entscheidung

Ich speichere Module, Aktivitäten und das Wochenziel in einer lokalen
SQLite-Datenbank. Die Python-App greift über das Modul `sqlite3` darauf zu.

## Alternative und Begründung

Eine JSON-Datei wäre für wenige Einträge ebenfalls geeignet. Für die
Wochenübersicht müsste ich die Einträge in Python nach Datum filtern
und die Lernzeiten je Modul addieren. Mit SQLite kann ich beides in
einer Datenbankabfrage erledigen. Dafür muss ich die Tabellen und ihre
Beziehungen vor der Umsetzung festlegen.

## Bezug zu den Anforderungen

REQ-06 verlangt, dass gespeicherte Daten nach einem Neustart erhalten
bleiben. Die lokale Datenbank unterstützt außerdem den Offline-Betrieb
aus NFR-03.

## Geplante Prüfung

Ich trenne die Internetverbindung, starte die App und erfasse 30 Minuten
Lernzeit für ein vorhandenes Modul. Danach schließe ich die App und
öffne sie erneut. In der Wochenübersicht muss der Eintrag weiterhin
mit 30 Minuten zur Lernzeit des Moduls beitragen.
