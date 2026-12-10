# UC-02 – Wochenübersicht anzeigen

**Stand:** 05.12.2026 (Issue #16). Die Sequenzdiagramme verwenden die Klassen, Methoden und
Signaturen aus dem [UML-Klassendiagramm](klassendiagramm.md) und dem
[Schnittstellenentwurf](schnittstellen.md) nach
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md). Alle gezeigten Klassen und
Methoden sind **geplant, noch nicht implementiert**, außer dem Funktionsmodul
`kalenderwoche` (implementiert seit #51, 06.12.2026). Der fachliche Ablauf ist gegenüber dem
Stand vom 03.12.2026 unverändert.
*Seit #26 (09.12.2026)* sind alle gezeigten Klassen und Methoden implementiert. Die
Umsetzung weicht an drei Stellen vom Diagramm ab (Einzelheiten im
[Schnittstellenentwurf](schnittstellen.md) unter „Stand seit #26“): Die aktuelle Woche
zeigt schon der Konstruktor des `Hauptfensters` mit `woche_anzeigen(heute_liefern())`,
`starten` ruft nur die Ereignisschleife auf (Diagramm 1); KW und Datumsbereich zeigt das
`Hauptfenster` in seiner Wochenleiste mit `formatierung.woche_text_erzeugen`, nicht die
`WochenuebersichtAnsicht`; und die Summen stehen wie in AC-05.1 in Minuten, nur der
Zielvergleich nutzt `stunden_text_erzeugen` (Diagramm 2). Die Diagramme selbst sind
unverändert.
*Seit #74 (10.12.2026)* zeigt die `WochenuebersichtAnsicht` dieselbe `Wochenuebersicht`
zusätzlich als Kennzahlen und Fortschrittsbalken; den Prozentwert bildet sie mit
`formatierung.fortschritt_prozent_berechnen` nur für die Anzeige. Die Aufrufe der Diagramme
sind gleich geblieben: Das `Hauptfenster` erzeugt außerdem die `Navigation` und setzt die
`WochenzielAnsicht` in den Bereich `zielbereich()` der `WochenuebersichtAnsicht`; danach
läuft `woche_anzeigen` wie gezeigt.

**Anwendungsfall:** [UC-02 – Wochenübersicht anzeigen](../requirements/use-cases.md#uc-02--wochenübersicht-anzeigen),
mit dem Wochenwechsel aus [UC-03](../requirements/use-cases.md#uc-03--woche-wechseln)
**Anforderungen:** REQ-04 und REQ-05 ([Anforderungen](../requirements/anforderungen.md));
Regeln E9, E10, E11, E20, E21 und E22

Beim Start zeigt die App die aktuelle Kalenderwoche. Die Person in der Rolle „Lernende“
kann zu vergangenen, zur aktuellen und zu künftigen Wochen wechseln (E11). Jede Woche hat
höchstens ein eigenes Wochenziel; ein Ziel wird nicht aus einer anderen Woche übernommen
(E9).

Der Ablauf ist auf zwei Diagramme verteilt: Diagramm 1 zeigt den Start und den
Wochenwechsel, Diagramm 2 die Berechnung und Anzeige einer Woche. Diagramm 2 läuft an
jeder Stelle ab, an der `Hauptfenster.woche_anzeigen` den Montag bestimmt hat. Mermaid
kennt kein UML-Fragment „ref“ für den Verweis auf ein anderes Diagramm; der Verweis steht
deshalb als Notiz im Diagramm.

Die Lebenslinien sind Objekte der Klassen (`:Klasse`) und Funktionsmodule («utility») aus
dem Klassendiagramm. Durchgezogene Pfeile sind Methoden- oder Funktionsaufrufe, gestrichelte
Pfeile Rückgaben.

## Diagramm 1 – Start und Wochenwechsel

```mermaid
sequenceDiagram
    actor L as Lernende
    participant M as «utility» main
    participant DB as «utility» datenbank
    participant HF as :Hauptfenster
    participant KW as «utility» kalenderwoche

    L->>M: startet die App
    M->>DB: verbindung_oeffnen(dateipfad)
    DB-->>M: Connection
    M->>DB: tabellen_anlegen(verbindung)
    DB-->>M: None
    Note over M: erzeugt ModulRepository(verbindung), AktivitaetRepository(verbindung),<br/>WochenzielRepository(verbindung), die vier Services mit ihren Repositories und wurzel = Tk()
    M->>HF: «create» Hauptfenster(wurzel, modul_service, aktivitaet_service,<br/>wochenziel_service, wochenuebersicht_service, heute_liefern)
    Note over HF: erzeugt die vier Ansichten
    M->>HF: starten()
    HF->>HF: woche_anzeigen(_heute_liefern())
    HF->>KW: wochenbeginn_bestimmen(datum)
    KW-->>HF: date (Montag der aktuellen Woche)
    Note over HF: _angezeigter_montag = Montag
    Note over HF,KW: Berechnen und Anzeigen siehe Diagramm 2
    HF-->>L: Wochenübersicht der aktuellen Woche

    loop beliebig oft, ohne zeitliche Grenze (E11, UC-03)
        L->>HF: klickt auf „vorherige Woche“ oder „nächste Woche“
        HF->>HF: _woche_wechseln_klicken(anzahl_wochen)
        Note over HF: anzahl_wochen ist -1 oder +1
        HF->>KW: woche_wechseln(_angezeigter_montag, anzahl_wochen)
        KW-->>HF: date (neuer Montag)
        HF->>HF: woche_anzeigen(neuer_montag)
        HF->>KW: wochenbeginn_bestimmen(datum)
        KW-->>HF: date (neuer Montag)
        Note over HF: _angezeigter_montag = neuer Montag
        Note over HF,KW: Berechnen und Anzeigen siehe Diagramm 2
        HF-->>L: Wochenübersicht der gewählten Woche
    end

    L->>HF: schließt das Fenster
    HF-->>M: None (starten kehrt zurück)
    M->>M: verbindung.close()
```

## Diagramm 2 – Wochenübersicht berechnen und anzeigen

```mermaid
sequenceDiagram
    actor L as Lernende
    participant HF as :Hauptfenster
    participant WS as :WochenuebersichtService
    participant KW as «utility» kalenderwoche
    participant AR as :AktivitaetRepository
    participant WR as :WochenzielRepository
    participant WA as «utility» wochenauswertung
    participant UA as :WochenuebersichtAnsicht
    participant AA as :AktivitaetAnsicht
    participant ZA as :WochenzielAnsicht
    participant FO as «utility» formatierung

    HF->>WS: berechnen(_angezeigter_montag)
    WS->>WS: sonntag = montag + 6 Tage
    WS->>KW: kalenderwoche_bestimmen(montag)
    KW-->>WS: Tuple[int, int] (kw_jahr, kw_nummer)
    WS->>AR: lernzeit_je_modul(montag, sonntag)
    AR-->>WS: List[Tuple[str, int]]
    WS->>AR: zeit_je_kategorie(montag, sonntag)
    AR-->>WS: Dict[str, int]
    WS->>WS: ergänzt fehlende Kategorien mit 0, lernzeit_minuten = Kategorie Lernen
    WS->>AR: im_zeitraum_laden(montag, sonntag)
    AR-->>WS: List[Aktivitaet]
    WS->>WR: laden(montag)
    WR-->>WS: Optional[int]

    alt kein Ziel für diese Woche (None)
        WS->>WS: ziel_minuten, fehlende_minuten und ziel_erreicht = None
    else Ziel vorhanden
        WS->>WA: fehlende_minuten_berechnen(lernzeit_minuten, ziel_minuten)
        WA-->>WS: int
        Note over WS: ziel_erreicht = True, wenn fehlende_minuten 0 ist (E20)
    end
    WS-->>HF: Wochenuebersicht

    HF->>UA: anzeigen(uebersicht)
    UA->>FO: datum_text_erzeugen(datum)
    FO-->>UA: str
    UA->>FO: stunden_text_erzeugen(minuten)
    FO-->>UA: str
    Note over UA,FO: je Datum und Zeitangabe ein Aufruf, z. B. 75 ergibt "1:15"
    HF->>AA: eintraege_anzeigen(uebersicht.eintraege)
    HF->>ZA: anzeigen(montag, uebersicht.ziel_minuten)

    alt Woche ohne Einträge
        UA-->>L: KW und Datumsbereich, alle vier Kategorien mit 0 Minuten, keine Module
        AA-->>L: leere Liste der Einträge
    else Einträge vorhanden
        UA-->>L: KW und Datumsbereich, Lernzeit je Modul, Zeit je Kategorie
        AA-->>L: Liste der Einträge (E21)
    end

    alt ziel_minuten ist None
        UA-->>L: Hinweis, dass für diese Woche kein Wochenziel festgelegt ist
    else ziel_erreicht ist True
        UA-->>L: „Ziel erreicht“, noch offen 0
    else Ziel noch nicht erreicht
        UA-->>L: gelernt und Ziel in Stunden, noch offene Zeit
    end
```

## Erläuterung

- **Start (E11):** `main` öffnet die Datenbank mit `datenbank.verbindung_oeffnen` und legt
  fehlende Tabellen mit `datenbank.tabellen_anlegen` an (Entscheidung S-7). Danach erzeugt
  es die drei Repositories mit der Verbindung, die vier Services mit ihren Repositories und
  das `Hauptfenster` ([ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md),
  Regel 2). Nur `main` und die Repositories kennen die Verbindung. `starten` zeigt mit
  `woche_anzeigen(_heute_liefern())` die aktuelle Woche und kehrt erst zurück, wenn das
  Fenster geschlossen wird; danach schließt `main` die Verbindung.
- **Wochenwechsel (E11, UC-03):** `_woche_wechseln_klicken` rechnet mit
  `kalenderwoche.woche_wechseln` vom angezeigten Montag aus eine Woche zurück oder vor und
  ruft `woche_anzeigen` auf. Es gibt keine Grenze für vergangene oder künftige Wochen.
  Außerdem ruft die `AktivitaetAnsicht` nach dem Speichern einer Aktivität
  `woche_anzeigen` mit deren Datum auf (Entscheidung L-2, E23, [Ablauf UC-01](ablauf-uc-01.md)).
- **Woche (E10):** `woche_anzeigen` bestimmt mit `kalenderwoche.wochenbeginn_bestimmen` den
  Montag; `WochenuebersichtService.berechnen` bestimmt den Sonntag als Montag plus 6 Tage
  und mit `kalenderwoche.kalenderwoche_bestimmen` die KW nach ISO 8601. Die Woche
  28.12.2026–03.01.2027 ist KW 53 des Jahres 2026 (AC-05.6). Erhielte `berechnen` ein Datum,
  das kein Montag ist, löste es `ValueError` aus; das `Hauptfenster` übergibt immer den
  Montag aus `wochenbeginn_bestimmen`.
- **Abfragen (ADR-003):** Die Summen je Modul und je Kategorie bildet SQLite im
  `AktivitaetRepository`. Die Reihenfolge der vier Abfragen ist nicht festgelegt. Gefiltert
  wird mit `datum BETWEEN montag AND sonntag`
  ([Datenmodell](datenmodell.md#abfragen-für-die-wochenübersicht)).
- **Anzeige:** Das `Hauptfenster` gibt die `Wochenuebersicht` an die drei Ansichten weiter;
  die Ansichten kennen sich nicht gegenseitig (ADR-004, Regel 4). Die
  `WochenuebersichtAnsicht` formatiert Datum und Zeiten mit `formatierung`.
- **Leere Woche (AC-05.4):** Ohne Einträge liefern die Abfragen leere Ergebnisse.
  `berechnen` ergänzt alle vier Kategorien mit 0 Minuten; es tritt kein Fehler auf.
- **Kein Ziel (AC-04.6):** `WochenzielRepository.laden` liefert `None`, wenn für den Montag
  keine Zeile gespeichert ist. Die Übersicht zeigt dann einen Hinweis statt des Vergleichs;
  die Summen erscheinen trotzdem. Das Ziel einer anderen Woche wird nicht verwendet (E9).
- **Ziel erreicht (AC-04.4, E20):** `wochenauswertung.fehlende_minuten_berechnen` liefert nie
  einen negativen Wert. Bei 0 fehlenden Minuten ist das Ziel erreicht.
- **Ziel nicht erreicht (AC-04.3):** Bei 75 Minuten Lernzeit und einem Ziel von 3 Stunden
  zeigt die Oberfläche „1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden“.
- **Nur Lernen zählt (AC-04.5):** `lernzeit_minuten` ist die Summe der Kategorie „Lernen“.
  Einträge anderer Kategorien verändern den Zielvergleich nicht.

## Abgleich mit dem Schnittstellenentwurf

Für UC-02 werden nur Methoden und Funktionen aus dem Klassendiagramm und dem
Schnittstellenentwurf verwendet. Den Sonntag berechnet `berechnen` selbst; dafür gibt es
keine eigene Funktion. Festlegen, Ändern und Löschen eines Wochenziels gehören nicht zu
UC-02; dafür sind `WochenzielService.festlegen` und `WochenzielService.loeschen` vorgesehen
(REQ-04).

## Änderungen

- **24.11.2026:** Erste Fassung in `docs/architecture/` mit beschreibenden Nachrichten und
  dem Wochenwechsel als Annahme A7.
- **03.12.2026:** Datei nach `docs/design/` verschoben (Paket 3).
- **03.12.2026 (Paket 6):** A7 durch die Entscheidung E11 ersetzt (vergangene, aktuelle
  und künftige Wochen); ein Wochenziel je Kalenderwoche (E9); Nachrichten durch die
  Funktionen aus dem Schnittstellenentwurf ersetzt; Start, Wochenwechsel und die
  Alternativen „kein Ziel“, „leere Woche“ und „Ziel erreicht“ ergänzt.
- **05.12.2026 (Issue #16):** An [ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md)
  und das [Klassendiagramm](klassendiagramm.md) angepasst. Lebenslinien sind jetzt Objekte
  der Klassen (`Hauptfenster`, `WochenuebersichtService`, Repositories, Ansichten) und die
  Funktionsmodule `main`, `datenbank`, `kalenderwoche`, `wochenauswertung` und
  `formatierung`. Die Nachrichten sind die Methoden aus dem Klassendiagramm; die
  Datenbankverbindung wird nicht mehr durch die Schichten gereicht. Der Start zeigt das
  Erzeugen der Objekte in `main`. Die KW kommt aus `kalenderwoche.kalenderwoche_bestimmen`;
  die Anzeige verteilt das `Hauptfenster` auf die drei Ansichten. Fachlicher Ablauf und
  alt-Fragmente sind unverändert.
- **06.12.2026 (Issue #51):** Stand ergänzt: Das Funktionsmodul `kalenderwoche` ist
  implementiert. Diagramme und fachlicher Ablauf sind unverändert.
- **09.12.2026 (Issue #26):** Stand ergänzt: Alle gezeigten Klassen und Methoden sind
  implementiert; drei Abweichungen der Umsetzung im Kopf genannt. Diagramme und
  fachlicher Ablauf sind unverändert.
- **10.12.2026 (Issue #74):** Stand ergänzt: Kennzahlen und Fortschrittsbalken als
  Anzeige derselben `Wochenuebersicht`; Aufrufe, Diagramme und fachlicher Ablauf sind
  unverändert.
