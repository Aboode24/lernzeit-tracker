# Schnittstellenentwurf

**Stand:** 03.12.2026 (Paket 3, Issues #15 und #16). Entwurf vor der Umsetzung von REQ-02
bis REQ-07. Die Entwurfsentscheidungen S-1 bis S-7 sind am 03.12.2026 bestätigt (siehe
Abschnitt „Entwurfsentscheidungen“). *Geändert am 03.12.2026 (Paket 6):* Rückgabetyp von
`aktivitaet_eintragen` und Anzeige nach dem Speichern (L-1, L-2, siehe letzter Abschnitt).

Dieses Dokument legt die öffentlichen Funktionen der vier Python-Module fest. Es folgt der
Schichtenarchitektur aus [ADR-002](../architecture/adr-002-schichtenarchitektur.md) und der
Datenspeicherung aus [ADR-003](../architecture/adr-003-datenspeicherung.md). Das
Moduldiagramm (seit 05.12.2026 ersetzt durch das [Klassendiagramm](klassendiagramm.md) nach
ADR-004; dieser Entwurf wird in #16 angepasst) und das Komponentendiagramm in der
[Architekturübersicht](../architecture/uebersicht.md) zeigen dieselben Signaturen.

**Status-Spalte:**

- **implementiert:** Die Funktion steht mit genau dieser Signatur in `src/` (Commit
  `d4bc219`).
- **teilweise implementiert:** Die Funktion steht in `src/`, erfüllt aber noch nicht alle
  zugeordneten Regeln.
- **geplant:** Die Funktion ist entworfen, aber noch nicht umgesetzt.

## Grundsätze

1. **Aufrufrichtung (ADR-002):** `oberflaeche.py` ruft nur `anwendungslogik.py` auf,
   `anwendungslogik.py` ruft `speicherung.py` auf. `main.py` ist das Startmodul: Es öffnet
   die Datenbank über `speicherung.py` und startet danach `oberflaeche.py`.
2. **Keine Klassen:** Jedes Modul besteht aus Funktionen. Zusammengesetzte Ergebnisse sind
   Tupel, Listen oder Wörterbücher (`dict`).
3. **Typangaben nach Python 3.9:** `Optional[int]` statt `int | None`, `List[...]`,
   `Tuple[...]` und `Dict[...]` aus dem Modul `typing`. `date` steht für
   `datetime.date`, `Connection` für `sqlite3.Connection`.
4. **Fehlerbehandlung:**
   - Ungültige Eingaben lösen `ValueError` mit einer verständlichen deutschen Meldung aus.
     So arbeiten auch die vorhandenen Funktionen.
   - Die Oberfläche fängt `ValueError` ab und zeigt die Meldung an.
   - Fehler der Datenbank (`sqlite3.Error`) können in allen Funktionen auftreten, die
     `speicherung.py` nutzen. Sie werden nicht einzeln aufgeführt.
5. **Zuständigkeiten bei der Wochenübersicht (ADR-002, ADR-003):** Die Speicherung liefert
   die Summen einer Woche als Datenbankabfrage. Die Anwendungslogik bestimmt die Woche,
   ruft die Abfragen auf und berechnet den Zielvergleich.
6. **Wochenziele (E9–E11, E15–E17):**
   - Ein Wochenziel ist optional und gehört zu genau einer Kalenderwoche. Der Schlüssel
     ist das Datum ihres Montags (`montag: date`).
   - Eingegeben wird in ganzen Stunden, gespeichert in Minuten. Die Anwendungslogik
     rechnet um.
   - Für vergangene, aktuelle und künftige Wochen gelten dieselben Funktionen; es gibt
     keine zusätzlichen zeitlichen Prüfungen.
   - Gelöscht wird erst nach der Sicherheitsabfrage in der Oberfläche.
7. **Bewusst ohne Funktion:** Aktivitäten bearbeiten (E6) und Module löschen (E7).

## `main.py` – Startmodul (`src/main.py`)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln | Status |
|---|---|---|---|---|---|---|
| `main` | – | `None` | Bestimmt den Pfad der Datenbankdatei `DATENBANKDATEI` im Projektstammverzeichnis aus dem Speicherort von `src/main.py` (S-5), öffnet sie mit `speicherung.verbindung_oeffnen`, legt fehlende Tabellen mit `speicherung.tabellen_anlegen` an, startet `oberflaeche.starten` und schließt danach die Verbindung. | `sqlite3.Error` | REQ-06 (AC-06.2) | geplant |

| Konstante | Typ | Wert | Status |
|---|---|---|---|
| `DATENBANKDATEI` | `str` | `"lernzeit.db"` – Dateiname; die Datei liegt im Projektstammverzeichnis (S-5) | geplant |

## `oberflaeche.py` – Benutzeroberfläche (Tkinter)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln | Status |
|---|---|---|---|---|---|---|
| `starten` | `verbindung: Connection` | `None` | Baut das Hauptfenster auf, zeigt beim Start die aktuelle Woche und startet die Tkinter-Ereignisschleife. | – (fängt `ValueError` ab und zeigt die Meldung an) | REQ-01 bis REQ-07; E11 | geplant |

Interne Funktionen (mit Unterstrich, im Moduldiagramm mit `-`). Sie reagieren auf Klicks und
rufen ausschließlich Funktionen der Anwendungslogik auf:

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ruft auf | REQ / Regeln | Status |
|---|---|---|---|---|---|---|
| `_modul_anlegen_klicken` | – | `None` | Liest den eingegebenen Modulnamen und legt das Modul an. | `modul_anlegen`, `module_laden` | REQ-01 | geplant |
| `_modul_umbenennen_klicken` | – | `None` | Benennt das ausgewählte Modul um. | `modul_umbenennen`, `module_laden` | REQ-01 | geplant |
| `_aktivitaet_speichern_klicken` | – | `None` | Liest Datum, Dauer, Kategorie und Modul und speichert die Aktivität. Danach zeigt sie die Kalenderwoche des gespeicherten Eintrags an: Montag mit `wochenbeginn_bestimmen` bestimmen, `_angezeigter_montag` setzen, Übersicht neu anzeigen (L-2, AC-05.5). Bei einem Fehler bleibt die angezeigte Woche unverändert. | `aktivitaet_eintragen`, `wochenbeginn_bestimmen` | REQ-02, REQ-03 | geplant |
| `_aktivitaet_loeschen_klicken` | – | `None` | Zeigt die Sicherheitsabfrage; nur nach Bestätigung wird die ausgewählte Aktivität gelöscht (AC-07.1, AC-07.2). | `aktivitaet_loeschen` | REQ-07 | geplant |
| `_wochenziel_speichern_klicken` | – | `None` | Legt das Wochenziel der angezeigten Woche fest oder ändert es. | `wochenziel_festlegen` | REQ-04; E9, E11, E16 | geplant |
| `_wochenziel_loeschen_klicken` | – | `None` | Zeigt die Sicherheitsabfrage; nur nach Bestätigung wird das Wochenziel der angezeigten Woche gelöscht (AC-04.11, AC-04.21). | `wochenziel_loeschen` | REQ-04; E17 | geplant |
| `_woche_wechseln_klicken` | `anzahl_wochen: int` | `None` | Wechselt zur vorherigen (−1) oder nächsten (+1) Woche. | `woche_wechseln` | REQ-05; E11 | geplant |
| `_wochenuebersicht_anzeigen` | – | `None` | Zeigt KW, Datumsbereich, Summen, Einträge und Zielvergleich der angezeigten Woche. | `wochenuebersicht_berechnen`, `stunden_text_erzeugen` | REQ-04, REQ-05 | geplant |
| `_sicherheitsabfrage_zeigen` | `frage: str` | `bool` | Zeigt ein Ja/Nein-Fenster; `True` nur bei Bestätigung. | – | REQ-07; E17 | geplant |
| `_meldung_zeigen` | `text: str` | `None` | Zeigt eine Fehler- oder Hinweismeldung an. | – | AC-01.2, AC-02.2 u. a. | geplant |

| Modulvariable (intern) | Typ | Inhalt | Status |
|---|---|---|---|
| `_verbindung` | `Optional[Connection]` | Datenbankverbindung, die `starten` erhält; wird an die Anwendungslogik weitergereicht. | geplant |
| `_angezeigter_montag` | `Optional[date]` | Montag der gerade angezeigten Woche. | geplant |

## `anwendungslogik.py` – Anwendungslogik

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln | Status |
|---|---|---|---|---|---|---|
| `modulname_pruefen` | `name: str` | `str` | Entfernt Leerzeichen am Anfang und Ende und prüft den Namen. Gibt den bereinigten Namen zurück. | `ValueError` bei leerem Namen; geplant auch bei mehr als 50 Zeichen | REQ-01; E14 | teilweise implementiert (Längengrenze fehlt) |
| `modul_anlegen` | `verbindung: Connection`, `name: str` | `None` | Prüft den Namen und speichert das Modul. | `ValueError` (leer, doppelt, geplant: zu lang) | REQ-01; E14 | teilweise implementiert (Längengrenze fehlt) |
| `modul_umbenennen` | `verbindung: Connection`, `modul_id: int`, `neuer_name: str` | `None` | Prüft den neuen Namen und ändert den Namen des Moduls. | `ValueError` (leer, doppelt, Modul nicht gefunden, geplant: zu lang) | REQ-01; E14 | teilweise implementiert (Längengrenze fehlt) |
| `module_laden` | `verbindung: Connection` | `List[Tuple[int, str]]` | Liefert alle Module als `(modul_id, name)` in der Reihenfolge des Anlegens. | – | REQ-01, REQ-03 | implementiert |
| `dauer_pruefen` | `eingabe: str` | `int` | Wandelt die Eingabe in ganze Minuten um und prüft den Bereich 1 bis 1440. | `ValueError` bei leerer Eingabe, Text, Dezimalzahl, Wert unter 1 oder über 1440 | REQ-02; E12 | geplant |
| `datum_pruefen` | `eingabe: str`, `heute: date` | `date` | Wandelt die Eingabe im Format `TT.MM.JJJJ` in ein Datum um und lehnt Tage nach `heute` ab. | `ValueError` bei ungültigem Datum oder künftigem Tag | REQ-02; E13 | geplant |
| `aktivitaet_eintragen` | `verbindung: Connection`, `datum_eingabe: str`, `dauer_eingabe: str`, `kategorie: str`, `modul_id: Optional[int]`, `heute: date` | `date` | Prüft Datum, Dauer und Kategorie. Bei „Lernen“ ist ein Modul Pflicht, bei anderen Kategorien ist kein Modul erlaubt. Fehlt bei „Lernen“ die Modul-ID, unterscheidet die Funktion mit `module_laden` aus der Speicherung zwischen fehlender Auswahl und leerer Modulliste (L-1). Speichert die Aktivität und gibt danach das geprüfte Datum zurück (L-2). | `ValueError` (Datum, Dauer, Kategorie, fehlendes oder unzulässiges Modul, kein Modul vorhanden) | REQ-02, REQ-03; E3, E4, E12, E13 | geplant |
| `aktivitaet_loeschen` | `verbindung: Connection`, `aktivitaet_id: int` | `None` | Löscht eine Aktivität. Die Oberfläche ruft die Funktion erst nach der Bestätigung auf. | `ValueError`, wenn die Aktivität nicht existiert | REQ-07; E6 | geplant |
| `wochenbeginn_bestimmen` | `datum: date` | `date` | Liefert den Montag der Kalenderwoche nach ISO 8601, zu der `datum` gehört. | – | REQ-04, REQ-05; E10 | geplant |
| `woche_wechseln` | `montag: date`, `anzahl_wochen: int` | `date` | Liefert den Montag der Woche, die `anzahl_wochen` vor (negativ) oder nach (positiv) der gegebenen Woche liegt. | – | REQ-05; E11 | geplant |
| `wochenziel_pruefen` | `eingabe: str` | `int` | Entfernt Leerzeichen am Anfang und Ende und prüft auf eine ganze Zahl von 1 bis 168. Gibt die Stunden zurück. | `ValueError` bei leerer Eingabe, Text, Dezimalzahl, Wert unter 1 oder über 168 | REQ-04; E15 | geplant |
| `wochenziel_festlegen` | `verbindung: Connection`, `montag: date`, `eingabe: str` | `None` | Prüft die Eingabe, rechnet Stunden in Minuten um und legt das Ziel der Woche an oder ändert es. Andere Wochen bleiben unverändert. | `ValueError` bei ungültiger Eingabe oder wenn `montag` kein Montag ist | REQ-04; E9, E11, E15, E16 | geplant |
| `wochenziel_loeschen` | `verbindung: Connection`, `montag: date` | `None` | Löscht das Ziel der Woche. Die Oberfläche ruft die Funktion erst nach der Bestätigung auf. | `ValueError`, wenn `montag` kein Montag ist | REQ-04; E9, E17 | geplant |
| `fehlende_minuten_berechnen` | `lernzeit_minuten: int`, `ziel_minuten: int` | `int` | Liefert die noch fehlenden Minuten bis zum Ziel, mindestens 0 (AC-04.4). | – | REQ-04 | geplant |
| `wochenuebersicht_berechnen` | `verbindung: Connection`, `montag: date` | `Dict[str, Any]` | Bestimmt Sonntag und KW, ruft die Summen, die Einträge und das Ziel der Woche aus der Speicherung ab, ergänzt fehlende Kategorien mit 0 und berechnet den Zielvergleich. Inhalt siehe unten. | `ValueError`, wenn `montag` kein Montag ist | REQ-04, REQ-05, REQ-07; E10, E11 | geplant |
| `stunden_text_erzeugen` | `minuten: int` | `str` | Formatiert Minuten als Stunden und Minuten, z. B. 75 → `"1:15"` (AC-04.3). | – | REQ-04 | geplant |

| Konstante | Typ | Wert | Status |
|---|---|---|---|
| `KATEGORIEN` | `Tuple[str, str, str, str]` | `("Lernen", "Arbeit", "Freizeit", "Sonstiges")` – die vier festen Kategorien (E3, AC-02.6). Im Moduldiagramm erscheinen sie zusätzlich als fachliche «enumeration» `Kategorie`. | geplant |

**Rückgabe von `wochenuebersicht_berechnen`** (Wörterbuch mit festen Schlüsseln):

| Schlüssel | Typ | Inhalt | Bezug |
|---|---|---|---|
| `"montag"`, `"sonntag"` | `date` | Datumsbereich der Woche | E10, E11 |
| `"kw_jahr"`, `"kw_nummer"` | `int` | Kalenderwoche nach ISO 8601, z. B. 2026 und 53 | E10, AC-05.6 |
| `"lernzeit_je_modul"` | `List[Tuple[str, int]]` | Modulname und Minuten, nur Module mit Einträgen in dieser Woche | AC-05.1, AC-01.4 |
| `"zeit_je_kategorie"` | `Dict[str, int]` | Minuten für alle vier Kategorien, auch 0 | AC-05.2, AC-05.4 |
| `"lernzeit_gesamt"` | `int` | Minuten der Kategorie Lernen | REQ-04, AC-04.5 |
| `"ziel_minuten"` | `Optional[int]` | Wochenziel in Minuten oder `None`, wenn kein Ziel festgelegt ist | E9, AC-04.6 |
| `"fehlende_minuten"` | `Optional[int]` | Noch fehlende Minuten oder `None` ohne Ziel | AC-04.3, AC-04.4 |
| `"ziel_erreicht"` | `Optional[bool]` | `True`, wenn das Ziel erreicht ist; `None` ohne Ziel | AC-04.4 |
| `"aktivitaeten"` | `List[Tuple[int, date, int, str, Optional[str]]]` | Einträge der Woche als `(aktivitaet_id, datum, dauer_minuten, kategorie, modulname)` | AC-02.1, AC-07.1 |

## `speicherung.py` – Datenspeicherung (SQLite)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln | Status |
|---|---|---|---|---|---|---|
| `verbindung_oeffnen` | `dateipfad: str` | `Connection` | Öffnet die SQLite-Datei; existiert sie nicht, wird sie angelegt. | `sqlite3.Error` | REQ-06 | geplant |
| `tabellen_anlegen` | `verbindung: Connection` | `None` | Legt alle fehlenden Tabellen an (Module, Aktivitäten, Wochenziele); nutzt dafür auch `modultabelle_anlegen`. | `sqlite3.Error` | REQ-06; AC-06.2 | geplant |
| `modultabelle_anlegen` | `verbindung: Connection` | `None` | Legt die Tabelle `modul` an, falls sie fehlt. | `sqlite3.Error` | REQ-01, REQ-06 | implementiert |
| `_modulname_verfuegbar_pruefen` (intern) | `verbindung: Connection`, `name: str`, `eigene_modul_id: Optional[int] = None` | `None` | Prüft unabhängig von Groß- und Kleinschreibung, ob der Name schon vergeben ist. | `ValueError("Dieses Modul gibt es bereits.")` | REQ-01; E14 | implementiert |
| `modul_speichern` | `verbindung: Connection`, `name: str` | `None` | Speichert ein neues Modul, wenn der Name frei ist. | `ValueError` (doppelt) | REQ-01 | implementiert |
| `modulname_aendern` | `verbindung: Connection`, `modul_id: int`, `neuer_name: str` | `None` | Ändert den Namen eines Moduls, wenn der Name frei ist. | `ValueError` (doppelt, Modul nicht gefunden) | REQ-01 | implementiert |
| `module_laden` | `verbindung: Connection` | `List[Tuple[int, str]]` | Liefert alle Module als `(modul_id, name)`, sortiert nach `modul_id`. | – | REQ-01, REQ-03 | implementiert |
| `aktivitaet_speichern` | `verbindung: Connection`, `datum: date`, `dauer_minuten: int`, `kategorie: str`, `modul_id: Optional[int]` | `None` | Speichert eine geprüfte Aktivität. | `ValueError`, wenn das Modul nicht existiert | REQ-02, REQ-03, REQ-06 | geplant |
| `aktivitaet_loeschen` | `verbindung: Connection`, `aktivitaet_id: int` | `None` | Löscht eine Aktivität. | `ValueError`, wenn die Aktivität nicht existiert | REQ-07 | geplant |
| `aktivitaeten_laden` | `verbindung: Connection`, `von: date`, `bis: date` | `List[Tuple[int, date, int, str, Optional[str]]]` | Liefert die Aktivitäten im Zeitraum mit aktuellem Modulnamen, sortiert nach Datum. | – | REQ-02, REQ-07; AC-01.4 | geplant |
| `lernzeit_je_modul_laden` | `verbindung: Connection`, `von: date`, `bis: date` | `List[Tuple[str, int]]` | Summiert die Minuten der Kategorie Lernen je Modul im Zeitraum (Datenbankabfrage). | – | REQ-05; AC-05.1, AC-01.4 | geplant |
| `zeit_je_kategorie_laden` | `verbindung: Connection`, `von: date`, `bis: date` | `Dict[str, int]` | Summiert die Minuten je Kategorie im Zeitraum; nur Kategorien mit Einträgen (Datenbankabfrage). | – | REQ-04, REQ-05; AC-05.2 | geplant |
| `wochenziel_speichern` | `verbindung: Connection`, `montag: date`, `ziel_minuten: int` | `None` | Legt das Ziel der Woche an oder ersetzt es. Das Montagsdatum ist der Schlüssel; je Woche gibt es höchstens ein Ziel. | – | REQ-04, REQ-06; E9, E16 | geplant |
| `wochenziel_laden` | `verbindung: Connection`, `montag: date` | `Optional[int]` | Liefert das Ziel der Woche in Minuten oder `None`. | – | REQ-04, REQ-06 | geplant |
| `wochenziel_loeschen` | `verbindung: Connection`, `montag: date` | `None` | Löscht das Ziel der Woche. Ist kein Ziel gespeichert, ändert sich nichts. | – | REQ-04; E9 | geplant |

Die Tabellendefinitionen, das Speicherformat des Datums und die Absicherung der
Eindeutigkeit je Woche legt das [Datenmodell](datenmodell.md) fest (Paket 6).
Erwartete, fachlich erklärbare Verletzungen von Datenbankbedingungen, z. B. ein nicht
vorhandenes Modul in `aktivitaet_speichern`, übersetzt `speicherung.py` gezielt in einen
`ValueError` mit verständlicher Meldung. Unerwartete Datenbankfehler werden nicht als
Eingabefehler behandelt (Entscheidung T-4 im Datenmodell).
Wie die Funktionen bei UC-01 und UC-02 zusammenwirken, zeigen die Sequenzdiagramme
[Ablauf UC-01](ablauf-uc-01.md) und [Ablauf UC-02](ablauf-uc-02.md).

## Schnittstellen im Komponentendiagramm

Das UML-Komponentendiagramm in der [Architekturübersicht](../architecture/uebersicht.md)
fasst die Funktionen, die eine Schicht der nächsthöheren anbietet, zu benannten
Schnittstellen zusammen:

| Schnittstelle | Angeboten von | Benötigt von | Funktionen |
|---|---|---|---|
| Modulverwaltung | Anwendungslogik | Benutzeroberfläche | `modul_anlegen`, `modul_umbenennen`, `module_laden` |
| Aktivitaetserfassung | Anwendungslogik | Benutzeroberfläche | `KATEGORIEN`, `aktivitaet_eintragen`, `aktivitaet_loeschen` |
| Wochenziele | Anwendungslogik | Benutzeroberfläche | `wochenziel_festlegen`, `wochenziel_loeschen` |
| Wochenuebersicht | Anwendungslogik | Benutzeroberfläche | `wochenbeginn_bestimmen`, `woche_wechseln`, `wochenuebersicht_berechnen`, `stunden_text_erzeugen` |
| Moduldaten | Datenspeicherung | Anwendungslogik | `modul_speichern`, `modulname_aendern`, `module_laden` |
| Aktivitaetsdaten | Datenspeicherung | Anwendungslogik | `aktivitaet_speichern`, `aktivitaet_loeschen`, `aktivitaeten_laden` |
| Wochenzieldaten | Datenspeicherung | Anwendungslogik | `wochenziel_speichern`, `wochenziel_laden`, `wochenziel_loeschen` |
| Wochenauswertung | Datenspeicherung | Anwendungslogik | `lernzeit_je_modul_laden`, `zeit_je_kategorie_laden` |

`verbindung_oeffnen` und `tabellen_anlegen` gehören zu keiner dieser Schnittstellen. Sie
ruft das Startmodul `main.py` direkt auf (Entscheidung S-7). `main.py` ist keine
Komponente des Komponentendiagramms.

Nicht Teil einer Schnittstelle zwischen den Komponenten sind die Prüf- und
Rechenfunktionen `modulname_pruefen`, `dauer_pruefen`, `datum_pruefen`,
`wochenziel_pruefen` und `fehlende_minuten_berechnen`. Die Anwendungslogik nutzt sie
selbst; sie sind öffentlich, damit sie als Unit-Tests ohne Datenbank geprüft werden
können. Dasselbe gilt für `modultabelle_anlegen`, das `tabellen_anlegen` und die
vorhandenen Tests verwenden.

## Zuordnung der Anforderungen

| REQ | Anwendungslogik | Speicherung | Oberfläche |
|---|---|---|---|
| REQ-01 Modul anlegen und umbenennen | `modulname_pruefen`, `modul_anlegen`, `modul_umbenennen`, `module_laden` | `modul_speichern`, `modulname_aendern`, `module_laden`, `_modulname_verfuegbar_pruefen` | `_modul_anlegen_klicken`, `_modul_umbenennen_klicken` |
| REQ-02 Aktivität eintragen | `aktivitaet_eintragen`, `dauer_pruefen`, `datum_pruefen`, `KATEGORIEN`, `wochenbeginn_bestimmen` | `aktivitaet_speichern`, `aktivitaeten_laden` | `_aktivitaet_speichern_klicken` |
| REQ-03 Lernaktivität einem Modul zuordnen | `aktivitaet_eintragen` (Modulpflicht), `module_laden` | `aktivitaet_speichern` | `_aktivitaet_speichern_klicken` |
| REQ-04 Wochenlernziel festlegen und vergleichen | `wochenziel_pruefen`, `wochenziel_festlegen`, `wochenziel_loeschen`, `fehlende_minuten_berechnen`, `wochenuebersicht_berechnen`, `stunden_text_erzeugen` | `wochenziel_speichern`, `wochenziel_laden`, `wochenziel_loeschen`, `zeit_je_kategorie_laden` | `_wochenziel_speichern_klicken`, `_wochenziel_loeschen_klicken`, `_sicherheitsabfrage_zeigen` |
| REQ-05 Wochenübersicht anzeigen | `wochenuebersicht_berechnen`, `wochenbeginn_bestimmen`, `woche_wechseln` | `lernzeit_je_modul_laden`, `zeit_je_kategorie_laden` | `starten`, `_woche_wechseln_klicken`, `_wochenuebersicht_anzeigen` |
| REQ-06 Daten dauerhaft speichern | – | `verbindung_oeffnen`, `tabellen_anlegen`, alle Speicherfunktionen | `main.main` |
| REQ-07 Eintrag löschen | `aktivitaet_loeschen` | `aktivitaet_loeschen` | `_aktivitaet_loeschen_klicken`, `_sicherheitsabfrage_zeigen` |

Jede Anforderung ist mindestens einer Funktion der Anwendungslogik oder der Speicherung
zugeordnet. REQ-06 hat keine eigene Funktion in der Anwendungslogik: Die dauerhafte
Speicherung entsteht durch die Speicherfunktionen und den Start in `main.py`.

## Entwurfsentscheidungen (bestätigt am 03.12.2026)

Die folgenden Entscheidungen gingen aus Vorschlägen dieses Entwurfs hervor. Ich habe sie am
03.12.2026 bestätigt. Die IDs bleiben unverändert.

| Nr. | Entscheidung | Begründung |
|---|---|---|
| S-1 | Die Datenbankverbindung `verbindung: Connection` wird als Parameter durch Oberfläche und Anwendungslogik bis zur Speicherung weitergereicht. | So arbeiten die bereits implementierten Funktionen `modul_anlegen`, `modul_umbenennen` und `module_laden`. Die Oberfläche benutzt die Verbindung nicht selbst, sie reicht sie nur weiter. |
| S-2 | Das Datum wird als Text im Format `TT.MM.JJJJ` eingegeben und in der Anwendungslogik geprüft (`datum_pruefen`). | Tkinter hat kein eingebautes Datumsfeld; die Prüfung in der Logik ist ohne Fenster testbar. |
| S-3 | Funktionen, deren Ergebnis vom aktuellen Datum abhängt, erhalten `heute: date` als Parameter (`datum_pruefen`, `aktivitaet_eintragen`). | Tests können ein festes Datum übergeben, z. B. den 13.11.2026 aus AC-02.5. |
| S-4 | Die Wochenübersicht ist ein Wörterbuch (`dict`) mit den oben dokumentierten festen Schlüsseln. | Keine zusätzliche Klasse; die Schlüssel sind festgelegt. |
| S-5 | Die Datenbankdatei heißt `lernzeit.db` und liegt im Projektstammverzeichnis, also in dem Ordner, der `src/` und `tests/` enthält. Der Pfad hängt nicht vom aktuellen Arbeitsverzeichnis ab: `src/main.py` bestimmt ihn aus seinem eigenen Speicherort, z. B. mit `pathlib.Path(__file__).resolve().parent.parent / DATENBANKDATEI`. Programmcode dafür wird erst bei der Umsetzung geschrieben. | Der Speicherort ist eindeutig, auch wenn das Programm aus einem anderen Ordner gestartet wird. `*.db` ist bereits in `.gitignore` ausgeschlossen. |
| S-6 | Die Oberfläche hält den notwendigen Zustand (Verbindung und angezeigte Woche) in zwei Modulvariablen. | Tkinter-Ereignisfunktionen erhalten keine eigenen Parameter; ohne Klassen ist das der einfachste Weg. |
| S-7 | `main.py` ruft die Speicherfunktionen `verbindung_oeffnen` und `tabellen_anlegen` direkt zur Initialisierung auf. Die Benutzeroberfläche greift weiterhin nicht direkt auf die Speicherung zu. | `main.py` gehört zu keiner der drei Schichten; die Aufrufrichtung zwischen Oberfläche, Logik und Speicherung bleibt erhalten (ADR-002). |

## Entwurfsänderungen nach Paket 6 (entschieden am 03.12.2026)

Beim Erstellen der Sequenzdiagramme ([Ablauf UC-01](ablauf-uc-01.md)) sind zwei Lücken
aufgefallen. Ich habe sie am 03.12.2026 nach Prüfung mit ChatGPT entschieden. Die Zahl der
Funktionen bleibt gleich; die übrigen Signaturen bleiben unverändert.

| Nr. | Entscheidung | Begründung | Geänderte Stellen |
|---|---|---|---|
| L-1 | Fehlt bei „Lernen“ die Modul-ID, ruft `aktivitaet_eintragen` die vorhandene Funktion `module_laden` der Speicherung auf. So unterscheidet sie zwischen fehlender Auswahl (AC-03.2) und leerer Modulliste (AC-03.3). | Die Funktion gehört schon zur Schnittstelle „Moduldaten“; es ist keine zusätzliche öffentliche Funktion nötig. Die Regel bleibt in der Anwendungslogik (ADR-002). | Beschreibung von `aktivitaet_eintragen` |
| L-2 | `aktivitaet_eintragen` gibt nach erfolgreicher Speicherung das geprüfte Datum zurück (`date` statt bisher `None`). Die Oberfläche bestimmt daraus mit `wochenbeginn_bestimmen` den Montag, setzt `_angezeigter_montag` und zeigt die Wochenübersicht dieser Woche an. Bei einem Fehler bleibt die angezeigte Woche unverändert. | Liegt das Datum des Eintrags nicht in der angezeigten Woche, wäre der neue Eintrag sonst erst nach einem Wochenwechsel sichtbar. Die Oberfläche kennt das geprüfte Datum nicht, weil die Eingabe erst in der Anwendungslogik geprüft wird (S-2). | Rückgabe von `aktivitaet_eintragen`; `_aktivitaet_speichern_klicken`; Zuordnung REQ-02; Moduldiagramm (seit 05.12.2026 [Klassendiagramm](klassendiagramm.md)) und Generator; [Ablauf UC-01](ablauf-uc-01.md) |

Die Akzeptanzkriterien sind dadurch nicht geändert. Dass die App nach dem Speichern zur
Woche des Eintrags wechselt, ist bisher nur im Entwurf festgelegt. Bei der späteren
Prüfung von Use Cases und Anforderungen (Paket 8) wird geprüft, ob UC-01 oder AC-02.1
diesen Anzeigeablauf nennen sollen.
