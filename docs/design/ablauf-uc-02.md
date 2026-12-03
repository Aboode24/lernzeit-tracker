# UC-02 – Wochenübersicht anzeigen

> **Hinweis (03.12.2026):** Diese Datei wurde aus `docs/architecture/` nach `docs/design/`
> verschoben; der Inhalt ist unverändert und in diesen Punkten **überholt**:
>
> - „Annahme A7“ ist inzwischen als E11 entschieden: Gewechselt werden kann zu
>   vergangenen, zur aktuellen und zu künftigen Wochen.
> - Die Wochenziele gelten je Kalenderwoche (E9); „das festgelegte Wochenziel“ meint das
>   Ziel der gewählten Woche.
> - Die Nachrichten verwenden noch nicht die Funktionsnamen aus dem
>   [Schnittstellenentwurf](schnittstellen.md) (z. B. `wochenuebersicht_berechnen`,
>   `lernzeit_je_modul_laden`, `zeit_je_kategorie_laden`, `wochenziel_laden`).
>
> Die Überarbeitung folgt in Paket 6.

Beim Öffnen zeigt die App die aktuelle Woche. Wählt die Person eine
frühere Woche, lädt die App die Übersicht für diese Woche erneut
(Annahme A7).

```mermaid
sequenceDiagram
    actor Person as Lernende
    participant UI as Oberfläche
    participant Logik as Anwendungslogik
    participant DB as SQLite-Datenspeicherung

    Person->>UI: Öffnet die Wochenübersicht
    UI->>Logik: Fordert die Übersicht für die gewählte Woche an
    Logik->>DB: Fragt Wochensummen und das festgelegte Wochenziel ab
    DB-->>Logik: Liefert Lernzeit je Modul, Zeit je Kategorie und ggf. das Ziel
    alt Wochenziel festgelegt
        Logik->>Logik: Vergleicht die gesamte Lernzeit mit dem Ziel
        Logik-->>UI: Liefert Summen und Restzeit oder „Ziel erreicht“
    else Kein Wochenziel festgelegt
        Logik-->>UI: Liefert Summen und den Hinweis „Kein Wochenziel festgelegt“
    end
    UI-->>Person: Zeigt die Wochenübersicht an
```

In einer Woche ohne Einträge zeigt die App die Summen mit 0 Minuten an.
Für den Vergleich mit dem Wochenziel zählt nur die Kategorie „Lernen“.

Zugehörige Anforderungen: [REQ-04 und REQ-05](../requirements/anforderungen.md)  
Anwendungsfall: [UC-02 – Wochenübersicht anzeigen](../requirements/use-cases.md)
