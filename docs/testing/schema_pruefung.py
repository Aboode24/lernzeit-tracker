"""Prüft die Tabellendefinition aus docs/design/datenmodell.md mit SQLite.

Einmaliges Prüfskript für Issue #16, kein Teil der Anwendung und kein Teil
der Tests in tests/. Es liest den SQL-Block unter der Überschrift
„Tabellendefinition (Entwurf)“ unverändert aus dem Datenmodell, legt die
Tabellen in einer Datenbank im Arbeitsspeicher (":memory:") an und fügt
gültige und ungültige Datensätze ein. Die Datei lernzeit.db wird nie
geöffnet. Das Datenmodell wird nur gelesen.

Aufruf:
    py -3.9 schema_pruefung.py <Pfad zu docs/design/datenmodell.md>

Rückgabewert: 0, wenn alle Fälle wie erwartet ausgehen, sonst 1.
"""
import platform
import re
import sqlite3
import sys
from pathlib import Path
from typing import Callable, List, Optional, Tuple

ANGENOMMEN = "angenommen"
ABGELEHNT = "abgelehnt"
UEBERSCHRIFT = "## Tabellendefinition (Entwurf)"


def sql_aus_datenmodell_lesen(pfad: Path) -> str:
    """Liefert den ersten SQL-Block nach der Überschrift der Definition."""
    text = pfad.read_text(encoding="utf-8")
    start = text.find(UEBERSCHRIFT)
    if start == -1:
        raise SystemExit(f"Überschrift {UEBERSCHRIFT!r} nicht gefunden.")
    treffer = re.search(r"```sql\r?\n(.*?)```", text[start:], re.S)
    if treffer is None:
        raise SystemExit("Kein SQL-Block nach der Überschrift gefunden.")
    return treffer.group(1)


def verbindung_mit_schema(sql: str, fremdschluessel: bool = True):
    """Öffnet eine leere Datenbank im Arbeitsspeicher mit den Tabellen.

    Legt zusätzlich das Modul 1 („Mathematik“) an, damit Lernaktivitäten
    einen gültigen Fremdschlüssel haben können.
    """
    verbindung = sqlite3.connect(":memory:")
    wert = "ON" if fremdschluessel else "OFF"
    verbindung.execute(f"PRAGMA foreign_keys = {wert}")
    verbindung.executescript(sql)
    verbindung.execute("INSERT INTO modul (modul_id, name) VALUES (1, 'Mathematik')")
    verbindung.commit()
    return verbindung


def einfuegen(tabelle: str, spalten: Tuple[str, ...], werte: tuple):
    """Erzeugt einen Prüfschritt, der genau einen Datensatz einfügt."""
    platzhalter = ", ".join("?" for _ in spalten)
    befehl = (
        f"INSERT INTO {tabelle} ({', '.join(spalten)}) "
        f"VALUES ({platzhalter})"
    )

    def schritt(verbindung):
        verbindung.execute(befehl, werte)

    return schritt


def aktivitaet(datum, dauer=30, kategorie="Arbeit", modul_id=None):
    return einfuegen(
        "aktivitaet",
        ("datum", "dauer_minuten", "kategorie", "modul_id"),
        (datum, dauer, kategorie, modul_id),
    )


def wochenziel(montag, ziel=180):
    return einfuegen("wochenziel", ("montag", "ziel_minuten"), (montag, ziel))


def modul(name):
    return einfuegen("modul", ("name",), (name,))


def zweimal(schritt1, schritt2):
    def schritt(verbindung):
        schritt1(verbindung)
        schritt2(verbindung)

    return schritt


def modul_mit_aktivitaet_loeschen(verbindung):
    verbindung.execute(
        "INSERT INTO aktivitaet (datum, dauer_minuten, kategorie, modul_id) "
        "VALUES ('2026-11-12', 45, 'Lernen', 1)"
    )
    verbindung.execute("DELETE FROM modul WHERE modul_id = 1")


