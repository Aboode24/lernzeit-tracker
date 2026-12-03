# Anwendungsfälle

![Use-Case-Diagramm des Lernzeit-Trackers](use-case-diagramm.svg)

## UC-01 – Aktivität eintragen

**Akteur:** Lernende  
**Ziel:** Eine abgeschlossene Aktivität nachtragen.  
**Anforderungen:** [REQ-02 und REQ-03](anforderungen.md)  
**Auslöser:** Die Person möchte eine abgeschlossene Aktivität erfassen.

### Hauptablauf

1. Die Person öffnet die Eingabe für eine neue Aktivität.
2. Sie gibt Datum und Dauer ein und wählt eine Kategorie.
3. Bei der Kategorie „Lernen“ wählt sie ein vorhandenes Modul aus.
4. Sie speichert den Eintrag.
5. Die App prüft die Eingaben, speichert den Eintrag und zeigt ihn in der Liste an.

### Andere Fälle

- Bei Arbeit, Freizeit oder Sonstiges wird der Eintrag ohne Modul gespeichert.
- Bei ungültiger Dauer oder einem Datum in der Zukunft zeigt die App eine Meldung. Sie speichert den Eintrag erst nach der Korrektur.
- Fehlt bei „Lernen“ das Modul, fordert die App zur Auswahl auf. Gibt es noch kein Modul, weist sie darauf hin, dass zuerst eines angelegt werden muss.

## UC-02 – Wochenübersicht anzeigen

**Akteur:** Lernende  
**Ziel:** Die erfasste Zeit einer Woche ansehen und die Lernzeit mit dem Wochenziel vergleichen.  
**Anforderungen:** [REQ-04 und REQ-05](anforderungen.md)  
**Auslöser:** Die Person öffnet die Wochenübersicht.

### Hauptablauf

1. Die App zeigt die aktuelle Kalenderwoche mit KW-Nummer und Datumsbereich an (E11; vorher Annahme A7).
2. Die App zeigt die Lernzeit je Modul und die erfasste Zeit je Kategorie an.
3. Wenn ein Wochenziel festgelegt ist, zeigt die App die bisherige Lernzeit und die noch fehlende Zeit an. Sobald das Ziel erreicht ist, zeigt sie „Ziel erreicht“ an.

### Andere Fälle

- Ohne Wochenziel zeigt die App die Summen und einen Hinweis, dass noch kein Ziel festgelegt ist.
- In einer Woche ohne Einträge zeigt die App alle Summen mit 0 Minuten an.
- Die Person kann eine andere Woche auswählen. Die App zeigt dann die Summen und den Zielvergleich für diese Woche an. Möglich sind vergangene, die aktuelle und künftige Wochen (E11; vorher Annahme A7).

## Abdeckung der Anforderungen

*Ergänzt am 03.12.2026 (Konsistenzrunde vor `v0.3`):* Die beiden Use Cases decken noch nicht
alle Anforderungen ab.

| Anforderung | Use Case | Stand |
|---|---|---|
| REQ-01 Modul anlegen und umbenennen | kein eigener Use Case | In UC-01 ist ein vorhandenes Modul nur für Aktivitäten der Kategorie „Lernen“ nötig (Schritt 3, E4); Arbeit, Freizeit und Sonstiges werden ohne Modul eingetragen. |
| REQ-02 Aktivität eintragen, REQ-03 Modulzuordnung | UC-01 | – |
| REQ-04 Wochenlernziel festlegen und vergleichen | UC-02 nur für den Vergleich | Festlegen, Ändern und Löschen des Wochenziels (E9, E15 bis E17) haben noch keinen Use Case. |
| REQ-05 Wochenübersicht anzeigen | UC-02 | – |
| REQ-06 Daten dauerhaft speichern | kein Use Case | Systemeigenschaft ohne eigene Bedienhandlung. |
| REQ-07 Eintrag löschen | kein eigener Use Case | – |

Ob REQ-01, das Festlegen des Wochenziels (REQ-04) und REQ-07 eigene Use Cases bekommen,
entscheide ich nach dem Gespräch mit dem Professor am 04.12.2026. Die vollständigen
Use-Case-Vorlagen folgen mit #12.

**Für die spätere Bearbeitung vorgemerkt:**

- UC-01, Schritt 5: Nach dem Speichern wechselt die App laut Entscheidung L-2 zur Woche des
  Eintrags ([Ablauf UC-01](../design/ablauf-uc-01.md#entscheidungen-zu-den-lücken-l-1-und-l-2)).
  Ob der Use Case das ausdrücklich nennt, wird mit den Vorlagen entschieden.
- UC-01, andere Fälle: Ein leeres oder ungültiges Datum ist weder hier noch in den
  Akzeptanzkriterien von REQ-02 beschrieben, im Entwurf aber geprüft (`datum_pruefen`). Das
  wird im Anforderungsreview (#10) geklärt.
