# Datenmodell des Lernzeit-Trackers

**Stand:** 03.12.2026 (Paket 6; Entscheidungen T-1 bis T-4, robustere Datumsprüfung und
Schemaprüfung mit SQLite 3.33.0 am selben Tag ergänzt; Funktions- und Methodennamen am
05.12.2026 an das [Klassendiagramm](klassendiagramm.md) angepasst, Issue #16; Stand der
Umsetzung am 06.12.2026 nach Issue #23 und #50 und am 07.12.2026 nach Issue #19, #24 und #21 sowie am 08.12.2026 nach Issue #22 und am 09.12.2026 nach Issue #52 ergänzt; Entscheidung T-3
nach der Messung von NFR-02 am 16.12.2026 nachgetragen, Issue #30). Grundlage sind die Entscheidungen E1 bis E17 in den
[Anforderungen](../requirements/anforderungen.md), die Datenspeicherung aus
[ADR-003](../architecture/adr-003-datenspeicherung.md) und der
[Schnittstellenentwurf](schnittstellen.md).

Das Datenmodell beschreibt die drei SQLite-Tabellen der Datei `lernzeit.db`. Nur die
Repositories und `datenbank` im Paket `speicherung` greifen auf diese Tabellen zu (im Code
seit #49: `src/speicherung/`; bis #49 `src/speicherung.py`)
([ADR-002](../architecture/adr-002-schichtenarchitektur.md)).

## Stand der Umsetzung

| Tabelle | Fachlicher Begriff | Status am 03.12.2026; spätere Stände mit Issue gekennzeichnet |
|---|---|---|
| `modul` | Modul | **implementiert** in `src/speicherung.py`, Funktion `modultabelle_anlegen` (nach ADR-004 geplant als Teil von `datenbank.tabellen_anlegen`, Umbau in #49; Spalten `modul_id` und `name`, `name` mit NOT NULL). Die CHECK-Bedingung für die Länge des Namens ist **nur entworfen**; sie wird zusammen mit der Längengrenze in der Anwendungslogik umgesetzt (Entscheidung T-1). *Stand 06.12.2026 (#49, #8):* Die Tabelle legt jetzt `datenbank.tabellen_anlegen` in `src/speicherung/datenbank.py` an, weiterhin ohne CHECK-Bedingung. Die Längengrenze in der Anwendungslogik ist seit #8 umgesetzt, die CHECK-Bedingung noch nicht: Das Testkonzept ordnet ihren Test TC-I-DB-06 Issue #23 zu. Damit weicht die Umsetzung vom Zeitpunkt in T-1 ab. Entschieden am 06.12.2026: Die CHECK-Bedingung wird mit #23 umgesetzt und mit TC-I-DB-06 geprüft. *Seit #23:* **implementiert mit CHECK-Bedingung** in neuen Datenbankdateien; eine schon vorhandene Tabelle `modul` ohne Bedingung bleibt unverändert (bekannte Einschränkung, entschieden am 06.12.2026 zu T-1, siehe [Technische Entscheidungen](#technische-entscheidungen)). |
| `aktivitaet` | Aktivität | **nur entworfen**. *Seit #23:* **Tabelle implementiert** mit allen Bedingungen und dem Fremdschlüssel; Repository und Service folgen mit #19, #20 und #24. *Seit #19:* `AktivitaetRepository.speichern` und `AktivitaetService.eintragen` implementiert; Lesen, Summen (#22) und Löschen (#24) folgen. *Seit #24:* auch `AktivitaetRepository.loeschen` implementiert; Lesen und Summen folgen mit #22. *Seit #22:* `im_zeitraum_laden`, `lernzeit_je_modul` und `zeit_je_kategorie` implementiert. |
| `wochenziel` | Wochenziel | **nur entworfen**. *Seit #23:* **Tabelle implementiert** mit allen Bedingungen; Repository und Service folgen mit #21. *Seit #21:* `WochenzielRepository` (`speichern`, `laden`, `loeschen`) und `WochenzielService` (`festlegen`, `loeschen`) implementiert; das Laden für die Wochenübersicht folgt mit #22. *Seit #22 (Abgrenzung am 08.12.2026 bestätigt):* Die Wochenübersicht nutzt `WochenzielRepository.laden` erst mit dem Zielvergleich in #52. *Seit #52:* `WochenuebersichtService.berechnen` lädt damit das Ziel der angezeigten Woche; die Tabelle ist unverändert. |

Angelegt werden sollen alle Tabellen über die geplante Funktion
`datenbank.tabellen_anlegen`. Sie übernimmt beim Umbau (#49) die Aufgabe der heutigen
Funktion `modultabelle_anlegen` ([Schnittstellenentwurf](schnittstellen.md)).
*Seit #23* legt `datenbank.tabellen_anlegen` in `src/speicherung/datenbank.py` alle drei
Tabellen mit dem SQL aus [Tabellendefinition](#tabellendefinition-entwurf) an, und
`datenbank.verbindung_oeffnen` schaltet für jede Verbindung die Fremdschlüsselprüfung ein.
Der Index aus T-3 ist weiterhin nicht angelegt. *Seit #29 (Entscheidung vom 15.12.2026):*
Er wird vorerst nicht angelegt, weil die Messung von NFR-02 keinen Bedarf gezeigt hat
(siehe [Technische Entscheidungen](#technische-entscheidungen)).

## ER-Diagramm

```mermaid
erDiagram
    modul |o--o{ aktivitaet : "ist zugeordnet (nur bei Lernen)"
    modul {
        INTEGER modul_id PK
        TEXT name "NOT NULL, 1 bis 50 Zeichen"
    }
    aktivitaet {
        INTEGER aktivitaet_id PK
        TEXT datum "NOT NULL, YYYY-MM-DD"
        INTEGER dauer_minuten "NOT NULL, 1 bis 1440"
        TEXT kategorie "NOT NULL, eine von vier"
        INTEGER modul_id FK "Pflicht bei Lernen, sonst leer"
    }
    wochenziel {
        TEXT montag PK "NOT NULL, Montag der KW"
        INTEGER ziel_minuten "NOT NULL, 60 bis 10080"
    }
```

**Beziehungen und Kardinalitäten:**

- **Modul – Aktivität:** Ein Modul kann zu keiner, einer oder mehreren Aktivitäten gehören
  (0..*). Eine Aktivität gehört zu höchstens einem Modul (0..1): bei „Lernen“ zu genau
  einem, bei „Arbeit“, „Freizeit“ und „Sonstiges“ zu keinem (E4, REQ-03).
- **Wochenziel:** Die Tabelle hat keine Beziehung zu anderen Tabellen. Ein Wochenziel
  gehört zu genau einer Kalenderwoche; jede Kalenderwoche hat kein oder ein Wochenziel
  (0..1, E9). Die Kalenderwoche ist keine eigene Tabelle, sondern wird durch das Datum
  ihres Montags bezeichnet (E10).
- **Wochenziel – Aktivität:** Welche Aktivitäten zu einer Woche gehören, ergibt sich nur
  aus ihrem Datum (Montag bis Sonntag). Deshalb gibt es keinen Fremdschlüssel zwischen
  diesen Tabellen. Wird ein Wochenziel gelöscht, bleiben die Aktivitäten der Woche
  unverändert (E9, AC-04.11).

## Tabellen

### `modul`

| Spalte | SQLite-Typ | Schlüssel | NOT NULL | CHECK | Bedeutung | REQ / E |
|---|---|---|---|---|---|---|
| `modul_id` | `INTEGER` | Primärschlüssel | ja (automatisch) | – | Wird von SQLite beim Einfügen vergeben. | REQ-01 |
| `name` | `TEXT` | – | ja | `length(name) BETWEEN 1 AND 50` (T-1; implementiert seit #23) | Modulname ohne Leerzeichen am Anfang und Ende | REQ-01; E14 |

Module können nicht gelöscht werden (E7). Eine Regel für das Löschen eines Moduls
(z. B. `ON DELETE`) ist deshalb nicht nötig.

### `aktivitaet`

| Spalte | SQLite-Typ | Schlüssel | NOT NULL | CHECK | Bedeutung | REQ / E |
|---|---|---|---|---|---|---|
| `aktivitaet_id` | `INTEGER` | Primärschlüssel | ja (automatisch) | – | Wird beim Einfügen vergeben; dient zum Löschen. | REQ-07 |
| `datum` | `TEXT` | – | ja | gültiger Kalendertag im Format `YYYY-MM-DD`, Jahr nicht `0000` | Tag der Aktivität | REQ-02; E13 |
| `dauer_minuten` | `INTEGER` | – | ja | ganze Zahl, `BETWEEN 1 AND 1440` | Dauer in ganzen Minuten | REQ-02; E12 |
| `kategorie` | `TEXT` | – | ja | `IN ('Lernen', 'Arbeit', 'Freizeit', 'Sonstiges')` | eine der vier festen Kategorien | REQ-02; E3 |
| `modul_id` | `INTEGER` | Fremdschlüssel auf `modul (modul_id)` | nein | Tabellenbedingung, siehe unten | Modul der Lernaktivität; leer bei anderen Kategorien | REQ-03; E4 |

Tabellenbedingung: Bei der Kategorie „Lernen“ muss `modul_id` gefüllt sein, bei allen
anderen Kategorien muss `modul_id` leer (`NULL`) sein.

Aktivitäten werden nicht bearbeitet (E6). Es gibt deshalb nur Einfügen und Löschen.

### `wochenziel`

| Spalte | SQLite-Typ | Schlüssel | NOT NULL | CHECK | Bedeutung | REQ / E |
|---|---|---|---|---|---|---|
| `montag` | `TEXT` | Primärschlüssel | ja (ausdrücklich) | gültiger Kalendertag im Format `YYYY-MM-DD`, Jahr nicht `0000`, und ein Montag | Montag der Kalenderwoche, für die das Ziel gilt | REQ-04; E9, E10 |
| `ziel_minuten` | `INTEGER` | – | ja | ganze Zahl, `BETWEEN 60 AND 10080`, durch 60 teilbar | Wochenziel in Minuten (1 bis 168 Stunden) | REQ-04; E15 |

- **Höchstens ein Ziel je Woche:** Der Primärschlüssel `montag` lässt je Montag nur eine
  Zeile zu (E9). Ein zweites Ziel für dieselbe Woche lehnt SQLite ab.
- **Kein Ziel = keine Zeile:** Hat eine Woche kein Ziel, gibt es für ihren Montag keine
  Zeile. Es gibt keinen Platzhalter wie 0 (AC-04.6).
- **Keine automatische Übernahme:** Ziele werden nur gespeichert, wenn sie für diese
  Woche festgelegt werden. Keine Funktion kopiert ein Ziel in eine andere Woche (E9).
- **Vergangene, aktuelle und künftige Wochen:** Weder die Tabelle noch die Logik
  beschränken das Montagsdatum zeitlich (E11, E16).
- **Warum `NOT NULL` beim Primärschlüssel?** In SQLite darf ein Primärschlüssel vom Typ
  `TEXT` ohne diese Angabe `NULL` enthalten. Erst `NOT NULL` sichert ab, dass jedes Ziel
  einer Woche zugeordnet ist.
- **Warum Minuten durch 60 teilbar?** Eingegeben werden ganze Stunden (E15); die
  Anwendungslogik rechnet in Minuten um (ADR-003). Ein Wert wie 90 Minuten kann deshalb
  nur durch einen Fehler entstehen.

## Tabellendefinition (Entwurf)

*Stand 03.12.2026 (historisch):* So sollen die Tabellen angelegt werden. Die Definition ist
ein **Entwurf** und noch nicht im Code umgesetzt; vorhanden ist nur die Tabelle `modul`
ohne die CHECK-Bedingung.

*Seit #23 (06.12.2026):* Diese Definition steht unverändert in
`datenbank.tabellen_anlegen` (`src/speicherung/datenbank.py`); nur die Zeilenumbrüche sind
an die Zeilenlänge des Coding-Standards angepasst. Die Überschrift „Entwurf“ bleibt, weil
das Prüfskript [`schema_pruefung.py`](../testing/schema_pruefung.py) den SQL-Block unter
diesem Namen liest.

```sql
CREATE TABLE IF NOT EXISTS modul (
    modul_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 50)
);

CREATE TABLE IF NOT EXISTS aktivitaet (
    aktivitaet_id INTEGER PRIMARY KEY,
    datum TEXT NOT NULL
        CHECK (date(datum, '+0 days') IS datum
               AND substr(datum, 1, 4) <> '0000'),
    dauer_minuten INTEGER NOT NULL
        CHECK (typeof(dauer_minuten) = 'integer'
               AND dauer_minuten BETWEEN 1 AND 1440),
    kategorie TEXT NOT NULL
        CHECK (kategorie IN ('Lernen', 'Arbeit', 'Freizeit', 'Sonstiges')),
    modul_id INTEGER REFERENCES modul (modul_id),
    CHECK ((kategorie = 'Lernen' AND modul_id IS NOT NULL)
           OR (kategorie <> 'Lernen' AND modul_id IS NULL))
);

CREATE TABLE IF NOT EXISTS wochenziel (
    montag TEXT NOT NULL PRIMARY KEY
        CHECK (date(montag, '+0 days') IS montag
               AND substr(montag, 1, 4) <> '0000'
               AND strftime('%w', montag) = '1'),
    ziel_minuten INTEGER NOT NULL
        CHECK (typeof(ziel_minuten) = 'integer'
               AND ziel_minuten BETWEEN 60 AND 10080
               AND ziel_minuten % 60 = 0)
);
```

Bewusst verschoben (Entscheidung T-3): Dieser Index wird nur ergänzt, wenn die spätere
Messung von NFR-02 den Bedarf zeigt. *Seit #29 (15.12.2026):* Die Messung hat keinen
Bedarf gezeigt; der Index wird vorerst nicht angelegt.

```sql
CREATE INDEX IF NOT EXISTS aktivitaet_datum_idx ON aktivitaet (datum);
```

Erläuterungen zu einzelnen Bedingungen:

- `date(datum, '+0 days') IS datum`: Mit dem Modifikator `'+0 days'` rechnet SQLite das
  Datum um und gibt es wieder im Format `YYYY-MM-DD` aus. Für einen gültigen Tag entsteht
  derselbe Text. Ein nicht existierender Tag wie `2026-02-30` wird dabei zu einem anderen
  Datum (`2026-03-02`) und stimmt nicht mehr überein; ein falsches Format ergibt `NULL`.
  `IS` statt `=` ist nötig, weil eine CHECK-Bedingung mit dem Ergebnis `NULL` als erfüllt
  gilt.
- `substr(datum, 1, 4) <> '0000'`: SQLite nimmt das Jahr 0000 als Datum an. In Python
  gibt es dieses Jahr nicht (`date` reicht von Jahr 1 bis 9999).
- Ursprünglich war `date(datum) IS datum` ohne Modifikator vorgesehen. Nach der Prüfung des
  Entwurfs durch ChatGPT gilt diese Form je nach SQLite-Version als nicht zuverlässig genug
  für ungültige Kalendertage. In den beiden von Claude geprüften Versionen hat sie
  ungültige Tage zwar ebenfalls abgelehnt, das Jahr 0000 aber angenommen (siehe
  [Geprüft am Entwurf](#geprüft-am-entwurf)). Ältere SQLite-Versionen sind nicht geprüft.
  Die fachliche Prüfung des Datums bleibt in `aktivitaeten.datum_pruefen`.
- `typeof(...) = 'integer'`: Wegen der Typaffinität von SQLite würde eine Spalte vom Typ
  `INTEGER` sonst auch eine Dezimalzahl wie 2,5 speichern.
- `strftime('%w', montag) = '1'`: `%w` liefert den Wochentag; `1` ist Montag.

## Speicherformat des Datums

- **In der Datenbank:** Text im Format `YYYY-MM-DD` nach ISO 8601, z. B. `2026-11-30`.
  Die Repositories wandeln ein `date` mit `date.isoformat()` in diesen Text um und beim
  Laden mit `date.fromisoformat()` zurück.
- **In der Oberfläche:** Eingabe als Text `TT.MM.JJJJ` (S-2). `aktivitaeten.datum_pruefen` wandelt sie
  in ein `date` um. Das Eingabeformat erreicht die Datenbank nie.
- **Gründe:** Texte im Format `YYYY-MM-DD` sind alphabetisch in derselben Reihenfolge wie
  zeitlich. Die Aktivitäten einer Woche lassen sich deshalb mit
  `datum BETWEEN montag AND sonntag` auswählen. SQLite hat keinen eigenen Datumstyp; die
  Datumsfunktionen von SQLite arbeiten mit diesem Textformat.

## Wo welche Regel geprüft wird

Die Anwendungslogik prüft jede Eingabe und meldet Fehler als `ValueError` mit einer
verständlichen Meldung (Schnittstellenentwurf). Die Bedingungen in SQLite sind eine
**zusätzliche Absicherung**: Sie verhindern ungültige Daten, falls eine Prüfung im Code
fehlt oder fehlerhaft ist. Ein Verstoß führt dort zu `sqlite3.IntegrityError`; diese
Meldung ist nicht für die Lernenden gedacht.

*Seit #23 (06.12.2026):* Alle Absicherungen der rechten Spalte, die dort als „entworfen“
markiert sind, sind in `datenbank.tabellen_anlegen` implementiert. „Entworfen“ beschreibt
den Stand vor #23. Im Code geprüft sind davon bisher nur die Fälle aus TC-I-DB-06 und
TC-I-DB-08 (Name mit 51 Zeichen, Dauer 0, Lernen ohne Modul, nicht vorhandenes Modul).
*Seit #21* prüft TC-I-DB-11 zusätzlich die Bedingungen und den Primärschlüssel der Tabelle
`wochenziel`. *Bis 08.12.2026 stand hier außerdem:* „Die Angaben ‚geplant‘ in der Spalte
‚Prüfung im Python-Code‘ gelten weiter.“ Das trifft nicht mehr zu: *Stand 08.12.2026* sind
alle Prüfungen dieser Spalte implementiert (#49, #8, #50, #19, #21, #22); „geplant“ steht
dort nur noch für den historischen Stand vor dem jeweiligen Issue. In der rechten Spalte
bedeutet „entworfen“ den Stand vor #23.

| Regel | REQ / E | Prüfung im Python-Code | Absicherung in SQLite |
|---|---|---|---|
| Modulname 1 bis 50 Zeichen nach Entfernen der Leerzeichen am Anfang und Ende | REQ-01; E14 | `module.modulname_pruefen`, implementiert in `src/logik/module.py`: Leerzeichen entfernen und leeren Namen ablehnen seit #49, die Grenze von 50 Zeichen (`MAX_MODULNAME_LAENGE`) seit #8. *Bis #49* hieß die Funktion `anwendungslogik.modulname_pruefen` und prüfte die Grenze nicht. | `NOT NULL` implementiert; `CHECK (length(name) BETWEEN 1 AND 50)` implementiert seit #23 (T-1; *bis #23* entworfen). Leerzeichen am Rand erkennt SQLite nicht. |
| Modulname eindeutig, unabhängig von Groß- und Kleinschreibung | REQ-01; E14 | `ModulRepository._name_verfuegbar_pruefen` vergleicht mit `casefold()`, innerhalb einer Transaktion `BEGIN IMMEDIATE` in `ModulRepository.speichern` und `ModulRepository.umbenennen`, implementiert seit #49 in `src/speicherung/modul_repository.py`. *Bis #49* implementiert als `speicherung._modulname_verfuegbar_pruefen` in `modul_speichern` und `modulname_aendern`. | Keine (bewusst, siehe unten und T-2) |
| Dauer: ganze Minuten, 1 bis 1440 | REQ-02; E12 | `aktivitaeten.dauer_pruefen`, implementiert seit #50 in `src/logik/aktivitaeten.py` (`MIN_DAUER_MINUTEN`, `MAX_DAUER_MINUTEN`; nur Ziffern 0 bis 9 nach E19) | `typeof` und `BETWEEN` (implementiert seit #23; *bis #23* entworfen) |
| Datum gültig | REQ-02 | `aktivitaeten.datum_pruefen` (implementiert seit #50), Eingabe `TT.MM.JJJJ` (E18) | `date(datum, '+0 days') IS datum` und Jahr nicht `0000` (implementiert seit #23; *bis #23* entworfen) |
| Datum nicht in der Zukunft | REQ-02; E13 | `aktivitaeten.datum_pruefen` mit `heute: date` (S-3; implementiert seit #50) | **Keine.** SQLite erlaubt `date('now')` nicht in einer CHECK-Bedingung, weil das Ergebnis vom Tag abhängt. |
| Vier feste Kategorien | REQ-02; E3 | `AktivitaetService.eintragen` prüft gegen `aktivitaeten.KATEGORIEN`, implementiert seit #19 (*bis #19* geplant) | `kategorie IN (...)` (implementiert seit #23; *bis #23* entworfen) |
| Bei „Lernen“ genau ein Modul, sonst keins | REQ-03; E4 | `AktivitaetService.eintragen`, implementiert seit #19 in `_modul_pruefen` (*bis #19* geplant) | Tabellenbedingung (implementiert seit #23; *bis #23* entworfen) |
| Das gewählte Modul existiert | REQ-03 | `AktivitaetRepository.speichern` übersetzt die Verletzung des Fremdschlüssels in einen `ValueError` (*bis #19 geplant*, T-4). *Seit #19 implementiert als Vorabprüfung:* `AktivitaetRepository.speichern` sucht das Modul in derselben Transaktion `BEGIN IMMEDIATE` vor dem `INSERT` und löst sonst `ValueError` aus, wie `ModulRepository` beim Namen. So muss kein englischer SQLite-Fehlertext ausgewertet werden; der Fremdschlüssel bleibt als Absicherung. | Fremdschlüssel; wirkt nur mit `PRAGMA foreign_keys = ON` (beides implementiert seit #23) |
| Es gibt noch kein Modul (AC-03.3) | REQ-03 | `AktivitaetService.eintragen` lädt bei „Lernen“ ohne Modul-ID die Module mit `ModulRepository.alle_laden` und unterscheidet so fehlende Auswahl und leere Modulliste (Entscheidung L-1, [Ablauf UC-01](ablauf-uc-01.md); implementiert seit #19, *bis #19* geplant) | Keine |
| Wochenziel: ganze Stunden 1 bis 168 | REQ-04; E15 | `wochenziele.stunden_pruefen` (implementiert seit #21, *bis #21* geplant; mit `MIN_ZIEL_STUNDEN`, `MAX_ZIEL_STUNDEN`, nur Ziffern 0 bis 9 nach E19); `WochenzielService.festlegen` rechnet in Minuten um | 60 bis 10.080 Minuten, ganze Zahl, durch 60 teilbar (implementiert seit #23; *bis #23* entworfen) |
| Wochenziel gehört zu einem Montag | REQ-04; E10 | `WochenzielService.festlegen`, `WochenzielService.loeschen` und `WochenuebersichtService.berechnen` lösen `ValueError` aus, wenn `montag` kein Montag ist: für `WochenzielService` implementiert seit #21 in `_montag_pruefen` mit `kalenderwoche.wochenbeginn_bestimmen`, für `WochenuebersichtService` implementiert seit #22 in `berechnen` ebenfalls mit `kalenderwoche.wochenbeginn_bestimmen` (*bis #21 bzw. #22* geplant; *bis #22 hieß es hier* „`WochenuebersichtService` folgt mit #22“) | gültiger Kalendertag, Jahr nicht `0000` und `strftime('%w', montag) = '1'` (implementiert seit #23; *bis #23* entworfen) |
| Höchstens ein Wochenziel je Woche; Ändern ersetzt das Ziel | REQ-04; E9 | `WochenzielRepository.speichern` legt an oder ersetzt (implementiert seit #21 mit `INSERT OR REPLACE`, *bis #21* geplant; bestätigt am 07.12.2026: Keine Tabelle verweist per Fremdschlüssel auf `wochenziel`, und es gibt keine Trigger; das Ersetzen betrifft deshalb nur die Zeile dieser Woche) | Primärschlüssel `montag` (implementiert seit #23; *bis #23* entworfen) |
| Kein Ziel bedeutet keine Zeile | REQ-04; E9 | `WochenzielRepository.laden` liefert `None`; `WochenzielRepository.loeschen` löscht die Zeile (implementiert seit #21, *bis #21* geplant) | – |

### Eindeutigkeit der Modulnamen

Die Eindeutigkeit prüft nur der Python-Code. Eine Regel wie `UNIQUE COLLATE NOCASE` in
SQLite wäre schwächer: `NOCASE` vergleicht nur die Buchstaben A bis Z ohne Rücksicht auf
Groß- und Kleinschreibung. Für „Ökonomie“ und „ökonomie“ würde sie keinen Doppelnamen
erkennen, `casefold()` dagegen schon. Die Prüfung mit `casefold()` bleibt deshalb
maßgeblich und darf nicht durch eine Prüfung in SQLite ersetzt werden. Damit zwei
gleichzeitige Speichervorgänge nicht beide denselben Namen eintragen, laufen Prüfung und
Einfügen in einer Transaktion mit `BEGIN IMMEDIATE`. Eine zusätzliche `NOCASE`-Regel wird
nicht ergänzt (Entscheidung T-2).

### Fremdschlüssel nur mit `PRAGMA foreign_keys = ON`

SQLite prüft Fremdschlüssel nur, wenn die Prüfung **für jede Verbindung** eingeschaltet
wird. Ohne diesen Befehl speichert SQLite auch eine Lernaktivität mit einer `modul_id`,
zu der es kein Modul gibt.

- *Entwurf vor #23:* Der Befehl `PRAGMA foreign_keys = ON` gehört deshalb in die geplante Funktion
  `datenbank.verbindung_oeffnen`, direkt nach dem Öffnen der Datei. Innerhalb einer offenen
  Transaktion wirkt er nicht.
- *Entwurf vor #23:* Tests, die Aktivitäten speichern, sollen ihre Verbindung ebenfalls über
  `datenbank.verbindung_oeffnen(":memory:")` öffnen. Die vorhandenen Integrationstests öffnen die
  Verbindung direkt mit `sqlite3.connect(":memory:")`; für die Modulverwaltung ist das
  ausreichend, weil die Tabelle `modul` keinen Fremdschlüssel hat.
- *Seit #23:* `datenbank.verbindung_oeffnen` ist implementiert und führt den Befehl direkt
  nach `sqlite3.connect` aus. TC-I-DB-01 prüft `PRAGMA foreign_keys` = 1, TC-I-DB-08 die
  Wirkung (Lernen mit dem nicht vorhandenen Modul 99 wird abgelehnt). Die Tests in
  `tests/test_module.py` öffnen ihre Verbindung weiterhin direkt.

### Geprüft am Entwurf

*Hinweis (08.12.2026):* Dieser Abschnitt beschreibt die Prüfungen des **Entwurfs** vom
03.12.2026 und den damaligen Stand vor #23. Aussagen wie „nicht implementiert“ oder
„entstehen mit der Umsetzung“ gelten nur für diesen Zeitpunkt. Den Stand seit #23 nennen
die Absätze „Ergänzt am 06.12.2026 (#23)“ und „Stand 08.12.2026“ am Ende des Abschnitts.

**Erste Prüfung (03.12.2026):** Claude hat die damalige Tabellendefinition mit Python und
SQLite 3.53.1 in seiner Arbeitsumgebung ausprobiert. Alle Bedingungen haben die ungültigen
Werte aus den Akzeptanzkriterien abgelehnt und die Grenzwerte angenommen.

**Zweite Prüfung nach der Änderung der Datumsprüfung (03.12.2026):** Claude hat die
Tabellendefinition oben in seiner Arbeitsumgebung mit zwei SQLite-Versionen geprüft:
SQLite 3.45.1 (mit Python 3.11) und SQLite 3.53.1 (mit Python 3.13). Für jeden Fall wurde
ein Datensatz in eine leere Datenbank im Arbeitsspeicher eingefügt. In beiden Versionen
war das Ergebnis in allen 39 Fällen wie erwartet.

| Bereich | Angenommen | Abgelehnt |
|---|---|---|
| Datum der Aktivität | `2026-11-12`; Schaltjahre `2024-02-29` und `2000-02-29` | kein Schaltjahr `2025-02-29` und `1900-02-29`; ungültige Tage `2026-02-30` und `2026-04-31`; Monat `2026-13-01`; Jahr `0000-01-01`; Formate `12.11.2026`, `2026-1-5`, `2026/11/12` und `2026-11-12 10:00`; `NULL` |
| Montag des Wochenziels | `2026-11-30`; `2024-02-26` | Dienstag `2026-12-01`; ungültiger Tag `2026-02-30`; Jahr `0000-01-03`; Format `30.11.2026`; `NULL`; zweites Ziel für denselben Montag |
| Dauer | 1 und 1440 Minuten | 0, 1441 und 2,5 |
| Kategorie und Modul | Lernen mit vorhandenem Modul | Kategorie „Schlafen“; Lernen ohne Modul; Arbeit mit Modul; Lernen mit nicht vorhandenem Modul 99 |
| Wochenziel in Minuten | 60, 180 und 10.080 | 59, 90 und 10.140 |
| Modulname | 50 Zeichen | 51 Zeichen; leerer Name |

Zusätzlich hat Claude beide Datumsbedingungen einzeln verglichen, mit weiteren Fällen wie
Tag `00` und `32`, Monat `00`, Leerzeichen vor oder nach dem Datum, `2026-11-12T10:00`,
`20261112` und einem julianischen Datum als Text. Ergebnis: Die alte Form
`date(datum) IS datum` hat in beiden Versionen nur das Jahr `0000` fälschlich angenommen,
die neue Form keinen Fall.

Ohne `PRAGMA foreign_keys = ON` wurde in beiden Versionen eine Aktivität mit dem nicht
vorhandenen Modul 99 gespeichert.

Diese Prüfungen sind **keine Tests auf meinem Windows-PC** und nicht Teil der Tests in
`tests/`. Welche SQLite-Version meine Python-3.9-Installation nutzt, ist noch nicht
festgestellt; sie lässt sich mit
`py -3.9 -c "import sqlite3; print(sqlite3.sqlite_version)"` anzeigen. Die automatisierten
Tests für die Tabellen entstehen mit der Umsetzung.

*Ergänzt am 03.12.2026:* Auf meinem Windows-PC nutzt Python 3.9.1 die SQLite-Version
3.33.0. Sie ist älter als die beiden von Claude geprüften Versionen 3.45.1 und 3.53.1. In
3.33.0 ist die Tabellendefinition noch nicht geprüft; das geschieht mit den
automatisierten Tests bei der Umsetzung.

**Dritte Prüfung auf meinem Windows-PC (03.12.2026, abends):** Ich habe die
Tabellendefinition oben mit Python 3.9.1 und SQLite 3.33.0 geprüft (Branch
`konsistenzrunde-v0-3`, Commit `f81e6da`). Das Prüfskript
[`schema_pruefung.py`](../testing/schema_pruefung.py) liest den SQL-Block unter
„Tabellendefinition (Entwurf)“ unverändert aus dieser Datei und fügt in 75 Prüffällen
Datensätze in jeweils neue Datenbanken im Arbeitsspeicher (`:memory:`) ein. Es umfasst die
39 Fälle der zweiten Prüfung und weitere Grenz- und Formatfälle.

| Prüfpunkt | Ergebnis |
|---|---|
| Tabellen | alle drei angelegt; `PRAGMA foreign_keys` = 1; kein Index (T-3) |
| Prüffälle | 75 von 75 wie erwartet: 26 erwartete Annahmen, 49 erwartete Ablehnungen, 0 Abweichungen |
| Fremdschlüssel | nicht vorhandenes Modul mit `foreign_keys = ON` abgelehnt, mit `OFF` angenommen |
| Datei `lernzeit.db` | nicht geöffnet; Git-Arbeitsverzeichnis nach der Prüfung unverändert |

Damit verhalten sich die CHECK-Bedingungen, Schlüssel und der Fremdschlüssel auch in der
SQLite-Version meines PCs wie entworfen. Einzelheiten, Befehl und Grenzen stehen in den
[Testläufen](../testing/testlaeufe.md#schemaprüfung-1--tabellendefinition-mit-sqlite-3330-auf-dem-windows-pc).

**Grenzen (Stand 03.12.2026, historisch):** Geprüft ist der Entwurf, nicht der Code. Die Tabellen `aktivitaet` und
`wochenziel` sind weiterhin **nicht implementiert**, und die implementierte Tabelle `modul`
hat die CHECK-Bedingung für die Länge noch nicht (T-1). Regeln, die nur der Python-Code
prüft (Spalte „Prüfung im Python-Code“ oben), sind damit nicht nachgewiesen. Beim Löschen
eines Wochenziels wurde nur die Anzahl der Aktivitäten verglichen; AC-04.11 ist dadurch
nicht vollständig getestet. Die automatisierten Tests für die Tabellen entstehen weiterhin
mit der Umsetzung.

*Ergänzt am 06.12.2026 (#23):* Die Tabellen sind jetzt im Code umgesetzt, auch die
CHECK-Bedingung für `modul`. Die automatisierten Tests TC-I-DB-01, 02 und 06 bis 08 stehen
in den [Testläufen (Lauf 7)](../testing/testlaeufe.md#lauf-7--datenbank-schema-und-persistenz-issue-23).
Die übrigen Regeln aus „Geprüft am Entwurf“ sind für den Code noch nicht mit
automatisierten Tests nachgewiesen; sie folgen mit den Repositories für Aktivitäten und
Wochenziele (#19, #21). *Seit #21:* Die Bedingungen der Tabelle `wochenziel` prüft
TC-I-DB-11 am implementierten Schema
([Lauf 14](../testing/testlaeufe.md#lauf-14--check-bedingungen-der-wochenziele-issue-21)).
Bekannte technische Eigenschaft (übernommen am 07.12.2026): Ein Text wie `'60'` wird
wegen der Spaltenart `INTEGER` vor der Prüfung in die Zahl 60 umgewandelt und erfüllt
dann `typeof(ziel_minuten) = 'integer'`. Die Anwendung übergibt immer eine Zahl.

*Stand 08.12.2026:* Alle drei Tabellen sind seit #23 implementiert, einschließlich der
CHECK-Bedingung für `modul`; der Index aus T-3 bewusst nicht. Am implementierten Schema
prüfen automatisierte Tests: für `modul` den Namen mit 51 Zeichen (TC-I-DB-06), für
`aktivitaet` Dauer 0 und Lernen ohne Modul (TC-I-DB-06) und die Wirkung des
Fremdschlüssels: Lernen mit dem vorhandenen Modul 1 wird gespeichert, mit dem nicht
vorhandenen Modul 99 abgelehnt (TC-I-DB-08); für `wochenziel` alle Bedingungen und den
Primärschlüssel (TC-I-DB-11). TC-I-DB-01 prüft dagegen nur, dass `PRAGMA foreign_keys`
nach dem Öffnen den Wert 1 hat, also die Prüfung eingeschaltet ist. Die übrigen
Bedingungen der Tabelle `aktivitaet` (Datumsformat, Jahr `0000`, ganze Zahl, Obergrenze
1440, Kategorie, andere Kategorie mit Modul) sind nur in der Schemaprüfung 1 am Entwurf
geprüft, nicht mit einem eigenen Test am Code. Die
Regeln der Spalte „Prüfung im Python-Code“ prüfen die Unit- und Integrationstests der
Anwendungslogik.

## Abfragen für die Wochenübersicht

Die Anwendungslogik übergibt den Montag und den Sonntag der Woche (E10). Die geplanten
Methoden von `AktivitaetRepository` und `WochenzielRepository` filtern mit
`datum BETWEEN ? AND ?` und summieren in SQLite (ADR-003). *Seit #22* sind die drei
Methoden des `AktivitaetRepository` so implementiert; `im_zeitraum_laden` sortiert bei
gleichem Datum nach `aktivitaet_id` (E21), `lernzeit_je_modul` nach `modul_id`,
also in der Reihenfolge des Anlegens (E22; Vorschlag von Claude Code, *am 08.12.2026
bestätigt*). `WochenzielRepository.laden` ist seit #21 implementiert; die Wochenübersicht
nutzt es erst mit #52 (*seit #52* umgesetzt, mit unveränderter Abfrage):

| Methode | Inhalt der Abfrage |
|---|---|
| `AktivitaetRepository.lernzeit_je_modul` | Summe von `dauer_minuten` je Modul, nur Kategorie „Lernen“, Verknüpfung mit `modul` für den Namen |
| `AktivitaetRepository.zeit_je_kategorie` | Summe von `dauer_minuten` je Kategorie; Kategorien ohne Eintrag fehlen und werden in der Anwendungslogik mit 0 ergänzt |
| `AktivitaetRepository.im_zeitraum_laden` | Alle Aktivitäten der Woche mit aktuellem Modulnamen (Verknüpfung mit `modul`, bei anderen Kategorien ohne Modul), sortiert nach Datum |
| `WochenzielRepository.laden` | `ziel_minuten` der Zeile mit diesem Montag oder `None` |

Platzhalter `?` übergeben die Werte als Parameter; Werte werden nie in den SQL-Text
eingesetzt.

## Beispiel

Beispielwoche KW 46 (09.11.–15.11.2026) aus REQ-05. Zusätzlich ist zur Veranschaulichung
ein Ziel von 3 Stunden angenommen.

`modul`:

| modul_id | name |
|---|---|
| 1 | Mathematik |
| 2 | BWL |

`aktivitaet`:

| aktivitaet_id | datum | dauer_minuten | kategorie | modul_id |
|---|---|---|---|---|
| 1 | 2026-11-09 | 45 | Lernen | 1 |
| 2 | 2026-11-10 | 30 | Lernen | 1 |
| 3 | 2026-11-11 | 60 | Lernen | 2 |
| 4 | 2026-11-12 | 120 | Arbeit | `NULL` |
| 5 | 2026-11-15 | 90 | Freizeit | `NULL` |
| 6 | 2026-11-16 | 40 | Lernen | 1 |

`wochenziel`:

| montag | ziel_minuten |
|---|---|
| 2026-11-09 | 180 |

Für die Woche vom `2026-11-09` bis `2026-11-15` liefern die Abfragen: Mathematik 75 und
BWL 60 Minuten; je Kategorie Lernen 135, Arbeit 120 und Freizeit 90 Minuten
(AC-05.1, AC-05.2). Die Anwendungslogik ergänzt Sonstiges mit 0 Minuten. Die Aktivität 6
liegt am Montag der Folgewoche und zählt nicht mit (AC-05.3). Bei einem Ziel von 180
Minuten fehlen noch 45 Minuten.

## Technische Entscheidungen

Die Fragen T-1 bis T-4 habe ich als Vorschläge dieses Entwurfs gestellt. Ich habe sie am
03.12.2026 nach Prüfung mit ChatGPT entschieden.

| Nr. | Frage | Entscheidung vom 03.12.2026 | Folge |
|---|---|---|---|
| T-1 | Soll die implementierte Tabelle `modul` die CHECK-Bedingung `length(name) BETWEEN 1 AND 50` erhalten? | **Ja.** Umgesetzt wird sie später zusammen mit der Längengrenze in `modulname_pruefen` (E14). | Änderung an der Tabellendefinition von `modul` bei der Umsetzung (heute `modultabelle_anlegen` in `src/speicherung.py`, nach ADR-004 `datenbank.tabellen_anlegen`). `CREATE TABLE IF NOT EXISTS` verändert eine schon vorhandene Tabelle nicht: Eine bereits angelegte Datenbankdatei behielte die Tabelle `modul` ohne die neue Bedingung. Vorhandene Datenbankdateien werden nicht ungeprüft gelöscht; wie mit ihnen umgegangen wird, lege ich bei der Umsetzung fest. *Stand nach #23 (06.12.2026):* Umgesetzt mit `CREATE TABLE IF NOT EXISTS`, ohne Migration. Eine untersuchte Datei mit alter Tabelle `modul` behielt ihre Daten, erhielt die fehlenden Tabellen, aber nicht die CHECK-Bedingung ([Lauf 7](../testing/testlaeufe.md#lauf-7--datenbank-schema-und-persistenz-issue-23)). Bisher gibt es keine solche Datei: Die Anwendung war noch nie startbar, und `lernzeit.db` existiert nicht. **Entschieden am 06.12.2026:** Eine Migration alter Schemata und eine zusätzliche Schemaerkennung gehören nicht zum MVP. Die Einschränkung bleibt als bekannt dokumentiert; bestehende Daten werden nicht gelöscht. |
| T-2 | Soll SQLite die Eindeutigkeit der Modulnamen zusätzlich absichern (`UNIQUE COLLATE NOCASE`)? | **Nein.** Die Prüfung mit `casefold()` und die Transaktion `BEGIN IMMEDIATE` bleiben maßgeblich. | Keine Codeänderung |
| T-3 | Wird ein Index auf `aktivitaet.datum` angelegt? | **Bewusst verschoben.** Der Index wird nur ergänzt, wenn die spätere Messung von NFR-02 mit 1.000 Einträgen den Bedarf zeigt. | Gegebenenfalls eine zusätzliche Zeile in `datenbank.tabellen_anlegen`. *Entschieden am 15.12.2026 nach der Messung (#29):* Auf den Index wird vorerst verzichtet. Mit 1.000 Einträgen dauerte der Wochenwechsel in der Wochenübersicht höchstens 0,239 s, wenn alle Einträge in der angezeigten Woche liegen, und höchstens 0,029 s bei Verteilung über 52 Wochen (Grenze 2 s; [Testläufe](../testing/testlaeufe.md#messung-der-qualitätsanforderungen-issue-29)). Keine Codeänderung. |
| T-4 | Wie werden Verletzungen von Datenbankbedingungen behandelt? | **Gezielt übersetzen.** Erwartete, fachlich erklärbare Verletzungen, z. B. ein nicht vorhandenes Modul, übersetzt das zuständige Repository in einen `ValueError` mit verständlicher Meldung. Unerwartete Datenbankfehler werden weder als Eingabefehler behandelt noch verschluckt. | Betrifft die Umsetzung von `AktivitaetRepository.speichern`; die Signaturen bleiben gleich |

**Umsetzung von T-4 (bestätigt am 07.12.2026, #19):** `AktivitaetRepository.speichern`
prüft in derselben Transaktion `BEGIN IMMEDIATE` vor dem `INSERT`, ob das Modul
existiert, und löst sonst `ValueError` („Dieses Modul wurde nicht gefunden.“) aus. Der
englische SQLite-Fehlertext wird also nicht ausgewertet. Der Fremdschlüssel bleibt als
Absicherung; ein trotzdem auftretender `sqlite3.IntegrityError` wird nicht abgefangen.
Die Entscheidung T-4 (verständlicher `ValueError`, unerwartete Fehler nicht verschlucken)
gilt unverändert.

## Änderungen

- **24.11.2026:** Erste Fassung in `docs/architecture/datenmodell.md` mit einem einzigen
  Wochenziel (Spalten „Ziel-ID“ und „Ziel in Minuten“).
- **03.12.2026:** Datei nach `docs/design/` verschoben (Paket 3).
- **03.12.2026 (Paket 6):** Vollständig überarbeitet nach E9 bis E17: Wochenziel je
  Kalenderwoche mit dem Montagsdatum als Schlüssel statt eines einzigen Ziels mit
  „Ziel-ID“; Spaltennamen, SQLite-Typen, Bedingungen, Aufteilung der Prüfungen zwischen
  Python und SQLite, `PRAGMA foreign_keys` und ER-Diagramm ergänzt.
- **03.12.2026 (Paket 6, Korrektur):** Entscheidungen T-1 bis T-4 eingetragen; Datumsprüfung
  in SQLite auf `date(..., '+0 days')` mit Ausschluss des Jahres 0000 umgestellt und mit
  zwei SQLite-Versionen geprüft; L-1 in der Regeltabelle ergänzt.
- **03.12.2026 (abends):** Ergebnis der Schemaprüfung mit SQLite 3.33.0 auf meinem
  Windows-PC ergänzt. Die SQL-Definitionen sind unverändert.
- **05.12.2026 (Issue #16):** Funktions- und Methodennamen an das
  [Klassendiagramm](klassendiagramm.md) nach ADR-004 angepasst, z. B. `aktivitaet_speichern`
  → `AktivitaetRepository.speichern` und `wochenziel_pruefen` → `wochenziele.stunden_pruefen`.
  Wo es heute Code gibt, steht zusätzlich der heutige Name. Tabellen, Spalten, Schlüssel,
  SQL-Definitionen und fachliche Regeln sind unverändert.
- **06.12.2026 (Issue #8):** Umsetzungsstand der Tabelle `modul` und der Längenprüfung im
  Python-Code nachgetragen (seit #49 und #8). Vermerkt, dass die CHECK-Bedingung abweichend
  von T-1 noch fehlt (TC-I-DB-06 gehört laut Testkonzept zu #23). Entwurf und
  SQL-Definitionen sind unverändert.
- **06.12.2026 (Issue #23):** Umsetzungsstand nachgetragen: alle drei Tabellen mit
  Bedingungen und `verbindung_oeffnen` mit Fremdschlüsselprüfung implementiert; Verweise
  auf die Tests TC-I-DB-01, 02 und 06 bis 08; Ergebnis der Untersuchung einer Datei mit
  altem Schema und offene Entscheidung dazu bei T-1. Der frühere Stand bleibt erhalten.
  Entwurf und SQL-Definitionen sind unverändert.
- **06.12.2026 (Issue #23, Entscheidung):** Bei T-1 eingetragen: keine Migration und
  keine Schemaerkennung im MVP; die Einschränkung bleibt dokumentiert, bestehende Daten
  werden nicht gelöscht.
- **06.12.2026 (Issue #50):** In der Tabelle der Regeln die Prüfungen von Dauer und Datum
  im Python-Code als implementiert eingetragen (`aktivitaeten.dauer_pruefen`,
  `aktivitaeten.datum_pruefen`). Entwurf und SQL-Definitionen sind unverändert.
- **07.12.2026 (Issue #19):** Kategorien, Modulregel E4, L-1 und T-4 im Python-Code als
  implementiert eingetragen; T-4 ist als Vorabprüfung in derselben Transaktion umgesetzt
  statt durch Übersetzen der Fremdschlüssel-Verletzung. Tabelle `aktivitaet`: Speichern
  implementiert. Entwurf und SQL-Definitionen sind unverändert. Am selben Tag die
  bestätigte Umsetzung von T-4 unter den technischen Entscheidungen eingetragen.
- **07.12.2026 (Issue #24):** Umsetzungsstand der Tabelle `aktivitaet` nachgetragen:
  Löschen implementiert. Entwurf und SQL-Definitionen sind unverändert.
- **07.12.2026 (Issue #21):** Umsetzungsstand der Tabelle `wochenziel` und der vier Regeln
  zum Wochenziel nachgetragen: `stunden_pruefen`, Montagsprüfung im `WochenzielService`,
  `WochenzielRepository` mit `INSERT OR REPLACE`. Entwurf und SQL-Definitionen sind
  unverändert. Am selben Tag die Bestätigung von `INSERT OR REPLACE` und TC-I-DB-11
  eingetragen, danach die automatische Typumwandlung als bekannte Eigenschaft.
- **08.12.2026 (Issue #22):** Umsetzungsstand der Abfragen für die Wochenübersicht und der
  Tabelle `aktivitaet` nachgetragen. Entwurf und SQL-Definitionen sind unverändert.
  Danach den überholten Vermerk „Bestätigung steht aus“ zur Reihenfolge nach `modul_id`
  entfernt, im Stand der Tabelle `wochenziel` vermerkt, dass die Wochenübersicht das Ziel
  erst mit #52 lädt (bisheriger Hinweis „folgt mit #22“ bleibt als Verlauf), und den Kopf
  um #22 ergänzt. Danach historischen Entwurfsstand und aktuellen Umsetzungsstand
  eindeutig getrennt: in der Tabelle „Wo welche Regel geprüft wird“ jede Prüfung im
  Python-Code als implementiert mit Issue gekennzeichnet (frühere Planung als „bis #…
  geplant“) und „entworfen“ in der rechten Spalte als „implementiert seit #23; bis #23
  entworfen“; den überholten Satz „Die Angaben ‚geplant‘ … gelten weiter“ als historisch
  gekennzeichnet und TC-I-DB-11 ergänzt; „Tabellendefinition (Entwurf)“, die ersten
  beiden Punkte zum Fremdschlüssel, „Geprüft am Entwurf“ und „Grenzen“ als Stand vom
  03.12.2026 bzw. vor #23 gekennzeichnet; am Ende von „Geprüft am Entwurf“ den Stand vom
  08.12.2026 mit den tatsächlich vorhandenen Schematests ergänzt; Spaltenkopf der Tabelle
  „Stand der Umsetzung“ präzisiert. Historische Aussagen, SQL-Definitionen und
  Entscheidungen sind unverändert.
- **09.12.2026 (Issue #52):** Stand der Umsetzung ergänzt: Die Wochenübersicht lädt das
  Wochenziel seit #52 mit `WochenzielRepository.laden`. Tabellen, SQL-Definitionen und
  Entscheidungen sind unverändert.
- **16.12.2026 (Issue #30, Nachtrag zu #29):** Ergebnis der Entscheidung T-3 nach der
  Messung von NFR-02 nachgetragen (kein Index, Entscheidung vom 15.12.2026): im Stand der
  Umsetzung, beim SQL des Index und in der Tabelle der technischen Entscheidungen; Kopf
  ergänzt. Bisherige Aussagen bleiben als Verlauf stehen. Tabellen und SQL-Definitionen
  sind unverändert.
