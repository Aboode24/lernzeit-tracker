# UC-02 – Wochenübersicht anzeigen

**Stand:** 03.12.2026 (Paket 6). Die Sequenzdiagramme verwenden die Funktionen und
Signaturen aus dem [Schnittstellenentwurf](schnittstellen.md). Alle gezeigten Funktionen
sind **geplant**.

**Anwendungsfall:** [UC-02 – Wochenübersicht anzeigen](../requirements/use-cases.md#uc-02--wochenübersicht-anzeigen)
**Anforderungen:** REQ-04 und REQ-05 ([Anforderungen](../requirements/anforderungen.md));
Regeln E9, E10 und E11

Beim Start zeigt die App die aktuelle Kalenderwoche. Die Person in der Rolle „Lernende“
kann zu vergangenen, zur aktuellen und zu künftigen Wochen wechseln (E11). Jede Woche hat
höchstens ein eigenes Wochenziel; ein Ziel wird nicht aus einer anderen Woche übernommen
(E9).

Der Ablauf ist auf zwei Diagramme verteilt: Diagramm 1 zeigt den Start und den
Wochenwechsel, Diagramm 2 die Berechnung und Anzeige einer Woche. Diagramm 2 läuft an
jeder Stelle ab, an der Diagramm 1 `_wochenuebersicht_anzeigen()` aufruft. Mermaid
kennt kein UML-Fragment „ref“ für den Verweis auf ein anderes Diagramm; der Verweis steht
deshalb als Notiz im Diagramm.

## Diagramm 1 – Start und Wochenwechsel

```mermaid
sequenceDiagram
    actor L as Lernende
    participant M as main
    participant UI as oberflaeche
    participant AL as anwendungslogik
    participant SP as speicherung

    L->>M: startet die App
    M->>SP: verbindung_oeffnen(dateipfad)
    SP-->>M: Connection
    M->>SP: tabellen_anlegen(verbindung)
    SP-->>M: None
    M->>UI: starten(verbindung)
    UI->>AL: wochenbeginn_bestimmen(date.today())
    AL-->>UI: date (Montag der aktuellen Woche)
    Note over UI: _angezeigter_montag = Montag
    UI->>UI: _wochenuebersicht_anzeigen()
    Note over UI,SP: Ablauf siehe Diagramm 2
    UI-->>L: Wochenübersicht der aktuellen Woche

    loop beliebig oft, ohne zeitliche Grenze (E11)
        L->>UI: klickt auf „vorherige Woche“ oder „nächste Woche“
        UI->>UI: _woche_wechseln_klicken(anzahl_wochen)
        Note over UI: anzahl_wochen ist -1 oder +1
        UI->>AL: woche_wechseln(_angezeigter_montag, anzahl_wochen)
        AL-->>UI: date (neuer Montag)
        Note over UI: _angezeigter_montag = neuer Montag
        UI->>UI: _wochenuebersicht_anzeigen()
        Note over UI,SP: Ablauf siehe Diagramm 2
        UI-->>L: Wochenübersicht der gewählten Woche
    end

    L->>UI: schließt das Fenster
    UI-->>M: None
    M->>M: schließt die Verbindung
```

## Diagramm 2 – Wochenübersicht berechnen und anzeigen

```mermaid
sequenceDiagram
    actor L as Lernende
    participant UI as oberflaeche
    participant AL as anwendungslogik
    participant SP as speicherung

    UI->>AL: wochenuebersicht_berechnen(_verbindung, _angezeigter_montag)
    AL->>AL: bestimmt Sonntag sowie KW-Jahr und KW-Nummer nach ISO 8601
    AL->>SP: lernzeit_je_modul_laden(verbindung, montag, sonntag)
    SP-->>AL: List[Tuple[str, int]]
    AL->>SP: zeit_je_kategorie_laden(verbindung, montag, sonntag)
    SP-->>AL: Dict[str, int]
    AL->>AL: ergänzt fehlende Kategorien mit 0, lernzeit_gesamt = Kategorie Lernen
    AL->>SP: aktivitaeten_laden(verbindung, montag, sonntag)
    SP-->>AL: List[Tuple[int, date, int, str, Optional[str]]]
    AL->>SP: wochenziel_laden(verbindung, montag)
    SP-->>AL: Optional[int]

    alt kein Ziel für diese Woche (None)
        AL->>AL: ziel_minuten, fehlende_minuten und ziel_erreicht = None
    else Ziel vorhanden
        AL->>AL: fehlende_minuten_berechnen(lernzeit_gesamt, ziel_minuten)
        Note over AL: ziel_erreicht = True, wenn fehlende_minuten 0 ist
    end
    AL-->>UI: Dict[str, Any]

    UI->>AL: stunden_text_erzeugen(minuten)
    AL-->>UI: str
    Note over UI,AL: je Zeitangabe ein Aufruf, z. B. 75 ergibt "1:15"

    alt Woche ohne Einträge
        UI-->>L: KW und Datumsbereich, alle vier Kategorien mit 0 Minuten, keine Module, leere Liste
    else Einträge vorhanden
        UI-->>L: KW und Datumsbereich, Lernzeit je Modul, Zeit je Kategorie, Liste der Einträge
    end

    alt ziel_minuten ist None
        UI-->>L: Hinweis, dass für diese Woche kein Wochenziel festgelegt ist
    else ziel_erreicht ist True
        UI-->>L: „Ziel erreicht“, noch offen 0
    else Ziel noch nicht erreicht
        UI-->>L: gelernt und Ziel in Stunden, noch offene Zeit
    end
```

## Erläuterung

- **Start (E11):** `main` öffnet die Datenbank und legt fehlende Tabellen an
  (Entscheidung S-7), danach startet es die Oberfläche. Die Oberfläche bestimmt mit
  `wochenbeginn_bestimmen(date.today())` den Montag der aktuellen Woche und merkt ihn in
  der Modulvariable `_angezeigter_montag` (S-6). `starten` kehrt erst zurück, wenn das
  Fenster geschlossen wird; danach schließt `main` die Verbindung.
- **Wochenwechsel (E11):** `woche_wechseln` rechnet vom angezeigten Montag aus eine Woche
  zurück oder vor. Es gibt keine Grenze für vergangene oder künftige Wochen.
  Außerdem wechselt die Oberfläche nach dem Speichern einer Aktivität zur Woche des
  Eintrags (Entscheidung L-2, [Ablauf UC-01](ablauf-uc-01.md)).
- **Woche (E10):** `wochenuebersicht_berechnen` bestimmt den Sonntag und die KW nach
  ISO 8601. Dafür gibt es keine eigene öffentliche Funktion; das ist Teil dieser Funktion.
  Die Woche 28.12.2026–03.01.2027 ist KW 53 des Jahres 2026 (AC-05.6).
- **Abfragen (ADR-003):** Die Summen je Modul und je Kategorie bildet SQLite. Die
  Reihenfolge der vier Abfragen ist nicht festgelegt. Gefiltert wird mit
  `datum BETWEEN montag AND sonntag` ([Datenmodell](datenmodell.md)).
- **Leere Woche (AC-05.4):** Ohne Einträge liefern die Abfragen leere Ergebnisse.
  `wochenuebersicht_berechnen` ergänzt alle vier Kategorien mit 0 Minuten; es tritt kein
  Fehler auf.
- **Kein Ziel (AC-04.6):** `wochenziel_laden` liefert `None`, wenn für den Montag keine
  Zeile gespeichert ist. Die Übersicht zeigt dann einen Hinweis statt des Vergleichs; die
  Summen erscheinen trotzdem. Das Ziel einer anderen Woche wird nicht verwendet (E9).
- **Ziel erreicht (AC-04.4):** `fehlende_minuten_berechnen` liefert nie einen negativen
  Wert. Bei 0 fehlenden Minuten ist das Ziel erreicht.
- **Ziel nicht erreicht (AC-04.3):** Bei 75 Minuten Lernzeit und einem Ziel von 3 Stunden
  zeigt die Oberfläche „1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden“.
- **Nur Lernen zählt (AC-04.5):** `lernzeit_gesamt` ist die Summe der Kategorie „Lernen“.
  Einträge anderer Kategorien verändern den Zielvergleich nicht.

## Abgleich mit dem Schnittstellenentwurf

Für UC-02 werden nur Funktionen aus dem Schnittstellenentwurf verwendet. Es ist keine
Lücke aufgefallen. Festlegen, Ändern und Löschen eines Wochenziels gehören nicht zu UC-02;
dafür sind `wochenziel_festlegen` und `wochenziel_loeschen` vorgesehen (REQ-04).

## Änderungen

- **24.11.2026:** Erste Fassung in `docs/architecture/` mit beschreibenden Nachrichten und
  dem Wochenwechsel als Annahme A7.
- **03.12.2026:** Datei nach `docs/design/` verschoben (Paket 3).
- **03.12.2026 (Paket 6):** A7 durch die Entscheidung E11 ersetzt (vergangene, aktuelle
  und künftige Wochen); ein Wochenziel je Kalenderwoche (E9); Nachrichten durch die
  Funktionen aus dem Schnittstellenentwurf ersetzt; Start, Wochenwechsel und die
  Alternativen „kein Ziel“, „leere Woche“ und „Ziel erreicht“ ergänzt.
