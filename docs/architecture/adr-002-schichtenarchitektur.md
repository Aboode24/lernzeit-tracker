# ADR-002 – Schichtenarchitektur für den Lernzeit-Tracker

## Entscheidung

Ich teile die App in drei Bereiche. Beim Eintragen einer Lernaktivität
(UC-01) hat jeder Bereich eine eigene Aufgabe:

- Die Oberfläche nimmt Datum, Dauer, Kategorie und Modul entgegen.
- Die Anwendungslogik prüft die Eingaben. Bei „Lernen“ muss ein Modul ausgewählt sein.
- Die Datenspeicherung speichert den geprüften Eintrag auf dem Rechner.

## Alternative und Begründung

Eine einfachere Möglichkeit wäre, die Eingaben direkt beim Klick auf
„Speichern“ zu prüfen und im selben Schritt in eine Datei zu schreiben.
Das wäre anfangs kürzer. Mit der Trennung kann ich die Regel zur
Modulauswahl aber auch ohne geöffnetes Fenster testen.

## Bezug zur Qualitätsanforderung

Für NFR-02 soll die Wochenübersicht bei 1.000 Einträgen innerhalb von
zwei Sekunden erscheinen. Die getrennte Anwendungslogik erlaubt mir,
die Berechnung der Wochensummen einzeln zu testen. Für den Nachweis von
NFR-02 messe ich später die gesamte Zeit vom Öffnen der Wochenübersicht
bis zur sichtbaren Anzeige.
