"""NFR-02 (#29): erzeugt genau 1.000 Testeinträge in einer Testkopie.

Hilfsskript für die Messung der Qualitätsanforderung NFR-02, gehört
nicht zur Anwendung. Messprotokoll: docs/testing/testlaeufe.md,
Abschnitt „Messung der Qualitätsanforderungen (Issue #29)“.

Aufruf:  py -3.9 werkzeuge/nfr02_testdaten.py <Testkopie> A|B

A: alle 1.000 Einträge in KW 50/2026 (07.12.-13.12.2026), ungünstigster Fall
B: 1.000 Einträge verteilt über 52 Wochen, KW 51/2025 bis KW 50/2026
In beiden Varianten: Module „Mathematik“ und „BWL“, Wochenziel KW 50 = 20 h.
Alle Einträge laufen über den echten AktivitaetService.eintragen, also mit
allen Prüfungen der Anwendung (Datum, Dauer, Kategorie, Modul).

Sicherheit: Nur Ordner mit „lernzeit-nfr-“ im Namen, nie der Projektordner,
und nur, wenn dort noch keine lernzeit.db existiert.

Übernommen am 16.12.2026 aus der Fassung, mit der am 15.12.2026 gemessen
wurde. Geändert sind nur der Schutzpfad (vorher fester lokaler Pfad des
Projektordners, jetzt der Ordner über werkzeuge/), Zeilenumbrüche,
Reihenfolge der Importe und dieser Docstring.
"""
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

# Projektordner dieses Repositorys (Ordner über werkzeuge/)
ECHTER_PROJEKTORDNER = Path(__file__).resolve().parent.parent
ANZAHL = 1000
KW50_MONTAG = date(2026, 12, 7)
ERSTER_MONTAG_B = date(2025, 12, 15)  # KW 51/2025
WOCHEN_B = 52


def ziel_pruefen(ordner: Path) -> Path:
    ordner = ordner.resolve()
    if (ordner == ECHTER_PROJEKTORDNER
            or ECHTER_PROJEKTORDNER in ordner.parents):
        sys.exit(f"ABBRUCH: {ordner} ist der echte Projektordner.")
    if not ordner.name.startswith("lernzeit-nfr-"):
        sys.exit(f"ABBRUCH: {ordner} ist keine NFR-Testkopie.")
    if not (ordner / "src" / "main.py").is_file():
        sys.exit(f"ABBRUCH: {ordner} enthält kein src/main.py.")
    db = ordner / "lernzeit.db"
    if db.exists():
        sys.exit(f"ABBRUCH: {db} existiert bereits.")
    return ordner


def termine(variante: str):
    if variante == "A":
        return [KW50_MONTAG + timedelta(days=i % 7) for i in range(ANZAHL)]
    return [ERSTER_MONTAG_B + timedelta(weeks=i % WOCHEN_B,
                                        days=(i // WOCHEN_B) % 7)
            for i in range(ANZAHL)]


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[2] not in ("A", "B"):
        sys.exit("Aufruf: py -3.9 nfr02_testdaten.py <Testkopie> A|B")
    ordner = ziel_pruefen(Path(sys.argv[1]))
    variante = sys.argv[2]
    db = ordner / "lernzeit.db"
    print(f"Zielordner: {ordner}\nDatenbank:  {db}\nVariante:   {variante}")
    sys.path.insert(0, str(ordner))
    import src
    from src.logik.aktivitaeten import KATEGORIEN, AktivitaetService
    from src.logik.module import ModulService
    from src.logik.wochenziele import WochenzielService
    from src.speicherung.aktivitaet_repository import AktivitaetRepository
    from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
    from src.speicherung.modul_repository import ModulRepository
    from src.speicherung.wochenziel_repository import WochenzielRepository
    assert Path(src.__file__).resolve().parent == ordner / "src", src.__file__

    heute = date.today()
    v = verbindung_oeffnen(str(db))
    try:
        tabellen_anlegen(v)
        mr = ModulRepository(v)
        ar = AktivitaetRepository(v)
        wr = WochenzielRepository(v)
        ms = ModulService(mr)
        for name in ("Mathematik", "BWL"):
            ms.anlegen(name)
        modul_ids = [m.modul_id for m in ms.alle_laden()]
        aservice = AktivitaetService(ar, mr)
        for i, tag in enumerate(termine(variante)):
            assert tag < heute
            # A: Kategorien wechseln je Eintrag. B: je Woche gemischt
            # (52 ist durch 4 teilbar; i % 4 gäbe jeder Woche nur eine
            # Kategorie, korrigiert am 15.12.2026 nach dem ersten Lauf)
            kategorie = KATEGORIEN[
                i % 4 if variante == "A" else (i // WOCHEN_B) % 4]
            modul_id = (modul_ids[(i // 4) % 2] if kategorie == "Lernen"
                        else None)
            aservice.eintragen(tag.strftime("%d.%m.%Y"),
                               str(1 + (i * 7) % 60),
                               kategorie, modul_id, heute)
        WochenzielService(wr).festlegen(KW50_MONTAG, "20")
    finally:
        v.close()

    # Kontrolle mit einer eigenen, schreibgeschützten Verbindung
    c = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    gesamt = c.execute("SELECT COUNT(*) FROM aktivitaet").fetchone()[0]
    kw50 = c.execute(
        "SELECT COUNT(*), SUM(dauer_minuten) FROM aktivitaet "
        "WHERE datum BETWEEN '2026-12-07' AND '2026-12-13'").fetchone()
    spanne = c.execute("SELECT MIN(datum), MAX(datum), COUNT(DISTINCT datum) "
                       "FROM aktivitaet").fetchone()
    kat = c.execute(
        "SELECT kategorie, COUNT(*) FROM aktivitaet GROUP BY kategorie "
        "ORDER BY kategorie").fetchall()
    ziel = c.execute("SELECT montag, ziel_minuten FROM wochenziel").fetchall()
    module = c.execute("SELECT COUNT(*) FROM modul").fetchone()[0]
    c.close()
    print(f"Einträge gesamt: {gesamt}")
    print(f"davon in KW 50: {kw50[0]} (Summe {kw50[1]} Minuten)")
    print(f"Datumsspanne: {spanne[0]} bis {spanne[1]}, "
          f"{spanne[2]} verschiedene Tage")
    print(f"Kategorien: {kat}")
    print(f"Module: {module}, Wochenziele: {ziel}")
    if gesamt != ANZAHL:
        sys.exit(f"FEHLER: {gesamt} statt {ANZAHL} Einträge")
    print("OK: genau 1000 Einträge")


if __name__ == "__main__":
    main()