def beispielwoche_einfuegen(verbindung):
    """Beispiel KW 46 aus dem Datenmodell (Abschnitt „Beispiel“)."""
    verbindung.execute("INSERT INTO modul (modul_id, name) VALUES (2, 'BWL')")
    zeilen = [
        ("2026-11-09", 45, "Lernen", 1),
        ("2026-11-10", 30, "Lernen", 1),
        ("2026-11-11", 60, "Lernen", 2),
        ("2026-11-12", 120, "Arbeit", None),
        ("2026-11-15", 90, "Freizeit", None),
        ("2026-11-16", 40, "Lernen", 1),
    ]
    verbindung.executemany(
        "INSERT INTO aktivitaet (datum, dauer_minuten, kategorie, modul_id) "
        "VALUES (?, ?, ?, ?)",
        zeilen,
    )
    verbindung.execute(
        "INSERT INTO wochenziel (montag, ziel_minuten) "
        "VALUES ('2026-11-09', 180)"
    )


def ziel_loeschen_aktivitaeten_bleiben(verbindung):
    """E9, AC-04.11: Löschen des Ziels lässt die Aktivitäten unverändert."""
    beispielwoche_einfuegen(verbindung)
    vorher = verbindung.execute("SELECT count(*) FROM aktivitaet").fetchone()
    verbindung.execute("DELETE FROM wochenziel WHERE montag = '2026-11-09'")
    nachher = verbindung.execute("SELECT count(*) FROM aktivitaet").fetchone()
    if vorher != nachher:
        raise AssertionError(f"Aktivitäten vorher {vorher}, nachher {nachher}")


# (Gruppe, Beschreibung, Prüfschritt, erwartetes Ergebnis, Fremdschlüssel an)
Fall = Tuple[str, str, Callable, str, bool]

