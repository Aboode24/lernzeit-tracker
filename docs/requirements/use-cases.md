# Anwendungsfälle

<img width="800" height="340" alt="lernzeit-tracker-use-case-diagramm" src="https://github.com/user-attachments/assets/aaa9c8c3-4f8c-4d32-94b5-5a541bc000ed" />

## UC-01 – Aktivität eintragen

**Akteur:** Studierende Person  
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

**Akteur:** Studierende Person  
**Ziel:** Die erfasste Zeit einer Woche ansehen und die Lernzeit mit dem Wochenziel vergleichen.  
**Anforderungen:** [REQ-04 und REQ-05](anforderungen.md)  
**Auslöser:** Die Person öffnet die Wochenübersicht.

### Hauptablauf

1. Die App zeigt die aktuelle Woche an (Annahme A7).
2. Die App zeigt die Lernzeit je Modul und die erfasste Zeit je Kategorie an.
3. Wenn ein Wochenziel festgelegt ist, zeigt die App die bisherige Lernzeit und die noch fehlende Zeit an. Sobald das Ziel erreicht ist, zeigt sie „Ziel erreicht“ an.

### Andere Fälle

- Ohne Wochenziel zeigt die App die Summen und einen Hinweis, dass noch kein Ziel festgelegt ist.
- In einer Woche ohne Einträge zeigt die App alle Summen mit 0 Minuten an.
- Die Person kann eine andere Woche auswählen. Die App zeigt dann die Summen und den Zielvergleich für diese Woche an (Annahme A7).
