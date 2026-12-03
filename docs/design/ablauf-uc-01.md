# UC-01 – Aktivität eintragen

**Stand:** 03.12.2026 (Paket 6). Das Sequenzdiagramm verwendet die Funktionen und
Signaturen aus dem [Schnittstellenentwurf](schnittstellen.md). Alle gezeigten Funktionen
sind **geplant**; nur `module_laden` ist bereits implementiert. Die Entscheidungen L-1 und
L-2 vom 03.12.2026 sind berücksichtigt.

**Anwendungsfall:** [UC-01 – Aktivität eintragen](../requirements/use-cases.md#uc-01--aktivität-eintragen)
**Anforderungen:** REQ-02 und REQ-03 ([Anforderungen](../requirements/anforderungen.md));
Regeln E3, E4, E12 und E13

**Vorbedingung:** Die App läuft und zeigt eine Woche an (`_angezeigter_montag`). Die
Auswahlliste der Module hat die Oberfläche über `anwendungslogik.module_laden` gefüllt.
Die Person in der Rolle „Lernende“ hat Datum (`TT.MM.JJJJ`), Dauer und Kategorie
eingegeben und bei „Lernen“ ein Modul gewählt.

## Sequenzdiagramm

Die Lebenslinien sind die Python-Module der drei Schichten
([ADR-002](../architecture/adr-002-schichtenarchitektur.md)). Durchgezogene Pfeile sind
Funktionsaufrufe, gestrichelte Pfeile Rückgaben oder ausgelöste Ausnahmen.

```mermaid
sequenceDiagram
    actor L as Lernende
    participant UI as oberflaeche
    participant AL as anwendungslogik
    participant SP as speicherung

    L->>UI: klickt auf „Speichern“
    UI->>UI: _aktivitaet_speichern_klicken()
    UI->>AL: aktivitaet_eintragen(_verbindung, datum_eingabe, dauer_eingabe, kategorie, modul_id, date.today())
    AL->>AL: datum_pruefen(datum_eingabe, heute)
    AL->>AL: dauer_pruefen(dauer_eingabe)
    AL->>AL: prüft kategorie gegen KATEGORIEN
    AL->>AL: prüft modul_id passend zur Kategorie

    alt Datum ungültig oder nach heute, Dauer ungültig oder Kategorie unbekannt
        AL-->>UI: ValueError (Meldung)
        UI->>UI: _meldung_zeigen(text)
        UI-->>L: Hinweis zur Korrektur, nichts gespeichert
    else Kategorie Lernen ohne Modul
        AL->>SP: module_laden(verbindung)
        Note over AL,SP: L-1: unterscheidet fehlende Auswahl und leere Modulliste
        SP-->>AL: List[Tuple[int, str]]
        alt Liste leer
            AL-->>UI: ValueError (zuerst ein Modul anlegen)
        else Module vorhanden
            AL-->>UI: ValueError (Modul wählen)
        end
        UI->>UI: _meldung_zeigen(text)
        UI-->>L: Hinweis, nichts gespeichert
    else andere Kategorie mit Modul
        AL-->>UI: ValueError (Meldung)
        UI->>UI: _meldung_zeigen(text)
        UI-->>L: Hinweis, nichts gespeichert
    else alle Eingaben gültig
        AL->>SP: aktivitaet_speichern(verbindung, datum, dauer_minuten, kategorie, modul_id)
        alt Modul existiert nicht
            SP-->>AL: ValueError (Modul nicht gefunden)
            AL-->>UI: ValueError
            UI->>UI: _meldung_zeigen(text)
            UI-->>L: Hinweis, nichts gespeichert
        else gespeichert
            SP-->>AL: None
            AL-->>UI: date (geprüftes Datum)
            UI->>AL: wochenbeginn_bestimmen(datum)
            AL-->>UI: date (Montag der Woche des Eintrags)
            Note over UI: L-2: _angezeigter_montag = Montag
            UI->>UI: _wochenuebersicht_anzeigen()
            UI->>AL: wochenuebersicht_berechnen(_verbindung, _angezeigter_montag)
            AL-->>UI: Dict[str, Any]
            UI-->>L: Woche des Eintrags mit dem neuen Eintrag und aktualisierten Summen
        end
    end
```

## Erläuterung

- **Aufruf:** `_aktivitaet_speichern_klicken` liest die Eingabefelder und ruft nur
  Funktionen der Anwendungslogik auf: `aktivitaet_eintragen` und nach dem Speichern
  `wochenbeginn_bestimmen`. Die Oberfläche greift nie direkt auf `speicherung.py` zu
  (ADR-002). Das heutige Datum übergibt sie als Parameter `heute` (Entscheidung S-3), damit
  Tests ein festes Datum verwenden können.
- **Prüfungen:** `aktivitaet_eintragen` prüft nacheinander Datum (E13, kein Tag nach
  `heute`), Dauer (E12, 1 bis 1440 ganze Minuten), Kategorie (E3) und Modul (E4). Die
  erste fehlgeschlagene Prüfung löst `ValueError` aus; weitere Prüfungen laufen dann nicht
  mehr. Das Diagramm fasst die Fehlerfälle deshalb in Alternativen zusammen.
- **Prüfung der Kategorie:** Die Oberfläche bietet nur die vier Werte aus `KATEGORIEN` an
  (AC-02.6). Die Anwendungslogik prüft trotzdem, damit die Regel auch ohne Fenster
  getestet werden kann.
- **Fehlerfälle:** Jeder `ValueError` enthält eine verständliche Meldung. Die Oberfläche
  fängt ihn ab und zeigt die Meldung mit `_meldung_zeigen` an; es wird nichts gespeichert
  (AC-02.2, AC-02.4, AC-02.5, AC-02.8, AC-03.2, AC-03.3). Die genauen Meldungstexte werden
  bei der Umsetzung festgelegt.
- **Modul nicht vorhanden:** Existiert die übergebene `modul_id` nicht mehr, verhindert
  der Fremdschlüssel das Speichern, wenn `PRAGMA foreign_keys = ON` gesetzt ist
  ([Datenmodell](datenmodell.md#fremdschlüssel-nur-mit-pragma-foreign_keys--on)).
  `aktivitaet_speichern` meldet das als `ValueError` (Schnittstellenentwurf, T-4 im
  Datenmodell).
- **Kein Modul gewählt oder keins vorhanden (L-1):** Fehlt bei „Lernen“ die Modul-ID, lädt
  `aktivitaet_eintragen` die Module mit `module_laden`. Ist die Liste leer, lautet der
  Hinweis, dass zuerst ein Modul angelegt werden muss (AC-03.3); sonst, dass ein Modul
  gewählt werden muss (AC-03.2).
- **Erfolg (L-2):** `aktivitaet_speichern` schreibt das Datum als `YYYY-MM-DD`. Erst danach
  gibt `aktivitaet_eintragen` das geprüfte Datum zurück. Die Oberfläche bestimmt mit
  `wochenbeginn_bestimmen` den Montag dieser Woche, setzt `_angezeigter_montag` und zeigt
  die Wochenübersicht ohne Neustart neu an (AC-05.5). Der neue Eintrag ist damit sofort
  sichtbar, auch wenn er in einer anderen Woche liegt als der bisher angezeigten. Die
  Einzelschritte von `wochenuebersicht_berechnen` zeigt [UC-02](ablauf-uc-02.md#diagramm-2--wochenübersicht-berechnen-und-anzeigen).
- **Bei einem Fehler** wird `_angezeigter_montag` nicht verändert; die angezeigte Woche
  bleibt dieselbe.

## Entscheidungen zu den Lücken L-1 und L-2

Beim Abgleich mit dem Schnittstellenentwurf waren zwei Lücken aufgefallen. Ich habe sie am
03.12.2026 nach Prüfung mit ChatGPT entschieden; die Entscheidungen und Begründungen stehen
im [Schnittstellenentwurf](schnittstellen.md#entwurfsänderungen-nach-paket-6-entschieden-am-03122026).

| Nr. | Lücke | Entscheidung |
|---|---|---|
| L-1 | Bei „Lernen“ ohne Modul muss die App unterscheiden, ob kein Modul gewählt wurde (AC-03.2) oder ob es noch gar kein Modul gibt (AC-03.3). | `aktivitaet_eintragen` nutzt die vorhandene Funktion `module_laden`. Keine zusätzliche öffentliche Funktion. |
| L-2 | Nach dem Speichern wurde nur die bisher angezeigte Woche neu angezeigt. Ein Eintrag aus einer anderen Woche war dann erst nach einem Wochenwechsel sichtbar. | `aktivitaet_eintragen` gibt das geprüfte Datum zurück (`date` statt `None`). Die Oberfläche wechselt zur Woche des Eintrags. Bei einem Fehler bleibt die angezeigte Woche unverändert. |

**Für die spätere Prüfung (Paket 8):** Die Akzeptanzkriterien sind nicht geändert. Ob UC-01
oder AC-02.1 den Wechsel zur Woche des Eintrags ausdrücklich nennen sollen, wird bei der
Prüfung von Use Cases und Anforderungen entschieden.

## Änderungen

- **24.11.2026:** Erste Fassung in `docs/architecture/` mit beschreibenden Nachrichten.
- **03.12.2026:** Datei nach `docs/design/` verschoben (Paket 3).
- **03.12.2026 (Paket 6):** Nachrichten durch die Funktionen aus dem Schnittstellenentwurf
  ersetzt; Lebenslinien als Module der drei Schichten; Fehlerfälle als alt-Fragmente;
  Aktualisierung der Anzeige ergänzt; Lücken L-1 und L-2 dokumentiert.
- **03.12.2026 (Paket 6, Korrektur):** L-1 und L-2 entschieden und im Diagramm umgesetzt:
  Unterscheidung „kein Modul gewählt“ und „kein Modul vorhanden“; Rückgabe des geprüften
  Datums und Wechsel zur Woche des Eintrags.