FAELLE: List[Fall] = [
    # Modulname (E14). Leerzeichen am Rand und Eindeutigkeit prüft nur Python.
    ("Modul", "Name mit 1 Zeichen", modul("A"), ANGENOMMEN, True),
    ("Modul", "Name mit 50 Zeichen", modul("M" * 50), ANGENOMMEN, True),
    ("Modul", "Name mit 51 Zeichen", modul("M" * 51), ABGELEHNT, True),
    ("Modul", "leerer Name ''", modul(""), ABGELEHNT, True),
    ("Modul", "Name NULL", modul(None), ABGELEHNT, True),
    ("Modul", "Name '  Statistik  ' (Rand prüft nur Python)",
     modul("  Statistik  "), ANGENOMMEN, True),
    ("Modul", "'mathematik' neben 'Mathematik' (Eindeutigkeit nur Python, T-2)",
     modul("mathematik"), ANGENOMMEN, True),
    # Datum der Aktivität (REQ-02).
    ("Datum", "2026-11-12", aktivitaet("2026-11-12"), ANGENOMMEN, True),
    ("Datum", "Schaltjahr 2024-02-29", aktivitaet("2024-02-29"), ANGENOMMEN, True),
    ("Datum", "Schaltjahr 2000-02-29", aktivitaet("2000-02-29"), ANGENOMMEN, True),
    ("Datum", "Jahr 0001-01-01 (kleinstes Jahr in Python)",
     aktivitaet("0001-01-01"), ANGENOMMEN, True),
    ("Datum", "Jahr 9999-12-31 (größtes Jahr in Python)",
     aktivitaet("9999-12-31"), ANGENOMMEN, True),
    ("Datum", "kein Schaltjahr 2025-02-29", aktivitaet("2025-02-29"), ABGELEHNT, True),
    ("Datum", "kein Schaltjahr 1900-02-29", aktivitaet("1900-02-29"), ABGELEHNT, True),
    ("Datum", "2026-02-30", aktivitaet("2026-02-30"), ABGELEHNT, True),
    ("Datum", "2026-04-31", aktivitaet("2026-04-31"), ABGELEHNT, True),
    ("Datum", "Monat 13: 2026-13-01", aktivitaet("2026-13-01"), ABGELEHNT, True),
    ("Datum", "Monat 00: 2026-00-10", aktivitaet("2026-00-10"), ABGELEHNT, True),
    ("Datum", "Tag 00: 2026-11-00", aktivitaet("2026-11-00"), ABGELEHNT, True),
    ("Datum", "Tag 32: 2026-01-32", aktivitaet("2026-01-32"), ABGELEHNT, True),
    ("Datum", "Jahr 0000-01-01", aktivitaet("0000-01-01"), ABGELEHNT, True),
    ("Datum", "Format 12.11.2026", aktivitaet("12.11.2026"), ABGELEHNT, True),
    ("Datum", "Format 2026-1-5", aktivitaet("2026-1-5"), ABGELEHNT, True),
    ("Datum", "Format 2026/11/12", aktivitaet("2026/11/12"), ABGELEHNT, True),
    ("Datum", "Format 20261112", aktivitaet("20261112"), ABGELEHNT, True),
    ("Datum", "mit Uhrzeit 2026-11-12 10:00", aktivitaet("2026-11-12 10:00"), ABGELEHNT, True),
    ("Datum", "mit Uhrzeit 2026-11-12T10:00", aktivitaet("2026-11-12T10:00"), ABGELEHNT, True),
    ("Datum", "Leerzeichen davor ' 2026-11-12'", aktivitaet(" 2026-11-12"), ABGELEHNT, True),
    ("Datum", "Leerzeichen danach '2026-11-12 '", aktivitaet("2026-11-12 "), ABGELEHNT, True),
    ("Datum", "julianisches Datum als Text '2461356.5'", aktivitaet("2461356.5"), ABGELEHNT, True),
    ("Datum", "leerer Text ''", aktivitaet(""), ABGELEHNT, True),
    ("Datum", "NULL", aktivitaet(None), ABGELEHNT, True),
    ("Datum", "Zukunft 2099-01-01 (E13 prüft nur Python)",
     aktivitaet("2099-01-01"), ANGENOMMEN, True),
    # Dauer (E12).
    ("Dauer", "1 Minute", aktivitaet("2026-11-12", 1), ANGENOMMEN, True),
    ("Dauer", "1440 Minuten", aktivitaet("2026-11-12", 1440), ANGENOMMEN, True),
    ("Dauer", "0 Minuten", aktivitaet("2026-11-12", 0), ABGELEHNT, True),
    ("Dauer", "-5 Minuten", aktivitaet("2026-11-12", -5), ABGELEHNT, True),
    ("Dauer", "1441 Minuten", aktivitaet("2026-11-12", 1441), ABGELEHNT, True),
    ("Dauer", "2.5 Minuten (Dezimalzahl)", aktivitaet("2026-11-12", 2.5), ABGELEHNT, True),
    ("Dauer", "Text 'dreißig'", aktivitaet("2026-11-12", "dreißig"), ABGELEHNT, True),
    ("Dauer", "NULL", aktivitaet("2026-11-12", None), ABGELEHNT, True),
    # Kategorie und Modul (E3, E4, REQ-03).
    ("Kategorie", "Lernen mit Modul 1", aktivitaet("2026-11-12", 45, "Lernen", 1), ANGENOMMEN, True),
    ("Kategorie", "Arbeit ohne Modul", aktivitaet("2026-11-12", 45, "Arbeit"), ANGENOMMEN, True),
    ("Kategorie", "Freizeit ohne Modul", aktivitaet("2026-11-12", 45, "Freizeit"), ANGENOMMEN, True),
    ("Kategorie", "Sonstiges ohne Modul", aktivitaet("2026-11-12", 45, "Sonstiges"), ANGENOMMEN, True),
    ("Kategorie", "unbekannt 'Schlafen'", aktivitaet("2026-11-12", 45, "Schlafen"), ABGELEHNT, True),
    ("Kategorie", "Kleinschreibung 'lernen' mit Modul 1",
     aktivitaet("2026-11-12", 45, "lernen", 1), ABGELEHNT, True),
    ("Kategorie", "NULL", aktivitaet("2026-11-12", 45, None), ABGELEHNT, True),
    ("Kategorie", "Lernen ohne Modul", aktivitaet("2026-11-12", 45, "Lernen"), ABGELEHNT, True),
    ("Kategorie", "Arbeit mit Modul 1", aktivitaet("2026-11-12", 45, "Arbeit", 1), ABGELEHNT, True),
    # Fremdschlüssel (REQ-03, T-4).
    ("Fremdschlüssel", "Lernen mit nicht vorhandenem Modul 99 (foreign_keys = ON)",
     aktivitaet("2026-11-12", 45, "Lernen", 99), ABGELEHNT, True),
    ("Fremdschlüssel", "Lernen mit nicht vorhandenem Modul 99 (foreign_keys = OFF)",
     aktivitaet("2026-11-12", 45, "Lernen", 99), ANGENOMMEN, False),
    ("Fremdschlüssel", "Modul mit Lernaktivität löschen (foreign_keys = ON)",
     modul_mit_aktivitaet_loeschen, ABGELEHNT, True),
    # Wochenziel: Montag (E9, E10, E11).
    ("Wochenziel", "Montag 2026-11-30", wochenziel("2026-11-30"), ANGENOMMEN, True),
    ("Wochenziel", "Montag im Schaltjahr 2024-02-26", wochenziel("2024-02-26"), ANGENOMMEN, True),
    ("Wochenziel", "vergangener Montag 2020-01-06", wochenziel("2020-01-06"), ANGENOMMEN, True),
    ("Wochenziel", "künftiger Montag 2030-12-30", wochenziel("2030-12-30"), ANGENOMMEN, True),
    ("Wochenziel", "Dienstag 2026-12-01", wochenziel("2026-12-01"), ABGELEHNT, True),
    ("Wochenziel", "Sonntag 2026-11-29", wochenziel("2026-11-29"), ABGELEHNT, True),
    ("Wochenziel", "ungültiger Tag 2026-02-30", wochenziel("2026-02-30"), ABGELEHNT, True),
    ("Wochenziel", "Jahr 0000-01-03", wochenziel("0000-01-03"), ABGELEHNT, True),
    ("Wochenziel", "Format 30.11.2026", wochenziel("30.11.2026"), ABGELEHNT, True),
    ("Wochenziel", "Montag NULL", wochenziel(None), ABGELEHNT, True),
    ("Wochenziel", "zweites Ziel für denselben Montag",
     zweimal(wochenziel("2026-11-30", 180), wochenziel("2026-11-30", 240)), ABGELEHNT, True),
    # Wochenziel: Minuten (E15).
    ("Wochenziel", "60 Minuten (1 Stunde)", wochenziel("2026-11-30", 60), ANGENOMMEN, True),
    ("Wochenziel", "180 Minuten", wochenziel("2026-11-30", 180), ANGENOMMEN, True),
    ("Wochenziel", "10080 Minuten (168 Stunden)", wochenziel("2026-11-30", 10080), ANGENOMMEN, True),
    ("Wochenziel", "0 Minuten", wochenziel("2026-11-30", 0), ABGELEHNT, True),
    ("Wochenziel", "59 Minuten", wochenziel("2026-11-30", 59), ABGELEHNT, True),
    ("Wochenziel", "90 Minuten (nicht durch 60 teilbar)", wochenziel("2026-11-30", 90), ABGELEHNT, True),
    ("Wochenziel", "10140 Minuten (169 Stunden)", wochenziel("2026-11-30", 10140), ABGELEHNT, True),
    ("Wochenziel", "120.5 Minuten (Dezimalzahl)", wochenziel("2026-11-30", 120.5), ABGELEHNT, True),
    ("Wochenziel", "Minuten NULL", wochenziel("2026-11-30", None), ABGELEHNT, True),
    # Gesamtbeispiel aus dem Datenmodell.
    ("Beispiel", "Beispielwoche KW 46 aus dem Datenmodell", beispielwoche_einfuegen, ANGENOMMEN, True),
    ("Beispiel", "Wochenziel löschen, Aktivitäten bleiben (AC-04.11)",
     ziel_loeschen_aktivitaeten_bleiben, ANGENOMMEN, True),
]


