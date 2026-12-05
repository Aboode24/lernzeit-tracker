# ADR-002 – Schichtenarchitektur für den Lernzeit-Tracker

**Status:** Angenommen; teilweise ersetzt am 05.12.2026 durch [ADR-004](adr-004-verfeinerung-der-schichten.md) (interne Struktur der Schichten); davor aktualisiert am 04.12.2026 (Bezug zu NFR-05; Verweis NFR-03 → REQ-06.3)

## Ausgangslage (ergänzt am 03.12.2026)

Die App muss Eingaben entgegennehmen und anzeigen, fachliche Regeln prüfen und berechnen
und Daten dauerhaft speichern (REQ-06). Zu den Regeln gehören zum Beispiel die
Modulpflicht bei Lernaktivitäten (E4), die Dauer einer Aktivität (E12), die
Kalenderwoche (E10) und der Zielvergleich (REQ-04). Die Aufgabenstellung verlangt
automatisierte Tests der Kernlogik. Diese Regeln sollen deshalb ohne geöffnetes Fenster
testbar sein.

Die App wird als eine lokale Desktop-Anwendung ausgeliefert ([ADR-001](adr-001-technologiewahl.md))
und speichert ihre Daten mit SQLite ([ADR-003](adr-003-datenspeicherung.md)). Diese
Entscheidung betrifft nur die interne Struktur des Codes.

## Entscheidung

Ich teile die App in drei Bereiche. Beim Eintragen einer Lernaktivität
(UC-01) hat jeder Bereich eine eigene Aufgabe:

- Die Oberfläche nimmt Datum, Dauer, Kategorie und Modul entgegen.
- Die Anwendungslogik prüft die Eingaben. Bei „Lernen“ muss ein Modul ausgewählt sein.
- Die Datenspeicherung speichert den geprüften Eintrag auf dem Rechner.

*Ergänzt am 03.12.2026:*

- **Aufrufrichtung:** Die Schichten rufen sich nur von oben nach unten auf. Die
  Oberfläche ruft ausschließlich Funktionen der Anwendungslogik auf; die
  Anwendungslogik ruft die Datenspeicherung auf. Die Oberfläche greift nie direkt auf
  `speicherung.py` zu (Kursbuch Kap. 3.3.3). Jede Schicht ist ein Python-Modul mit
  Funktionen, ohne eigene Klassen.

  *Ersetzt am 05.12.2026 durch [ADR-004](adr-004-verfeinerung-der-schichten.md):* Jede
  Schicht ist jetzt ein Paket mit Ansichten, Services oder Repositories als Klassen.
  Die drei Schichten und die Aufrufrichtung von oben nach unten gelten unverändert.
- **Wochenübersicht:** Die Anwendungslogik bestimmt die Kalenderwoche, ruft die
  Abfragen der Datenspeicherung auf und berechnet den Zielvergleich. Die
  Datenspeicherung liefert die Summen je Modul und je Kategorie für die angefragte
  Woche ([ADR-003](adr-003-datenspeicherung.md)).
- **Löschen:** Die Sicherheitsabfrage vor dem Löschen einer Aktivität (REQ-07) oder
  eines Wochenziels (E17) zeigt die Oberfläche. Erst nach der Bestätigung ruft sie die
  entsprechende Funktion der Anwendungslogik auf. Wird die Abfrage abgebrochen, wird
  nichts gelöscht.

Stand am 03.12.2026: Im vorhandenen Code ruft `anwendungslogik.py` bereits Funktionen
aus `speicherung.py` auf (Modulverwaltung). Die Oberfläche und die übrigen Funktionen
sind geplant.

## Alternative und Begründung

Eine einfachere Möglichkeit wäre, die Eingaben direkt beim Klick auf
„Speichern“ zu prüfen und im selben Schritt in eine Datei zu schreiben.
Das wäre anfangs kürzer. Mit der Trennung kann ich die Regel zur
Modulauswahl aber auch ohne geöffnetes Fenster testen.

## Vergleich der Alternativen (ergänzt am 03.12.2026)

*Historischer Entwurfsstand vom 03.12.2026.* Der Vergleich betrifft die Wahl der drei
Schichten und gilt dafür weiter. Die aktuelle interne Paketstruktur ergibt sich aus
[ADR-004](adr-004-verfeinerung-der-schichten.md).

Diesen Vergleich habe ich am 03.12.2026 ergänzt. Alle drei Varianten sind lokale
Desktop-Anwendungen mit derselben Speichertechnik SQLite; sie unterscheiden sich nur in
der internen Struktur. Ein Monolith im Sinn des Kursbuchs (Kap. 3.3.2) beschreibt, dass
die App als eine Einheit ausgeliefert und betrieben wird. Das gilt für alle drei
Varianten und ist hier keine Alternative. Die oben beschriebene einfachere Möglichkeit
entspricht Alternative A; im Vergleich wird sie mit SQLite statt mit einer Datei
betrachtet.

