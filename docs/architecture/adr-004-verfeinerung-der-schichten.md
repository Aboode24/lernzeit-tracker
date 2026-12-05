# ADR-004 – Verfeinerung der Schichten in Ansichten, Services und Repositories

**Status:** Angenommen am 05.12.2026. Ergänzt [ADR-002](adr-002-schichtenarchitektur.md):
Die drei Schichten und die Aufrufrichtung bleiben; ersetzt wird nur die Festlegung
„Jede Schicht ist ein Python-Modul mit Funktionen, ohne eigene Klassen“.

## Kontext

Nach [ADR-002](adr-002-schichtenarchitektur.md) besteht jede Schicht aus genau einer
Datei: `oberflaeche.py`, `anwendungslogik.py` und `speicherung.py`. Im Feedback vom
04.12.2026 hat der Professor die drei Schichten als Komponenten akzeptiert, den Zuschnitt
darin aber als zu grob bewertet: Module, Aktivitäten und Wochen sind unterschiedliche
Einheiten, und jede Einheit soll eine konzentrierte Aufgabe haben. Als Beispiele nannte
er Services in der Anwendungslogik und Ansichten (Views) in der Oberfläche.

Im bisherigen Entwurf zeigt sich das so:

- `anwendungslogik.py` ist für Modulverwaltung, Aktivitäten, Kalenderwoche, Wochenziel,
  Auswertung und Textformatierung zuständig, hat also sechs Gründe für Änderungen.
- `speicherung.py` enthält Verbindung, Tabellenaufbau und den Zugriff auf drei Tabellen.
- `oberflaeche.py` enthält alle Ansichten; ihr Zustand liegt in Modulvariablen.
- Die Datenbankverbindung wird als Parameter durch alle Schichten gereicht. Dadurch
  kennt auch die Oberfläche `sqlite3`.

Die Qualitätsanforderung NFR-05 (Modularität) verlangt, dass Abhängigkeiten nur von oben
nach unten verlaufen ([Qualitätsanforderungen](../requirements/qualitaetsanforderungen.md)).

## Entscheidung

Jede Schicht wird ein Paket. Darin hat jede Klasse oder jedes Modul genau eine Aufgabe.
Der folgende Zuschnitt ist mein eigener Entwurf; der Professor hat nur die Richtung
vorgegeben.

| Paket (Komponente) | Inhalt | Aufgabe |
|---|---|---|
| `src/oberflaeche/` | `Hauptfenster` | Fenster, angezeigte Woche, Wochenwechsel; aktualisiert die Ansichten |
| | `ModulAnsicht`, `AktivitaetAnsicht`, `WochenzielAnsicht`, `WochenuebersichtAnsicht` | je eine Ansicht für eine fachliche Aufgabe |
| | `dialoge`, `formatierung` (Funktionen) | Meldungen und Sicherheitsabfrage; Anzeige von Stunden und Minuten |
| `src/logik/` | `ModulService`, `AktivitaetService`, `WochenzielService`, `WochenuebersichtService` | Eingaben prüfen, fachliche Regeln anwenden, Repositories aufrufen |
| | `kalenderwoche` (Funktionen) | Montag und Kalenderwoche bestimmen, Woche wechseln |
| `src/speicherung/` | `ModulRepository`, `AktivitaetRepository`, `WochenzielRepository` | Zugriff auf je eine Tabelle |
| | `datenbank` (Funktionen) | Verbindung öffnen, Tabellen anlegen |
| `src/` | `datenobjekte`: `Modul`, `Aktivitaet`, `Wochenuebersicht` | unveränderliche Datenobjekte (`@dataclass(frozen=True)`), die zwischen den Schichten übergeben werden |
| `src/` | `main` | Startmodul: erzeugt Verbindung, Repositories, Services und Hauptfenster und verbindet sie |

Dazu gelten diese Regeln:

1. **Aufrufrichtung wie in ADR-002:** Ansichten rufen Services auf, Services rufen
   Repositories auf. Die Oberfläche importiert weder `speicherung` noch `sqlite3`; die
   Datenspeicherung importiert nicht die Anwendungslogik (NFR-05).
