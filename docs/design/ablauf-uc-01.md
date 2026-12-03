# UC-01 – Aktivität eintragen

> **Hinweis (03.12.2026):** Diese Datei wurde aus `docs/architecture/` nach `docs/design/`
> verschoben; der Inhalt ist unverändert. Die Nachrichten verwenden noch nicht die
> Funktionsnamen aus dem [Schnittstellenentwurf](schnittstellen.md) (z. B.
> `aktivitaet_eintragen`, `aktivitaet_speichern`). Der Abgleich folgt in Paket 6.

Die Person in der Rolle „Lernende“ hat Datum, Dauer und Kategorie eingegeben.
Bei „Lernen“ gehört auch die Auswahl eines vorhandenen Moduls dazu.

```mermaid
sequenceDiagram
    actor Person as Lernende
    participant UI as Oberfläche
    participant Logik as Anwendungslogik
    participant DB as SQLite-Datenspeicherung

    Person->>UI: Klickt auf „Speichern“
    UI->>Logik: Übergibt die Eingaben
    Logik->>Logik: Prüft Datum, Dauer, Kategorie und Modul
    alt Eingaben gültig
        Logik->>DB: Speichert die Aktivität
        DB-->>Logik: Bestätigt die Speicherung
        Logik-->>UI: Gibt den gespeicherten Eintrag zurück
        UI-->>Person: Zeigt den Eintrag in der Liste
    else Eingaben ungültig
        Logik-->>UI: Meldet den Grund
        UI-->>Person: Zeigt einen Hinweis zur Korrektur
    end
```

Bezug: [UC-01 – Aktivität eintragen](../requirements/use-cases.md)