| | A: Ein-Datei-Ansatz ohne Schichtentrennung | B: Zwei Schichten – fachliche Regeln in der Oberfläche, Speicherung getrennt | Gewählt: drei Schichten |
|---|---|---|---|
| Aufbau | Oberfläche, fachliche Regeln und SQLite-Zugriffe in einer Datei, zum Beispiel direkt in den Tkinter-Ereignisfunktionen | Fachliche Regeln in den Tkinter-Ereignisfunktionen; SQLite-Zugriffe in einem eigenen Modul | Oberfläche, Anwendungslogik und Datenspeicherung in je einem Modul |
| Vorteile | Wenige Dateien; anfangs am schnellsten geschrieben | SQLite-Zugriffe an einer Stelle; weniger Funktionen als bei drei Schichten | Regeln ohne Fenster als Unit-Tests prüfbar; klare Zuständigkeiten; Oberfläche und Speicherung einzeln änderbar |
| Nachteile | Anzeige, Regeln und Speicherung sind eng verbunden; eine Änderung wirkt leicht auf andere Teile. Automatisierte Tests der Regeln sind aufwendiger, weil sie zusammen mit Fenster- und Datenbankcode laufen. | Automatisierte Tests der Regeln sind aufwendiger, weil die Regeln an die Oberfläche gebunden sind. | Mehr Dateien und Funktionsaufrufe; die Schnittstellen müssen vor der Umsetzung entworfen werden |
| NFR-01 Bedienbarkeit | Kein Unterschied in der Bedienung zu erwarten | Kein Unterschied in der Bedienung zu erwarten | Kein Unterschied in der Bedienung zu erwarten; die Oberfläche lässt sich ändern, ohne die Logik anzufassen |
| NFR-02 Antwortzeit | Keine Aufrufe zwischen Schichten | Aufrufe zwischen zwei Schichten | Aufrufe zwischen drei Schichten; das Kursbuch nennt dafür einen gewissen Mehraufwand (Kap. 3.3.3, S. 97) |
| Offline-Nutzung REQ-06.3 (bis 04.12.2026 NFR-03) | Gleich: alles lokal | Gleich: alles lokal | Gleich: alles lokal |

NFR-02 misst die gesamte Antwortzeit vom Öffnen der Wochenübersicht bis zur Anzeige der
Summen. Der Mehraufwand der Schichten wird dadurch nicht einzeln gemessen.

Ich habe die drei Schichten gewählt, weil die fachlichen Regeln mit wenig Aufwand ohne
Fenster automatisiert testbar sein sollen. Den höheren Aufwand für Dateien und
Schnittstellen nehme ich dafür in Kauf.

## Konsequenzen (ergänzt am 03.12.2026)

**Positiv:**

- Regeln wie Modulname (E14), Dauer (E12) und Kalenderwoche (E10) können als Unit-Tests
  ohne Fenster geprüft werden. Für die Prüfung des Modulnamens gibt es bereits drei
  Unit-Tests.
- Die Datenspeicherung kann geändert werden, ohne die Oberfläche anzupassen.
- Die klaren Zuständigkeiten erleichtern die Zuordnung von Anforderungen zu den
  beteiligten Modulen in der Traceability-Matrix.

**Negativ:**

- Mehr Dateien und Funktionsaufrufe. Die Funktionen jeder Schicht muss ich vor der
  Umsetzung entwerfen.
- Die Schichtentrennung verursacht zusätzliche Funktionsaufrufe, insbesondere wenn die
  Anwendungslogik auf die Datenspeicherung zugreift (Kursbuch Kap. 3.3.3, S. 97).
- Fachliche Regeln können versehentlich in der Oberfläche landen. Das prüfe ich im
  Code-Review.

## Bezug zur Qualitätsanforderung

Für NFR-02 soll die Wochenübersicht bei 1.000 Einträgen innerhalb von
zwei Sekunden erscheinen. Die getrennte Anwendungslogik erlaubt mir,
die Berechnung der Wochensummen einzeln zu testen. Für den Nachweis von
NFR-02 messe ich später die gesamte Zeit vom Öffnen der Wochenübersicht
bis zur sichtbaren Anzeige.

*Ergänzt am 03.12.2026:* Die Summen je Modul und je Kategorie liefert nach
[ADR-003](adr-003-datenspeicherung.md) die Datenspeicherung. Einzeln testbar sind damit
die Bestimmung der Woche und der Zielvergleich in der Anwendungslogik (Unit-Tests) sowie
die Abfragen der Datenspeicherung (Integrationstests). Die Schichtentrennung dient vor
allem der Testbarkeit; NFR-01 bis NFR-03 unterstützt sie nur indirekt. Der Nachweis von
NFR-02 steht noch aus.

*Ergänzt am 04.12.2026:* NFR-03 ist seitdem die funktionale Anforderung REQ-06.3. Direkt
unterstützt die Schichtentrennung die neue Qualitätsanforderung NFR-05 (Modularität):
Abhängigkeiten verlaufen nur von oben nach unten. Der Nachweis steht noch aus.

## Änderungen

- **05.12.2026:** Die Festlegung „Jede Schicht ist ein Python-Modul mit Funktionen, ohne
  eigene Klassen“ ist durch [ADR-004](adr-004-verfeinerung-der-schichten.md) ersetzt
  (Feedback vom 04.12.2026). Die Entscheidung für drei Schichten, die Aufrufrichtung und die
  Konsequenzen bleiben gültig. Der Alternativenvergleich ist als historischer
  Entwurfsstand vom 03.12.2026 gekennzeichnet; die Angaben zum Stand vom 03.12.2026
  bleiben als Historie stehen.