2. **Klassen nur bei Zustand oder Abhängigkeiten:** Repositories erhalten die Verbindung
   einmal im Konstruktor, Services ihre Repositories, Ansichten ihren Service. Reine
   Berechnungen ohne Zustand bleiben Funktionen.
3. **Keine Vererbung eigener Klassen, keine Interfaces oder abstrakten Basisklassen.**
   Es gibt je Aufgabe nur eine Umsetzung.
4. **Ansichten kennen sich nicht gegenseitig.** Nach einer Änderung melden sie die
   Woche an das `Hauptfenster`, das alle Ansichten aktualisiert.
5. **Datenobjekte liegen in einem neutralen Modul** `src/datenobjekte.py`, das nur die
   Standardbibliothek importiert. So kann die Datenspeicherung Datenobjekte
   zurückgeben, ohne die Anwendungslogik zu importieren.

Begründung (Folien 04-design):

- Separation of Concerns und hohe Kohäsion: Jede Klasse hat einen Grund für Änderungen
  (Folien 5, 9 und 12).
- Information Hiding: Der Zustand der Ansichten und die Verbindung liegen in
  internen Attributen statt in Modulvariablen oder Parametern (Folie 7).
- Geringe Kopplung: Die Oberfläche kennt keine Datenbank mehr; nur `main` verbindet die
  Teile (Folie 9).
- KISS und Komposition vor Vererbung: Objekte werden über den Konstruktor
  zusammengesetzt; auf Interfaces und Vererbung verzichte ich (Folien 11 und 35).

## Alternativen

| Alternative | Warum nicht gewählt |
|---|---|
| Unverändert lassen: drei Dateien mit Funktionen | widerspricht dem Feedback; eine Datei hat mehrere Gründe für Änderungen |
| Feinere Module nur mit Funktionen, gleicher Zuschnitt ohne Klassen | Die Verbindung müsste weiter durch die Schichten gereicht werden; der Zustand der Oberfläche bliebe in Modulvariablen. |
| Zusätzlich Interfaces für Repositories (Folie 12, DIP) | Es gibt nur eine Speichertechnik ([ADR-003](adr-003-datenspeicherung.md)); Integrationstests nutzen eine echte SQLite-Datenbank im Arbeitsspeicher. Ein Interface brächte nur zusätzlichen Code (KISS, Folie 11). |

## Konsequenzen

**Positiv:**

- Jede Anforderung lässt sich wenigen Klassen zuordnen, zum Beispiel REQ-04 der
  `WochenzielAnsicht`, dem `WochenzielService` und dem `WochenzielRepository`
  (Ziel festlegen, ändern, löschen) sowie dem `WochenuebersichtService` (Zielvergleich).
- Reine Funktionen wie die Eingabeprüfung und die Kalenderwoche werden mit Unit-Tests
  ohne Datenbank und ohne Fenster geprüft. Services werden zusammen mit ihren
  Repositories auf einer SQLite-Datenbank im Arbeitsspeicher geprüft; das sind
  Integrationstests, ebenfalls ohne Fenster.
- NFR-05 ist automatisch prüfbar, weil jede Schicht ein eigenes Paket ist.

**Negativ:**

- Statt drei Dateien gibt es 18 Python-Dateien (ohne `__init__.py`). Das Klassendiagramm,
  die Schnittstellen und die Sequenzdiagramme müssen angepasst werden.
- Vorhandener Code (Modulverwaltung) und seine 8 Tests müssen umgebaut werden; die
  Testfälle bleiben fachlich gleich.
- Ohne Interfaces hängen die Services direkt von den konkreten Repositories ab. Käme
  eine zweite Speichertechnik hinzu, müsste diese Entscheidung überprüft werden.
- `main` muss alle Objekte in der richtigen Reihenfolge erzeugen.

## Bezug zu den Qualitätsanforderungen

- **NFR-05 (Modularität):** direkt unterstützt durch die Pakete und Regel 1. Der
  Nachweis mit der automatisierten Importprüfung steht noch aus.
- **NFR-01, NFR-02, NFR-04:** Die Anforderungen bleiben unverändert; die Bedienung, die
  Abfragen und die Transaktionen ändern sich durch diese Entscheidung nicht. Ihre
  Erfüllung muss weiterhin nachgewiesen werden; die Nachweise stehen noch aus.
