# Schnittstellenentwurf

**Stand:** 05.12.2026 (Issue #16); Stand der Umsetzung am 06.12.2026 ergänzt (Issues #49,
#8, #23, #50 und #51), am 07.12.2026 (Issues #19, #24 und #21), am 08.12.2026
(Issue #22) und am 09.12.2026 (Issues #52, #25 und #26).
**Teilweise implementiert (Stand 09.12.2026):** Implementiert sind die Modulverwaltung, die
Funktionsmodule `datenbank` und `kalenderwoche`, die Prüffunktionen für Dauer und Datum,
das Eintragen und Löschen einer Aktivität, das Festlegen, Ändern und Löschen eines
Wochenziels, *seit #22* die Wochenübersicht und *seit #52* der Zielvergleich (siehe
unten). Geplant sind noch die Oberfläche (#25, #26) und das Startmodul `main`.
*Seit #25 (09.12.2026)* sind `main` und die Teile der Oberfläche für Module und das
Eintragen implementiert; geplant sind nur noch die Teile für #26 (siehe „Stand seit #25“
unten). *Seit #26 (09.12.2026)* ist alles in diesem Dokument implementiert, mit den
Abweichungen unter „Stand seit #26“ unten.
**Lesehilfe (seit #26):** Gültig ist der Entwurf in den Tabellen ab „Grundsätze“
zusammen mit den Abweichungen im Absatz „Stand seit #26“. Die Absätze „Stand der
Umsetzung“ bis „Stand seit #25“ und ihre Tabellen beschreiben frühere Zwischenstände und
sind nur noch historisch. Die Kennzeichnung „Teilweise implementiert“ in diesem Kopf gilt
bis #26.
*Bis 08.12.2026 lautete diese Kennzeichnung „Überwiegend geplant“.* *Am 08.12.2026*
stand hier „Teilweise implementiert (Stand 08.12.2026)“ mit der Wochenübersicht „ohne
Zielvergleich“ und dem Zielvergleich (#52) unter „Geplant“. Grundlage sind
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md) und das
[UML-Klassendiagramm](klassendiagramm.md). Dieses Dokument ersetzt den Schnittstellenentwurf
vom 03.12.2026 mit vier Python-Modulen und Funktionen nach
[ADR-002](../architecture/adr-002-schichtenarchitektur.md) (siehe
[Umbenennung gegenüber dem Stand vom 03.12.2026](#umbenennung-gegenüber-dem-stand-vom-03122026)
und [Änderungen](#änderungen)).

Das Dokument legt für jede Klasse und jedes Funktionsmodul die öffentlichen Methoden und
Funktionen fest: Parameter, Rückgabe, Verantwortung und Ausnahmen. Namen, Parameter und
Rückgabetypen stimmen mit dem Klassendiagramm überein. Das Klassendiagramm zeigt keine
Ausnahmen; sie stehen nur hier.

**Stand der Umsetzung (06.12.2026, Issues #49, #8 und #23):** Implementiert sind `ModulService` und
`module.modulname_pruefen` (`src/logik/module.py`), `ModulRepository`
(`src/speicherung/modul_repository.py`), das Datenobjekt `Modul` (`src/datenobjekte.py`)
sowie `datenbank.verbindung_oeffnen` und `datenbank.tabellen_anlegen`
(`src/speicherung/datenbank.py`, beide vollständig seit #23), mit diesen
Einschränkungen:

- `modulname_pruefen` prüft die Längengrenze von 50 Zeichen (E14) seit #8; *bis #8*
  fehlte sie. Die Grenze steht als Konstante `MAX_MODULNAME_LAENGE = 50` am Anfang von
  `logik/module.py` (Coding-Standard, Abschnitt 12: keine Magic Numbers). Sie wird nur in
  diesem Modul verwendet und ist deshalb, wie die Grenzwert-Konstanten der anderen
  Funktionsmodule, keine Schnittstelle dieses Dokuments.
- `tabellen_anlegen` legte *bis #23* nur die Tabelle `modul` an, ohne die
  CHECK-Bedingungen aus dem Datenmodell. Seit #23 legt es alle drei Tabellen nach dem
  Datenmodell an. Eine schon vorhandene Tabelle verändert es nicht (`CREATE TABLE IF NOT
  EXISTS`); zum Umgang mit Dateien im alten Schema siehe Entscheidung T-1 im
  [Datenmodell](datenmodell.md#technische-entscheidungen).
- `main` und die Konstante `DATENBANKDATEI` (S-5, S-7) sind noch nicht implementiert. Bis
  dahin ruft nur der Testcode `verbindung_oeffnen` auf, immer mit einer temporären Datei.

*Seit #50 (06.12.2026)* sind außerdem `aktivitaeten.dauer_pruefen` und
`aktivitaeten.datum_pruefen` (`src/logik/aktivitaeten.py`) implementiert, mit Parametern,
Rückgaben und Ausnahmen wie unten im Funktionsmodul `aktivitaeten`. Die Konstante
`KATEGORIEN` und der `AktivitaetService` in derselben Datei waren damals (06.12.2026) noch
geplant (#19). *Seit #19* sind beide implementiert (siehe unten); `AktivitaetService.loeschen`
kam *seit #24* hinzu. Die
Grenzen stehen als Konstanten `MIN_DAUER_MINUTEN = 1` und `MAX_DAUER_MINUTEN = 1440` am
Anfang der Datei; wie `MAX_MODULNAME_LAENGE` sind sie keine Schnittstelle dieses
Dokuments. Der [Ablauf UC-01](ablauf-uc-01.md) ließ die genauen Meldungstexte für die
Umsetzung offen. Festgelegt sind diese Texte des `ValueError`:

| Funktion | Fall (Klasse) | Meldung |
|---|---|---|
| `dauer_pruefen` | leer (DAU-U1) | „Bitte gib eine Dauer in Minuten ein.“ |
| `dauer_pruefen` | keine ganze Zahl aus Ziffern (DAU-U2) | „Die Dauer muss eine ganze Zahl in Minuten sein, z. B. 45.“ |
| `dauer_pruefen` | unter 1 oder über 1440 (DAU-U3, U4) | „Die Dauer muss zwischen 1 und 1440 Minuten liegen.“ |
| `datum_pruefen` | leer (DAT-U1) | „Bitte gib ein Datum im Format TT.MM.JJJJ ein.“ |
| `datum_pruefen` | nicht `TT.MM.JJJJ` (DAT-U2) | „Das Datum muss im Format TT.MM.JJJJ stehen, z. B. 05.11.2026.“ |
| `datum_pruefen` | Tag existiert nicht (DAT-U3) | „Dieses Datum gibt es nicht. Bitte gib ein gültiges Datum im Format TT.MM.JJJJ ein.“ |
| `datum_pruefen` | nach heute (DAT-U4) | „Das Datum darf nicht in der Zukunft liegen. Erlaubt sind heute und vergangene Tage.“ |

Die drei Meldungen aus AC-02.10 (leer, falsches Format, Tag existiert nicht) nennen das
erwartete Format TT.MM.JJJJ.

*Seit #51 (06.12.2026)* ist das Funktionsmodul `kalenderwoche` (`src/logik/kalenderwoche.py`)
vollständig implementiert: `wochenbeginn_bestimmen`, `woche_wechseln` und
`kalenderwoche_bestimmen` mit Parametern und Rückgaben wie unten. Wie im Entwurf lösen sie
keine Ausnahmen aus; ob `montag` wirklich ein Montag ist, prüfen nach dem Entwurf erst
`WochenzielService` und `WochenuebersichtService` (MON-U1, #21, #22). *Seit #21* prüft
`WochenzielService` das (siehe unten). *Seit #22* prüft auch
`WochenuebersichtService.berechnen` den Montag, ebenfalls mit
`kalenderwoche.wochenbeginn_bestimmen` und mit derselben Meldung, aber ohne
`wochenziele._montag_pruefen` zu importieren (siehe unten). Die Funktionen von
`kalenderwoche` lösen weiterhin keine Ausnahmen aus.

*Seit #19 (07.12.2026)* sind die Konstante `aktivitaeten.KATEGORIEN`,
`AktivitaetService.eintragen` (`src/logik/aktivitaeten.py`) und
`AktivitaetRepository.speichern` (`src/speicherung/aktivitaet_repository.py`)
implementiert, mit Parametern, Rückgaben und Ausnahmen wie unten. `eintragen` prüft
Datum, Dauer, Kategorie und Modul in dieser Reihenfolge, speichert erst danach und gibt
das Datum zurück (L-2). Damals (07.12.2026) noch geplant waren
`AktivitaetService.loeschen` (#24; *seit #24* implementiert), die lesenden Methoden des
`AktivitaetRepository` (#22; *seit #22* implementiert) und das Datenobjekt `Aktivitaet`
(#22; *seit #22* implementiert); siehe jeweils unten.
T-4 ist als Vorabprüfung in derselben Transaktion umgesetzt (am 07.12.2026 bestätigt; siehe
[Datenmodell](datenmodell.md#wo-welche-regel-geprüft-wird)). Die neuen
Meldungstexte des `ValueError` sind:

| Methode | Fall | Meldung |
|---|---|---|
| `AktivitaetService.eintragen` | Kategorie nicht in `KATEGORIEN` (E3) | „Bitte wähle eine Kategorie: Lernen, Arbeit, Freizeit oder Sonstiges.“ |
| `AktivitaetService.eintragen` | andere Kategorie mit Modul (E4) | „Nur Lernaktivitäten können einem Modul zugeordnet werden.“ |
| `AktivitaetService.eintragen` | Lernen ohne Modul, Module vorhanden (AC-03.2, L-1) | „Bitte wähle ein Modul für die Lernaktivität.“ |
| `AktivitaetService.eintragen` | Lernen ohne Modul, kein Modul vorhanden (AC-03.3, L-1) | „Bitte lege zuerst ein Modul an. Eine Lernaktivität braucht ein Modul.“ |
| `AktivitaetRepository.speichern` | Modul existiert nicht (T-4) | „Dieses Modul wurde nicht gefunden.“ |

*Seit #24 (07.12.2026)* sind auch `AktivitaetService.loeschen` und
`AktivitaetRepository.loeschen` implementiert, mit Parametern, Rückgaben und Ausnahmen wie
unten. Der Service gibt die ID an das Repository weiter. Das Repository löscht in einer
Transaktion mit `DELETE ... WHERE aktivitaet_id = ?` und erkennt eine nicht vorhandene ID
an `rowcount == 0`, wie `ModulRepository.umbenennen`. Die Sicherheitsabfrage bleibt nach
dem Entwurf in der Oberfläche (`AktivitaetAnsicht._loeschen_klicken`, #26). Neue Meldung:

| Methode | Fall | Meldung |
|---|---|---|
| `AktivitaetRepository.loeschen` (über `AktivitaetService.loeschen`) | keine Aktivität mit dieser ID (LOE-U1) | „Dieser Eintrag wurde nicht gefunden.“ |

*Seit #21 (07.12.2026)* sind `WochenzielService` (`festlegen`, `loeschen`),
`wochenziele.stunden_pruefen` (`src/logik/wochenziele.py`) und `WochenzielRepository`
(`speichern`, `laden`, `loeschen`; `src/speicherung/wochenziel_repository.py`)
implementiert, mit Parametern, Rückgaben und Ausnahmen wie unten. Umsetzung im Einzelnen:

- `festlegen` prüft zuerst den Montag, dann die Eingabe mit `stunden_pruefen` und speichert
  erst danach Stunden × 60 Minuten. Bei ungültiger Eingabe bleibt ein vorhandenes Ziel
  deshalb erhalten (AC-04.2).
- `stunden_pruefen` ist wie `dauer_pruefen` aufgebaut (E19: nur die Ziffern 0 bis 9 nach
  dem Entfernen des Randleerraums, führende Nullen erlaubt). Die Grenzen stehen als
  Konstanten `MIN_ZIEL_STUNDEN = 1` und `MAX_ZIEL_STUNDEN = 168` am Anfang der Datei; wie
  die übrigen Grenzwert-Konstanten sind sie keine Schnittstelle dieses Dokuments.
- Die Montagsprüfung (MON-U1) steht als interne Funktion `_montag_pruefen` in
  `logik/wochenziele.py`. Sie verwendet `kalenderwoche.wochenbeginn_bestimmen` wieder: Nur
  ein Montag ist sein eigener Wochenbeginn. *Entschieden am 07.12.2026:*
  `_montag_pruefen` bleibt privat; `WochenuebersichtService` (#22) importiert sie nicht,
  sondern verwendet die öffentlichen Funktionen von `kalenderwoche` (siehe
  [Entwurfsprinzipien](entwurfsprinzipien.md)). *Seit #22* ist das so umgesetzt.
- `WochenzielRepository.speichern` legt das Ziel mit `INSERT OR REPLACE` an oder ersetzt
  es; der Primärschlüssel `montag` lässt je Woche nur eine Zeile zu (E9). *Bestätigt am
  07.12.2026*, nachdem geprüft war, dass keine Tabelle per Fremdschlüssel auf `wochenziel`
  verweist und es keine Trigger gibt: Das Ersetzen betrifft nur die Zeile dieser Woche. `speichern` und
  `loeschen` schreiben in einer Transaktion (`with`-Block). Keine der drei Methoden fängt
  `sqlite3.Error` ab.
- Die Sicherheitsabfrage vor dem Löschen bleibt nach dem Entwurf in der Oberfläche
  (`WochenzielAnsicht._loeschen_klicken`, #26).

Neue Meldungstexte des `ValueError` (Vorschlag von Claude Code; *bestätigt am 07.12.2026*):

| Funktion / Methode | Fall (Klasse) | Meldung |
|---|---|---|
| `stunden_pruefen` | leer (ZIEL-U1) | „Bitte gib ein Wochenziel in Stunden ein.“ |
| `stunden_pruefen` | keine ganze Zahl aus Ziffern (ZIEL-U2) | „Das Wochenziel muss eine ganze Zahl in Stunden sein, z. B. 20.“ |
| `stunden_pruefen` | unter 1 oder über 168 (ZIEL-U3, U4) | „Das Wochenziel muss zwischen 1 und 168 Stunden liegen.“ |
| `WochenzielService.festlegen`, `loeschen` | `montag` ist kein Montag (MON-U1) | „Eine Woche wird durch ihren Montag angegeben; der TT.MM.JJJJ ist kein Montag.“ (mit dem übergebenen Datum) |

*Seit #22 (08.12.2026)* sind die Datenobjekte `Aktivitaet` und `Wochenuebersicht`
(`src/datenobjekte.py`), die Methoden `im_zeitraum_laden`, `lernzeit_je_modul` und
`zeit_je_kategorie` des `AktivitaetRepository` und `WochenuebersichtService.berechnen`
(`src/logik/wochenauswertung.py`) implementiert, mit Parametern, Rückgaben und Ausnahmen
wie unten. Der Zielvergleich (REQ-04.3) gehört zu #52; deshalb gilt bis dahin
(*Abgrenzung am 08.12.2026 von mir bestätigt;* keine vorgezogene Logik des Zielvergleichs):

- `WochenuebersichtService.__init__` erhält nur das `aktivitaet_repository`. Das
  `wochenziel_repository` kommt mit #52 hinzu. Der Service liest nur; Wochenziele lädt und
  ändert er nicht.
- `Wochenuebersicht` hat die Felder `montag`, `sonntag`, `kw_jahr`, `kw_nummer`,
  `lernzeit_je_modul`, `zeit_je_kategorie`, `lernzeit_minuten` und `eintraege`. Die Felder
  `ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` sowie
  `wochenauswertung.fehlende_minuten_berechnen` folgen mit #52.

Umsetzung im Einzelnen:

- `berechnen` prüft zuerst den Montag (MON-U1) mit `kalenderwoche.wochenbeginn_bestimmen`,
  ohne `wochenziele._montag_pruefen` zu importieren (entschieden am 07.12.2026). Die
  Meldung lautet wie bei `WochenzielService`. Den Sonntag bestimmt er als Montag plus
  6 Tage (Konstante `TAGE_BIS_SONNTAG`), die KW mit `kalenderwoche.kalenderwoche_bestimmen`.
  Fehlende Kategorien ergänzt er mit 0 in der Reihenfolge von `aktivitaeten.KATEGORIEN`;
  `lernzeit_minuten` ist die Zeit der Kategorie „Lernen“.
- Alle drei Lesemethoden filtern mit `datum BETWEEN ? AND ?` (Datenmodell).
  `im_zeitraum_laden` sortiert nach `datum` und `aktivitaet_id` (E21) und liest den
  aktuellen Modulnamen mit `LEFT JOIN modul`. `lernzeit_je_modul` summiert nur die
  Kategorie „Lernen“ und gibt die Module in der Reihenfolge des Anlegens (`modul_id`)
  zurück (*Vorschlag von Claude Code nach E22, am 08.12.2026 von mir bestätigt:*
  Grundlage ist E22, Reihenfolge des Anlegens; es erscheinen nur Module
  mit Lernzeit). „Lernen“ steht im
  SQL als Text, wie in den CHECK-Bedingungen, weil die Speicherung die Anwendungslogik
  nicht importiert. Keine der drei Methoden schreibt oder fängt `sqlite3.Error` ab.
- Es gibt keine neuen Meldungstexte außer der Montagsmeldung, die wörtlich der von
  `WochenzielService` entspricht.

*Seit #52 (09.12.2026)* sind der Parameter `wochenziel_repository` von
`WochenuebersichtService`, das Laden des Ziels in `berechnen`,
`wochenauswertung.fehlende_minuten_berechnen` und die Felder `ziel_minuten`,
`fehlende_minuten` und `ziel_erreicht` von `Wochenuebersicht` implementiert, mit
Parametern, Rückgaben und Ausnahmen wie in den Tabellen unten. Umsetzung im Einzelnen:

- `__init__` merkt beide Repositories in `_aktivitaet_repository` und
  `_wochenziel_repository`. Die Aufrufe in den Tests (`setUp` in
  `tests/test_wochenauswertung.py`, TC-I-DB-03) übergeben jetzt beide.
- `berechnen` lädt mit `WochenzielRepository.laden(montag)` nur das Ziel dieser Woche
  (E9). Ohne Ziel sind `ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` `None`
  (AC-04.6). Mit Ziel berechnet er `fehlende_minuten_berechnen(lernzeit_minuten,
  ziel_minuten)`; `ziel_erreicht` ist `True`, wenn 0 Minuten fehlen (E20). Verglichen
  wird nur `lernzeit_minuten`, also die Kategorie „Lernen“ (AC-04.5).
- `fehlende_minuten_berechnen` liefert `max(ziel_minuten - lernzeit_minuten, 0)`, also nie
  einen negativen Wert (AC-04.4).
- Die drei neuen Felder stehen in `Wochenuebersicht` nach `eintraege` und haben keinen
  Standardwert. Es gibt keine neuen Meldungstexte und keine neuen Ausnahmen; der Service
  liest weiterhin nur.

Alle anderen Klassen, Methoden und Funktionen dieses Dokuments sind **geplant**. Am
08.12.2026 sind das die Oberfläche (Paket `oberflaeche`, #25, #26), `main` mit der
Konstante `DATENBANKDATEI` und für den Zielvergleich (#52) der Parameter
`wochenziel_repository` von `WochenuebersichtService`, das Laden des Ziels in `berechnen`,
`wochenauswertung.fehlende_minuten_berechnen` und die Felder `ziel_minuten`,
`fehlende_minuten` und `ziel_erreicht` von `Wochenuebersicht`. *Seit #52 (09.12.2026)*
sind nur noch die Oberfläche und `main` mit `DATENBANKDATEI` geplant. Die
früheren Funktionsnamen zeigt die
[Umbenennungstabelle](#umbenennung-gegenüber-dem-stand-vom-03122026).
*Seit #25 (09.12.2026)* sind nur noch die Teile für #26 geplant (siehe den nächsten
Absatz). *Seit #26 (09.12.2026)* ist nichts mehr geplant (siehe „Stand seit #26“).

**Stand seit #25 (09.12.2026):** Implementiert sind `main` mit `DATENBANKDATEI`,
`Hauptfenster`, `ModulAnsicht`, `AktivitaetAnsicht`, `dialoge.meldung_zeigen` und
`formatierung.datum_text_erzeugen` (`src/main.py`, Paket `src/oberflaeche/`). Umgesetzt ist
nur, was die Akzeptanzkriterien von #25 brauchen. Zu #26 gehören laut Issue die Liste der
Einträge, der Wochenwechsel, das Wochenziel mit Zielvergleich und das Löschen; dafür gibt
es noch keinen Code und keine Platzhalter. Bis #26 weicht die Umsetzung deshalb so von den
Tabellen unten ab (*diese Tabelle gilt bis #26*; seit #26 sind alle Reste umgesetzt):

| Element | Entwurf (Tabellen unten) | Umsetzung seit #25 | Rest |
|---|---|---|---|
| `main` | drei Repositories, vier Services | `ModulRepository`, `AktivitaetRepository`, `ModulService`, `AktivitaetService`; `Hauptfenster(Tk(), modul_service, aktivitaet_service, date.today)` | `WochenzielRepository`, `WochenzielService`, `WochenuebersichtService` (#26) |
| `Hauptfenster.__init__` | sechs Parameter, vier Ansichten | ohne `wochenziel_service` und `wochenuebersicht_service`; erzeugt `AktivitaetAnsicht` und `ModulAnsicht` | #26 |
| `Hauptfenster.starten` | `woche_anzeigen(heute)`, dann Ereignisschleife | nur die Ereignisschleife (`mainloop`) | #26 |
| `Hauptfenster.module_geaendert` | `module_aktualisieren` und `woche_anzeigen` | nur `AktivitaetAnsicht.module_aktualisieren` | #26 |
| `Hauptfenster.woche_anzeigen`, `_woche_wechseln_klicken`; Attribute `_wochenziel_ansicht`, `_uebersicht_ansicht`, `_wochenuebersicht_service`, `_heute_liefern`, `_angezeigter_montag` | wie unten | fehlen | #26 |
| `AktivitaetAnsicht.__init__` | mit `woche_anzeigen` | ohne `woche_anzeigen` | #26 |
| `AktivitaetAnsicht._speichern_klicken` | danach `self._woche_anzeigen(datum)` (E23, AC-02.12, AC-05.5) | danach eine Erfolgszeile (siehe unten); die Woche des Eintrags wird noch nicht angezeigt | #26 |
| `AktivitaetAnsicht.eintraege_anzeigen`, `_loeschen_klicken`; `dialoge.loeschen_bestaetigen`; `formatierung.stunden_text_erzeugen`; `WochenzielAnsicht`; `WochenuebersichtAnsicht` | wie unten | fehlen | #26 |

Der Entwurf legt die folgenden Punkte nicht fest. Es sind Entscheidungen der Darstellung
ohne neue fachliche Regel (Vorschlag von Claude Code; *bis 09.12.2026:* Bestätigung
durch mich offen; *am 09.12.2026 von mir als funktionale Grundlage akzeptiert*, eine
einheitliche gestalterische Überarbeitung ist nach #26 vorgesehen):

- **Aufbau:** Kopfzeile mit Titel; darunter ein `ttk.Notebook` mit den Bereichen
  „Aktivität eintragen“ (Startbereich, NFR-01) und „Module“. Wechsel mit der Maus, mit
  Alt+A und Alt+M oder mit Strg+Tab. Startgröße 760 × 540 Pixel, Mindestgröße 620 × 460
  Pixel; bei dieser Größe sind alle Bedienelemente sichtbar. Native ttk-Darstellung von
  Windows, keine weiteren Bibliotheken.
- **Erfolgszeile:** Beide Ansichten haben eine grüne Textzeile (`_status`), z. B.
  „Modul „Statistik“ angelegt.“, „Modul umbenannt in „BWL 1“.“ oder „Gespeichert: Lernen
  am 13.11.2026, Modul „Mathematik“.“. Nach einem Fehler ist sie leer. Grund: sichtbare
  Rückmeldung ohne zusätzlichen Klick (NFR-01). Fehler erscheinen wie im Entwurf als
  Meldungsfenster mit `dialoge.meldung_zeigen`; es nutzt `messagebox.showerror`.
- **Eingaben:** Das Datum ist mit heute vorbelegt (`formatierung.datum_text_erzeugen`).
  Nach dem Speichern wird nur die Dauer geleert, damit derselbe Eintrag nicht versehentlich
  zweimal gespeichert wird. Nach einem Fehler bleiben alle Eingaben zum Korrigieren stehen.
  Die Eingabetaste speichert bzw. legt an.
- **Auswahlfelder:** Kategorie und Modul sind schreibgeschützte `ttk.Combobox`-Felder. Die
  Kategorieauswahl bietet genau `KATEGORIEN` an (AC-02.6), vorgewählt ist „Lernen“. Bei
  Arbeit, Freizeit und Sonstiges ist die Modulauswahl gesperrt und leer (AC-03.4). Ein
  Modul ist nicht vorgewählt, damit kein falsches Modul unbemerkt gespeichert wird.
- **Umbenennen:** Die Auswahl eines Moduls in der Liste schreibt seinen Namen in das Feld
  „Neuer Name“ (`_auswahl_uebernehmen`). Ohne Auswahl erscheint „Bitte wähle zuerst in der
  Liste das Modul aus, das du umbenennen möchtest.“ Diese Meldung steht in der Ansicht,
  weil es ohne Auswahl keine Modul-ID für `ModulService.umbenennen` gibt; sie ist keine
  fachliche Prüfung.
- **Weitere interne Methoden und Konstanten:** Aufbaumethoden, `_kategorie_geaendert`,
  `_gewaehlte_modul_id`, `_ausgewaehlte_modul_id`, `_fehler_zeigen`, `_stile_einrichten`;
  `dialoge.FENSTERTITEL` (Titel von Fenster und Meldungen), `ABSTAND` in beiden Ansichten,
  Größen, Farben und Schriftgrößen in `hauptfenster`, `main.PROJEKTORDNER` (Ordner über
  `src/`; die Tests ersetzen ihn durch einen temporären Ordner). Wie
  `MAX_MODULNAME_LAENGE` sind sie keine Schnittstelle dieses Dokuments. Die Widgets haben
  Tk-Namen (z. B. `name_eingabe`, `speichern_knopf`), über die die Oberflächentests sie
  finden.
- **Verbindung:** `main` schließt die Verbindung in `finally`, also auch, wenn das Fenster
  mit einem Fehler endet.

Gestartet wird im Projektordner mit `py -3.9 -m src.main`.

**Stand seit #26 (09.12.2026):** Implementiert sind `WochenzielAnsicht`,
`WochenuebersichtAnsicht`, `dialoge.loeschen_bestaetigen`,
`formatierung.stunden_text_erzeugen` und alle Reste aus der Tabelle „Stand seit #25“:
`main` erzeugt drei Repositories auf derselben Verbindung und vier Services und ruft
`Hauptfenster(Tk(), modul_service, aktivitaet_service, wochenziel_service,
wochenuebersicht_service, date.today)` auf; `Hauptfenster` hat alle sechs Parameter,
`woche_anzeigen`, `module_geaendert` wie im Entwurf und `_woche_wechseln_klicken`; die
`AktivitaetAnsicht` hat `woche_anzeigen`, `eintraege_anzeigen` und `_loeschen_klicken` und
zeigt nach dem Speichern die Woche des Eintrags. Gegenüber den Tabellen unten weicht die
Umsetzung so ab (Vorschlag von Claude Code; *bis 09.12.2026:* Bestätigung durch mich
offen; *am 09.12.2026 von mir akzeptiert*):

| Element | Entwurf (Tabellen unten) | Umsetzung seit #26 | Grund |
|---|---|---|---|
| `Hauptfenster.starten` und `__init__` | `starten` zeigt mit `woche_anzeigen(self._heute_liefern())` die aktuelle Woche | `__init__` ruft am Ende `self.woche_anzeigen(heute_liefern())` auf; `starten` ruft nur `mainloop` auf | Das Fenster ist nie ohne Woche, auch in den Tests ohne `starten` (E11, AC-04.9). |
| Attribut `Hauptfenster._heute_liefern` | vorhanden | entfällt; `heute_liefern` wird nur im Konstruktor gebraucht | Folge der vorigen Zeile; im Klassendiagramm seit #26 entfernt. |
| KW und Datumsbereich | `WochenuebersichtAnsicht.anzeigen` | eine Wochenleiste im `Hauptfenster` über allen Bereichen (Label `woche_anzeige`, Knöpfe `woche_zurueck_knopf` „◀ Vorherige Woche“ und `woche_vor_knopf` „Nächste Woche ▶“) | Die angezeigte Woche gilt für die Liste der Einträge, das Ziel und die Übersicht; so ist sie in jedem Bereich sichtbar und wird nur einmal gezeigt. |
| Zeitangaben | alle Zeitwerte mit `stunden_text_erzeugen` | Summen je Modul und Kategorie und die Dauer der Einträge in Minuten; nur der Zielvergleich in H:MM mit „Stunden“ | Quellenkonflikt, siehe unten. |
| `formatierung` | zwei Funktionen | zusätzlich `ziel_text_erzeugen(stunden)` („1 Stunde“, „3 Stunden“) und `woche_text_erzeugen(kw_nummer, montag, sonntag)` („KW 53: 28.12.2026 – 03.01.2027“) | gleiche Texte an mehreren Stellen ohne Wiederholung (DRY); im Klassendiagramm seit #26 ergänzt. |
| `WochenzielAnsicht._loeschen_klicken` | fängt `ValueError` ab | kein `try`; die Schaltfläche „Ziel löschen“ ist ohne Ziel gesperrt (`state="disabled"`) | `_montag` kommt immer aus `anzeigen` und ist ein Montag, ein `ValueError` kann nicht auftreten; ohne Ziel gibt es nichts zu löschen. |
| `WochenzielAnsicht.anzeigen` | ohne Ziel bleibt das Feld leer | zusätzlich die Zeile `ziel_anzeige`: „Noch kein Wochenziel festgelegt.“ bzw. „Wochenziel dieser Woche: 3 Stunden“; mit Ziel steht die Stundenzahl im Feld | sichtbare Rückmeldung (NFR-01) |
| `AktivitaetAnsicht._loeschen_klicken` | löscht den ausgewählten Eintrag | ohne Auswahl die Meldung „Bitte wähle zuerst in der Liste den Eintrag aus, den du löschen möchtest.“; nach dem Löschen die Erfolgszeile „Gelöscht: Lernen am 09.12.2026.“; bei `ValueError` (Eintrag schon gelöscht) die Meldung der Logik; in jedem Fall nach der Bestätigung `woche_anzeigen` mit dem Datum des Eintrags | wie beim Umbenennen in #25 gibt es ohne Auswahl keine ID; die Liste soll nach einem Fehler nicht veraltet bleiben. |

**Quellenkonflikt Zeitangaben:** Der Entwurf oben sagte, die Übersicht zeige alle Zeitwerte
mit `stunden_text_erzeugen` (H:MM). Die Akzeptanzkriterien nennen für Summen und Einträge
Minuten (AC-05.1 „Mathematik 120 Minuten“, AC-07.1, AC-04.11) und nur für den Zielvergleich
Stunden und Minuten (AC-04.3 „1:15 von 2:00 Stunden“). Weil die Akzeptanzkriterien die
fachliche Vorgabe sind, folgt die Umsetzung ihnen: Spalte „Minuten“ in beiden
Summenlisten, Spalte „Dauer (Minuten)“ in der Liste der Einträge, H:MM im Zielvergleich.
Es ist keine neue fachliche Regel. *Am 09.12.2026 von mir bestätigt:* Die Zeitdarstellung
bleibt so (Einträge und Summen in Minuten, Zielvergleich in Stunden und Minuten); die
fachlichen Anforderungen ändern sich nicht.

Weitere Entscheidungen der Darstellung (Vorschlag von Claude Code; *bis 09.12.2026:*
Bestätigung durch mich offen; *am 09.12.2026 von mir als funktionale Grundlage
akzeptiert*; eine professionelle gestalterische Überarbeitung folgt nach #26 in einem
eigenen Issue):

- **Aufbau:** Drei Bereiche im `ttk.Notebook`: „Aktivität eintragen“ (Alt+A),
  „Wochenübersicht“ (Alt+W) und „Module“ (Alt+M). Die Wochenübersicht enthält oben den
  Rahmen „Wochenziel“ (`WochenzielAnsicht`), darunter den Rahmen „Zielvergleich“ und die
  Listen „Lernzeit je Modul“ und „Zeit je Kategorie“ (`WochenuebersichtAnsicht`). Startgröße
  820 × 620 Pixel, Mindestgröße 720 × 560 Pixel (*bis #26* 760 × 540 und 620 × 460); bei
  der Mindestgröße sind alle Bedienelemente sichtbar.
- **Eintragen:** Die vier Eingaben stehen in einem Raster von 2 × 2 Feldern, darunter die
  Schaltfläche „Speichern“. Darunter der Rahmen „Einträge der angezeigten Woche“ mit der
  Liste (Spalten Datum, Dauer (Minuten), Kategorie, Modul; Zeilen-ID = ID der Aktivität)
  und der Schaltfläche „Ausgewählten Eintrag löschen“.
- **Zielvergleich:** ohne Ziel „Für diese Woche ist kein Wochenziel festgelegt.“; nicht
  erreicht „Gelernt 1:15 Stunden von 2:00 Stunden, noch offen 0:45 Stunden.“; erreicht
  „Ziel erreicht: gelernt 2:00 Stunden von 2:00 Stunden, noch offen 0:00 Stunden.“
- **Löschabfragen:** `loeschen_bestaetigen` nutzt `messagebox.askyesno` mit Warnsymbol und
  „Nein“ als Vorauswahl. Die Frage nennt Datum, Kategorie, Modul (falls vorhanden) und Dauer des Eintrags
  bzw. sagt beim Ziel, dass die Einträge der Woche erhalten bleiben.
- **Umrechnung:** `formatierung` und `WochenzielAnsicht` rechnen mit der Konstante
  `MINUTEN_JE_STUNDE` aus `logik.wochenziele` zwischen Minuten und Stunden um, statt die
  Zahl 60 zu wiederholen. Die Abhängigkeit zeigt die Legende des Klassendiagramms.
- **Weitere interne Methoden und Konstanten:** `_wochenleiste_aufbauen`, `_liste_aufbauen`,
  `_zeilen_setzen`, `_zielvergleich_text`, `_loeschfrage`; `SCHRIFT_WOCHE`,
  `VORHERIGE_WOCHE`, `NAECHSTE_WOCHE`, `ZEILEN_EINTRAEGE`, `SPALTEN`, `ZEILEN_MODULE`,
  `ZEILEN_KATEGORIEN`, `BREITE_NAME`, `BREITE_MINUTEN`. Neue Tk-Namen für die Tests sind
  u. a. `eintrag_liste`, `loeschen_knopf`, `ziel_eingabe`, `ziel_speichern_knopf`,
  `ziel_loeschen_knopf`, `ziel_anzeige`, `zielvergleich`, `modul_summen` und
  `kategorie_summen`.
- **Für die spätere Designüberarbeitung zu prüfen (vermerkt am 09.12.2026, noch nicht
  umgesetzt):** Scrollleisten in den Summenlisten „Lernzeit je Modul“ und „Zeit je
  Kategorie“ (bisher haben nur die Liste der Einträge und die Modulliste eine), die Darstellung langer
  Modulnamen (bis 50 Zeichen) in Listen und Auswahl und die vollständige Bedienbarkeit bei
  kleiner Fenstergröße. *Seit #74 umgesetzt* (siehe „Stand seit #74“).

**Stand seit #74 (10.12.2026):** Die Oberfläche ist gestalterisch überarbeitet
([Gestaltungskonzept](gestaltungskonzept.md)). Fachliche Schnittstellen, Services,
Repositories, Datenobjekte und `main` sind unverändert; alle Methoden der Ansichten aus den
Tabellen unten behalten Namen, Parameter, Rückgaben und Verhalten. Neu sind drei Dateien in
`oberflaeche` und zwei Funktionen in `formatierung` (Tabellen „Funktionsmodul
`gestaltung`“, „Funktionsmodul `bausteine`“ und „Klasse `Navigation`“ unten). Gegenüber
dem Stand seit #26 ändert sich (Vorschlag von Claude Code; *bis 16.12.2026:* Bestätigung durch
mich offen; *am 16.12.2026* habe ich alle sieben Zeilen fachlich geprüft und ohne Änderung
bestätigt, siehe [Testläufe](../testing/testlaeufe.md#persönliche-sicht--und-bedienprüfung-und-bestätigungen-zu-74-16122026-nach-meinen-angaben)):

| Element | Stand seit #26 | Stand seit #74 | Grund |
|---|---|---|---|
| Bereichswechsel | Reiter des `ttk.Notebook` | Navigation links (`Navigation`); die Reiterleiste ist ausgeblendet (Stil `Seiten.TNotebook`), die Reiter bleiben | Alt+A, Alt+W, Alt+M und Strg+Tab funktionieren weiter über die Reiter. |
| `Hauptfenster.__init__` | erzeugt vier Ansichten, Stile in `_stile_einrichten` | ruft `gestaltung.stile_einrichten` und `gestaltung.anwendungsicon_setzen` auf, erzeugt die vier Ansichten und die `Navigation` (Attribut `_navigation`, Komposition); Startgröße 980 × 680, Mindestgröße unverändert 720 × 560 | Stile an einer Stelle; die Navigation hält ihre Bilder. |
| Reihenfolge `WochenuebersichtAnsicht` / `WochenzielAnsicht` | Ziel zuerst, beide in der Seite | erst `WochenuebersichtAnsicht`, dann `WochenzielAnsicht(uebersicht.zielbereich(), …)` | Ziel und Fortschritt stehen in einer Karte; so bleibt in der kleinsten Größe Platz für die Listen. |
| `WochenuebersichtAnsicht.anzeigen` | Zielvergleich als Satz, zwei Listen | zusätzlich Kennzahlen „Gelernt“, „Wochenziel“, „Noch offen“ (`formatierung.kennzahl_text_erzeugen`), Prozentwert und Fortschrittsbalken (`formatierung.fortschritt_prozent_berechnen`), Farbmarken der Kategorien; Sätze des Zielvergleichs unverändert | Dashboard (#74, AK 3 und AK 4); der Prozentwert ist nur ein Anzeigewert, „erreicht“ kommt weiter aus `ziel_erreicht` (E20). |
| Listen | `ttk.Treeview` je Ansicht, Scrollleiste nur bei Einträgen und Modulen | `bausteine.Tabelle` in allen vier Listen: Scrollleisten bei Bedarf, Leerhinweis, Namensspalte mindestens so breit wie der längste Name | lange Modulnamen (E14) und viele Einträge (#74, AK 8). |
| `ModulAnsicht` | – | Anzahl der Module in der Titelzeile (`modul_anzahl`, Funktion `anzahl_text_erzeugen` im selben Modul) | Überblick bei langen Listen. |
| Konstanten | `ABSTAND` je Ansicht, Farben in `hauptfenster` | Farben, Schriften und Abstände nur in `gestaltung`; in den Ansichten nur Spalten, Zeilenzahlen und Texte | ein System für alle Bereiche (#74, AK 6). |

Tk-Namen und Texte, über die die Tests die Oberfläche finden, bleiben erhalten. Neue Tk-Namen
sind u. a. `navigation`, `nav_aktivitaet`, `nav_wochenuebersicht`, `nav_module`, `logo`,
`logo_titel`, `kennzahl_gelernt`, `kennzahl_ziel`, `kennzahl_offen` (mit `…_hinweis`),
`fortschritt_prozent`, `ziel_fortschritt`, `modul_anzahl` und je Liste `…_senkrecht`,
`…_waagerecht` und `…_leer`.

## Grundsätze

1. **Aufrufrichtung (ADR-002, ADR-004 Regel 1):** Ansichten rufen Services auf, Services
   rufen Repositories auf. Alle Schichten dürfen `datenobjekte` nutzen. Die Oberfläche
   importiert weder `speicherung` noch `sqlite3`; die Datenspeicherung importiert nicht die
   Anwendungslogik (NFR-05).
2. **Datenbankverbindung (ADR-004 Regel 2):** Nur `datenbank.verbindung_oeffnen` liefert
   eine `Connection`. `main` übergibt sie einmal an die Konstruktoren der drei Repositories.
   Hauptfenster, Ansichten und Services erhalten **keine** Verbindung und reichen keine
   weiter. Das ersetzt die Entscheidung S-1.
3. **Klassen nur bei Zustand oder Abhängigkeiten (ADR-004 Regeln 2 und 3):** Ansichten,
   Services und Repositories sind Klassen. Reine Berechnungen ohne Zustand sind Funktionen
   in «utility»-Modulen. Es gibt keine Vererbung eigener Klassen, keine Interfaces und keine
   abstrakten Klassen.
4. **Ansichten kennen sich nicht (ADR-004 Regel 4):** Nach einer Änderung rufen sie eine
   Funktion auf, die sie im Konstruktor erhalten haben (`bei_aenderung` oder
   `woche_anzeigen`). Dahinter steht eine Methode des `Hauptfenster`, das alle Ansichten
   aktualisiert.
5. **Datenobjekte (ADR-004 Regel 5):** `Modul`, `Aktivitaet` und `Wochenuebersicht` sind
   unveränderliche Datenobjekte (`@dataclass(frozen=True)`) in `src/datenobjekte.py`. Sie
   ersetzen Tupel und das Wörterbuch der Wochenübersicht (ersetzt S-4).
6. **Typangaben nach Python 3.9:** `Optional[int]`, `List[...]`, `Tuple[...]`,
   `Dict[...]` und `Callable[...]` aus `typing`. `date` steht für `datetime.date`,
   `Connection` für `sqlite3.Connection`; `Tk`, `Widget` und `Frame` kommen aus `tkinter`.
   `__init__` gibt `None` zurück; die Rückgabe ist in den Tabellen nicht eigens genannt.
7. **Fehlerbehandlung:**
   - Ungültige Eingaben lösen `ValueError` mit einer verständlichen deutschen Meldung aus.
   - Die Ansichten fangen `ValueError` ab und zeigen die Meldung mit
     `dialoge.meldung_zeigen` an.
   - Fehler der Datenbank (`sqlite3.Error`) können in allen Methoden auftreten, die ein
     Repository nutzen. Sie werden nicht einzeln aufgeführt.
   - Erwartete, fachlich erklärbare Verletzungen von Datenbankbedingungen übersetzen die
     Repositories gezielt in einen `ValueError` (Entscheidung T-4 im
     [Datenmodell](datenmodell.md#technische-entscheidungen)). *Seit #19, bestätigt am
     07.12.2026:* Das geschieht als Vorabprüfung in derselben Transaktion
     `BEGIN IMMEDIATE` vor dem Schreiben, nicht durch Auswerten des SQLite-Fehlers. Die
     Bedingung in SQLite bleibt als Absicherung.
8. **Wochenziele (E9–E11, E15–E17):**
   - Ein Wochenziel ist optional und gehört zu genau einer Kalenderwoche. Der Schlüssel ist
     das Datum ihres Montags (`montag: date`).
   - Eingegeben wird in ganzen Stunden, gespeichert in Minuten. Der `WochenzielService`
     rechnet um.
   - Für vergangene, aktuelle und künftige Wochen gelten dieselben Methoden.
   - Gelöscht wird erst nach der Sicherheitsabfrage in der `WochenzielAnsicht`.
9. **Bewusst ohne Methode:** Aktivitäten bearbeiten (E6) und Module löschen (E7).

## Startmodul `main` (`src/main.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `main` | – | `None` | Bestimmt den Pfad der Datei `DATENBANKDATEI` im Projektstammverzeichnis (S-5). Öffnet sie mit `datenbank.verbindung_oeffnen` und legt fehlende Tabellen mit `datenbank.tabellen_anlegen` an (S-7). Erzeugt `ModulRepository`, `AktivitaetRepository` und `WochenzielRepository` mit der Verbindung, danach die vier Services mit ihren Repositories, das Tkinter-Fenster `Tk()` und das `Hauptfenster`; als `heute_liefern` übergibt es `date.today` (S-3). Ruft `Hauptfenster.starten` auf und schließt die Verbindung, wenn das Fenster geschlossen ist. | `sqlite3.Error` | REQ-06 (AC-06.2) |

| Konstante | Typ | Wert |
|---|---|---|
| `DATENBANKDATEI` | `str` | `"lernzeit.db"`; die Datei liegt im Projektstammverzeichnis (S-5) |

`main` gehört zu keiner Schicht und ist keine Komponente des Komponentendiagramms. Es ist
die einzige Stelle, die alle Teile kennt und verbindet.

## Paket `oberflaeche` – Benutzeroberfläche (Tkinter)

### Klasse `Hauptfenster` (`oberflaeche/hauptfenster.py`)

Fenster, angezeigte Woche und Wochenwechsel. Erzeugt die vier Ansichten und besitzt sie
(Komposition). `ModulService`, `AktivitaetService` und `WochenzielService` erhält es nur im
Konstruktor und gibt sie an die Ansichten weiter; es hält sie nicht als Attribut.

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `wurzel: Tk`, `modul_service: ModulService`, `aktivitaet_service: AktivitaetService`, `wochenziel_service: WochenzielService`, `wochenuebersicht_service: WochenuebersichtService`, `heute_liefern: Callable[[], date]` | – | Baut das Fenster auf und erzeugt die vier Ansichten. Übergibt `self.module_geaendert` an die `ModulAnsicht` und `self.woche_anzeigen` an die `AktivitaetAnsicht` und die `WochenzielAnsicht`. | – | REQ-01 bis REQ-07 |
| `starten` | – | `None` | Zeigt die aktuelle Woche mit `woche_anzeigen(self._heute_liefern())` und startet die Tkinter-Ereignisschleife. Kehrt zurück, wenn das Fenster geschlossen wird. *Seit #26:* Die aktuelle Woche zeigt schon `__init__`; `starten` startet nur die Ereignisschleife (siehe „Stand seit #26“). | – | REQ-05; E11 |
| `woche_anzeigen` | `datum: date` | `None` | Bestimmt mit `kalenderwoche.wochenbeginn_bestimmen(datum)` den Montag der Woche, zu der das Datum gehört, und merkt ihn in `_angezeigter_montag`. Holt mit `WochenuebersichtService.berechnen` die `Wochenuebersicht` und gibt sie weiter: `WochenuebersichtAnsicht.anzeigen(uebersicht)`, `AktivitaetAnsicht.eintraege_anzeigen(uebersicht.eintraege)` und `WochenzielAnsicht.anzeigen(montag, uebersicht.ziel_minuten)`. | – | REQ-04, REQ-05; E10, E11, E23 |
| `module_geaendert` | – | `None` | Wird nach dem Anlegen oder Umbenennen eines Moduls aufgerufen. Aktualisiert die Modulauswahl mit `AktivitaetAnsicht.module_aktualisieren` und zeigt die angezeigte Woche mit `woche_anzeigen(self._angezeigter_montag)` neu an, damit geänderte Modulnamen erscheinen (AC-01.4). | – | REQ-01, REQ-03 |
| `_woche_wechseln_klicken` (intern) | `anzahl_wochen: int` | `None` | Reagiert auf „vorherige Woche“ (−1) und „nächste Woche“ (+1). Bestimmt mit `kalenderwoche.woche_wechseln(self._angezeigter_montag, anzahl_wochen)` den neuen Montag und ruft `woche_anzeigen` auf. | – | REQ-05; E11 (UC-03) |

| Attribut (intern) | Typ | Inhalt |
|---|---|---|
| `_wurzel` | `Tk` | Hauptfenster von Tkinter |
| `_modul_ansicht`, `_aktivitaet_ansicht`, `_wochenziel_ansicht`, `_uebersicht_ansicht` | `ModulAnsicht`, `AktivitaetAnsicht`, `WochenzielAnsicht`, `WochenuebersichtAnsicht` | die vier Ansichten (Komposition) |
| `_wochenuebersicht_service` | `WochenuebersichtService` | berechnet die angezeigte Woche |
| `_heute_liefern` | `Callable[[], date]` | liefert das heutige Datum (*entfällt seit #26*, siehe „Stand seit #26“) |
| `_angezeigter_montag` | `date` | Montag der angezeigten Woche (ersetzt die Modulvariable aus S-6) |

### Klasse `ModulAnsicht` (`oberflaeche/modul_ansicht.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `eltern: Widget`, `modul_service: ModulService`, `bei_aenderung: Callable[[], None]` | – | Baut Eingabefeld, Modulliste und Schaltflächen auf. | – | REQ-01 |
| `aktualisieren` | – | `None` | Zeigt die Module aus `ModulService.alle_laden()` in der Reihenfolge des Anlegens (E22). | – | REQ-01 (AC-01.1); E22 |
| `_anlegen_klicken` (intern) | – | `None` | Liest den Namen und ruft `ModulService.anlegen(name)` auf. Bei Erfolg: `aktualisieren()` und `self._bei_aenderung()`. Bei `ValueError`: `dialoge.meldung_zeigen(text)`, nichts wird angelegt. | – (fängt `ValueError` ab) | REQ-01 (AC-01.1 bis AC-01.3) |
| `_umbenennen_klicken` (intern) | – | `None` | Liest das ausgewählte Modul und den neuen Namen und ruft `ModulService.umbenennen(modul_id, neuer_name)` auf. Weiter wie `_anlegen_klicken`. | – (fängt `ValueError` ab) | REQ-01 (AC-01.4, AC-01.5) |

Interne Attribute: `_modul_service: ModulService`, `_bei_aenderung: Callable[[], None]`.

### Klasse `AktivitaetAnsicht` (`oberflaeche/aktivitaet_ansicht.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `eltern: Widget`, `aktivitaet_service: AktivitaetService`, `modul_service: ModulService`, `heute_liefern: Callable[[], date]`, `woche_anzeigen: Callable[[date], None]` | – | Baut die Eingabe (Datum, Dauer, Kategorie, Modul) und die Liste der Einträge auf. Die Kategorieauswahl bietet genau die Werte aus `aktivitaeten.KATEGORIEN` an (AC-02.6). | – | REQ-02, REQ-03, REQ-07 |
| `module_aktualisieren` | – | `None` | Füllt die Modulauswahl mit `ModulService.alle_laden()`. | – | REQ-03 |
| `eintraege_anzeigen` | `eintraege: Tuple[Aktivitaet, ...]` | `None` | Zeigt die Einträge der angezeigten Woche in der gegebenen Reihenfolge; das Datum mit `formatierung.datum_text_erzeugen`. | – | REQ-02 (AC-02.1); E21 |
| `_speichern_klicken` (intern) | – | `None` | Liest Datum, Dauer, Kategorie und Modul und ruft `AktivitaetService.eintragen(datum_eingabe, dauer_eingabe, kategorie, modul_id, self._heute_liefern())` auf. Mit dem zurückgegebenen Datum ruft sie `self._woche_anzeigen(datum)` auf; die Übersicht zeigt dann die Woche des Eintrags (L-2, E23, AC-05.5). Bei `ValueError`: `dialoge.meldung_zeigen(text)`; nichts wird gespeichert, die angezeigte Woche bleibt unverändert. | – (fängt `ValueError` ab) | REQ-02, REQ-03; E23 |
| `_loeschen_klicken` (intern) | – | `None` | Fragt mit `dialoge.loeschen_bestaetigen(frage)` nach. Nur bei `True` ruft sie `AktivitaetService.loeschen(aktivitaet_id)` des ausgewählten Eintrags auf und danach `self._woche_anzeigen(datum)` mit dem Datum dieses Eintrags. Bei `False` ändert sich nichts (AC-07.2). | – (fängt `ValueError` ab) | REQ-07 (AC-07.1, AC-07.2) |

Interne Attribute: `_aktivitaet_service: AktivitaetService`, `_modul_service: ModulService`,
`_heute_liefern: Callable[[], date]`, `_woche_anzeigen: Callable[[date], None]`.

### Klasse `WochenzielAnsicht` (`oberflaeche/wochenziel_ansicht.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `eltern: Widget`, `wochenziel_service: WochenzielService`, `woche_anzeigen: Callable[[date], None]` | – | Baut Eingabefeld und Schaltflächen für das Wochenziel auf. | – | REQ-04 |
| `anzeigen` | `montag: date`, `ziel_minuten: Optional[int]` | `None` | Merkt den Montag der angezeigten Woche in `_montag` und zeigt deren Ziel; ohne Ziel bleibt das Feld leer. | – | REQ-04; E9 |
| `_speichern_klicken` (intern) | – | `None` | Ruft `WochenzielService.festlegen(self._montag, stunden_eingabe)` auf und danach `self._woche_anzeigen(self._montag)`. Bei `ValueError`: `dialoge.meldung_zeigen(text)`, das Ziel bleibt unverändert. | – (fängt `ValueError` ab) | REQ-04; E9, E15, E16 |
| `_loeschen_klicken` (intern) | – | `None` | Fragt mit `dialoge.loeschen_bestaetigen(frage)` nach. Nur bei `True` ruft sie `WochenzielService.loeschen(self._montag)` und danach `self._woche_anzeigen(self._montag)` auf. Bei `False` bleibt das Ziel unverändert (AC-04.21). | – (fängt `ValueError` ab) | REQ-04 (AC-04.11, AC-04.21); E17 |

Interne Attribute: `_wochenziel_service: WochenzielService`,
`_woche_anzeigen: Callable[[date], None]`, `_montag: Optional[date]`.

### Klasse `WochenuebersichtAnsicht` (`oberflaeche/wochenuebersicht_ansicht.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `eltern: Widget` | – | Legt den Rahmen `_rahmen: Frame` für die Übersicht an. | – | REQ-05 |
| `zielbereich` (*seit #74*) | – | `ttk.Frame` | Bereich in der Fortschrittskarte, in den das `Hauptfenster` die `WochenzielAnsicht` setzt. | – | REQ-04 |
| `anzeigen` | `uebersicht: Wochenuebersicht` | `None` | Zeigt KW, Datumsbereich (`formatierung.datum_text_erzeugen`), Lernzeit je Modul, Zeit je Kategorie und den Zielvergleich mit `formatierung.stunden_text_erzeugen`. Ist `ziel_minuten` `None`, zeigt sie den Hinweis, dass kein Ziel festgelegt ist (AC-04.6); ist `ziel_erreicht` `True`, „Ziel erreicht“ (AC-04.4). | – | REQ-04, REQ-05; E10, E20, E22 |

### Funktionsmodul `dialoge` (`oberflaeche/dialoge.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `meldung_zeigen` | `text: str` | `None` | Zeigt eine Fehler- oder Hinweismeldung an. | – | AC-01.2, AC-02.2 u. a. |
| `loeschen_bestaetigen` | `frage: str` | `bool` | Zeigt ein Ja/Nein-Fenster; `True` nur bei Bestätigung. | – | REQ-04, REQ-07; E17 |

### Funktionsmodul `formatierung` (`oberflaeche/formatierung.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `stunden_text_erzeugen` | `minuten: int` | `str` | Formatiert Minuten als Stunden und Minuten, z. B. 75 → `"1:15"` (AC-04.3). | – | REQ-04, REQ-05 |
| `datum_text_erzeugen` | `datum: date` | `str` | Formatiert ein Datum als `TT.MM.JJJJ`. | – | REQ-02, REQ-05; E18 |
| `ziel_text_erzeugen` (*seit #26*) | `stunden: int` | `str` | Formatiert ein Wochenziel in ganzen Stunden, z. B. 1 → `"1 Stunde"`, 3 → `"3 Stunden"`. | – | REQ-04 |
| `woche_text_erzeugen` (*seit #26*) | `kw_nummer: int`, `montag: date`, `sonntag: date` | `str` | Formatiert die angezeigte Woche, z. B. `"KW 50: 07.12.2026 – 13.12.2026"`. | – | REQ-05; E10 |
| `kennzahl_text_erzeugen` (*seit #74*) | `minuten: Optional[int]` | `str` | Formatiert eine Kennzahl des Dashboards, z. B. 95 → `"1:35 h"`; `None` → `"–"`. | – | REQ-04, REQ-05; AC-04.6 |
| `fortschritt_prozent_berechnen` (*seit #74*) | `lernzeit_minuten: int`, `ziel_minuten: int` | `int` | Prozentwert für die Anzeige, kaufmännisch gerundet, z. B. 95 von 180 → 53. Unter dem Ziel höchstens 99 und mit Lernzeit mindestens 1; ab dem Ziel der echte Wert (auch über 100). Wird nur mit Ziel aufgerufen, also nie mit 0 geteilt. | – | REQ-04; E20 |

### Funktionsmodul `gestaltung` (`oberflaeche/gestaltung.py`, «utility», *seit #74*)

Konstanten für Farben (`FARBE_…`), Schriftgrößen (`SCHRIFT_…`), Abstände (`ABSTAND_…`) und
`KATEGORIE_FARBEN`; dazu:

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `stile_einrichten` | `wurzel: Tk` | `None` | Wählt das ttk-Design `clam`, setzt Schriften und alle benannten Stile (Karten, Knöpfe, Felder, Tabellen, Navigation) und blendet die Reiterleiste aus. | – | #74 (AK 1, AK 5, AK 6) |
| `schriftfamilie_waehlen` | `wurzel: Tk` | `str` | Segoe UI, falls vorhanden, sonst die Standardschrift von Tk. | – | #74 (AK 6) |
| `kategorie_farbe` | `kategorie: str` | `str` | Farbmarke einer Kategorie als `#RRGGBB`; unbekannt → Grau. | – | E3 |
| `bild_laden` | `eltern: Widget`, `name: str` | `PhotoImage` | Lädt `bilder/<name>.png` über den Pfad der Quelldatei. | `TclError`, wenn die Datei fehlt | #74 (AK 7) |
| `anwendungsicon_setzen` | `wurzel: Tk` | `None` | Setzt das eigene Icon in 16, 32, 48 und 256 Pixeln mit `iconphoto(True, …)`. | `TclError`, wenn eine Datei fehlt | #74 (AK 7) |

### Funktionsmodul `bausteine` (`oberflaeche/bausteine.py`, «utility», *seit #74*)

| Funktion oder Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `karte_erzeugen` | `eltern: Widget`, `titel: Optional[str]` | `(ttk.Frame, ttk.Frame)` | Weiße Karte mit Titelzeile; liefert Karte und Inhaltsbereich. | – | #74 (AK 1, AK 5) |
| `kopf_ergaenzen` | `karte: ttk.Frame`, `element: Widget` | `None` | Setzt ein Element (z. B. Löschknopf, Anzahl) rechts in die Titelzeile. | – | #74 (AK 9) |
| `kennzahl_erzeugen` | `eltern: Widget`, `titel: str`, `name: str`, `farbe: str` | `(ttk.Frame, ttk.Label, ttk.Label)` | Karte einer Kennzahl mit Farbstreifen; liefert Karte, Wert und Erklärung (`name + "_hinweis"`). | – | #74 (AK 3) |
| `umbrechen` | `beschriftung: ttk.Label` | `None` | Bricht den Text an der Breite des Labels um. | – | #74 (AK 9) |
| `Tabelle.__init__` | `eltern: Widget`, `name: str`, `spalten`, `zeilen: int`, `leer_text: str`, `namensspalte: str`, `mit_symbol: bool = False`, `auswahl: str = "browse"` | – | Liste mit Kopfzeile, Scrollleisten bei Bedarf und Leerhinweis. | – | #74 (AK 5, AK 8); E14 |
| `Tabelle.liste` | – | `ttk.Treeview` | Liefert die Liste für Auswahl und Ereignisse. | – | – |
| `Tabelle.zeilen_setzen` | `zeilen`, `symbole: Sequence[PhotoImage] = ()` | `None` | Ersetzt alle Zeilen in der gegebenen Reihenfolge; passt die Namensspalte an. | – | E21, E22 |
| `Fortschrittsbalken.__init__` | `eltern: Widget`, `name: str` | – | Balken als `Canvas`, füllt die Breite. | – | #74 (AK 4) |
| `Fortschrittsbalken.anzeigen` | `prozent: Optional[int]`, `erreicht: bool` | `None` | Ohne Ziel und bei 0 % keine Füllung; Füllung höchstens 100 %; grün bei erreichtem Ziel. | – | AC-04.6; E20 |

### Klasse `Navigation` (`oberflaeche/navigation.py`, *seit #74*)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `eltern: Widget`, `bereiche: ttk.Notebook`, `knoepfe: Sequence[Sequence[str]]` | – | Leiste links mit Logo, Namen, je Bereich einem Knopf (Text und Unterstreichung aus dem Reiter, Symbol) und dem Tastaturhinweis. Markiert den aktiven Bereich auch nach einem Wechsel per Tastatur (`<<NotebookTabChanged>>`). | – | #74 (AK 2, AK 10) |

Interne Attribute: `_bereiche: ttk.Notebook`, `_bilder: List[PhotoImage]`,
`_knoepfe: List[ttk.Button]`, `_markierungen: List[ttk.Frame]`.

## Paket `logik` – Anwendungslogik

### Klasse `ModulService` (`logik/module.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `modul_repository: ModulRepository` | – | Merkt das Repository in `_modul_repository`. | – | REQ-01 |
| `anlegen` | `name: str` | `None` | Prüft den Namen mit `module.modulname_pruefen` und speichert ihn bereinigt mit `ModulRepository.speichern`. | `ValueError` (leer, mehr als 50 Zeichen, doppelt) | REQ-01; E14 |
| `umbenennen` | `modul_id: int`, `neuer_name: str` | `None` | Prüft den neuen Namen mit `module.modulname_pruefen` und ändert ihn mit `ModulRepository.umbenennen`. | `ValueError` (leer, mehr als 50 Zeichen, doppelt, Modul nicht gefunden) | REQ-01; E14 |
| `alle_laden` | – | `List[Modul]` | Liefert alle Module in der Reihenfolge des Anlegens (`ModulRepository.alle_laden`). | – | REQ-01, REQ-03; E22 |

### Funktionsmodul `module` (`logik/module.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `modulname_pruefen` | `name: str` | `str` | Entfernt Leerzeichen am Anfang und Ende und gibt den bereinigten Namen zurück. | `ValueError` bei leerem Namen oder mehr als 50 Zeichen | REQ-01; E14, E19 |

### Klasse `AktivitaetService` (`logik/aktivitaeten.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `aktivitaet_repository: AktivitaetRepository`, `modul_repository: ModulRepository` | – | Merkt die Repositories in `_aktivitaet_repository` und `_modul_repository`. | – | REQ-02, REQ-03 |
| `eintragen` | `datum_eingabe: str`, `dauer_eingabe: str`, `kategorie: str`, `modul_id: Optional[int]`, `heute: date` | `date` | Prüft nacheinander Datum (`aktivitaeten.datum_pruefen`), Dauer (`aktivitaeten.dauer_pruefen`), Kategorie (gegen `aktivitaeten.KATEGORIEN`) und Modul: Bei „Lernen“ ist ein Modul Pflicht, bei anderen Kategorien ist keins erlaubt. Fehlt bei „Lernen“ die Modul-ID, unterscheidet er mit `ModulRepository.alle_laden()` zwischen fehlender Auswahl (AC-03.2) und leerer Modulliste (AC-03.3) (L-1). Speichert mit `AktivitaetRepository.speichern` und gibt danach das geprüfte Datum zurück (L-2). | `ValueError` (Datum, Dauer, Kategorie, fehlendes oder unzulässiges Modul, kein Modul vorhanden, Modul existiert nicht) | REQ-02, REQ-03; E3, E4, E12, E13, E18, E19 |
| `loeschen` | `aktivitaet_id: int` | `None` | Löscht eine Aktivität mit `AktivitaetRepository.loeschen`. Die Ansicht ruft die Methode erst nach der Bestätigung auf. | `ValueError`, wenn die Aktivität nicht existiert | REQ-07; E6 |

### Funktionsmodul `aktivitaeten` (`logik/aktivitaeten.py`, «utility»)

| Funktion / Konstante | Parameter (Typ) | Rückgabe / Typ | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `KATEGORIEN` | – | `Tuple[str, ...]` | `("Lernen", "Arbeit", "Freizeit", "Sonstiges")`, die vier festen Kategorien | – | REQ-02 (AC-02.6); E3 |
| `dauer_pruefen` | `eingabe: str` | `int` | Wandelt die Eingabe in ganze Minuten um und prüft den Bereich 1 bis 1440. | `ValueError` bei leerer Eingabe, Text, Dezimalzahl, Wert unter 1 oder über 1440 | REQ-02; E12, E19 |
| `datum_pruefen` | `eingabe: str`, `heute: date` | `date` | Wandelt eine Eingabe im Format `TT.MM.JJJJ` in ein Datum um und lehnt Tage nach `heute` ab. | `ValueError` bei leerem oder ungültigem Datum, falschem Format oder künftigem Tag | REQ-02; E13, E18 |

### Klasse `WochenzielService` (`logik/wochenziele.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `wochenziel_repository: WochenzielRepository` | – | Merkt das Repository in `_wochenziel_repository`. | – | REQ-04 |
| `festlegen` | `montag: date`, `stunden_eingabe: str` | `None` | Prüft, dass `montag` ein Montag ist, prüft die Eingabe mit `wochenziele.stunden_pruefen`, rechnet Stunden in Minuten um und legt das Ziel mit `WochenzielRepository.speichern` an oder ersetzt es. Andere Wochen bleiben unverändert. | `ValueError` bei ungültiger Eingabe oder wenn `montag` kein Montag ist | REQ-04; E9, E11, E15, E16 |
| `loeschen` | `montag: date` | `None` | Prüft, dass `montag` ein Montag ist, und löscht das Ziel der Woche mit `WochenzielRepository.loeschen`. | `ValueError`, wenn `montag` kein Montag ist | REQ-04; E9, E17 |

### Funktionsmodul `wochenziele` (`logik/wochenziele.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `stunden_pruefen` | `eingabe: str` | `int` | Entfernt Leerzeichen am Anfang und Ende und prüft auf eine ganze Zahl von 1 bis 168. Gibt die Stunden zurück. | `ValueError` bei leerer Eingabe, Text, Dezimalzahl, Wert unter 1 oder über 168 | REQ-04; E15, E19 |

### Klasse `WochenuebersichtService` (`logik/wochenauswertung.py`)

*Hinweis (08.12.2026):* Die Tabelle zeigt die geplante Schnittstelle nach #52. Seit #22
implementiert ist `__init__` nur mit `aktivitaet_repository` und `berechnen` ohne Ziel und
ohne Zielvergleich. Geplant für #52 sind `wochenziel_repository`, das Laden des Ziels mit
`WochenzielRepository.laden` und `fehlende_minuten_berechnen` (siehe „Seit #22“ im Stand
der Umsetzung oben). *Seit #52 (09.12.2026)* ist die Tabelle vollständig implementiert.

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `aktivitaet_repository: AktivitaetRepository`, `wochenziel_repository: WochenzielRepository` | – | Merkt die Repositories in `_aktivitaet_repository` und `_wochenziel_repository`. | – | REQ-04, REQ-05 |
| `berechnen` | `montag: date` | `Wochenuebersicht` | Bestimmt den Sonntag (Montag plus 6 Tage) und mit `kalenderwoche.kalenderwoche_bestimmen` die KW. Lädt mit dem `AktivitaetRepository` `lernzeit_je_modul`, `zeit_je_kategorie` und `im_zeitraum_laden` für Montag bis Sonntag und mit `WochenzielRepository.laden` das Ziel. Ergänzt fehlende Kategorien mit 0 in der Reihenfolge von `aktivitaeten.KATEGORIEN`; `lernzeit_minuten` ist die Zeit der Kategorie „Lernen“. Mit Ziel berechnet er `wochenauswertung.fehlende_minuten_berechnen`; das Ziel ist erreicht, wenn 0 Minuten fehlen. | `ValueError`, wenn `montag` kein Montag ist | REQ-04, REQ-05; E9, E10, E20, E21, E22 |

### Funktionsmodul `wochenauswertung` (`logik/wochenauswertung.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `fehlende_minuten_berechnen` | `lernzeit_minuten: int`, `ziel_minuten: int` | `int` | Liefert die noch fehlenden Minuten bis zum Ziel, mindestens 0 (AC-04.4). | – | REQ-04; E20 |

### Funktionsmodul `kalenderwoche` (`logik/kalenderwoche.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `wochenbeginn_bestimmen` | `datum: date` | `date` | Liefert den Montag der Kalenderwoche nach ISO 8601, zu der `datum` gehört. | – | REQ-04, REQ-05; E10 |
| `woche_wechseln` | `montag: date`, `anzahl_wochen: int` | `date` | Liefert den Montag der Woche, die `anzahl_wochen` vor (negativ) oder nach (positiv) der gegebenen Woche liegt. | – | REQ-05; E11 |
| `kalenderwoche_bestimmen` | `montag: date` | `Tuple[int, int]` | Liefert `(kw_jahr, kw_nummer)` nach ISO 8601, z. B. `(2026, 53)` für die Woche ab dem 28.12.2026 (AC-05.6). | – | REQ-05; E10 |

## Paket `speicherung` – Datenspeicherung (SQLite)

Jedes Repository erhält die Verbindung einmal im Konstruktor und greift auf genau eine
Tabelle zu ([Datenmodell](datenmodell.md)). Nur dieses Paket enthält SQL.

### Klasse `ModulRepository` (`speicherung/modul_repository.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `verbindung: Connection` | – | Merkt die Verbindung in `_verbindung`. | – | REQ-06 |
| `speichern` | `name: str` | `None` | Speichert ein neues Modul, wenn der Name frei ist. Prüfung und Einfügen laufen in einer Transaktion `BEGIN IMMEDIATE`. | `ValueError` (doppelt) | REQ-01, REQ-06; E14 |
| `umbenennen` | `modul_id: int`, `neuer_name: str` | `None` | Ändert den Namen eines Moduls, wenn der Name frei ist; ebenfalls in einer Transaktion `BEGIN IMMEDIATE`. | `ValueError` (doppelt, Modul nicht gefunden) | REQ-01; E14 |
| `alle_laden` | – | `List[Modul]` | Liefert alle Module, sortiert nach `modul_id` (Reihenfolge des Anlegens). | – | REQ-01, REQ-03; E22 |
| `_name_verfuegbar_pruefen` (intern) | `name: str`, `eigene_modul_id: Optional[int] = None` | `None` | Prüft mit `casefold()`, also unabhängig von Groß- und Kleinschreibung, ob ein anderes Modul den Namen schon hat. | `ValueError("Dieses Modul gibt es bereits.")` | REQ-01; E14 |

### Klasse `AktivitaetRepository` (`speicherung/aktivitaet_repository.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `verbindung: Connection` | – | Merkt die Verbindung in `_verbindung`. | – | REQ-06 |
| `speichern` | `datum: date`, `dauer_minuten: int`, `kategorie: str`, `modul_id: Optional[int]` | `None` | Speichert eine geprüfte Aktivität. | `ValueError`, wenn das Modul nicht existiert (T-4) | REQ-02, REQ-03, REQ-06 |
| `loeschen` | `aktivitaet_id: int` | `None` | Löscht eine Aktivität. | `ValueError`, wenn die Aktivität nicht existiert | REQ-07 |
| `im_zeitraum_laden` | `von: date`, `bis: date` | `List[Aktivitaet]` | Liefert die Aktivitäten im Zeitraum mit aktuellem Modulnamen, sortiert nach Datum und bei gleichem Datum nach der Reihenfolge des Eintragens. | – | REQ-02, REQ-05, REQ-07; E21; AC-01.4 |
| `lernzeit_je_modul` | `von: date`, `bis: date` | `List[Tuple[str, int]]` | Summiert die Minuten der Kategorie „Lernen“ je Modul im Zeitraum (Datenbankabfrage); nur Module mit Lernzeit. | – | REQ-05 (AC-05.1, AC-01.4); E22 |
| `zeit_je_kategorie` | `von: date`, `bis: date` | `Dict[str, int]` | Summiert die Minuten je Kategorie im Zeitraum (Datenbankabfrage); nur Kategorien mit Einträgen. | – | REQ-04, REQ-05 (AC-05.2) |

### Klasse `WochenzielRepository` (`speicherung/wochenziel_repository.py`)

| Methode | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `__init__` | `verbindung: Connection` | – | Merkt die Verbindung in `_verbindung`. | – | REQ-06 |
| `speichern` | `montag: date`, `ziel_minuten: int` | `None` | Legt das Ziel der Woche an oder ersetzt es. Das Montagsdatum ist der Schlüssel; je Woche gibt es höchstens ein Ziel. | – | REQ-04, REQ-06; E9, E16 |
| `laden` | `montag: date` | `Optional[int]` | Liefert das Ziel der Woche in Minuten oder `None`. | – | REQ-04, REQ-06 |
| `loeschen` | `montag: date` | `None` | Löscht das Ziel der Woche. Ist kein Ziel gespeichert, ändert sich nichts. | – | REQ-04; E9 |

### Funktionsmodul `datenbank` (`speicherung/datenbank.py`, «utility»)

| Funktion | Parameter (Typ) | Rückgabe | Verantwortung | Ausnahmen | REQ / Regeln |
|---|---|---|---|---|---|
| `verbindung_oeffnen` | `dateipfad: str` | `Connection` | Öffnet die SQLite-Datei und legt sie an, wenn sie fehlt. Schaltet danach die Fremdschlüsselprüfung ein ([Datenmodell](datenmodell.md#fremdschlüssel-nur-mit-pragma-foreign_keys--on)). | `sqlite3.Error` | REQ-06 |
| `tabellen_anlegen` | `verbindung: Connection` | `None` | Legt alle fehlenden Tabellen (`modul`, `aktivitaet`, `wochenziel`) nach dem [Datenmodell](datenmodell.md) an. | `sqlite3.Error` | REQ-06 (AC-06.2) |

## Datenobjekte (`src/datenobjekte.py`, «dataclass»)

Alle Felder sind öffentlich, aber nicht änderbar (`frozen=True`). Datenobjekte haben kein
Verhalten.

| Datenobjekt | Feld | Typ | Inhalt | Bezug |
|---|---|---|---|---|
| `Modul` | `modul_id` | `int` | Schlüssel des Moduls | REQ-01 |
| | `name` | `str` | Modulname ohne Leerzeichen am Rand | E14 |
| `Aktivitaet` | `aktivitaet_id` | `int` | Schlüssel des Eintrags | REQ-07 |
| | `datum` | `date` | Tag der Aktivität | REQ-02 |
| | `dauer_minuten` | `int` | Dauer in Minuten | E12 |
| | `kategorie` | `str` | eine der vier Kategorien | E3 |
| | `modul_id` | `Optional[int]` | Modul bei „Lernen“, sonst `None` | E4 |
| | `modulname` | `Optional[str]` | aktueller Modulname bei „Lernen“, sonst `None` | AC-01.4 |
| `Wochenuebersicht` | `montag`, `sonntag` | `date` | Datumsbereich der Woche | E10, E11 |
| | `kw_jahr`, `kw_nummer` | `int` | Kalenderwoche nach ISO 8601, z. B. 2026 und 53 | E10, AC-05.6 |
| | `lernzeit_je_modul` | `Tuple[Tuple[str, int], ...]` | Modulname und Minuten, nur Module mit Lernzeit in dieser Woche | AC-05.1, AC-01.4; E22 |
| | `zeit_je_kategorie` | `Tuple[Tuple[str, int], ...]` | Kategorie und Minuten für alle vier Kategorien, auch 0 | AC-05.2, AC-05.4 |
| | `lernzeit_minuten` | `int` | Minuten der Kategorie „Lernen“ | REQ-04, AC-04.5 |
| | `eintraege` | `Tuple[Aktivitaet, ...]` | Einträge der Woche, sortiert nach E21 | AC-02.1, AC-07.1; E21 |
| | `ziel_minuten` | `Optional[int]` | Wochenziel in Minuten oder `None` ohne Ziel | E9, AC-04.6 |
| | `fehlende_minuten` | `Optional[int]` | noch fehlende Minuten oder `None` ohne Ziel | AC-04.3, AC-04.4 |
| | `ziel_erreicht` | `Optional[bool]` | `True`, wenn das Ziel erreicht ist; `None` ohne Ziel | AC-04.4; E20 |

*Hinweis (08.12.2026):* Die Felder `ziel_minuten`, `fehlende_minuten` und `ziel_erreicht`
von `Wochenuebersicht` sind geplant und kommen mit #52; die übrigen Felder sind seit #22
implementiert. *Seit #52 (09.12.2026)* sind alle Felder implementiert.

Die Tabellendefinitionen, das Speicherformat des Datums und die Absicherung der
Eindeutigkeit je Woche legt das [Datenmodell](datenmodell.md) fest. Wie die Klassen bei
UC-01 und UC-02 zusammenwirken, zeigen die Sequenzdiagramme [Ablauf UC-01](ablauf-uc-01.md)
und [Ablauf UC-02](ablauf-uc-02.md).

## Schnittstellen im Komponentendiagramm

Das UML-Komponentendiagramm in der [Architekturübersicht](../architecture/uebersicht.md)
zeigt fünf Schnittstellen der Anwendungslogik und drei der Datenspeicherung. Sie bestehen
aus diesen Methoden und Funktionen:

| Schnittstelle | Angeboten von | Benötigt von | Methoden / Funktionen |
|---|---|---|---|
| Kalenderwoche | `kalenderwoche` | `Hauptfenster` | `wochenbeginn_bestimmen`, `woche_wechseln` |
| Modulverwaltung | `ModulService` | `ModulAnsicht`, `AktivitaetAnsicht` (Modulauswahl) | `anlegen`, `umbenennen`, `alle_laden` |
| Aktivitaetserfassung | `AktivitaetService` | `AktivitaetAnsicht` | `eintragen`, `loeschen`; dazu die Konstante `aktivitaeten.KATEGORIEN` |
| Wochenuebersicht | `WochenuebersichtService` | `Hauptfenster` | `berechnen` |
| Wochenziele | `WochenzielService` | `WochenzielAnsicht` | `festlegen`, `loeschen` |
| Moduldaten | `ModulRepository` | `ModulService`, `AktivitaetService` (L-1) | `speichern`, `umbenennen`, `alle_laden` |
| Aktivitaetsdaten | `AktivitaetRepository` | `AktivitaetService`, `WochenuebersichtService` | `speichern`, `loeschen`, `im_zeitraum_laden`, `lernzeit_je_modul`, `zeit_je_kategorie` |
| Wochenzieldaten | `WochenzielRepository` | `WochenzielService`, `WochenuebersichtService` | `speichern`, `laden`, `loeschen` |

*Hinweis (08.12.2026):* `WochenuebersichtService` nutzt die Schnittstelle Wochenzieldaten
erst ab #52; bis dahin nutzt er nur Aktivitaetsdaten. *Seit #52 (09.12.2026)* nutzt er
`laden` dieser Schnittstelle.

- `datenbank.verbindung_oeffnen` und `datenbank.tabellen_anlegen` gehören zu keiner
  Schnittstelle. Sie ruft nur `main` auf (S-7).
- Nicht Teil einer Schnittstelle zwischen den Komponenten sind die Prüf- und
  Rechenfunktionen `module.modulname_pruefen`, `aktivitaeten.dauer_pruefen`,
  `aktivitaeten.datum_pruefen`, `wochenziele.stunden_pruefen`,
  `wochenauswertung.fehlende_minuten_berechnen` und `kalenderwoche.kalenderwoche_bestimmen`.
  Die Services nutzen sie innerhalb der Anwendungslogik. Sie sind öffentlich, damit sie als
  Unit-Tests ohne Datenbank und ohne Fenster geprüft werden können.
- Die Schnittstelle Wochenuebersicht nutzt das `Hauptfenster`: Es ruft `berechnen` auf und
  gibt die `Wochenuebersicht` an die `WochenuebersichtAnsicht` weiter. Die Ansicht selbst
  braucht deshalb keine Schnittstelle der Anwendungslogik.

## Zuordnung der Anforderungen

| REQ | Oberfläche | Anwendungslogik | Speicherung |
|---|---|---|---|
| REQ-01 Modul anlegen und umbenennen | `ModulAnsicht` (`aktualisieren`, `_anlegen_klicken`, `_umbenennen_klicken`), `Hauptfenster.module_geaendert` | `ModulService` (`anlegen`, `umbenennen`, `alle_laden`), `module.modulname_pruefen` | `ModulRepository` (`speichern`, `umbenennen`, `alle_laden`, `_name_verfuegbar_pruefen`) |
| REQ-02 Aktivität eintragen | `AktivitaetAnsicht` (`_speichern_klicken`, `eintraege_anzeigen`), `Hauptfenster.woche_anzeigen` | `AktivitaetService.eintragen`, `aktivitaeten` (`KATEGORIEN`, `dauer_pruefen`, `datum_pruefen`), `kalenderwoche.wochenbeginn_bestimmen` | `AktivitaetRepository` (`speichern`, `im_zeitraum_laden`) |
| REQ-03 Lernaktivität einem Modul zuordnen | `AktivitaetAnsicht` (`module_aktualisieren`, `_speichern_klicken`) | `AktivitaetService.eintragen` (Modulpflicht), `ModulService.alle_laden` | `AktivitaetRepository.speichern`, `ModulRepository.alle_laden` (L-1) |
| REQ-04 Wochenlernziel festlegen und vergleichen | `WochenzielAnsicht` (`anzeigen`, `_speichern_klicken`, `_loeschen_klicken`), `WochenuebersichtAnsicht.anzeigen`, `dialoge.loeschen_bestaetigen`, `formatierung.stunden_text_erzeugen` | `WochenzielService` (`festlegen`, `loeschen`), `wochenziele.stunden_pruefen`, `WochenuebersichtService.berechnen`, `wochenauswertung.fehlende_minuten_berechnen` | `WochenzielRepository` (`speichern`, `laden`, `loeschen`), `AktivitaetRepository.zeit_je_kategorie` |
| REQ-05 Wochenübersicht anzeigen | `Hauptfenster` (`starten`, `woche_anzeigen`, `_woche_wechseln_klicken`), `WochenuebersichtAnsicht.anzeigen` | `WochenuebersichtService.berechnen`, `kalenderwoche` (`wochenbeginn_bestimmen`, `woche_wechseln`, `kalenderwoche_bestimmen`) | `AktivitaetRepository` (`lernzeit_je_modul`, `zeit_je_kategorie`, `im_zeitraum_laden`) |
| REQ-06 Daten dauerhaft speichern | – (`main.main`) | – | `datenbank` (`verbindung_oeffnen`, `tabellen_anlegen`), alle Repositories |
| REQ-07 Eintrag löschen | `AktivitaetAnsicht._loeschen_klicken`, `dialoge.loeschen_bestaetigen` | `AktivitaetService.loeschen` | `AktivitaetRepository.loeschen` |

Jede Anforderung ist mindestens einer Klasse der Anwendungslogik oder der Speicherung
zugeordnet. REQ-06 hat keine eigene Methode in der Anwendungslogik: Die dauerhafte
Speicherung entsteht durch die Repositories und den Start in `main`.

## Umbenennung gegenüber dem Stand vom 03.12.2026

Die vollständigen Tabellen des bisherigen Entwurfs (vier Module mit Funktionen) stehen in
der Git-Historie dieser Datei (Stand vor Issue #16). Die Tabelle zeigt, wo jede bisherige
Funktion im neuen Entwurf steht. **Fett** markierte Funktionen gibt es heute im Code unter
dem alten Namen; sie werden in Issue #49 umgebaut.

| Bisher (Stand 03.12.2026) | Neu (ADR-004, Klassendiagramm) |
|---|---|
| `main.main`, `main.DATENBANKDATEI` | `main.main`, `main.DATENBANKDATEI` (unverändert; erzeugt jetzt zusätzlich Repositories, Services und `Hauptfenster`) |
| `oberflaeche.starten(verbindung)` | `Hauptfenster.starten()`; die Verbindung entfällt (ersetzt S-1) |
| `oberflaeche._modul_anlegen_klicken` | `ModulAnsicht._anlegen_klicken` |
| `oberflaeche._modul_umbenennen_klicken` | `ModulAnsicht._umbenennen_klicken` |
| `oberflaeche._aktivitaet_speichern_klicken` | `AktivitaetAnsicht._speichern_klicken` |
| `oberflaeche._aktivitaet_loeschen_klicken` | `AktivitaetAnsicht._loeschen_klicken` |
| `oberflaeche._wochenziel_speichern_klicken` | `WochenzielAnsicht._speichern_klicken` |
| `oberflaeche._wochenziel_loeschen_klicken` | `WochenzielAnsicht._loeschen_klicken` |
| `oberflaeche._woche_wechseln_klicken` | `Hauptfenster._woche_wechseln_klicken` |
| `oberflaeche._wochenuebersicht_anzeigen` | `Hauptfenster.woche_anzeigen` und `WochenuebersichtAnsicht.anzeigen` |
| `oberflaeche._sicherheitsabfrage_zeigen` | `dialoge.loeschen_bestaetigen` |
| `oberflaeche._meldung_zeigen` | `dialoge.meldung_zeigen` |
| Modulvariablen `_verbindung`, `_angezeigter_montag` | entfällt bzw. `Hauptfenster._angezeigter_montag` (ersetzt S-6) |
| **`anwendungslogik.modulname_pruefen`** | `module.modulname_pruefen` |
| **`anwendungslogik.modul_anlegen`** | `ModulService.anlegen` |
| **`anwendungslogik.modul_umbenennen`** | `ModulService.umbenennen` |
| **`anwendungslogik.module_laden`** | `ModulService.alle_laden` (Rückgabe `List[Modul]` statt `List[Tuple[int, str]]`) |
| `anwendungslogik.dauer_pruefen`, `datum_pruefen`, `KATEGORIEN` | `aktivitaeten.dauer_pruefen`, `aktivitaeten.datum_pruefen`, `aktivitaeten.KATEGORIEN` |
| `anwendungslogik.aktivitaet_eintragen` | `AktivitaetService.eintragen` |
| `anwendungslogik.aktivitaet_loeschen` | `AktivitaetService.loeschen` |
| `anwendungslogik.wochenbeginn_bestimmen`, `woche_wechseln` | `kalenderwoche.wochenbeginn_bestimmen`, `kalenderwoche.woche_wechseln` |
| Teil von `anwendungslogik.wochenuebersicht_berechnen` (KW bestimmen) | `kalenderwoche.kalenderwoche_bestimmen` |
| `anwendungslogik.wochenziel_pruefen` | `wochenziele.stunden_pruefen` |
| `anwendungslogik.wochenziel_festlegen`, `wochenziel_loeschen` | `WochenzielService.festlegen`, `WochenzielService.loeschen` |
| `anwendungslogik.fehlende_minuten_berechnen` | `wochenauswertung.fehlende_minuten_berechnen` |
| `anwendungslogik.wochenuebersicht_berechnen` (Rückgabe `dict`) | `WochenuebersichtService.berechnen` (Rückgabe `Wochenuebersicht`, ersetzt S-4); Schlüssel `lernzeit_gesamt` → Feld `lernzeit_minuten`, `aktivitaeten` → `eintraege` |
| `anwendungslogik.stunden_text_erzeugen` | `formatierung.stunden_text_erzeugen` (jetzt in der Oberfläche) |
| `speicherung.verbindung_oeffnen`, `tabellen_anlegen` | `datenbank.verbindung_oeffnen`, `datenbank.tabellen_anlegen` |
| **`speicherung.modultabelle_anlegen`** | Teil von `datenbank.tabellen_anlegen` |
| **`speicherung._modulname_verfuegbar_pruefen`** | `ModulRepository._name_verfuegbar_pruefen` |
| **`speicherung.modul_speichern`** | `ModulRepository.speichern` |
| **`speicherung.modulname_aendern`** | `ModulRepository.umbenennen` |
| **`speicherung.module_laden`** | `ModulRepository.alle_laden` |
| `speicherung.aktivitaet_speichern`, `aktivitaet_loeschen` | `AktivitaetRepository.speichern`, `AktivitaetRepository.loeschen` |
| `speicherung.aktivitaeten_laden` | `AktivitaetRepository.im_zeitraum_laden` |
| `speicherung.lernzeit_je_modul_laden`, `zeit_je_kategorie_laden` | `AktivitaetRepository.lernzeit_je_modul`, `AktivitaetRepository.zeit_je_kategorie` |
| `speicherung.wochenziel_speichern`, `wochenziel_laden`, `wochenziel_loeschen` | `WochenzielRepository.speichern`, `laden`, `loeschen` |
| Neu, ohne Vorgänger | `Hauptfenster.module_geaendert`, `ModulAnsicht.aktualisieren`, `AktivitaetAnsicht.module_aktualisieren`, `AktivitaetAnsicht.eintraege_anzeigen`, `WochenzielAnsicht.anzeigen`, `formatierung.datum_text_erzeugen` |

## Entwurfsentscheidungen (bestätigt am 03.12.2026)

Die folgenden Entscheidungen gingen aus Vorschlägen des Entwurfs vom 03.12.2026 hervor. Ich
habe sie am 03.12.2026 bestätigt. Die IDs und der ursprüngliche Text bleiben unverändert;
die letzte Spalte zeigt den Stand nach ADR-004 (05.12.2026).

| Nr. | Entscheidung | Begründung | Stand nach ADR-004 |
|---|---|---|---|
| S-1 | Die Datenbankverbindung `verbindung: Connection` wird als Parameter durch Oberfläche und Anwendungslogik bis zur Speicherung weitergereicht. | So arbeiten die bereits implementierten Funktionen `modul_anlegen`, `modul_umbenennen` und `module_laden`. Die Oberfläche benutzt die Verbindung nicht selbst, sie reicht sie nur weiter. | **Ersetzt durch ADR-004 (Regel 2):** Die Repositories erhalten die Verbindung im Konstruktor; Oberfläche und Services kennen keine Verbindung. Der heutige Code arbeitet bis #49 noch nach S-1. |
| S-2 | Das Datum wird als Text im Format `TT.MM.JJJJ` eingegeben und in der Anwendungslogik geprüft (`datum_pruefen`). | Tkinter hat kein eingebautes Datumsfeld; die Prüfung in der Logik ist ohne Fenster testbar. | **Gilt weiter**, mit `aktivitaeten.datum_pruefen`. |
| S-3 | Funktionen, deren Ergebnis vom aktuellen Datum abhängt, erhalten `heute: date` als Parameter (`datum_pruefen`, `aktivitaet_eintragen`). | Tests können ein festes Datum übergeben, z. B. den 13.11.2026 aus AC-02.5. | **Gilt weiter**, mit `aktivitaeten.datum_pruefen` und `AktivitaetService.eintragen`. `Hauptfenster` und `AktivitaetAnsicht` erhalten dafür `heute_liefern: Callable[[], date]`. |
| S-4 | Die Wochenübersicht ist ein Wörterbuch (`dict`) mit den oben dokumentierten festen Schlüsseln. | Keine zusätzliche Klasse; die Schlüssel sind festgelegt. | **Ersetzt durch ADR-004 (Regel 5):** Datenobjekt `Wochenuebersicht`. |
| S-5 | Die Datenbankdatei heißt `lernzeit.db` und liegt im Projektstammverzeichnis, also in dem Ordner, der `src/` und `tests/` enthält. Der Pfad hängt nicht vom aktuellen Arbeitsverzeichnis ab: `src/main.py` bestimmt ihn aus seinem eigenen Speicherort, z. B. mit `pathlib.Path(__file__).resolve().parent.parent / DATENBANKDATEI`. Programmcode dafür wird erst bei der Umsetzung geschrieben. | Der Speicherort ist eindeutig, auch wenn das Programm aus einem anderen Ordner gestartet wird. `*.db` ist bereits in `.gitignore` ausgeschlossen. | **Gilt weiter.** |
| S-6 | Die Oberfläche hält den notwendigen Zustand (Verbindung und angezeigte Woche) in zwei Modulvariablen. | Tkinter-Ereignisfunktionen erhalten keine eigenen Parameter; ohne Klassen ist das der einfachste Weg. | **Ersetzt durch ADR-004 (Regel 2):** Der Zustand liegt in internen Attributen, z. B. `Hauptfenster._angezeigter_montag`; eine Verbindung hält die Oberfläche nicht. |
| S-7 | `main.py` ruft die Speicherfunktionen `verbindung_oeffnen` und `tabellen_anlegen` direkt zur Initialisierung auf. Die Benutzeroberfläche greift weiterhin nicht direkt auf die Speicherung zu. | `main.py` gehört zu keiner der drei Schichten; die Aufrufrichtung zwischen Oberfläche, Logik und Speicherung bleibt erhalten (ADR-002). | **Gilt weiter**, mit `datenbank.verbindung_oeffnen` und `datenbank.tabellen_anlegen`. |

## Entwurfsänderungen nach Paket 6 (entschieden am 03.12.2026)

Beim Erstellen der Sequenzdiagramme ([Ablauf UC-01](ablauf-uc-01.md)) sind zwei Lücken
aufgefallen. Ich habe sie am 03.12.2026 nach Prüfung mit ChatGPT entschieden. Der Text der
Entscheidungen bleibt unverändert; die letzte Spalte zeigt die Umsetzung nach ADR-004.

| Nr. | Entscheidung | Begründung | Umsetzung nach ADR-004 (05.12.2026) |
|---|---|---|---|
| L-1 | Fehlt bei „Lernen“ die Modul-ID, ruft `aktivitaet_eintragen` die vorhandene Funktion `module_laden` der Speicherung auf. So unterscheidet sie zwischen fehlender Auswahl (AC-03.2) und leerer Modulliste (AC-03.3). | Die Funktion gehört schon zur Schnittstelle „Moduldaten“; es ist keine zusätzliche öffentliche Funktion nötig. Die Regel bleibt in der Anwendungslogik (ADR-002). | `AktivitaetService.eintragen` ruft `ModulRepository.alle_laden()` auf. Dafür hält der `AktivitaetService` das `ModulRepository` als Attribut. |
| L-2 | `aktivitaet_eintragen` gibt nach erfolgreicher Speicherung das geprüfte Datum zurück (`date` statt bisher `None`). Die Oberfläche bestimmt daraus mit `wochenbeginn_bestimmen` den Montag, setzt `_angezeigter_montag` und zeigt die Wochenübersicht dieser Woche an. Bei einem Fehler bleibt die angezeigte Woche unverändert. | Liegt das Datum des Eintrags nicht in der angezeigten Woche, wäre der neue Eintrag sonst erst nach einem Wochenwechsel sichtbar. Die Oberfläche kennt das geprüfte Datum nicht, weil die Eingabe erst in der Anwendungslogik geprüft wird (S-2). | `AktivitaetService.eintragen` gibt `date` zurück. Die `AktivitaetAnsicht` ruft damit `woche_anzeigen(datum)` auf; dahinter steht `Hauptfenster.woche_anzeigen`, das mit `kalenderwoche.wochenbeginn_bestimmen` den Montag bestimmt und `_angezeigter_montag` setzt. |

Die Akzeptanzkriterien wurden durch L-1 und L-2 nicht geändert. Der Wechsel zur Woche des
Eintrags ist inzwischen als Entscheidung E23 in den
[Anforderungen](../requirements/anforderungen.md) und in der Nachbedingung von
[UC-01](../requirements/use-cases.md#uc-01--aktivität-eintragen) festgehalten.

## Änderungen

- **03.12.2026 (Paket 3, Issues #15 und #16):** Erste Fassung mit den öffentlichen Funktionen
  der vier Python-Module nach ADR-002; Entscheidungen S-1 bis S-7 bestätigt.
- **03.12.2026 (Paket 6):** Rückgabetyp von `aktivitaet_eintragen` und Anzeige nach dem
  Speichern geändert (L-1, L-2).
- **05.12.2026 (Issue #16):** Nach [ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md)
  und dem [Klassendiagramm](klassendiagramm.md) (Issue #15) neu gegliedert nach Ansichten,
  Services, Repositories, Funktionsmodulen und Datenobjekten. Keine Verbindung mehr durch
  Oberfläche und Services. S-1, S-4 und S-6 als „ersetzt durch ADR-004“ markiert; L-1 und
  L-2 den neuen Klassen zugeordnet. Die bisherigen Funktionstabellen sind durch die
  [Umbenennungstabelle](#umbenennung-gegenüber-dem-stand-vom-03122026) ersetzt und in der
  Git-Historie erhalten. Die Status-Spalte entfällt, weil alle Elemente geplant sind.
- **06.12.2026 (Issue #49):** „Stand der Umsetzung“ ergänzt: Modulverwaltung nach ADR-004
  implementiert, mit den Einschränkungen Längengrenze (#8) und Tabellendefinition (#23).
  Die Methoden, Parameter und Rückgaben sind unverändert. In der Umbenennungstabelle
  beschreibt der Hinweis „gibt es heute im Code unter dem alten Namen“ den Stand vor
  #49.
- **06.12.2026 (Issue #8):** „Stand der Umsetzung“ ergänzt: Längengrenze in
  `modulname_pruefen` umgesetzt. Methoden, Parameter, Rückgaben und Ausnahmen sind
  unverändert; die Ausnahme „mehr als 50 Zeichen“ stand schon im Entwurf.
- **06.12.2026 (Issue #23):** „Stand der Umsetzung“ ergänzt: `datenbank.verbindung_oeffnen`
  und das vollständige `datenbank.tabellen_anlegen` umgesetzt; `main` weiterhin geplant.
  Parameter, Rückgaben und Ausnahmen des Funktionsmoduls `datenbank` sind unverändert.
- **06.12.2026 (Issue #50):** „Stand der Umsetzung“ ergänzt: `aktivitaeten.dauer_pruefen`
  und `aktivitaeten.datum_pruefen` umgesetzt; die im Ablauf UC-01 offen gelassenen
  Meldungstexte für Dauer und Datum festgelegt. Parameter, Rückgaben und Ausnahmen sind
  unverändert; `KATEGORIEN` und `AktivitaetService` weiterhin geplant.
- **06.12.2026 (Issue #51):** „Stand der Umsetzung“ ergänzt: Funktionsmodul
  `kalenderwoche` vollständig umgesetzt. Parameter, Rückgaben und Ausnahmen sind
  unverändert.
- **07.12.2026 (Issue #19):** „Stand der Umsetzung“ ergänzt: `KATEGORIEN`,
  `AktivitaetService.eintragen` und `AktivitaetRepository.speichern` umgesetzt; T-4 als
  Vorabprüfung; Meldungstexte für Kategorie und Modul festgelegt. Parameter, Rückgaben und
  Ausnahmen sind unverändert. Am selben Tag die bestätigte Umsetzung von T-4 auch unter
  „Grundsätze“, Punkt 7, nachgetragen.
- **07.12.2026 (Issue #24):** „Stand der Umsetzung“ ergänzt: `AktivitaetService.loeschen`
  und `AktivitaetRepository.loeschen` umgesetzt; Meldungstext für eine unbekannte ID
  festgelegt. Parameter, Rückgaben und Ausnahmen sind unverändert.
- **07.12.2026 (Issue #21):** „Stand der Umsetzung“ ergänzt: `WochenzielService`,
  `wochenziele.stunden_pruefen` und `WochenzielRepository` umgesetzt; `INSERT OR REPLACE`,
  die interne Montagsprüfung `_montag_pruefen` und vier Meldungstexte als Vorschlag
  eingetragen. Parameter, Rückgaben und Ausnahmen sind unverändert. Am selben Tag meine
  Entscheidungen zu `INSERT OR REPLACE` und zur Montagsprüfung eingetragen; die
  Meldungstexte waren zunächst noch nicht bestätigt. Danach die Bestätigung der vier
  Meldungstexte eingetragen.
- **08.12.2026 (Issue #22):** „Stand der Umsetzung“ ergänzt: `Aktivitaet`,
  `Wochenuebersicht` ohne die Felder des Zielvergleichs, die drei Lesemethoden des
  `AktivitaetRepository` und `WochenuebersichtService.berechnen` mit nur dem
  `aktivitaet_repository` im Konstruktor bis #52; Reihenfolge von `lernzeit_je_modul` als
  Vorschlag eingetragen. Die geplanten Signaturen unten sind unverändert. Am selben Tag
  die Bestätigung der Reihenfolge und der Abgrenzung zu #52 eingetragen. Danach den
  überholten Vermerk „Bestätigung steht aus“ entfernt und bei der Klasse
  `WochenuebersichtService`, den Feldern von `Wochenuebersicht` und der Schnittstelle
  Wochenzieldaten je einen Hinweis ergänzt, dass der Zielvergleich geplant ist (#52). Die
  Tabellen selbst sind unverändert. Danach zeitliche Unstimmigkeiten am Code geprüft und
  korrigiert: Die Kennzeichnung im Kopf („Überwiegend geplant“) durch den Stand vom
  08.12.2026 ersetzt; in den Absätzen zu #50 und #19 die damals geplanten Teile als
  damaligen Stand gekennzeichnet und ergänzt, seit welchem Issue sie implementiert sind;
  im Absatz zu #51 die Montagsprüfung in `WochenuebersichtService.berechnen` (*seit #22*)
  ergänzt; beim Punkt zu `_montag_pruefen` die Umsetzung seit #22 vermerkt; nach dem
  Stand der Umsetzung die am 08.12.2026 noch geplanten Teile aufgezählt. Methoden,
  Parameter, Rückgaben und Ausnahmen in den Tabellen sind unverändert.
- **09.12.2026 (Issue #52):** „Stand der Umsetzung“ ergänzt: Zielvergleich mit
  `wochenziel_repository`, `WochenzielRepository.laden` in `berechnen`,
  `fehlende_minuten_berechnen` und den drei Feldern von `Wochenuebersicht` umgesetzt.
  Kopf, die Aufzählung der geplanten Teile und die drei Hinweise vom 08.12.2026 um den
  Stand seit #52 ergänzt; der bisherige Wortlaut bleibt stehen. Methoden, Parameter,
  Rückgaben und Ausnahmen in den Tabellen sind unverändert.
- **09.12.2026 (Issue #25):** Kopf, Kennzeichnung und Aufzählung der geplanten Teile um
  den Stand seit #25 ergänzt; neuer Absatz „Stand seit #25“ mit den bis #26 fehlenden
  Teilen und den Entscheidungen der Darstellung, die der Entwurf nicht festlegt
  (Erfolgszeile, Vorbelegung des Datums, gesperrte Modulauswahl, Meldung ohne Auswahl
  beim Umbenennen). Methoden, Parameter, Rückgaben und Ausnahmen in den Tabellen sind
  unverändert; sie beschreiben weiterhin die Zielarchitektur.
- **09.12.2026 (Issue #25, persönliche Prüfung):** Die Gestaltungsentscheidungen von #25
  als funktionale Grundlage von mir akzeptiert; eine einheitliche gestalterische
  Überarbeitung ist nach #26 vorgesehen. Der Vermerk „Bestätigung durch mich offen“ ist
  als früherer Stand gekennzeichnet.
- **09.12.2026 (Issue #26):** Kopf um den Stand seit #26 und eine Lesehilfe ergänzt
  (gültig sind die Tabellen ab „Grundsätze“ mit den Abweichungen „Stand seit #26“; die
  früheren Stände sind historisch). Die Tabelle „Stand seit #25“ als „gilt bis #26“
  gekennzeichnet. Neuer Absatz „Stand seit #26“ mit den Abweichungen der Umsetzung
  (Woche im Konstruktor, kein Attribut `_heute_liefern`, Wochenleiste im `Hauptfenster`,
  zwei neue Funktionen in `formatierung`, gesperrte Schaltfläche „Ziel löschen“, Meldungen
  beim Löschen), dem Quellenkonflikt Minuten/Stunden und den Entscheidungen der
  Darstellung. In den Tabellen `starten` und `_heute_liefern` mit „seit #26“ vermerkt und
  `ziel_text_erzeugen` und `woche_text_erzeugen` ergänzt; sonst sind Methoden, Parameter,
  Rückgaben und Ausnahmen unverändert.
- **09.12.2026 (Issue #26, nach der Prüfung durch ChatGPT und mich):** Abweichungen,
  Darstellungsentscheidungen und die Zeitdarstellung nach den Akzeptanzkriterien als von
  mir akzeptiert vermerkt; Punkte für die spätere Designüberarbeitung ergänzt (Scrollleisten
  der Summenlisten, lange Modulnamen, Bedienbarkeit bei kleiner Fenstergröße).
- **10.12.2026 (Issue #74):** Absatz „Stand seit #74“ mit den Änderungen der Gestaltung
  ergänzt; neue Abschnitte zu `gestaltung`, `bausteine` und `Navigation`; in den Tabellen
  `formatierung.kennzahl_text_erzeugen`, `formatierung.fortschritt_prozent_berechnen` und
  `WochenuebersichtAnsicht.zielbereich` mit „seit #74“ ergänzt. Die drei Punkte für die
  Designüberarbeitung als umgesetzt vermerkt. Fachliche Schnittstellen unverändert.
- **16.12.2026 (Issue #74, Bestätigung):** Im Absatz „Stand seit #74“ meine Bestätigung
  der sieben Zeilen ohne Änderung vermerkt; der Vermerk „Bestätigung durch mich offen“
  bleibt als Verlauf. Schnittstellen unverändert.
