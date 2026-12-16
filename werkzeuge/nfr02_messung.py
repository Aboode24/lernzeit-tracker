"""NFR-02 (#29): misst die Anzeige der Wochenübersicht in einer Testkopie.

Hilfsskript für die Messung der Qualitätsanforderung NFR-02, gehört
nicht zur Anwendung. Messprotokoll: docs/testing/testlaeufe.md,
Abschnitt „Messung der Qualitätsanforderungen (Issue #29)“.

Aufruf:  py -3.9 werkzeuge/nfr02_messung.py <Testkopie> <Ausgabe.json>

Aufbau des Fensters wie in src/main.py (gleiche Klassen, gleiche Reihenfolge).
Zeitmessung mit time.perf_counter() vom Auslösen des echten Knopfs (invoke)
bis wurzel.update() zurückkehrt, also bis Tk alle anstehenden Ereignisse
und Zeichenaufträge abgearbeitet hat.

Hauptmessung (D2): Wochenwechsel KW 51 -> KW 50 mit „◀ Vorherige Woche“,
während der Bereich „Wochenübersicht“ angezeigt wird, 5 Durchläufe.
Zusatzmessungen: App-Start bis zum gezeichneten Fenster (5x) und
Reiterwechsel „Aktivität eintragen“ -> „Wochenübersicht“ (5x).
Die Datenbank wird nur gelesen; die Anwendung schreibt beim Anzeigen nichts.

Übernommen am 16.12.2026 aus der Fassung, mit der am 15.12.2026 die gültigen
Läufe gemessen wurden. Geändert sind nur der Schutzpfad (vorher fester
lokaler Pfad des Projektordners, jetzt der Ordner über werkzeuge/),
Zeilenumbrüche, Reihenfolge der Importe und dieser Docstring.
"""
import json
import platform
import sqlite3
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path

# Projektordner dieses Repositorys (Ordner über werkzeuge/)
ECHTER_PROJEKTORDNER = Path(__file__).resolve().parent.parent
DURCHLAEUFE = 5


def ziel_pruefen(ordner: Path) -> Path:
    ordner = ordner.resolve()
    if (ordner == ECHTER_PROJEKTORDNER
            or ECHTER_PROJEKTORDNER in ordner.parents):
        sys.exit(f"ABBRUCH: {ordner} ist der echte Projektordner.")
    if not ordner.name.startswith("lernzeit-nfr-"):
        sys.exit(f"ABBRUCH: {ordner} ist keine NFR-Testkopie.")
    db = ordner / "lernzeit.db"
    if not db.is_file():
        sys.exit(f"ABBRUCH: {db} fehlt.")
    c = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    n = c.execute("SELECT COUNT(*) FROM aktivitaet").fetchone()[0]
    c.close()
    if n != 1000:
        sys.exit(f"ABBRUCH: {n} statt 1000 Einträge.")
    return ordner


def widget_finden(wurzel, name):
    stapel = [wurzel]
    while stapel:
        w = stapel.pop()
        if w.winfo_name() == name:
            return w
        stapel.extend(w.winfo_children())
    raise LookupError(name)


def alle_widgets(wurzel):
    stapel, alle = [wurzel], []
    while stapel:
        w = stapel.pop()
        alle.append(w)
        stapel.extend(w.winfo_children())
    return alle