def fall_ausfuehren(sql: str, schritt: Callable, fremdschluessel: bool) -> Tuple[str, str]:
    """Führt einen Fall in einer neuen Datenbank aus.

    Rückgabe: (Ergebnis, Meldung). Ergebnis ist ANGENOMMEN, ABGELEHNT oder
    FEHLER (unerwartete Ausnahme, die keine Integritätsverletzung ist).
    """
    verbindung = verbindung_mit_schema(sql, fremdschluessel)
    try:
        with verbindung:
            schritt(verbindung)
        return ANGENOMMEN, ""
    except sqlite3.IntegrityError as fehler:
        return ABGELEHNT, str(fehler)
    except Exception as fehler:  # noqa: BLE001 - jeder andere Fehler zählt als Abweichung
        return "FEHLER", f"{type(fehler).__name__}: {fehler}"
    finally:
        verbindung.close()


def umgebung_pruefen(sql: str) -> List[str]:
    """Prüft PRAGMA foreign_keys und das Anlegen der Tabellen."""
    probleme = []
    verbindung = verbindung_mit_schema(sql)
    try:
        if verbindung.execute("PRAGMA foreign_keys").fetchone() != (1,):
            probleme.append("PRAGMA foreign_keys ist nicht eingeschaltet.")
        tabellen = [
            zeile[0]
            for zeile in verbindung.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
            )
        ]
        if tabellen != ["aktivitaet", "modul", "wochenziel"]:
            probleme.append(f"Unerwartete Tabellen: {tabellen}")
        indizes = verbindung.execute(
            "SELECT count(*) FROM sqlite_master WHERE type = 'index' "
            "AND name = 'aktivitaet_datum_idx'"
        ).fetchone()[0]
        if indizes != 0:
            probleme.append("Index aktivitaet_datum_idx wurde angelegt (T-3: verschoben).")
    finally:
        verbindung.close()
    return probleme


