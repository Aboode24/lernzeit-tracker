# UML-Moduldiagramm

**Stand:** 03.12.2026 (Paket 3, Issue #15). Grundlage ist der
[Schnittstellenentwurf](schnittstellen.md); beide zeigen dieselben Signaturen.

![UML-Moduldiagramm des Lernzeit-Trackers](moduldiagramm.svg)

## Was das Diagramm zeigt

Der Lernzeit-Tracker hat keine Klassen, sondern vier Python-Module mit Funktionen
(ADR-002). Das Diagramm zeigt deshalb Module statt Klassen. Dafür verwendet es die
UML-Klassennotation (Kursbuch Kap. 4.2):

- **Stereotyp «module»:** Jeder Kasten ist eine Python-Datei, keine Klasse. Ein solcher
  fachlicher Stereotyp ist nach Kap. 4.2.3 zulässig.
- **Attribute** sind Konstanten bzw. Modulvariablen, z. B. `KATEGORIEN` und
  `DATENBANKDATEI`. `DATENBANKDATEI` ist nur der Dateiname. Die Datei liegt im
  Projektstammverzeichnis; `src/main.py` bestimmt den Pfad aus seinem eigenen Speicherort
  (Entscheidung S-5 im [Schnittstellenentwurf](schnittstellen.md)).
- **Operationen** sind Funktionen in der Form `name(parameter: Typ): Rückgabetyp`
  (Kap. 4.2.5). Jeder Parameter und jede Rückgabe hat einen Typ. Lange Signaturen sind
  eingerückt umbrochen.
- **Sichtbarkeit:**
  - `+` bedeutet öffentlich.
  - `-` bedeutet intern; in Python beginnen solche Namen mit einem Unterstrich, z. B.
    `_modulname_verfuegbar_pruefen`.
- **Typen:** Die Angaben folgen Python 3.9 (`Optional[int]`, `List[Tuple[int, str]]`).
  `date` steht für `datetime.date`, `Connection` für `sqlite3.Connection`.
- **Abhängigkeiten:** Gestrichelte Pfeile mit «use» zeigen vom nutzenden zum genutzten
  Modul. Zwischen den Schichten verlaufen sie nur von oben nach unten (ADR-002):
  - `oberflaeche` → `anwendungslogik` → `speicherung`
  - `main` ist das Startmodul: Es öffnet über `speicherung` die Datenbank und startet
    danach `oberflaeche`.
- **«enumeration» Kategorie:** zeigt die vier festen Kategorien aus E3 als fachliche
  Wertemenge. Damit ist keine Python-Aufzählungsklasse (`enum.Enum`) festgelegt. Im
  Entwurf stehen die Kategorien als Zeichenketten in der Konstante
  `anwendungslogik.KATEGORIEN`.

## Umgesetzt und geplant

Das Diagramm zeigt den geplanten Endstand der ersten Version. Davon sind am 03.12.2026
vorhanden (Commit `d4bc219`):

- in `anwendungslogik`: `module_laden`; außerdem `modulname_pruefen`, `modul_anlegen`
  und `modul_umbenennen`, diese drei nur teilweise, weil die Längengrenze aus E14 noch
  fehlt;
- in `speicherung`: `modultabelle_anlegen`, `_modulname_verfuegbar_pruefen`,
  `modul_speichern`, `modulname_aendern`, `module_laden`.

Alle übrigen Elemente, auch die Module `main` und `oberflaeche`, sind geplant. Den Status
jeder Funktion nennt der [Schnittstellenentwurf](schnittstellen.md).

## Quelle

Das Bild `moduldiagramm.svg` wird mit dem Skript
[`diagramme_erzeugen.py`](diagramme_erzeugen.py) erzeugt. Das Skript ist die bearbeitbare
Quelle und erzeugt auch das Komponenten- und das Verteilungsdiagramm. Es nutzt nur die
Python-Standardbibliothek und gehört nicht zur Anwendung.

Aufruf aus dem Projektordner:

```powershell
py -3.9 docs/design/diagramme_erzeugen.py
```

Ändert sich eine Signatur, werden `schnittstellen.md` und das Skript gemeinsam angepasst.

## Änderungen

- **03.12.2026 (Paket 6):** Rückgabetyp von `aktivitaet_eintragen` von `None` auf `date`
  geändert (Entscheidung L-2 im [Schnittstellenentwurf](schnittstellen.md#entwurfsänderungen-nach-paket-6-entschieden-am-03122026)).
  Skript und Bild sind neu erzeugt; sonst ist das Diagramm unverändert.