def main() -> None:
    ordner = ziel_pruefen(Path(sys.argv[1]))
    ausgabe = Path(sys.argv[2])
    db = ordner / "lernzeit.db"
    print(f"Testkopie: {ordner}\nDatenbank: {db} (1000 Einträge geprüft)")
    sys.path.insert(0, str(ordner))
    from tkinter import Tk, ttk

    import src
    from src.logik.aktivitaeten import AktivitaetService
    from src.logik.module import ModulService
    from src.logik.wochenauswertung import WochenuebersichtService
    from src.logik.wochenziele import WochenzielService
    from src.oberflaeche.hauptfenster import Hauptfenster
    from src.speicherung.aktivitaet_repository import AktivitaetRepository
    from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
    from src.speicherung.modul_repository import ModulRepository
    from src.speicherung.wochenziel_repository import WochenzielRepository
    assert Path(src.__file__).resolve().parent == ordner / "src", src.__file__

    def app_aufbauen():
        # wie src/main.py
        v = verbindung_oeffnen(str(db))
        tabellen_anlegen(v)
        mr = ModulRepository(v)
        ar = AktivitaetRepository(v)
        wr = WochenzielRepository(v)
        wurzel = Tk()
        Hauptfenster(wurzel, ModulService(mr), AktivitaetService(ar, mr),
                     WochenzielService(wr), WochenuebersichtService(ar, wr),
                     date.today)
        return v, wurzel

    ergebnis = {
        "testkopie": str(ordner),
        "commit": subprocess.run(
            ["git", "-C", str(ordner), "log", "-1", "--format=%h"],
            capture_output=True, text=True).stdout.strip(),
        "zeitpunkt": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
        "python": platform.python_version(),
        "sqlite": sqlite3.sqlite_version,
        "heute": date.today().isoformat(),
    }

    # Zusatzmessung 1: App-Start bis zum gezeichneten Fenster
    start = []
    for _ in range(DURCHLAEUFE):
        t0 = time.perf_counter()
        v, wurzel = app_aufbauen()
        wurzel.update()
        start.append(time.perf_counter() - t0)
        woche_beim_start = widget_finden(wurzel, "woche_zurueck_knopf").master
        texte = [w.cget("text") for w in woche_beim_start.winfo_children()
                 if isinstance(w, ttk.Label)]
        wurzel.destroy()
        v.close()
    ergebnis["start_s"] = start
    ergebnis["start_woche"] = [t for t in texte if "KW" in str(t)]

    # Hauptmessung und Zusatzmessung 2 in einem Fenster
    v, wurzel = app_aufbauen()
    wurzel.update()
    zurueck = widget_finden(wurzel, "woche_zurueck_knopf")
    vor = widget_finden(wurzel, "woche_vor_knopf")
    nav_uebersicht = widget_finden(wurzel, "nav_wochenuebersicht")
    nav_aktivitaet = widget_finden(wurzel, "nav_aktivitaet")
    nav_uebersicht.invoke()
    wurzel.update()

    c = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    soll_kw50 = c.execute(
        "SELECT COUNT(*) FROM aktivitaet WHERE datum "
        "BETWEEN '2026-12-07' AND '2026-12-13'").fetchone()[0]
    c.close()
    eintrag_liste = widget_finden(wurzel, "eintrag_liste")

    def angezeigte_woche():
        return [w.cget("text") for w in zurueck.master.winfo_children()
                if isinstance(w, ttk.Label) and "KW" in str(w.cget("text"))]

    # Ausgangslage jedes Durchlaufs: KW 51 (aktuelle Woche, leer)
    assert any("KW 51" in t for t in angezeigte_woche()), angezeigte_woche()
    wechsel, kontrolle = [], []
    for _ in range(DURCHLAEUFE):
        t0 = time.perf_counter()
        zurueck.invoke()        # KW 51 -> KW 50 (gemessen)
        wurzel.update()
        wechsel.append(time.perf_counter() - t0)
        woche, zeilen = angezeigte_woche(), len(eintrag_liste.get_children())
        kontrolle.append((woche, zeilen))
        assert (any("KW 50" in t for t in woche)
                and zeilen == soll_kw50), (woche, zeilen)
        vor.invoke()            # zurück auf KW 51 (nicht gemessen)
        wurzel.update()
        assert any("KW 51" in t for t in angezeigte_woche())
    ergebnis["wochenwechsel_s"] = wechsel
    ergebnis["wochenwechsel_kontrolle"] = kontrolle
    ergebnis["soll_eintraege_kw50"] = soll_kw50

    # Für Kontrolle und Reiterwechsel KW 50 anzeigen (nicht gemessen)
    zurueck.invoke()
    wurzel.update()
    widgets = alle_widgets(wurzel)
    ergebnis["angezeigt_woche"] = [
        w.cget("text") for w in zurueck.master.winfo_children()
        if isinstance(w, ttk.Label) and "KW" in str(w.cget("text"))]
    ergebnis["angezeigt_tabellenzeilen"] = sorted(
        (w.winfo_name(), len(w.get_children())) for w in widgets
        if isinstance(w, ttk.Treeview))
    ergebnis["angezeigt_zielvergleich"] = [
        w.cget("text") for w in widgets
        if isinstance(w, ttk.Label) and "Stunden von" in str(w.cget("text"))]

    reiter = []
    bereiche = widget_finden(wurzel, "bereiche")
    for _ in range(DURCHLAEUFE):
        nav_aktivitaet.invoke()
        wurzel.update()
        assert bereiche.index("current") == 0
        t0 = time.perf_counter()
        nav_uebersicht.invoke()
        wurzel.update()
        reiter.append(time.perf_counter() - t0)
        assert bereiche.index("current") == 1
        assert any("KW 50" in t for t in angezeigte_woche())
    ergebnis["reiterwechsel_s"] = reiter
    wurzel.destroy()
    v.close()

    ausgabe.write_text(json.dumps(ergebnis, ensure_ascii=False, indent=1),
                       encoding="utf-8")
    for k, w in ergebnis.items():
        if k.endswith("_s"):
            print(f"{k}: " + ", ".join(f"{x:.3f}" for x in w)
                  + f"  | max {max(w):.3f} s")
        else:
            print(f"{k}: {w}")


if __name__ == "__main__":
    main()