def main(argumente: List[str]) -> int:
    if len(argumente) != 2:
        print("Aufruf: py -3.9 schema_pruefung.py <Pfad zu docs/design/datenmodell.md>")
        return 2
    pfad = Path(argumente[1])
    sql = sql_aus_datenmodell_lesen(pfad)

    print("SQLite-Schemaprüfung für docs/design/datenmodell.md (Issue #16)")
    print(f"Python  {platform.python_version()}")
    print(f"SQLite  {sqlite3.sqlite_version}")
    print(f"Datei   {pfad.resolve()}")
    print("Datenbank: nur im Arbeitsspeicher (:memory:)")
    print(f"SQL-Block: {len(sql.splitlines())} Zeilen, "
          f"{sql.count('CREATE TABLE')} CREATE-TABLE-Befehle")
    print()

    probleme = umgebung_pruefen(sql)
    for problem in probleme:
        print(f"UMGEBUNG ABWEICHUNG: {problem}")
    if not probleme:
        print("Umgebung: 3 Tabellen angelegt, foreign_keys = 1, kein Index (T-3)")
    print()

    abweichungen = 0
    gruppe_vorher: Optional[str] = None
    for nummer, (gruppe, text, schritt, erwartet, fk) in enumerate(FAELLE, 1):
        if gruppe != gruppe_vorher:
            print(f"--- {gruppe} ---")
            gruppe_vorher = gruppe
        ergebnis, meldung = fall_ausfuehren(sql, schritt, fk)
        passt = ergebnis == erwartet
        if not passt:
            abweichungen += 1
        markierung = "OK        " if passt else "ABWEICHUNG"
        zeile = f"{markierung} {nummer:2d}. {text}: erwartet {erwartet}, tatsächlich {ergebnis}"
        if meldung:
            zeile += f" ({' '.join(meldung.split())})"
        print(zeile)

    print()
    print(f"Fälle: {len(FAELLE)}, wie erwartet: {len(FAELLE) - abweichungen}, "
          f"Abweichungen: {abweichungen}")
    if abweichungen == 0 and not probleme:
        print("ERGEBNIS: ALLE FÄLLE WIE ERWARTET")
        return 0
    print("ERGEBNIS: ABWEICHUNGEN GEFUNDEN")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
