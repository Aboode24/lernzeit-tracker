# Qualitätsanforderungen

**Status:** Entwurf vom 13.11.2026; überarbeitet am 04.12.2026 nach dem Professorenfeedback.
Die Tests sind noch nicht durchgeführt. *Seit 16.12.2026 (#29):* Alle vier
Qualitätsanforderungen sind gemessen und erfüllt (Abschnitt [Messergebnisse](#messergebnisse-29));
der Satz davor beschreibt den Stand bis zum 15.12.2026.

*Änderungen am 04.12.2026:* NFR-01 und NFR-02 sind inhaltlich unverändert; Priorität und
Begründung sind ergänzt. NFR-03 (Offline-Nutzung) beschrieb Systemverhalten und keine
messbare Produkteigenschaft; die Anforderung steht deshalb jetzt als REQ-06.3 mit AC-06.5
in den [funktionalen Anforderungen](anforderungen.md#req-06-daten-dauerhaft-speichern).
Die Nummer NFR-03 wird nicht neu vergeben. NFR-04 und NFR-05 sind neu.

## Qualitätsanforderungen

| ID | Merkmal (ISO/IEC 25010) | Anforderung und Prüfung | Priorität | Begründung |
| --- | --- | --- | --- | --- |
| NFR-01 | Usability – Bedienbarkeit | Nach einer kurzen Einführung können drei Testpersonen mit einem bereits angelegten Modul jeweils einen gültigen Lerneintrag in höchstens 60 Sekunden speichern. Gemessen wird vom Öffnen des Eingabeformulars bis zur Anzeige des gespeicherten Eintrags. | Must | G-02 erfasst seine Lernzeit bisher nicht, weil es ihm zu aufwendig ist, und möchte direkt nach dem Lernen eintragen (G-02 F3–F5). Ist das Eintragen zu umständlich, wird die App nicht genutzt. |
| NFR-02 | Effizienz – Zeitverhalten | Mit 1.000 vorbereiteten Einträgen erscheint die Wochenübersicht innerhalb von 2 Sekunden. Gemessen wird auf dem im Testbericht genannten Windows-Rechner vom Öffnen der Übersicht bis zur Anzeige der Summen. | Should | Die Wochenübersicht ist die am häufigsten genutzte Anzeige (REQ-05, beim Start). Sie soll auch nach längerer Nutzung ohne spürbare Wartezeit erscheinen. 1.000 Einträge entsprechen bei drei Einträgen pro Tag knapp einem Jahr Nutzung (eigene Annahme). Eine längere Wartezeit macht die App langsamer, aber nicht unbrauchbar. |
| NFR-04 | Zuverlässigkeit – Wiederherstellbarkeit | Wird die App direkt nach dem Speichern eines Eintrags nicht normal geschlossen, sondern ihr Prozess im Task-Manager beendet, ist der Eintrag nach dem Neustart unverändert vorhanden. Geprüft in 5 Versuchen; erfüllt, wenn der Eintrag in allen 5 Versuchen vorhanden ist. Die Anforderung gilt für Einträge, die die App bereits in der Liste angezeigt hat; sie trifft keine Aussage zu Stromausfall oder Datenträgerfehlern. | Should | G-01 möchte, dass seine Daten nicht verloren gehen (G-01 F12). REQ-06 prüft nur das normale Schließen; ein abgebrochener Prozess ist der wahrscheinlichste Fall, in dem Daten verloren gehen könnten. |
| NFR-05 | Wartbarkeit – Modularität | Abhängigkeiten zwischen den Schichten verlaufen nur von oben nach unten: Kein Modul der Anwendungslogik oder der Datenspeicherung importiert die Benutzeroberfläche oder `tkinter`; kein Modul der Datenspeicherung importiert die Anwendungslogik; kein Modul der Benutzeroberfläche importiert die Datenspeicherung oder `sqlite3`. Ausgenommen sind das Startmodul `main.py`, das die Schichten zusammensetzt, und das Modul mit den gemeinsamen Datenobjekten, das alle Schichten nutzen dürfen und das selbst nur die Python-Standardbibliothek importiert. Geprüft mit einem automatisierten Test, der die Import-Anweisungen aller Dateien in `src/` auswertet; erfüllt bei 0 Verstößen. | Must | Der Professor hat den Zuschnitt des Entwurfs kritisiert (Feedback vom 04.12.2026). Die Aufgabenstellung verlangt Code, dessen Struktur dem Entwurf entspricht (Aufgabenstellung S. 3). Nur bei getrennten Schichten lässt sich die Anwendungslogik ohne Oberfläche testen. |

## Messergebnisse (#29)

*Ergänzt am 16.12.2026.* Gemessen am 15. und 16.12.2026 auf dem Programmstand `f9fddde`
(Intel Core i5-1035G4, 7,8 GB RAM, Windows 11, Python 3.9.1, SQLite 3.33.0). Durchführung,
Einzelwerte und Grenzen der Messung stehen in
[testlaeufe.md, Abschnitt „Messung der Qualitätsanforderungen“](../testing/testlaeufe.md#messung-der-qualitätsanforderungen-issue-29).

| ID | Erwartet | Gemessen | Erfüllt |
| --- | --- | --- | --- |
| NFR-01 | drei Testpersonen je ≤ 60 s | P1 5,30 s, P2 6,30 s, P3 6,71 s | ja |
| NFR-02 | Wochenübersicht mit 1.000 Einträgen in ≤ 2 s | Wochenwechsel in die Woche mit 1.000 Einträgen höchstens 0,239 s, bei 1.000 Einträgen über 52 Wochen höchstens 0,029 s (je 5 Messungen); Stoppuhr-Gegenprobe alle Werte unter 2 s | ja |
| NFR-04 | Eintrag in 5 von 5 Versuchen nach dem Prozessabbruch vorhanden | 5 von 5 | ja |
| NFR-05 | 0 Verstöße gegen die Importregeln | 0 Verstöße (TC-I-ARC-01); Konstruktor-Prüfung ohne Abweichung | ja |

## Geprüfte, aber nicht aufgenommene Qualitätsmerkmale

Grundlage sind die acht Merkmale nach ISO/IEC 25010 aus den Vorlesungsfolien
Softwarearchitektur (Folien 17 bis 21).

| Merkmal | Bewertung für den Lernzeit-Tracker |
| --- | --- |
| Funktionale Eignung | durch die funktionalen Anforderungen REQ-01 bis REQ-07 abgedeckt |
| Effizienz – Ressourcen, Kapazität | eine Person, eine lokale Datei; kein Lastfall außer dem in NFR-02 |
| Kompatibilität | keine anderen Systeme und keine Schnittstellen nach außen |
| Usability – Schutz vor Fehlbedienung | als funktionale Regeln festgelegt: Eingabeprüfung (E12 bis E19) und Sicherheitsabfragen (E17, REQ-07) |
| Zuverlässigkeit – Verfügbarkeit, Fehlertoleranz | kein Server, kein Dauerbetrieb; relevant ist nur die Wiederherstellbarkeit (NFR-04) |
| Sicherheit | eine Person, lokale Daten, keine Anmeldung (mehrere Benutzer sind Won't); die Integrität der Daten sichern die Datenbankbedingungen im Datenmodell |
| Portabilität | Windows und Python 3.9 sind festgelegt (ADR-001); ob die App mit den Schritten aus dem README startet, wird bei der Abgabe geprüft |
