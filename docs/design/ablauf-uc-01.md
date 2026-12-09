# UC-01 – Aktivität eintragen

**Stand:** 05.12.2026 (Issue #16). Das Sequenzdiagramm verwendet die Klassen, Methoden und
Signaturen aus dem [UML-Klassendiagramm](klassendiagramm.md) und dem
[Schnittstellenentwurf](schnittstellen.md) nach
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md). Alle gezeigten Klassen und
Methoden sind **geplant, noch nicht implementiert**, außer `aktivitaeten.datum_pruefen` und
`aktivitaeten.dauer_pruefen` (implementiert seit #50, 06.12.2026) sowie
`AktivitaetService.eintragen` und `AktivitaetRepository.speichern` (implementiert seit
#19, 07.12.2026). Die Entscheidungen L-1
und L-2 vom 03.12.2026 sind berücksichtigt. Der fachliche Ablauf ist gegenüber dem Stand vom
03.12.2026 unverändert.
*Seit #26 (09.12.2026)* sind alle gezeigten Klassen und Methoden implementiert, auch der
Aufruf `woche_anzeigen(datum)` nach dem Speichern (L-2, E23). Zusätzlich zeigt die
`AktivitaetAnsicht` nach dem Speichern eine Erfolgszeile (siehe
[Schnittstellenentwurf](schnittstellen.md), „Stand seit #25“). Das Diagramm ist
unverändert.

**Anwendungsfall:** [UC-01 – Aktivität eintragen](../requirements/use-cases.md#uc-01--aktivität-eintragen)
**Anforderungen:** REQ-02 und REQ-03 ([Anforderungen](../requirements/anforderungen.md));
Regeln E3, E4, E12, E13, E18, E19 und E23

**Vorbedingung:** Die App läuft, und das `Hauptfenster` zeigt eine Woche an
(`_angezeigter_montag`). Die `AktivitaetAnsicht` hat ihre Modulauswahl über
`ModulService.alle_laden()` gefüllt (`module_aktualisieren`). Die Person in der Rolle
„Lernende“ hat Datum (`TT.MM.JJJJ`), Dauer und Kategorie eingegeben und bei „Lernen“ ein
Modul gewählt.

## Sequenzdiagramm

Die Lebenslinien sind Objekte der Klassen (`:Klasse`) und Funktionsmodule («utility») aus
dem Klassendiagramm. Durchgezogene Pfeile sind Methoden- oder Funktionsaufrufe, gestrichelte
Pfeile Rückgaben oder ausgelöste Ausnahmen. Für die Lernende sind die Pfeile Bedienschritte
und Anzeigen.

```mermaid
sequenceDiagram
    actor L as Lernende
    participant AA as :AktivitaetAnsicht
    participant AS as :AktivitaetService
    participant AK as «utility» aktivitaeten
    participant MR as :ModulRepository
    participant AR as :AktivitaetRepository
    participant DI as «utility» dialoge
    participant HF as :Hauptfenster
    participant KW as «utility» kalenderwoche

    L->>AA: klickt auf „Speichern“
    AA->>AA: _speichern_klicken()
    AA->>AA: _heute_liefern()
    Note over AA: liefert das heutige Datum (date.today aus main, S-3)
    AA->>AS: eintragen(datum_eingabe, dauer_eingabe, kategorie, modul_id, heute)
    AS->>AK: datum_pruefen(datum_eingabe, heute)

    alt Datum leer, falsches Format, kein gültiger Tag oder nach heute (4b)
        AK-->>AS: ValueError (Meldung)
        AS-->>AA: ValueError
        AA->>DI: meldung_zeigen(text)
        DI-->>L: Hinweis zur Korrektur, nichts gespeichert
    else Datum gültig
        AK-->>AS: date
        AS->>AK: dauer_pruefen(dauer_eingabe)
        alt Dauer ungültig (4a)
            AK-->>AS: ValueError (Meldung)
            AS-->>AA: ValueError
            AA->>DI: meldung_zeigen(text)
            DI-->>L: Hinweis zur Korrektur, nichts gespeichert
        else Dauer gültig
            AK-->>AS: int
            AS->>AS: prüft kategorie gegen aktivitaeten.KATEGORIEN und modul_id passend zur Kategorie
            alt Kategorie unbekannt oder andere Kategorie mit Modul
                AS-->>AA: ValueError (Meldung)
                AA->>DI: meldung_zeigen(text)
                DI-->>L: Hinweis, nichts gespeichert
            else Kategorie Lernen ohne Modul (2a, 4c)
                AS->>MR: alle_laden()
                Note over AS,MR: L-1: unterscheidet fehlende Auswahl und leere Modulliste
                MR-->>AS: List[Modul]
                alt Liste leer
                    AS-->>AA: ValueError (zuerst ein Modul anlegen)
                else Module vorhanden
                    AS-->>AA: ValueError (Modul wählen)
                end
                AA->>DI: meldung_zeigen(text)
                DI-->>L: Hinweis, nichts gespeichert
            else Kategorie und Modul passen zusammen
                AS->>AR: speichern(datum, dauer_minuten, kategorie, modul_id)
                alt Modul existiert nicht
                    AR-->>AS: ValueError (Modul nicht gefunden)
                    AS-->>AA: ValueError
                    AA->>DI: meldung_zeigen(text)
                    DI-->>L: Hinweis, nichts gespeichert
                else gespeichert
                    AR-->>AS: None
                    AS-->>AA: date (geprüftes Datum)
                    AA->>HF: woche_anzeigen(datum)
                    Note over AA,HF: Aufruf über das Attribut _woche_anzeigen (L-2, E23)
                    HF->>KW: wochenbeginn_bestimmen(datum)
                    KW-->>HF: date (Montag der Woche des Eintrags)
                    Note over HF: _angezeigter_montag = Montag
                    Note over HF,KW: Berechnen und Anzeigen der Woche siehe UC-02, Diagramm 2
                    HF-->>L: Woche des Eintrags mit dem neuen Eintrag und aktualisierten Summen
                end
            end
        end
    end
```

## Erläuterung

- **Aufruf:** `_speichern_klicken` liest die Eingabefelder und ruft nur den
  `AktivitaetService` auf. Die Ansicht kennt weder ein Repository noch die
  Datenbankverbindung ([ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md),
  Regeln 1 und 2). Das heutige Datum holt sie mit `_heute_liefern()` und übergibt es als
  Parameter `heute` (Entscheidung S-3), damit Tests ein festes Datum verwenden können.
- **Prüfungen:** `AktivitaetService.eintragen` prüft nacheinander Datum
  (`aktivitaeten.datum_pruefen`; E13, E18), Dauer (`aktivitaeten.dauer_pruefen`; E12, E19),
  Kategorie (E3) und Modul (E4). Die erste fehlgeschlagene Prüfung löst `ValueError` aus
  und bricht `eintragen` sofort ab; weitere Prüfungen laufen dann nicht mehr. Das Diagramm
  zeigt das mit geschachtelten alt-Fragmenten: Jede Prüfung hat einen Fehlerzweig, und erst
  im Zweig „gültig“ folgt die nächste Prüfung. Die Buchstaben 2a, 4a, 4b und 4c verweisen
  auf die alternativen Szenarien von UC-01.
- **Prüfung der Kategorie:** Die `AktivitaetAnsicht` bietet nur die vier Werte aus
  `aktivitaeten.KATEGORIEN` an (AC-02.6). Der Service prüft trotzdem, damit die Regel auch
  ohne Fenster getestet werden kann.
- **Fehlerfälle:** Jeder `ValueError` enthält eine verständliche Meldung. Die Ansicht fängt
  ihn ab und zeigt die Meldung mit `dialoge.meldung_zeigen` an; es wird nichts gespeichert
  (AC-02.2, AC-02.4, AC-02.5, AC-02.8, AC-03.2, AC-03.3). Die genauen Meldungstexte werden
  bei der Umsetzung festgelegt. *Seit #50* stehen die Texte für Dauer und Datum im
  [Schnittstellenentwurf](schnittstellen.md) unter „Stand der Umsetzung“, *seit #19* auch
  die Texte für Kategorie und Modul.
- **Modul nicht vorhanden:** Existiert die übergebene `modul_id` nicht mehr, verhindert
  der Fremdschlüssel das Speichern, wenn `PRAGMA foreign_keys = ON` gesetzt ist
  ([Datenmodell](datenmodell.md#fremdschlüssel-nur-mit-pragma-foreign_keys--on)).
  `AktivitaetRepository.speichern` meldet das als `ValueError` (T-4 im Datenmodell).
  *Seit #19* prüft `speichern` das Modul vorher in derselben Transaktion; der
  Fremdschlüssel bleibt als Absicherung.
- **Kein Modul gewählt oder keins vorhanden (L-1):** Fehlt bei „Lernen“ die Modul-ID, lädt
  der `AktivitaetService` die Module mit `ModulRepository.alle_laden()`. Ist die Liste
  leer, lautet der Hinweis, dass zuerst ein Modul angelegt werden muss (AC-03.3); sonst,
  dass ein Modul gewählt werden muss (AC-03.2).
- **Erfolg (L-2, E23):** `AktivitaetRepository.speichern` schreibt das Datum als
  `YYYY-MM-DD`. Erst danach gibt `eintragen` das geprüfte Datum zurück. Die Ansicht ruft
  damit `woche_anzeigen(datum)` des `Hauptfenster` auf. Das `Hauptfenster` bestimmt mit
  `kalenderwoche.wochenbeginn_bestimmen` den Montag, setzt `_angezeigter_montag` und zeigt
  die Woche ohne Neustart neu an (AC-05.5). Der neue Eintrag ist damit sofort sichtbar, auch
  wenn er in einer anderen Woche liegt als der bisher angezeigten. Die Einzelschritte von
  `WochenuebersichtService.berechnen` und die Anzeige zeigt
  [UC-02, Diagramm 2](ablauf-uc-02.md#diagramm-2--wochenübersicht-berechnen-und-anzeigen).
- **Bei einem Fehler** wird `woche_anzeigen` nicht aufgerufen; die angezeigte Woche bleibt
  dieselbe.

## Entscheidungen zu den Lücken L-1 und L-2

Beim Abgleich mit dem Schnittstellenentwurf waren zwei Lücken aufgefallen. Ich habe sie am
03.12.2026 nach Prüfung mit ChatGPT entschieden; die Entscheidungen, Begründungen und ihre
Umsetzung nach ADR-004 stehen im
[Schnittstellenentwurf](schnittstellen.md#entwurfsänderungen-nach-paket-6-entschieden-am-03122026).

| Nr. | Lücke | Entscheidung (Namen nach ADR-004) |
|---|---|---|
| L-1 | Bei „Lernen“ ohne Modul muss die App unterscheiden, ob kein Modul gewählt wurde (AC-03.2) oder ob es noch gar kein Modul gibt (AC-03.3). | `AktivitaetService.eintragen` nutzt `ModulRepository.alle_laden()`. Keine zusätzliche öffentliche Methode. |
| L-2 | Nach dem Speichern wurde nur die bisher angezeigte Woche neu angezeigt. Ein Eintrag aus einer anderen Woche war dann erst nach einem Wochenwechsel sichtbar. | `AktivitaetService.eintragen` gibt das geprüfte Datum zurück (`date`). Die `AktivitaetAnsicht` ruft damit `Hauptfenster.woche_anzeigen` auf. Bei einem Fehler bleibt die angezeigte Woche unverändert. |

Der Wechsel zur Woche des Eintrags ist inzwischen als Entscheidung E23 in den
Anforderungen und in der Nachbedingung von UC-01 festgehalten.

## Änderungen

- **24.11.2026:** Erste Fassung in `docs/architecture/` mit beschreibenden Nachrichten.
- **03.12.2026:** Datei nach `docs/design/` verschoben (Paket 3).
- **03.12.2026 (Paket 6):** Nachrichten durch die Funktionen aus dem Schnittstellenentwurf
  ersetzt; Lebenslinien als Module der drei Schichten; Fehlerfälle als alt-Fragmente;
  Aktualisierung der Anzeige ergänzt; Lücken L-1 und L-2 dokumentiert.
- **03.12.2026 (Paket 6, Korrektur):** L-1 und L-2 entschieden und im Diagramm umgesetzt:
  Unterscheidung „kein Modul gewählt“ und „kein Modul vorhanden“; Rückgabe des geprüften
  Datums und Wechsel zur Woche des Eintrags.
- **05.12.2026 (Issue #16):** An [ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md)
  und das [Klassendiagramm](klassendiagramm.md) angepasst. Lebenslinien sind jetzt Objekte
  der Klassen `AktivitaetAnsicht`, `AktivitaetService`, `ModulRepository`,
  `AktivitaetRepository` und `Hauptfenster` sowie die Funktionsmodule `aktivitaeten`,
  `dialoge` und `kalenderwoche`. Die Nachrichten sind die Methoden aus dem Klassendiagramm;
  die Datenbankverbindung wird nicht mehr übergeben. Die Prüfungen stehen jetzt in
  geschachtelten alt-Fragmenten, damit der sofortige Abbruch beim ersten `ValueError`
  sichtbar ist; bisher standen alle Prüfungen vor einem gemeinsamen alt-Fragment. Die
  fachlichen Fälle sind unverändert. Die Anzeige der Woche nach dem Speichern verweist auf
  UC-02, Diagramm 2.
- **06.12.2026 (Issue #50):** Stand ergänzt: `aktivitaeten.datum_pruefen` und
  `aktivitaeten.dauer_pruefen` sind implementiert; Verweis auf die festgelegten
  Meldungstexte im Schnittstellenentwurf. Diagramm und fachlicher Ablauf sind unverändert.
- **07.12.2026 (Issue #19):** Stand ergänzt: `AktivitaetService.eintragen` und
  `AktivitaetRepository.speichern` sind implementiert; T-4 als Vorabprüfung. Diagramm und
  fachlicher Ablauf sind unverändert.
- **09.12.2026 (Issue #26):** Stand ergänzt: Alle gezeigten Klassen und Methoden sind
  implementiert. Diagramm und fachlicher Ablauf sind unverändert.
