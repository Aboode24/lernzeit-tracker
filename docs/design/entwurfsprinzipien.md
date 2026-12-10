# Entwurfsprinzipien und Muster

**Stand:** 05.12.2026 (Issue #16); Belege aus dem Code am 06.12.2026 nach dem Umbau der
Modulverwaltung ergänzt (Issue #49), Stand von `datenbank` nach Issue #23 und der
Prüffunktionen für Dauer und Datum nach Issue #50 sowie der Kalenderwochen nach Issue #51
nachgetragen; am 07.12.2026 der Stand nach den Issues #19, #24 und #21 und am 08.12.2026
nach Issue #22. Am 08.12.2026 sind alle Belege am Code geprüft und auf den Stand vom
08.12.2026 gebracht. Am 09.12.2026 der Stand nach Issue #52 (Zielvergleich) nachgetragen,
am selben Tag der Stand nach Issue #25 (`main`, Oberfläche für Module und Eintragen) und
nach Issue #26 (Oberfläche für Wochenübersicht, Wochenziel und Löschen). Am 10.12.2026
der Stand nach Issue #74 (Gestaltung der Oberfläche) nachgetragen.
Grundlage sind
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md), das
[UML-Klassendiagramm](klassendiagramm.md) und der [Schnittstellenentwurf](schnittstellen.md).
Die Fassung vom 03.12.2026 mit vier Python-Modulen nach ADR-002 steht in der Git-Historie
(siehe [Änderungen](#änderungen)).

Dieses Dokument erläutert, welche Entwurfsprinzipien der Lernzeit-Tracker anwendet und
welches Muster er verwendet. Grundlage sind Kursbuch Kap. 4.1 (S. 135–140) und die Folien
04-design zu Designprinzipien. Die Aufgabenstellung verlangt dafür eine kurze Erläuterung im
Detailentwurf.

**Wichtig zum Stand:** Seit dem Umbau am 06.12.2026 (Issue #49) ist die Modulverwaltung
nach ADR-004 implementiert; die mit *seit #…* markierten Teile sind danach hinzugekommen
(Stand 09.12.2026; bis 08.12.2026 ohne #52):

- `ModulService` und `modulname_pruefen` in `src/logik/module.py` (die Längengrenze
  von 50 Zeichen seit #8);
- `ModulRepository` in `src/speicherung/modul_repository.py`;
- `tabellen_anlegen` in `src/speicherung/datenbank.py`, bis #23 nur für die Tabelle
  `modul`, seit #23 für alle drei Tabellen, dazu `verbindung_oeffnen`;
- das Datenobjekt `Modul` in `src/datenobjekte.py`; *seit #22* auch `Aktivitaet` und
  `Wochenuebersicht`, diese noch ohne die Felder des Zielvergleichs; *seit #52* mit
  allen Feldern;
- *seit #50* die reinen Prüffunktionen `dauer_pruefen` und `datum_pruefen` in
  `src/logik/aktivitaeten.py`;
- *seit #51* das Funktionsmodul `kalenderwoche` in `src/logik/kalenderwoche.py`;
- *seit #19* `KATEGORIEN` und `AktivitaetService.eintragen` in
  `src/logik/aktivitaeten.py` sowie `AktivitaetRepository.speichern` in
  `src/speicherung/aktivitaet_repository.py`;
- *seit #24* `AktivitaetService.loeschen` und `AktivitaetRepository.loeschen`;
- *seit #21* `WochenzielService` und `stunden_pruefen` in `src/logik/wochenziele.py` sowie
  `WochenzielRepository` in `src/speicherung/wochenziel_repository.py`;
- *seit #22* `WochenuebersichtService.berechnen` in `src/logik/wochenauswertung.py` und die
  lesenden Methoden `im_zeitraum_laden`, `lernzeit_je_modul` und `zeit_je_kategorie` des
  `AktivitaetRepository`;
- *seit #52* der Zielvergleich: `fehlende_minuten_berechnen` in
  `src/logik/wochenauswertung.py`, der Parameter `wochenziel_repository` des
  `WochenuebersichtService` und die Felder `ziel_minuten`, `fehlende_minuten` und
  `ziel_erreicht` von `Wochenuebersicht`;
- *seit #25* `src/main.py` und im Paket `src/oberflaeche/` `Hauptfenster`,
  `ModulAnsicht`, `AktivitaetAnsicht`, `dialoge.meldung_zeigen` und
  `formatierung.datum_text_erzeugen`, noch ohne die Teile für #26;
- *seit #26* die übrige Oberfläche: `WochenzielAnsicht`, `WochenuebersichtAnsicht`, Liste
  und Löschen in der `AktivitaetAnsicht`, Woche und Wochenwechsel im `Hauptfenster`,
  `dialoge.loeschen_bestaetigen` und `formatierung.stunden_text_erzeugen` (dazu
  `ziel_text_erzeugen` und `woche_text_erzeugen`);
- *seit #74* die Gestaltung der Oberfläche: `gestaltung`, `bausteine` (mit `Tabelle` und
  `Fortschrittsbalken`) und `Navigation` in `src/oberflaeche/`, dazu
  `formatierung.kennzahl_text_erzeugen` und `formatierung.fortschritt_prozent_berechnen`.

Alles andere aus dem Entwurf ist **geplant** (Stand 08.12.2026): die Oberfläche (#25, #26),
`main` und der Zielvergleich (#52), also `wochenauswertung.fehlende_minuten_berechnen`, der
Parameter `wochenziel_repository` des `WochenuebersichtService` und die Felder
`ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` von `Wochenuebersicht`. *Seit #52
(09.12.2026)* sind nur noch die Oberfläche (#25, #26) und `main` geplant. *Seit #25
(09.12.2026)* sind nur noch die Teile der Oberfläche für #26 geplant (Wochenübersicht,
Liste der Einträge, Wochenwechsel, Wochenziel, Löschen). *Seit #26 (09.12.2026)* ist
nichts mehr geplant. Bis
08.12.2026 stand hier: „Dazu gehören die Oberfläche, `main`, das Lesen von Aktivitäten
(*bis #24* auch das Löschen), *bis #21* die Wochenziele, der Zielvergleich und die
Wochenübersicht.“ Bis #49 lag die Modulverwaltung als Funktionen in
`src/anwendungslogik.py` und `src/speicherung.py`.

Jeder Abschnitt trennt deshalb:

- **Im Entwurf (geplant):** wie das Prinzip im Klassendiagramm umgesetzt ist. Für die noch
  nicht implementierten Teile ist das ein Ziel, kein Nachweis.
- **Im heutigen Code (seit #49):** ein Beleg aus der implementierten Modulverwaltung. Seit
  08.12.2026 ergänzen Belege aus #19, #21, #22 und #24 diese Abschnitte; sie sind mit
  *Seit #…* gekennzeichnet.
- **Stand vor #49 (historisch):** der frühere Beleg aus den Funktionen nach ADR-002.
- **Grenzen:** wo das Prinzip nicht oder nur teilweise erfüllt ist.

## Überblick

| Prinzip | Kurz | Im Entwurf (geplant) | Im heutigen Code (seit #49, Modulverwaltung; ergänzt am 08.12.2026) |
|---|---|---|---|
| [Single Responsibility (SRP)](#single-responsibility-principle-srp) | Ein Grund für Änderungen je Klasse oder Funktion | eine Aufgabe je Ansicht, Service, Repository und Funktionsmodul | `ModulService`, `ModulRepository`, `modulname_pruefen`, `tabellen_anlegen` mit je einer Aufgabe; *seit #19 bis #22* ebenso die übrigen Services, Repositories und Prüffunktionen |
| [Separation of Concerns](#separation-of-concerns) | Oberfläche, Regeln und Datenzugriff getrennt | drei Pakete, SQL nur in Repositories, Tkinter nur in `oberflaeche` | Pakete `logik` und `speicherung` getrennt, SQL nur in `speicherung` (*seit #21* vier Dateien); Oberfläche fehlt noch |
| [Hohe Kohäsion](#hohe-kohäsion) | Was zusammengehört, steht zusammen | je fachlicher Einheit eine Zeile Ansicht – Service – Repository | `modul_repository.py` nur für die Tabelle `modul`, `logik/module.py` nur für Modulregeln; *seit #19 bis #22* je Einheit eine Datei in `logik` und `speicherung` |
| [Lose Kopplung](#lose-kopplung) | Wenige Abhängigkeiten, nur nach unten | Abhängigkeiten über den Konstruktor, Oberfläche ohne Datenbank | Repository und Verbindung über den Konstruktor; Importe nur nach unten, geprüft mit TC-I-ARC-01 |
| [Information Hiding](#information-hiding) | Innere Details bleiben verborgen | interne Attribute, SQL nur im Repository, Datenobjekte | interne Attribute `_verbindung`, `_modul_repository`; Datenobjekt `Modul` statt Tupel; *seit #22* auch `Aktivitaet` und `Wochenuebersicht` |
| [DRY](#dry--dont-repeat-yourself) | Jede Regel an einer Stelle | eine Prüffunktion je Regel, `KATEGORIEN` als einzige Quelle | Namensprüfung und Doppelprüfung je einmal; *seit #19* `KATEGORIEN` als einzige Quelle in Python |
| [KISS](#kiss--keep-it-simple-stupid) | So einfach wie möglich | keine Vererbung, keine Interfaces, nur Standardbibliothek | zwei Klassen ohne Vererbung, ein Datenobjekt, nur Standardbibliothek (Stand #49, historisch); *am 08.12.2026* sieben Klassen ohne Vererbung, drei Datenobjekte, weiterhin nur Standardbibliothek |

Die Abstraktion, ein weiteres Prinzip der Folien, ist nicht eigens aufgeführt. Sie zeigt
sich in den Schnittstellen: `ModulService.alle_laden()` liefert eine Liste von
`Modul`-Objekten, ohne dass die Ansicht die SQL-Abfrage oder die Tabelle kennt.

## Verwendetes Muster: Drei-Schichten-Architektur, verfeinert nach ADR-004

Der Lernzeit-Tracker folgt der Schichtenarchitektur aus Kursbuch Kap. 3.3.3 (S. 94–97)
mit drei Schichten ([ADR-002](../architecture/adr-002-schichtenarchitektur.md)). ADR-004
verfeinert jede Schicht zu einem Paket mit Klassen und Funktionsmodulen:

| Schicht im Kursbuch | Paket | Inhalt (Entwurf) | Heute im Code (seit #49; Stand 08.12.2026) |
|---|---|---|---|
| Presentation Layer | `src/oberflaeche/` | `Hauptfenster`, vier Ansichten, `dialoge`, `formatierung` | fehlt noch (geplant, #25, #26); *seit #25* `hauptfenster.py`, `modul_ansicht.py`, `aktivitaet_ansicht.py`, `dialoge.py` (`meldung_zeigen`) und `formatierung.py` (`datum_text_erzeugen`); `WochenzielAnsicht`, `WochenuebersichtAnsicht` und die übrigen Teile geplant (#26); *seit #26* vollständig, auch `wochenziel_ansicht.py` und `wochenuebersicht_ansicht.py` |
| Business Logic Layer | `src/logik/` | vier Services, `module`, `aktivitaeten`, `wochenziele`, `wochenauswertung`, `kalenderwoche` | `logik/module.py` mit `ModulService` und `modulname_pruefen` (Teil von REQ-01); seit #50 `logik/aktivitaeten.py` mit `dauer_pruefen` und `datum_pruefen` (Teil von REQ-02); seit #51 `logik/kalenderwoche.py` (REQ-05.1); seit #19 in `logik/aktivitaeten.py` auch `KATEGORIEN` und `AktivitaetService` (`eintragen`; `loeschen` seit #24); seit #21 `logik/wochenziele.py` mit `WochenzielService` und `stunden_pruefen`; seit #22 `logik/wochenauswertung.py` mit `WochenuebersichtService` (ohne Zielvergleich, #52 geplant; *seit #52* mit Zielvergleich und `fehlende_minuten_berechnen`); bis #49 `src/anwendungslogik.py` |
| Data Access Layer | `src/speicherung/` | drei Repositories, `datenbank` | `ModulRepository` und `datenbank` (`verbindung_oeffnen`, `tabellen_anlegen` für alle drei Tabellen seit #23; davor nur Tabelle `modul`); seit #19 `AktivitaetRepository` (`speichern`; `loeschen` seit #24; `im_zeitraum_laden`, `lernzeit_je_modul`, `zeit_je_kategorie` seit #22); seit #21 `WochenzielRepository` (`speichern`, `laden`, `loeschen`); bis #49 `src/speicherung.py` |

- **Regel:** Ansichten rufen Services auf, Services rufen Repositories auf. Die Oberfläche
  importiert weder `speicherung` noch `sqlite3` (ADR-004, Regel 1; NFR-05).
- **Neutral:** `src/datenobjekte.py` mit `Modul`, `Aktivitaet` und `Wochenuebersicht` dürfen
  alle Schichten nutzen (ADR-004, Regel 5). *Bis #22* war nur `Modul` (#49) implementiert;
  *seit #22* sind es alle drei, `Wochenuebersicht` noch ohne die Felder des Zielvergleichs
  (#52). *Seit #52* hat `Wochenuebersicht` alle Felder.
- **Startmodul:** `src/main.py` gehört zu keiner Schicht. Es öffnet die Datenbank, erzeugt
  Repositories, Services und `Hauptfenster` und verbindet sie (S-7). `main` ist noch
  geplant. *Seit #25* ist es implementiert, bis #26 ohne Wochenziel und Wochenübersicht.
  *Seit #26* erzeugt es alle drei Repositories und alle vier Services.
- **Darstellung:** [Komponentendiagramm](../architecture/uebersicht.md#komponentendiagramm)
  und [Klassendiagramm](klassendiagramm.md).

Die Schichtenarchitektur ist ein **Architekturmuster** und das einzige verwendete Muster.

- Die Namen „Service“, „Repository“ und „Ansicht“ beschreiben nur die Aufgabe der Klassen
  in ihrer Schicht (Feedback vom 04.12.2026, ADR-004). Ein zusätzliches Entwurfsmuster wird
  damit nicht beansprucht.
- Die Ansichten melden Änderungen über Funktionen, die sie im Konstruktor erhalten
  (`bei_aenderung`, `woche_anzeigen`). Das ist ein einfacher Rückruf, kein Observer-Muster:
  Es gibt keine Liste von Beobachtern und keine Registrierung.
- **Kein MVC:** Die Ansichten übernehmen Anzeige (View) und Ereignisbehandlung
  (Controller) gemeinsam; ihre `_..._klicken`-Methoden lesen die Eingaben und rufen den
  Service auf. Die Services sind keine Controller, weil sie keine Oberflächenereignisse
  verarbeiten. Die Datenobjekte haben kein Verhalten und benachrichtigen keine Ansicht. Ein
  Model-View-Controller-Muster liegt deshalb nicht vor.

## Single Responsibility Principle (SRP)

**Erklärung:** Eine Klasse oder Funktion soll nur einen Grund für Änderungen haben
(Kursbuch Kap. 4.1.5 und Tab. 4.1 zu SOLID; Folien 5 und 12).

**Im Entwurf (geplant):**

- ADR-004 begründet den neuen Zuschnitt damit, dass `anwendungslogik.py` nach dem Entwurf
  vom 03.12.2026 sechs Gründe für Änderungen gehabt hätte. Jetzt hat jede Klasse eine
  Aufgabe:
  - `ModulService` ändert sich nur, wenn sich die Regeln für Module ändern.
  - `ModulRepository` ändert sich nur, wenn sich die Tabelle `modul` ändert.
  - `WochenuebersichtAnsicht` ändert sich nur, wenn sich die Darstellung der Übersicht
    ändert.
  - `formatierung` ändert sich nur, wenn sich das Anzeigeformat von Zeiten oder Daten
    ändert.
- Reine Prüfungen sind eigene Funktionen: `module.modulname_pruefen` prüft nur den Namen,
  `wochenziele.stunden_pruefen` nur die Stunden.

**Im heutigen Code (seit #49):**

- `modulname_pruefen` prüft nur den Namen und gibt ihn bereinigt zurück; sie speichert
  nichts.
- `ModulService` wendet die Regeln für Module an und ruft danach das Repository auf.
  `ModulRepository` greift nur auf die Tabelle `modul` zu. `datenbank.tabellen_anlegen`
  legt nur die Tabellen an (seit #23 alle drei), `datenbank.verbindung_oeffnen` öffnet nur
  die Verbindung und schaltet die Fremdschlüsselprüfung ein. `Modul` enthält nur Daten.
- `ModulRepository.speichern` speichert nur. Die Prüfung auf Doppelnamen steht in der
  eigenen Methode `_name_verfuegbar_pruefen`.
- *Seit #19, #21 und #22:* `dauer_pruefen`, `datum_pruefen` und `stunden_pruefen` prüfen
  nur je eine Eingabe. `WochenzielRepository` greift nur auf die Tabelle `wochenziel` zu.
  `AktivitaetRepository` ist für die Tabelle `aktivitaet` zuständig; die Tabelle `modul`
  liest es nur für den Modulnamen (*seit #22*) und für die Prüfung T-4 in
  `_modul_vorhanden_pruefen`. `WochenuebersichtService.berechnen` berechnet nur die
  Übersicht und schreibt nichts.
- *Seit #52:* `berechnen` vergleicht auch mit dem Wochenziel. Die Rechenregel selbst
  (fehlende Minuten, nie negativ) steht in der reinen Funktion
  `fehlende_minuten_berechnen`, die ohne Datenbank getestet wird (TC-U-VGL-01 bis 03).

**Stand vor #49 (historisch):** `modulname_pruefen` prüfte nur den Namen; `modul_speichern`
speicherte nur, die Prüfung auf Doppelnamen stand in `_modulname_verfuegbar_pruefen`.

**Grenzen:**

- Das `Hauptfenster` hat mehrere Aufgaben: das Fenster, die angezeigte Woche, den
  Wochenwechsel und das Weitergeben der `Wochenuebersicht` an die Ansichten. ADR-004 ordnet
  sie gemeinsam dem `Hauptfenster` zu. Zusammen bilden sie die Steuerung der angezeigten
  Woche; ändert sich diese Steuerung, ändert sich nur das `Hauptfenster`.
- `AktivitaetService.eintragen` prüft Datum, Dauer, Kategorie und Modul. Die Einzelprüfungen
  für Datum und Dauer liegen in `aktivitaeten`; der Service fügt sie zur Aufgabe
  „Aktivität eintragen“ zusammen. *Seit #19* ist das so umgesetzt; die Prüfung des Moduls
  steht in der internen Methode `_modul_pruefen`.

## Separation of Concerns

**Erklärung:** Jeder Teil des Systems hat eine klar abgegrenzte Verantwortung. So können
Teile unabhängig verstanden, geändert und getestet werden (Kursbuch Kap. 4.1.3; Folie 5).
Die Schichtenarchitektur ist dafür das Beispiel aus dem Kursbuch.

**Im Entwurf (geplant):**

- Tkinter steht nur im Paket `oberflaeche`, fachliche Regeln stehen nur in `logik`, SQL
  steht nur in den Repositories und in `datenbank`.
- Die Ansichten prüfen keine Eingaben selbst: `AktivitaetAnsicht._speichern_klicken`
  übergibt die Texte an `AktivitaetService.eintragen` und zeigt nur das Ergebnis oder die
  Meldung an.
- Reine Funktionen wie `aktivitaeten.dauer_pruefen` und
  `kalenderwoche.kalenderwoche_bestimmen` sind ohne Datenbank und ohne Fenster als
  Unit-Tests prüfbar; Services mit ihren Repositories als Integrationstests auf einer
  SQLite-Datenbank im Arbeitsspeicher (ADR-004, Konsequenzen).

**Im heutigen Code (seit #49):**

- SQL-Befehle stehen nur im Paket `src/speicherung/` (`modul_repository.py`,
  `datenbank.py`, *seit #19* `aktivitaet_repository.py`, *seit #21*
  `wochenziel_repository.py`). `src/logik/module.py` enthält kein SQL und importiert
  `sqlite3` nicht; *seit #19 bis #22* gilt das auch für `aktivitaeten.py`,
  `wochenziele.py` und `wochenauswertung.py`.
- `ModulService.anlegen` prüft zuerst den Namen mit `modulname_pruefen` und übergibt das
  Speichern an `ModulRepository.speichern`.
- Die Unit-Tests in `TestModulname` prüfen `modulname_pruefen` ohne
  Datenbankverbindung (bei #49 fünf, *seit #8* sechs). Ebenso ohne Datenbank prüfen
  `TestDauerPruefen`, `TestDatumPruefen`, `TestKategorien`, `TestStundenPruefen` und die
  Tests in `tests/test_kalenderwoche.py` die reinen Funktionen.
- Eine Oberfläche gibt es noch nicht (#25, #26). *Seit #25:* Tkinter steht nur im Paket
  `oberflaeche` und in `main` (`Tk()`). `ModulAnsicht` und `AktivitaetAnsicht` prüfen
  keine Eingaben selbst; sie übergeben die Texte an `ModulService` bzw.
  `AktivitaetService.eintragen` und zeigen bei einem `ValueError` dessen Meldung mit
  `dialoge.meldung_zeigen`. Die einzige Prüfung in einer Ansicht ist, ob beim Umbenennen
  ein Modul ausgewählt ist; ohne Auswahl gibt es keine Modul-ID für den Service. Das ist
  keine fachliche Regel. Die Oberflächentests TC-I-OBF-01 bis 24 laufen mit einem
  unsichtbaren Tk-Fenster und einer Datenbank im Arbeitsspeicher.
  *Seit #26:* Auch `WochenzielAnsicht` und `AktivitaetAnsicht._loeschen_klicken` prüfen
  nichts fachlich. Die Stunden des Wochenziels gehen als Text an
  `WochenzielService.festlegen`; die Grenzen 1 bis 168 prüft `stunden_pruefen` in der
  Logik. `WochenuebersichtAnsicht` rechnet nichts, sie zeigt nur die fertige
  `Wochenuebersicht` (Summen, `fehlende_minuten`, `ziel_erreicht`) an. Wie beim Umbenennen
  ist die einzige Prüfung beim Löschen, ob ein Eintrag ausgewählt ist. Die
  Oberflächentests TC-I-OBF-25 bis 52 laufen genauso.

**Stand vor #49 (historisch):** SQL stand nur in `src/speicherung.py`; `modul_anlegen` in
`src/anwendungslogik.py` prüfte den Namen und übergab das Speichern an
`speicherung.modul_speichern`. Drei Unit-Tests prüften `modulname_pruefen` ohne Datenbank.

**Grenzen:**

- Die Regel „Modulname nicht doppelt“ (E14) ist eine fachliche Regel, wird aber in der
  Speicherung geprüft: seit #49 in `ModulRepository._name_verfuegbar_pruefen`, vorher in
  `speicherung._modulname_verfuegbar_pruefen`. Grund: Prüfen und Einfügen müssen in
  derselben Transaktion (`BEGIN IMMEDIATE`) stehen, damit nicht zwei Vorgänge gleichzeitig
  denselben Namen eintragen. Das Kursbuch ordnet der Datenzugriffsschicht auch die
  Konsistenz der Daten zu (Kap. 3.3.3).
- Die Bedingungen in SQLite ([Datenmodell](datenmodell.md)) wiederholen einige Regeln als
  Absicherung. Maßgeblich für die Meldungen an die Lernenden bleibt die Prüfung in der
  Anwendungslogik.

## Hohe Kohäsion

**Erklärung:** Die Aufgaben innerhalb einer Klasse, eines Moduls oder einer Funktion
gehören eng zusammen (Kursbuch Kap. 4.1.5; Folien 9 und 12).

**Im Entwurf (geplant):**

- Je fachlicher Einheit gibt es eine Zeile aus Ansicht, Service und Repository: Modul,
  Aktivität und Wochenziel; für die Woche `Hauptfenster`, `WochenuebersichtService` und
  `kalenderwoche` ([Klassendiagramm](klassendiagramm.md#was-das-diagramm-zeigt)).
- Ein Funktionsmodul enthält nur Funktionen einer Einheit, z. B. `kalenderwoche` mit
  `wochenbeginn_bestimmen`, `woche_wechseln` und `kalenderwoche_bestimmen`.
- Service und Funktionsmodul derselben Einheit stehen in einer Datei, z. B. `ModulService`
  und `modulname_pruefen` in `logik/module.py`.

**Im heutigen Code (seit #49):** `src/speicherung/modul_repository.py` enthält nur die
Methoden für die Tabelle `modul`, `src/logik/module.py` nur die Regeln und Abläufe für
Module (`modulname_pruefen` und `ModulService` in einer Datei). *Seit #19, #21 und #22*
gilt das auch für die übrigen Einheiten: je Tabelle ein Repository
(`aktivitaet_repository.py`, `wochenziel_repository.py`) und je Einheit eine Datei in
`logik` (`aktivitaeten.py` mit `KATEGORIEN`, Prüffunktionen und `AktivitaetService`;
`wochenziele.py` mit `stunden_pruefen` und `WochenzielService`; `wochenauswertung.py` mit
`WochenuebersichtService`).

**Stand vor #49 (historisch):** `src/speicherung.py` enthielt nur Funktionen für die
Tabelle `modul`, `src/anwendungslogik.py` nur Funktionen der Modulverwaltung.

**Grenzen:** Nach dem Entwurf vom 03.12.2026 hätte `anwendungslogik.py` 16 Funktionen für
Module, Aktivitäten, Wochenziele und die Wochenübersicht enthalten. Diese geringe Kohäsion
war ein Grund für ADR-004. Mit #49 ist die Aufteilung für die Modulverwaltung umgesetzt;
für die übrigen Einheiten zeigt sie sich erst mit deren Umsetzung (Stand #49,
historisch). *Seit #19, #21 und #22* ist sie auch für Aktivitäten, Wochenziele und
Wochenübersicht umgesetzt; für die Oberfläche steht sie noch aus. *Seit #25* gilt sie
auch in der Oberfläche für Module (`ModulAnsicht`) und das Eintragen
(`AktivitaetAnsicht`); `dialoge` enthält nur Meldungsfenster, `formatierung` nur
Textumwandlungen. *Seit #26* hat auch das Wochenziel eine eigene Ansicht
(`WochenzielAnsicht`) und die Übersicht eine eigene (`WochenuebersichtAnsicht`); das
`Hauptfenster` ist nur für die angezeigte Woche und das Verteilen der `Wochenuebersicht`
zuständig.

## Lose Kopplung

**Erklärung:** Module und Klassen sollen möglichst wenig voneinander abhängen (Kursbuch
Kap. 4.1.5; Folie 9).

**Im Entwurf (geplant):**

- Abhängigkeiten laufen nur von oben nach unten (NFR-05). Die Oberfläche kennt keine
  Datenbank mehr; nur `main` und die Repositories kennen die `Connection` (ADR-004,
  Regel 2).
- Jede Klasse erhält ihre Abhängigkeiten im Konstruktor, z. B.
  `ModulService(modul_repository)`. Nur `main` verbindet die Teile. Für Tests kann man so
  ein Repository mit einer Datenbank im Arbeitsspeicher übergeben.
- Die Ansichten kennen sich nicht gegenseitig. Sie rufen nur die Funktion auf, die sie im
  Konstruktor erhalten haben, z. B. `woche_anzeigen` (ADR-004, Regel 4).
- Zwischen den Schichten gibt es acht schmale Schnittstellen, z. B. „Moduldaten“ mit
  `speichern`, `umbenennen` und `alle_laden`
  ([Schnittstellenentwurf](schnittstellen.md#schnittstellen-im-komponentendiagramm)).

**Im heutigen Code (seit #49):**

- `ModulRepository` erhält die Verbindung im Konstruktor, `ModulService` das Repository.
  Der Service kennt keine Verbindung.
- `logik/module.py` importiert nur `ModulRepository` und `Modul`.
  `speicherung/modul_repository.py` importiert aus dem Projekt nur `datenobjekte`.
- *Seit #19 bis #22:* `AktivitaetService` erhält `AktivitaetRepository` und
  `ModulRepository` im Konstruktor, `WochenzielService` das `WochenzielRepository` und
  `WochenuebersichtService` nur das `AktivitaetRepository` (das `wochenziel_repository`
  folgt mit #52). Innerhalb der Anwendungslogik importiert `wochenziele.py`
  `wochenbeginn_bestimmen` aus `kalenderwoche`; `wochenauswertung.py` importiert
  `KATEGORIEN` und `KATEGORIE_LERNEN` aus `aktivitaeten` und zwei Funktionen aus
  `kalenderwoche`. `aktivitaet_repository.py` importiert aus dem Projekt nur
  `datenobjekte`, `wochenziel_repository.py` nichts.
- *Seit #52:* `WochenuebersichtService` erhält zusätzlich das `WochenzielRepository` im
  Konstruktor; `wochenauswertung.py` importiert dafür `WochenzielRepository` aus
  `speicherung` (Richtung `logik` → `speicherung`, erlaubt; TC-I-ARC-01 besteht).
- Der Architekturtest TC-I-ARC-01 (`tests/test_architektur.py`) prüft die Importe aller
  Dateien in `src/` und meldet 0 Verstöße (NFR-05).
- Die Integrationstests setzen die Objekte so zusammen, wie es später `main` tun soll, mit
  einer Datenbank im Arbeitsspeicher (`sqlite3.connect(":memory:")` in
  `tests/test_module.py`). Die Integrationstests in `test_aktivitaeten.py`,
  `test_wochenziele.py` und `test_wochenauswertung.py` öffnen sie mit
  `verbindung_oeffnen(":memory:")`, also mit eingeschalteter Fremdschlüsselprüfung.

**Stand vor #49 (historisch):** `anwendungslogik.py` importierte drei Funktionen aus
`speicherung.py`; `speicherung.py` importierte nichts aus dem Projekt. Die Verbindung wurde
als Parameter durch die Anwendungslogik gereicht (Entscheidung S-1).

**Grenzen:**

- Die Services hängen direkt von den konkreten Repositories ab. Eine Abstraktion
  dazwischen, wie sie das Dependency Inversion Principle (SOLID, Kursbuch Tab. 4.1)
  vorsieht, gibt es nicht. ADR-004 verzichtet bewusst darauf, weil es nur eine
  Speichertechnik gibt (KISS).
- `main` gibt es noch nicht. Die Teile werden bisher nur in den Tests zusammengesetzt.
  *Seit #25* setzt `main` sie zusammen. Die Ansichten erhalten ihre Services und
  `bei_aenderung` über den Konstruktor; `ModulAnsicht` kennt die `AktivitaetAnsicht`
  nicht, das `Hauptfenster` verbindet beide über `module_geaendert`. Die Ansichten
  verwenden Stilnamen (z. B. `Erfolg.TLabel`), die das `Hauptfenster` festlegt; diese
  Kopplung über Namen ist gering, aber im Code nicht geprüft. *Seit #26* erhalten
  `AktivitaetAnsicht` und `WochenzielAnsicht` `woche_anzeigen` als Funktion über den
  Konstruktor; sie kennen weder das `Hauptfenster` noch die `WochenuebersichtAnsicht`.
  Nur das `Hauptfenster` nutzt den `WochenuebersichtService`.

## Information Hiding

**Erklärung:** Ein Modul oder eine Klasse verbirgt seine inneren Abläufe und zeigt nach
außen nur, was andere brauchen (Kursbuch Kap. 4.1.4; Folie 7).

**Im Entwurf (geplant):**

- Alle Attribute der Klassen sind intern, z. B. `_verbindung` in den Repositories und
  `_angezeigter_montag` im `Hauptfenster`. Das ersetzt die Modulvariablen aus S-6.
- Tabellen- und Spaltennamen und SQL-Abfragen kennen nur die Repositories. Die Services
  erhalten Datenobjekte wie `Modul` und `Aktivitaet` statt Tupeln aus der Datenbank.
- Die Prüfung auf Doppelnamen ist die interne Methode
  `ModulRepository._name_verfuegbar_pruefen`; Ereignismethoden der Ansichten beginnen mit
  einem Unterstrich, z. B. `_anlegen_klicken`.

**Im heutigen Code (seit #49):**

- Die Attribute `ModulRepository._verbindung` und `ModulService._modul_repository` sind
  intern. Die Methode `ModulRepository._name_verfuegbar_pruefen` ist intern.
- Tabellen- und Spaltennamen kennt nur das Paket `speicherung`. Die Anwendungslogik erhält
  die Module als Liste von `Modul`-Objekten statt als Tupel.
- *Seit #19 bis #22:* Intern sind auch `_aktivitaet_repository`, `_modul_repository` und
  `_wochenziel_repository` der Services, `_verbindung` der beiden neuen Repositories sowie
  `AktivitaetService._modul_pruefen`, `AktivitaetRepository._modul_vorhanden_pruefen` und
  die Funktion `wochenziele._montag_pruefen`. `im_zeitraum_laden` liefert
  `Aktivitaet`-Objekte, `WochenuebersichtService.berechnen` eine `Wochenuebersicht`.
  `lernzeit_je_modul` und `zeit_je_kategorie` liefern nach dem Schnittstellenentwurf
  Tupel und ein Dictionary aus Namen und Minuten, aber keine Spaltennamen.

**Stand vor #49 (historisch):** `speicherung._modulname_verfuegbar_pruefen` war als intern
gekennzeichnet; `anwendungslogik.py` importierte nur `modul_speichern`, `modulname_aendern`
und `module_laden` und erhielt die Module als Liste von `(modul_id, name)`.

**Grenzen:**

- Der Unterstrich ist in Python nur eine Vereinbarung; der Zugriff wird nicht verhindert.
- Die Felder der Datenobjekte sind öffentlich, aber nicht änderbar (`frozen=True`).
- Die Integrationstests prüfen das Ergebnis teilweise mit eigenen SQL-Abfragen, z. B.
  `SELECT name FROM modul` in `test_doppelter_modulname`. Das ist nach dem
  [Coding-Standard](../coding-standard.md) erlaubt, um den Zustand der Datenbank zu
  prüfen. Die Tests hängen dadurch aber vom Tabellenaufbau ab.

## DRY – Don’t Repeat Yourself

**Erklärung:** Jedes Wissen und jede Regel soll im System genau eine eindeutige
Darstellung haben (Kursbuch Kap. 4.1.6).

**Im Entwurf (geplant):**

- `module.modulname_pruefen` wird von `ModulService.anlegen` und `ModulService.umbenennen`
  genutzt; `ModulRepository._name_verfuegbar_pruefen` von `speichern` und `umbenennen`.
- `aktivitaeten.KATEGORIEN` ist die einzige Quelle der vier Kategorien in Python. Sie
  nutzen die `AktivitaetAnsicht` (Auswahl), der `AktivitaetService` (Prüfung) und der
  `WochenuebersichtService` (Ergänzen fehlender Kategorien mit 0).
- Den Montag einer Woche bestimmt nur `Hauptfenster.woche_anzeigen` mit
  `kalenderwoche.wochenbeginn_bestimmen`. Start, Wochenwechsel und das Speichern einer
  Aktivität laufen alle über diese Methode.

**Im heutigen Code (seit #49):**

- `modulname_pruefen` wird von `ModulService.anlegen` und `ModulService.umbenennen`
  aufgerufen. Die Regel für Modulnamen steht damit nur einmal im Code.
- `ModulRepository._name_verfuegbar_pruefen` wird von `speichern` und `umbenennen`
  genutzt. Der Parameter `eigene_modul_id` sorgt dafür, dass beim Umbenennen das Modul
  selbst nicht als Doppelname zählt.
- In `tests/test_module.py` baut die Hilfsfunktion `_modul_service_erzeugen` Verbindung,
  Tabelle, Repository und Service für alle Integrationstests auf.
- *Seit #19:* `aktivitaeten.KATEGORIEN` ist die einzige Quelle der vier Kategorien in
  Python; `AktivitaetService.eintragen` prüft dagegen. *Seit #22* ergänzt auch
  `WochenuebersichtService.berechnen` fehlende Kategorien in dieser Reihenfolge.
  `KATEGORIE_LERNEN` nutzen `AktivitaetService._modul_pruefen` und
  `WochenuebersichtService.berechnen`. Die Auswahl in der `AktivitaetAnsicht` ist noch
  geplant. *Seit #25* bietet sie genau `KATEGORIEN` an und sperrt die Modulauswahl außer
  bei `KATEGORIE_LERNEN`; die Werte stehen also nicht ein zweites Mal in der Oberfläche.
  Den Abstand `ABSTAND = 6` definieren `ModulAnsicht` und `AktivitaetAnsicht` je für sich
  (zwei unabhängige Layouts); ein eigenes Modul nur für diese Konstante wäre im Diagramm
  ein weiteres Element ohne fachliche Aufgabe. *Seit #26* definieren vier Ansichten
  `ABSTAND = 6` je für sich; die Begründung gilt weiter, die Wiederholung ist aber
  bewusst in Kauf genommen. Die Umrechnung zwischen Minuten und Stunden nutzt in
  `formatierung` und `WochenzielAnsicht` die Konstante `MINUTEN_JE_STUNDE` aus der Logik
  statt einer zweiten 60. Texte, die an mehreren Stellen gebraucht werden, stehen einmal
  in `formatierung` (`stunden_text_erzeugen`, `ziel_text_erzeugen`,
  `woche_text_erzeugen`).
- *Seit #74:* Die Wiederholung von `ABSTAND = 6` in vier Ansichten ist aufgelöst. Farben,
  Schriften, Abstände und ttk-Stile stehen nur in `gestaltung`; die Ansichten verwenden
  benannte Stile wie `Primaer.TButton` statt eigener Farbwerte. Karten, Kennzahlen,
  Tabellen und der Fortschrittsbalken stehen einmal in `bausteine` und werden in allen drei
  Bereichen genutzt: `Tabelle` für vier Listen (Einträge, Module, Lernzeit je Modul, Zeit je
  Kategorie), `karte_erzeugen` für alle Karten. Die Farbmarke einer Kategorie liefert nur
  `gestaltung.kategorie_farbe`. Ein eigenes Modul hat hier eine echte Aufgabe (ein System
  für die Gestaltung), anders als die einzelne Konstante vor #74.

**Stand vor #49 (historisch):** Dieselben zwei Regeln standen einmal in `modulname_pruefen`
und `_modulname_verfuegbar_pruefen`.

**Grenzen:**

- Die Kategorien und die Grenzen (z. B. 1440 Minuten, 50 Zeichen) stehen nach dem
  [Datenmodell](datenmodell.md) zusätzlich in den CHECK-Bedingungen von SQLite. Das ist
  eine bewusste Wiederholung zur Absicherung. Die Speicherung kann `aktivitaeten.KATEGORIEN`
  nicht importieren, ohne gegen die Aufrufrichtung zu verstoßen. Ändert sich eine Regel,
  müssen beide Stellen angepasst werden. *Seit #23* gilt das im Code für die Länge der
  Modulnamen: `MAX_MODULNAME_LAENGE` in `logik/module.py` und die CHECK-Bedingung in
  `speicherung/datenbank.py`. *Seit #22* steht „Lernen“ außerdem als Text in der
  SQL-Abfrage von `AktivitaetRepository.lernzeit_je_modul`, aus demselben Grund.
- Die Prüfung, ob `montag` ein Montag ist, steht im Entwurf bei `WochenzielService` und
  `WochenuebersichtService`, also an zwei Stellen. *Stand 06.12.2026 (historisch, bis zur
  Entscheidung am 07.12.2026):* Wie sie bei der Umsetzung nur einmal
  geschrieben wird, ist noch nicht entschieden. #49 betraf nur die Modulverwaltung; die
  Frage bleibt für die Umsetzung von Wochenziel und Wochenübersicht (#21, #22) offen.
  *Seit #21:* Die Prüfung steht als private Funktion `_montag_pruefen` in
  `logik/wochenziele.py` und schreibt keine eigene Regel, sondern nutzt
  `kalenderwoche.wochenbeginn_bestimmen` (nur ein Montag ist sein eigener Wochenbeginn).
  *Entschieden am 07.12.2026:* `_montag_pruefen` bleibt privat. #22 importiert keine
  private Funktion aus `wochenziele.py`, sondern verwendet die öffentlichen Funktionen von
  `kalenderwoche`. Die Regel selbst steht damit nur einmal im Code
  (`wochenbeginn_bestimmen`); die kurze Prüfung darauf darf in #22 erneut stehen. *Seit
  #22* ist das so umgesetzt: `WochenuebersichtService.berechnen` prüft
  `wochenbeginn_bestimmen(montag) != montag` mit derselben Meldung wie
  `_montag_pruefen`, ohne diese Funktion zu importieren.
- *Seit #21:* `wochenziele.stunden_pruefen` ist ähnlich aufgebaut wie
  `aktivitaeten.dauer_pruefen` (Leerraum entfernen, nur Ziffern, Bereich prüfen), mit
  eigenen Grenzen und Meldungen. Eine gemeinsame Hilfsfunktion wurde bewusst nicht
  eingeführt, um den mit #50 abgeschlossenen Code nicht zu ändern.
- *Stand vor #49 (historisch):* In `tests/test_anwendungslogik.py` wiederholten fünf
  Tests den Aufbau der Datenbank. Seit #49 übernimmt das die Hilfsfunktion
  `_modul_service_erzeugen` (siehe oben).

## KISS – Keep it Simple, Stupid

**Erklärung:** Die Lösung soll so einfach wie möglich bleiben. DRY darf nicht zu
unnötiger Abstraktion führen (Kursbuch Kap. 4.1.6; Folien 11 und 35, Folie „DRY vermeidet
Redundanz – KISS verhindert Über-Abstraktion“).

**Im Entwurf (geplant):**

- Klassen nur dort, wo es Zustand oder Abhängigkeiten gibt; reine Berechnungen bleiben
  Funktionen (ADR-004, Regel 2).
- Keine Vererbung eigener Klassen, keine Interfaces und keine abstrakten Klassen
  (ADR-004, Regel 3). Objekte werden über den Konstruktor zusammengesetzt.
- Datenobjekte sind einfache `@dataclass(frozen=True)` ohne Verhalten.
- Rückrufe über einfache Funktionen (`Callable`) statt eines eigenen Benachrichtigungs-
  mechanismus.
- Nur die Standardbibliothek (`sqlite3`, `tkinter`, `datetime`, `dataclasses`, `typing`),
  kein Datenbank-Framework (ADR-001, ADR-003).

**Im heutigen Code (seit #49):** *Stand #49 (historisch, überholt seit #50 und #19):*
zwei Klassen (`ModulService`, `ModulRepository`) ohne
Vererbung und ohne Interface, ein Datenobjekt `Modul` als `@dataclass(frozen=True)` und
zwei Funktionen (`modulname_pruefen`, `tabellen_anlegen`). In `src/` werden nur
`sqlite3`, `typing` und `dataclasses` aus der Standardbibliothek importiert.

*Stand 08.12.2026 (am Code geprüft):* sieben Klassen (`ModulService`, `ModulRepository`,
`AktivitaetService`, `AktivitaetRepository`, `WochenzielService`, `WochenzielRepository`,
`WochenuebersichtService`) ohne Vererbung und ohne Interface; drei Datenobjekte (`Modul`,
`Aktivitaet`, `Wochenuebersicht`) als `@dataclass(frozen=True)`; als öffentliche
Funktionen `modulname_pruefen`, `dauer_pruefen`, `datum_pruefen`, `stunden_pruefen`, die
drei Funktionen von `kalenderwoche`, `verbindung_oeffnen` und `tabellen_anlegen`. Aus der
Standardbibliothek importiert `src/` `sqlite3`, `typing`, `dataclasses`, *seit #50*
`datetime` und `re`. `re` steht nicht in der Liste des Entwurfs oben; es gehört ebenfalls
zur Standardbibliothek und prüft in `dauer_pruefen`, `datum_pruefen` und
`stunden_pruefen` das Format der Eingabe.

*Stand 09.12.2026 (#52):* Dazu kommt die öffentliche Funktion
`fehlende_minuten_berechnen`; es gibt keine neue Klasse, kein neues Datenobjekt und keinen
neuen Import aus der Standardbibliothek.

**Stand vor #49 (historisch):** `src/` enthielt nur Funktionen und keine Klasse;
`module_laden` lieferte eine Liste von Tupeln. Importiert wurden nur `sqlite3` und
`typing`.

**Grenzen:** Statt drei Dateien gibt es nach ADR-004 18 Python-Dateien (ohne
`__init__.py`), und `main` muss alle Objekte in der richtigen Reihenfolge erzeugen
(ADR-004, Konsequenzen). Das ist mehr Aufwand als der Entwurf vom 03.12.2026, aber jede
Datei bleibt klein und einzeln verständlich. Am 08.12.2026 sind zehn dieser Dateien
vorhanden; es fehlen `main.py` und die sieben Dateien der Oberfläche. Daran ändert #52
nichts (09.12.2026), weil der Zielvergleich in vorhandenen Dateien steht. *Seit #25*
sind 16 der 18 Dateien vorhanden; es fehlen `wochenziel_ansicht.py` und
`wochenuebersicht_ansicht.py` (#26). *Seit #26* sind alle 18 Dateien vorhanden; es ist
keine weitere Datei dazugekommen.

## Zusammenfassung

Der Entwurf nach ADR-004 setzt die Prinzipien über die Aufteilung in Pakete, Klassen und
Funktionsmodule um. Seit dem Umbau (#49) sind in der Modulverwaltung alle sieben Prinzipien
am Code nachvollziehbar. Die Verbindung kommt jetzt über den Konstruktor, und die
Importrichtung prüft der Architekturtest TC-I-ARC-01 mit 0 Verstößen. Ob die übrigen
geplanten Klassen die Prinzipien einhalten, zeigt sich erst bei der Umsetzung der übrigen
Anforderungen (Stand #49, historisch; zum Stand vom 08.12.2026 siehe unten). Das prüfe
ich im Code-Review, mit dem [Coding-Standard](../coding-standard.md) und für NFR-05 mit
TC-I-ARC-01.

*Stand 08.12.2026:* Seit #19, #21, #22 und #24 sind die Prinzipien auch an Aktivitäten,
Wochenzielen und der Wochenübersicht am Code nachvollziehbar. Geplant sind noch die
Oberfläche (#25, #26), `main` und der Zielvergleich (#52); ob sie die Prinzipien
einhalten, zeigt sich erst bei ihrer Umsetzung.

*Stand 09.12.2026:* Seit #52 ist auch der Zielvergleich am Code nachvollziehbar. Geplant
sind noch die Oberfläche (#25, #26) und `main`.

*Stand nach #25 (09.12.2026):* Seit #25 sind auch `main` und die Oberfläche für Module und
das Eintragen am Code nachvollziehbar (Schichtentrennung, Ansichten ohne eigene fachliche
Prüfung, Abhängigkeiten über den Konstruktor, Verbindung der Ansichten über das
`Hauptfenster`). Geplant sind noch die Teile der Oberfläche für #26.

*Stand nach #26 (09.12.2026):* Seit #26 ist der gesamte Entwurf implementiert und die
Prinzipien sind in allen Schichten am Code nachvollziehbar. Der Architekturtest
TC-I-ARC-01 zeigt weiterhin 0 Verstöße.

*Stand nach #74 (10.12.2026):* Die Gestaltung hält die Prinzipien ein: `gestaltung` hat
nur die Aufgabe „Aussehen“ (SRP, Kohäsion), `bausteine` zeigt nur übergebene Werte an und
kennt weder Services noch Regeln (Separation of Concerns, lose Kopplung), und der
Prozentwert für den Balken ist ein Anzeigewert in `formatierung`; ob das Ziel erreicht ist,
entscheidet weiter der `WochenuebersichtService` (E20). Es gibt keine neue Abhängigkeit
außerhalb der Standardbibliothek (KISS) und keine Vererbung eigener Klassen. Grenzen:
`Tabelle.liste()` gibt die innere `ttk.Treeview` heraus, weil die Ansichten Auswahl und
Ereignisse brauchen (Information Hiding nur teilweise); `WochenuebersichtAnsicht` stellt
mit `zielbereich()` einen Bereich für die `WochenzielAnsicht` bereit, das `Hauptfenster`
verbindet beide wie bisher. Der Architekturtest TC-I-ARC-01 zeigt weiterhin 0 Verstöße.

*Stand vor #49 (historisch):* Lose Kopplung war nur eingeschränkt nachvollziehbar, weil die
Verbindung noch als Parameter gereicht wurde.

## Änderungen

- **03.12.2026 (Paket 6):** Erste Fassung mit sieben Prinzipien (Modularität, Separation
  of Concerns, Information Hiding, lose Kopplung, Kohäsion, DRY, KISS) am Entwurf mit vier
  Python-Modulen nach ADR-002 und am vorhandenen Code; am selben Tag nach Prüfung mit
  ChatGPT korrigiert.
- **05.12.2026 (Issue #16):** Nach [ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md)
  am neuen Entwurf belegt. Neu ist ein eigener Abschnitt zum Single Responsibility
  Principle; die frühere „Modularität“ ist in SRP, Separation of Concerns und Kohäsion
  aufgegangen. Jeder Abschnitt trennt jetzt Entwurf (geplant), heutigen Code (Stand vor
  #49) und Grenzen. Die Begründung „kein MVC“ ist an Ansichten und Services angepasst.
- **06.12.2026 (Issue #49):** Belege „Im heutigen Code“ auf die implementierte
  Modulverwaltung nach ADR-004 umgestellt. Die bisherigen Belege bleiben als
  „Stand vor #49 (historisch)“ erhalten. Der Architekturtest TC-I-ARC-01 ist als Beleg für
  lose Kopplung ergänzt. Bei der doppelten Montag-Prüfung ist richtiggestellt, dass sie
  nicht zu #49 gehört, sondern zu #21 und #22.
- **06.12.2026 (Issue #23):** Stand von `datenbank` nachgetragen (alle drei Tabellen,
  `verbindung_oeffnen`); bei den Grenzen der doppelten Regeln die Länge der Modulnamen als
  Beispiel im Code ergänzt.
- **06.12.2026 (Issue #50):** Stand nachgetragen: `dauer_pruefen` und `datum_pruefen` in
  `src/logik/aktivitaeten.py` sind implementiert. Die Prinzipien und ihre Belege sind
  sonst unverändert.
- **06.12.2026 (Issue #51):** Stand nachgetragen: `src/logik/kalenderwoche.py` ist
  implementiert. Die Prinzipien und ihre Belege sind sonst unverändert.
- **07.12.2026 (Issue #19):** Stand nachgetragen: `AktivitaetService.eintragen` und
  `AktivitaetRepository.speichern` sind implementiert. Die Prinzipien und ihre Belege
  sind sonst unverändert.
- **07.12.2026 (Issue #24):** Stand nachgetragen: Die beiden Methoden `loeschen` sind
  implementiert. Die Prinzipien und ihre Belege sind sonst unverändert.
- **07.12.2026 (Issue #21):** Stand nachgetragen: `WochenzielService`, `stunden_pruefen`
  und `WochenzielRepository` sind implementiert. Bei den Grenzen von DRY ergänzt, wo die
  Montagsprüfung jetzt steht, und dass `stunden_pruefen` und `dauer_pruefen` ähnlich
  aufgebaut sind. Die Prinzipien sind sonst unverändert. Am selben Tag meine Entscheidung
  zur Montagsprüfung für #22 eingetragen.
- **08.12.2026 (Issue #22, Überarbeitung):** Alle Belege am Code geprüft und auf den Stand
  vom 08.12.2026 gebracht: Kopf, Implementierungsübersicht (#8, #22) und die Liste der
  noch geplanten Teile (Oberfläche, `main`, Zielvergleich #52); Überblicks- und
  Schichtentabelle; Datenobjekte; Belege zu allen sieben Prinzipien aus #19, #21, #22 und
  #24; bei DRY die offene Frage zur Montagsprüfung als historischer Stand gekennzeichnet
  und die Umsetzung in #22 ergänzt; bei KISS Klassen, Datenobjekte, Funktionen und
  Importe der Standardbibliothek (`datetime`, `re` seit #50) nachgetragen; die Zahl der
  Unit-Tests in `TestModulname` richtiggestellt (seit #8 sechs). Frühere Aussagen bleiben
  als historischer Stand erhalten. Prinzipien, ADR-Begründungen und das Feedback vom
  04.12.2026 sind unverändert. Danach in einer weiteren Prüfung den Stand #49 an vier
  Stellen ausdrücklich als historisch gekennzeichnet (KISS in Überblickstabelle und
  Abschnitt, Grenzen der Kohäsion, Zusammenfassung) und in der Einleitung der
  Implementierungsübersicht klargestellt, dass die mit *seit #…* markierten Teile nach #49
  hinzugekommen sind.
- **09.12.2026 (Issue #52):** Stand nach dem Zielvergleich nachgetragen: Kopf,
  Implementierungsübersicht und Liste der geplanten Teile, Schichtentabelle,
  Datenobjekte, Single Responsibility (reine Funktion `fehlende_minuten_berechnen`), lose
  Kopplung (`WochenzielRepository` im Konstruktor), KISS, Grenzen und Zusammenfassung. Der
  bisherige Wortlaut bleibt als Stand vom 08.12.2026 erhalten. Prinzipien,
  ADR-Begründungen und das Feedback vom 04.12.2026 sind unverändert.
- **09.12.2026 (Issue #25):** Stand nach `main` und der Oberfläche für Module und das
  Eintragen nachgetragen: Kopf, Implementierungsübersicht und Liste der geplanten Teile,
  Schichtentabelle, Startmodul, Separation of Concerns (keine fachliche Prüfung in den
  Ansichten), Kohäsion, lose Kopplung (`main`, `module_geaendert`, Stilnamen), DRY
  (`KATEGORIEN`, `ABSTAND`), KISS (Dateizahl) und Zusammenfassung. Der bisherige Wortlaut
  bleibt stehen. Prinzipien und ADR-Begründungen sind unverändert.
- **09.12.2026 (Issue #26):** Stand nach der Oberfläche für Wochenübersicht, Wochenziel
  und Löschen nachgetragen: Kopf, Implementierungsübersicht und Liste der geplanten Teile,
  Schichtentabelle, Startmodul, Separation of Concerns, Kohäsion, lose Kopplung
  (`woche_anzeigen` über den Konstruktor), DRY (`ABSTAND` in vier Ansichten,
  `MINUTEN_JE_STUNDE`, Texte in `formatierung`), KISS (alle 18 Dateien) und
  Zusammenfassung. Der bisherige Wortlaut bleibt stehen. Prinzipien und ADR-Begründungen
  sind unverändert.
- **10.12.2026 (Issue #74):** Stand nach #74 nachgetragen: Kopf, Implementierungsübersicht,
  DRY (Auflösung der Wiederholung von `ABSTAND`, zentrale Gestaltung und Bausteine) und
  Zusammenfassung mit den Grenzen (`Tabelle.liste()`, `zielbereich()`). Der bisherige
  Wortlaut bleibt stehen; Prinzipien und ADR-Begründungen sind unverändert.
