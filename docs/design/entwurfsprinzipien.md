# Entwurfsprinzipien und Muster

**Stand:** 05.12.2026 (Issue #16). Grundlage sind
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md), das
[UML-Klassendiagramm](klassendiagramm.md) und der [Schnittstellenentwurf](schnittstellen.md).
Die Fassung vom 03.12.2026 mit vier Python-Modulen nach ADR-002 steht in der Git-Historie
(siehe [Änderungen](#änderungen)).

Dieses Dokument erläutert, welche Entwurfsprinzipien der Lernzeit-Tracker anwendet und
welches Muster er verwendet. Grundlage sind Kursbuch Kap. 4.1 (S. 135–140) und die Folien
04-design zu Designprinzipien. Die Aufgabenstellung verlangt dafür eine kurze Erläuterung im
Detailentwurf.

**Wichtig zum Stand:** Der Entwurf nach ADR-004 ist **geplant, noch nicht implementiert**;
der Umbau des Codes ist Issue #49. Im Code (`src/`) gibt es bisher nur einen Teil der
Modulverwaltung (REQ-01) als Funktionen in `src/anwendungslogik.py` und
`src/speicherung.py`. Jeder Abschnitt trennt deshalb:

- **Im Entwurf (geplant):** wie das Prinzip im Klassendiagramm umgesetzt ist. Das ist ein
  Ziel, kein Nachweis.
- **Im heutigen Code (Stand vor #49):** ein Beleg aus dem vorhandenen Code, soweit es
  einen gibt.
- **Grenzen:** wo das Prinzip nicht oder nur teilweise erfüllt ist.

## Überblick

| Prinzip | Kurz | Im Entwurf (geplant) | Im heutigen Code |
|---|---|---|---|
| [Single Responsibility (SRP)](#single-responsibility-principle-srp) | Ein Grund für Änderungen je Klasse oder Funktion | eine Aufgabe je Ansicht, Service, Repository und Funktionsmodul | auf Funktionsebene erfüllt |
| [Separation of Concerns](#separation-of-concerns) | Oberfläche, Regeln und Datenzugriff getrennt | drei Pakete, SQL nur in Repositories, Tkinter nur in `oberflaeche` | Logik und Speicherung getrennt; Oberfläche fehlt noch |
| [Hohe Kohäsion](#hohe-kohäsion) | Was zusammengehört, steht zusammen | je fachlicher Einheit eine Zeile Ansicht – Service – Repository | `speicherung.py` enthält nur Modulfunktionen |
| [Lose Kopplung](#lose-kopplung) | Wenige Abhängigkeiten, nur nach unten | Abhängigkeiten über den Konstruktor, Oberfläche ohne Datenbank | Richtung nach unten; Verbindung noch als Parameter (S-1) |
| [Information Hiding](#information-hiding) | Innere Details bleiben verborgen | interne Attribute, SQL nur im Repository, Datenobjekte | interne Funktion `_modulname_verfuegbar_pruefen` |
| [DRY](#dry--dont-repeat-yourself) | Jede Regel an einer Stelle | eine Prüffunktion je Regel, `KATEGORIEN` als einzige Quelle | Namensprüfung und Doppelprüfung je einmal |
| [KISS](#kiss--keep-it-simple-stupid) | So einfach wie möglich | keine Vererbung, keine Interfaces, nur Standardbibliothek | Funktionen, nur Standardbibliothek |

Die Abstraktion, ein weiteres Prinzip der Folien, ist nicht eigens aufgeführt. Sie zeigt
sich in den Schnittstellen: `ModulService.alle_laden()` liefert eine Liste von
`Modul`-Objekten, ohne dass die Ansicht die SQL-Abfrage oder die Tabelle kennt.

## Verwendetes Muster: Drei-Schichten-Architektur, verfeinert nach ADR-004

Der Lernzeit-Tracker folgt der Schichtenarchitektur aus Kursbuch Kap. 3.3.3 (S. 94–97)
mit drei Schichten ([ADR-002](../architecture/adr-002-schichtenarchitektur.md)). ADR-004
verfeinert jede Schicht zu einem Paket mit Klassen und Funktionsmodulen:

| Schicht im Kursbuch | Paket (geplant) | Inhalt | Heute im Code |
|---|---|---|---|
| Presentation Layer | `src/oberflaeche/` | `Hauptfenster`, vier Ansichten, `dialoge`, `formatierung` | fehlt noch |
| Business Logic Layer | `src/logik/` | vier Services, `module`, `aktivitaeten`, `wochenziele`, `wochenauswertung`, `kalenderwoche` | `src/anwendungslogik.py` (Teil von REQ-01) |
| Data Access Layer | `src/speicherung/` | drei Repositories, `datenbank` | `src/speicherung.py` (Tabelle `modul`) |

- **Regel:** Ansichten rufen Services auf, Services rufen Repositories auf. Die Oberfläche
  importiert weder `speicherung` noch `sqlite3` (ADR-004, Regel 1; NFR-05).
- **Neutral:** `src/datenobjekte.py` mit `Modul`, `Aktivitaet` und `Wochenuebersicht` dürfen
  alle Schichten nutzen (ADR-004, Regel 5).
- **Startmodul:** `src/main.py` gehört zu keiner Schicht. Es öffnet die Datenbank, erzeugt
  Repositories, Services und `Hauptfenster` und verbindet sie (S-7).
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

**Im heutigen Code (Stand vor #49):**

- `modulname_pruefen` prüft nur den Namen und gibt ihn bereinigt zurück; sie speichert
  nichts.
- `modul_speichern` speichert nur. Die Prüfung auf Doppelnamen steht in der eigenen
  Funktion `_modulname_verfuegbar_pruefen`.

**Grenzen:**

- Das `Hauptfenster` hat mehrere Aufgaben: das Fenster, die angezeigte Woche, den
  Wochenwechsel und das Weitergeben der `Wochenuebersicht` an die Ansichten. ADR-004 ordnet
  sie gemeinsam dem `Hauptfenster` zu. Zusammen bilden sie die Steuerung der angezeigten
  Woche; ändert sich diese Steuerung, ändert sich nur das `Hauptfenster`.
- `AktivitaetService.eintragen` prüft Datum, Dauer, Kategorie und Modul. Die Einzelprüfungen
  für Datum und Dauer liegen in `aktivitaeten`; der Service fügt sie zur Aufgabe
  „Aktivität eintragen“ zusammen.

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

**Im heutigen Code (Stand vor #49):**

- SQL-Befehle stehen nur in `src/speicherung.py`. `src/anwendungslogik.py` enthält kein
  SQL.
- `modul_anlegen` prüft zuerst den Namen mit `modulname_pruefen` und übergibt das Speichern
  an `speicherung.modul_speichern`.
- Die drei Unit-Tests in `TestModulname` prüfen `modulname_pruefen` ohne
  Datenbankverbindung.

**Grenzen:**

- Die Regel „Modulname nicht doppelt“ (E14) ist eine fachliche Regel, wird aber in der
  Speicherung geprüft: heute in `speicherung._modulname_verfuegbar_pruefen`, geplant in
  `ModulRepository._name_verfuegbar_pruefen`. Grund: Prüfen und Einfügen müssen in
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

**Im heutigen Code (Stand vor #49):** `src/speicherung.py` enthält nur Funktionen für die
Tabelle `modul`; `src/anwendungslogik.py` nur Funktionen der Modulverwaltung.

**Grenzen:** Nach dem Entwurf vom 03.12.2026 hätte `anwendungslogik.py` 16 Funktionen für
Module, Aktivitäten, Wochenziele und die Wochenübersicht enthalten. Diese geringe Kohäsion
war ein Grund für ADR-004. Der heutige Code hat die alte Struktur noch; die Aufteilung
entsteht erst mit #49.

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

**Im heutigen Code (Stand vor #49):**

- `anwendungslogik.py` importiert aus `speicherung.py`; `speicherung.py` importiert nichts
  aus dem Projekt.
- `anwendungslogik.py` nutzt nur drei Funktionen aus `speicherung.py`.
- Die Tests übergeben eine Datenbank im Arbeitsspeicher (`sqlite3.connect(":memory:")`).

**Grenzen:**

- Die Services hängen direkt von den konkreten Repositories ab. Eine Abstraktion
  dazwischen, wie sie das Dependency Inversion Principle (SOLID, Kursbuch Tab. 4.1)
  vorsieht, gibt es nicht. ADR-004 verzichtet bewusst darauf, weil es nur eine
  Speichertechnik gibt (KISS).
- Im heutigen Code wird die Verbindung noch als Parameter durch die Anwendungslogik
  gereicht (Entscheidung S-1, durch ADR-004 ersetzt). Das ändert sich erst mit #49.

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

**Im heutigen Code (Stand vor #49):**

- `speicherung._modulname_verfuegbar_pruefen` beginnt mit einem Unterstrich und ist damit
  als intern gekennzeichnet. `anwendungslogik.py` importiert nur `modul_speichern`,
  `modulname_aendern` und `module_laden`.
- Tabellen- und Spaltennamen kennt nur `speicherung.py`. Die Anwendungslogik erhält die
  Module als Liste von `(modul_id, name)`.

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

**Im heutigen Code (Stand vor #49):**

- `modulname_pruefen` wird von `modul_anlegen` und von `modul_umbenennen` aufgerufen. Die
  Regel für Modulnamen steht damit nur einmal im Code.
- `_modulname_verfuegbar_pruefen` wird von `modul_speichern` und `modulname_aendern`
  genutzt. Der Parameter `eigene_modul_id` sorgt dafür, dass beim Umbenennen das Modul
  selbst nicht als Doppelname zählt.

**Grenzen:**

- Die Kategorien und die Grenzen (z. B. 1440 Minuten, 50 Zeichen) stehen nach dem
  [Datenmodell](datenmodell.md) zusätzlich in den CHECK-Bedingungen von SQLite. Das ist
  eine bewusste Wiederholung zur Absicherung. Die Speicherung kann `aktivitaeten.KATEGORIEN`
  nicht importieren, ohne gegen die Aufrufrichtung zu verstoßen. Ändert sich eine Regel,
  müssen beide Stellen angepasst werden.
- Die Prüfung, ob `montag` ein Montag ist, steht im Entwurf bei `WochenzielService` und
  `WochenuebersichtService`, also an zwei Stellen. Wie sie bei der Umsetzung (#49) nur
  einmal geschrieben wird, ist noch nicht entschieden.
- In `tests/test_anwendungslogik.py` wiederholen fünf Tests den Aufbau der Datenbank
  (`sqlite3.connect(":memory:")` und `modultabelle_anlegen`). Das kann beim Umbau der
  Tests in eine gemeinsame `setUp`-Methode verschoben werden.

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

**Im heutigen Code (Stand vor #49):** `src/` enthält nur Funktionen und keine Klasse;
`module_laden` liefert eine einfache Liste von Tupeln. Es werden nur `sqlite3` und
`typing` aus der Standardbibliothek importiert.

**Grenzen:** Statt drei Dateien gibt es nach ADR-004 18 Python-Dateien (ohne
`__init__.py`), und `main` muss alle Objekte in der richtigen Reihenfolge erzeugen
(ADR-004, Konsequenzen). Das ist mehr Aufwand als der Entwurf vom 03.12.2026, aber jede
Datei bleibt klein und einzeln verständlich.

## Zusammenfassung

Der Entwurf nach ADR-004 setzt die Prinzipien über die Aufteilung in Pakete, Klassen und
Funktionsmodule um. Im vorhandenen Code der Modulverwaltung sind SRP auf Funktionsebene,
Separation of Concerns, Information Hiding, Kohäsion und DRY nachvollziehbar; lose
Kopplung nur eingeschränkt, weil die Verbindung noch als Parameter gereicht wird. Ob die
geplanten Klassen die Prinzipien einhalten, zeigt sich erst beim Umbau (#49) und bei der
Umsetzung der übrigen Anforderungen. Das prüfe ich im Code-Review, mit dem
[Coding-Standard](../coding-standard.md) und für NFR-05 mit der geplanten automatisierten
Importprüfung.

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
