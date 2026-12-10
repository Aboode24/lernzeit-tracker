"""Erzeugt drei UML-Diagramme des Lernzeit-Trackers als SVG-Dateien.

Bearbeitbare Quelle für:
- docs/design/klassendiagramm.svg             (UML-Klassendiagramm, P-10; ab 05.12.2026 nach
                                               ADR-004, ersetzt moduldiagramm.svg)
- docs/architecture/komponentendiagramm.svg   (UML-Komponentendiagramm, P-06; ab 05.12.2026 nach ADR-004)
- docs/architecture/verteilungsdiagramm.svg   (UML-Verteilungsdiagramm, P-07; ab 05.12.2026 nach ADR-004)

Aufruf aus dem Projektordner:  py -3.9 docs/design/diagramme_erzeugen.py

Das Skript nutzt nur die Python-Standardbibliothek. Es gehört nicht zur Anwendung.
Die Signaturen müssen mit docs/design/klassendiagramm.md und schnittstellen.md
übereinstimmen.
"""

from pathlib import Path
from typing import List, Tuple
from xml.sax.saxutils import escape

SCHRIFT = "DejaVu Sans Mono, Consolas, Menlo, monospace"
GROESSE = 13            # Schriftgröße in Pixel
ZEICHENBREITE = 7.9     # obere Grenze für eine Monospace-Schrift bei 13 px
ZEILE = 18              # Zeilenhöhe in Pixel
RAND = 10               # Innenabstand in Pixel

HIER = Path(__file__).resolve().parent
ARCHITEKTUR = HIER.parent / "architecture"


# ---------------------------------------------------------------------------
# Hilfsfunktionen für SVG
# ---------------------------------------------------------------------------

def text(x: float, y: float, inhalt: str, anker: str = "start",
         fett: bool = False, kursiv: bool = False) -> str:
    stil = ""
    if fett:
        stil += ' font-weight="bold"'
    if kursiv:
        stil += ' font-style="italic"'
    einrueckung = len(inhalt) - len(inhalt.lstrip(" "))
    if einrueckung and anker == "start":
        x += einrueckung * ZEICHENBREITE
        inhalt = inhalt.lstrip(" ")
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anker}"{stil}>'
            f'{escape(inhalt)}</text>')


def breite(inhalt: str) -> float:
    return len(inhalt) * ZEICHENBREITE


def svg_datei(breite_px: float, hoehe_px: float, titel: str, inhalt: List[str]) -> str:
    kopf = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{breite_px:.0f}" '
        f'height="{hoehe_px:.0f}" viewBox="0 0 {breite_px:.0f} {hoehe_px:.0f}" '
        f'font-family="{SCHRIFT}" font-size="{GROESSE}" role="img">\n'
        f'<title>{escape(titel)}</title>\n'
        '<defs>\n'
        '  <marker id="offen" viewBox="0 0 12 12" refX="11" refY="6" '
        'markerWidth="12" markerHeight="12" orient="auto-start-reverse">\n'
        '    <path d="M1,1 L11,6 L1,11" fill="none" stroke="#000" stroke-width="1.3"/>\n'
        '  </marker>\n'
        '</defs>\n'
        f'<rect width="100%" height="100%" fill="#ffffff"/>\n'
    )
    return kopf + "\n".join(inhalt) + "\n</svg>\n"


def abhaengigkeit(punkte: List[Tuple[float, float]], beschriftung: str = "",
                  bx: float = 0, by: float = 0) -> List[str]:
    """Gestrichelter Pfeil mit offener Spitze (UML-Abhängigkeit)."""
    pfad = " ".join(f"{x:.1f},{y:.1f}" for x, y in punkte)
    teile = [f'<polyline points="{pfad}" fill="none" stroke="#000" '
             f'stroke-width="1.2" stroke-dasharray="6,4" marker-end="url(#offen)"/>']
    if beschriftung:
        teile.append(text(bx, by, beschriftung))
    return teile


def teile_auf_ebene_null(zeile: str) -> List[str]:
    """Trennt nach ", " nur außerhalb eckiger Klammern (Typangaben bleiben ganz)."""
    teile: List[str] = []
    tiefe, start = 0, 0
    for i, zeichen in enumerate(zeile):
        if zeichen == "[":
            tiefe += 1
        elif zeichen == "]":
            tiefe -= 1
        elif zeichen == "," and tiefe == 0 and zeile[i + 1:i + 2] == " ":
            teile.append(zeile[start:i])
            start = i + 2
    teile.append(zeile[start:])
    return teile


# ---------------------------------------------------------------------------
# 1. Klassendiagramm (ab 05.12.2026 nach ADR-004; ersetzt das Moduldiagramm)
# ---------------------------------------------------------------------------

KLASSEN_ZEICHEN = 50     # Umbruchbreite in den Klassenkästen

# Je Element: (Stereotyp oder "", Name, Attribute, Operationen).
# «utility» = Python-Modul mit Funktionen, «dataclass» = unveränderliches Datenobjekt.
ELEMENTE = {
    "main": ("«utility»", "main",
             ['+DATENBANKDATEI: str = "lernzeit.db"'],
             ["+main(): None"]),
    # --- oberflaeche ---
    "Hauptfenster": ("", "Hauptfenster",
                     ["-_wurzel: Tk",
                      "-_modul_ansicht: ModulAnsicht",
                      "-_aktivitaet_ansicht: AktivitaetAnsicht",
                      "-_wochenziel_ansicht: WochenzielAnsicht",
                      "-_uebersicht_ansicht: WochenuebersichtAnsicht",
                      "-_navigation: Navigation",
                      "-_wochenuebersicht_service: WochenuebersichtService",
                      "-_angezeigter_montag: date"],
                     ["+__init__(wurzel: Tk, modul_service: ModulService, "
                      "aktivitaet_service: AktivitaetService, "
                      "wochenziel_service: WochenzielService, "
                      "wochenuebersicht_service: WochenuebersichtService, "
                      "heute_liefern: Callable[[], date])",
                      "+starten(): None",
                      "+woche_anzeigen(datum: date): None",
                      "+module_geaendert(): None",
                      "-_woche_wechseln_klicken(anzahl_wochen: int): None"]),
    "ModulAnsicht": ("", "ModulAnsicht",
                     ["-_modul_service: ModulService",
                      "-_bei_aenderung: Callable[[], None]"],
                     ["+__init__(eltern: Widget, modul_service: ModulService, "
                      "bei_aenderung: Callable[[], None])",
                      "+aktualisieren(): None",
                      "-_anlegen_klicken(): None",
                      "-_umbenennen_klicken(): None"]),
    "AktivitaetAnsicht": ("", "AktivitaetAnsicht",
                          ["-_aktivitaet_service: AktivitaetService",
                           "-_modul_service: ModulService",
                           "-_heute_liefern: Callable[[], date]",
                           "-_woche_anzeigen: Callable[[date], None]"],
                          ["+__init__(eltern: Widget, aktivitaet_service: AktivitaetService, "
                           "modul_service: ModulService, heute_liefern: Callable[[], date], "
                           "woche_anzeigen: Callable[[date], None])",
                           "+module_aktualisieren(): None",
                           "+eintraege_anzeigen(eintraege: Tuple[Aktivitaet, ...]): None",
                           "-_speichern_klicken(): None",
                           "-_loeschen_klicken(): None"]),
    "WochenzielAnsicht": ("", "WochenzielAnsicht",
                          ["-_wochenziel_service: WochenzielService",
                           "-_woche_anzeigen: Callable[[date], None]",
                           "-_montag: Optional[date]"],
                          ["+__init__(eltern: Widget, wochenziel_service: WochenzielService, "
                           "woche_anzeigen: Callable[[date], None])",
                           "+anzeigen(montag: date, ziel_minuten: Optional[int]): None",
                           "-_speichern_klicken(): None",
                           "-_loeschen_klicken(): None"]),
    "WochenuebersichtAnsicht": ("", "WochenuebersichtAnsicht",
                                ["-_rahmen: Frame"],
                                ["+__init__(eltern: Widget)",
                                 "+zielbereich(): Frame",
                                 "+anzeigen(uebersicht: Wochenuebersicht): None"]),
    "dialoge": ("«utility»", "dialoge", [],
                ["+meldung_zeigen(text: str): None",
                 "+loeschen_bestaetigen(frage: str): bool"]),
    "formatierung": ("«utility»", "formatierung", [],
                     ["+stunden_text_erzeugen(minuten: int): str",
                      "+datum_text_erzeugen(datum: date): str",
                      "+ziel_text_erzeugen(stunden: int): str",
                      "+woche_text_erzeugen(kw_nummer: int, montag: date, "
                      "sonntag: date): str",
                      "+kennzahl_text_erzeugen(minuten: Optional[int]): str",
                      "+fortschritt_prozent_berechnen(lernzeit_minuten: int, "
                      "ziel_minuten: int): int"]),
    "Navigation": ("", "Navigation",
                   ["-_bereiche: Notebook",
                    "-_bilder: List[PhotoImage]",
                    "-_knoepfe: List[Button]",
                    "-_markierungen: List[Frame]"],
                   ["+__init__(eltern: Widget, bereiche: Notebook, "
                    "knoepfe: Sequence[Sequence[str]])",
                    "-_markieren(): None"]),
    "gestaltung": ("«utility»", "gestaltung",
                   ["+FARBE_…, SCHRIFT_…, ABSTAND_…: Konstanten"],
                   ["+stile_einrichten(wurzel: Tk): None",
                    "+schriftfamilie_waehlen(wurzel: Tk): str",
                    "+kategorie_farbe(kategorie: str): str",
                    "+bild_laden(eltern: Widget, name: str): PhotoImage",
                    "+anwendungsicon_setzen(wurzel: Tk): None"]),
    "bausteine": ("«utility»", "bausteine", [],
                  ["+karte_erzeugen(eltern: Widget, titel: Optional[str]): "
                   "Tuple[Frame, Frame]",
                   "+kopf_ergaenzen(karte: Frame, element: Widget): None",
                   "+kennzahl_erzeugen(eltern: Widget, titel: str, name: str, "
                   "farbe: str): Tuple[Frame, Label, Label]",
                   "+umbrechen(beschriftung: Label): None"]),
    "Tabelle": ("", "Tabelle",
                ["-_liste: Treeview",
                 "-_namensspalte: str"],
                ["+__init__(eltern: Widget, name: str, spalten: Sequence[Spalte], "
                 "zeilen: int, leer_text: str, namensspalte: str, "
                 "mit_symbol: bool = False, auswahl: str = \"browse\")",
                 "+liste(): Treeview",
                 "+zeilen_setzen(zeilen: Sequence[Zeile], "
                 "symbole: Sequence[PhotoImage] = ()): None"]),
    "Fortschrittsbalken": ("", "Fortschrittsbalken",
                           ["-_leinwand: Canvas",
                            "-_prozent: Optional[int]",
                            "-_erreicht: bool"],
                           ["+__init__(eltern: Widget, name: str)",
                            "+anzeigen(prozent: Optional[int], erreicht: bool): None"]),
    # --- logik ---
    "WochenuebersichtService": ("", "WochenuebersichtService",
                                ["-_aktivitaet_repository: AktivitaetRepository",
                                 "-_wochenziel_repository: WochenzielRepository"],
                                ["+__init__(aktivitaet_repository: AktivitaetRepository, "
                                 "wochenziel_repository: WochenzielRepository)",
                                 "+berechnen(montag: date): Wochenuebersicht"]),
    "wochenauswertung": ("«utility»", "wochenauswertung", [],
                         ["+fehlende_minuten_berechnen(lernzeit_minuten: int, "
                          "ziel_minuten: int): int"]),
    "kalenderwoche": ("«utility»", "kalenderwoche", [],
                      ["+wochenbeginn_bestimmen(datum: date): date",
                       "+woche_wechseln(montag: date, anzahl_wochen: int): date",
                       "+kalenderwoche_bestimmen(montag: date): Tuple[int, int]"]),
    "ModulService": ("", "ModulService",
                     ["-_modul_repository: ModulRepository"],
                     ["+__init__(modul_repository: ModulRepository)",
                      "+anlegen(name: str): None",
                      "+umbenennen(modul_id: int, neuer_name: str): None",
                      "+alle_laden(): List[Modul]"]),
    "module": ("«utility»", "module", [],
               ["+modulname_pruefen(name: str): str"]),
    "AktivitaetService": ("", "AktivitaetService",
                          ["-_aktivitaet_repository: AktivitaetRepository",
                           "-_modul_repository: ModulRepository"],
                          ["+__init__(aktivitaet_repository: AktivitaetRepository, "
                           "modul_repository: ModulRepository)",
                           "+eintragen(datum_eingabe: str, dauer_eingabe: str, "
                           "kategorie: str, modul_id: Optional[int], heute: date): date",
                           "+loeschen(aktivitaet_id: int): None"]),
    "aktivitaeten": ("«utility»", "aktivitaeten",
                     ["+KATEGORIEN: Tuple[str, ...]"],
                     ["+dauer_pruefen(eingabe: str): int",
                      "+datum_pruefen(eingabe: str, heute: date): date"]),
    "WochenzielService": ("", "WochenzielService",
                          ["-_wochenziel_repository: WochenzielRepository"],
                          ["+__init__(wochenziel_repository: WochenzielRepository)",
                           "+festlegen(montag: date, stunden_eingabe: str): None",
                           "+loeschen(montag: date): None"]),
    "wochenziele": ("«utility»", "wochenziele", [],
                    ["+stunden_pruefen(eingabe: str): int"]),
    # --- speicherung ---
    "ModulRepository": ("", "ModulRepository",
                        ["-_verbindung: Connection"],
                        ["+__init__(verbindung: Connection)",
                         "+speichern(name: str): None",
                         "+umbenennen(modul_id: int, neuer_name: str): None",
                         "+alle_laden(): List[Modul]",
                         "-_name_verfuegbar_pruefen(name: str, "
                         "eigene_modul_id: Optional[int] = None): None"]),
    "AktivitaetRepository": ("", "AktivitaetRepository",
                             ["-_verbindung: Connection"],
                             ["+__init__(verbindung: Connection)",
                              "+speichern(datum: date, dauer_minuten: int, kategorie: str, "
                              "modul_id: Optional[int]): None",
                              "+loeschen(aktivitaet_id: int): None",
                              "+im_zeitraum_laden(von: date, bis: date): List[Aktivitaet]",
                              "+lernzeit_je_modul(von: date, bis: date): "
                              "List[Tuple[str, int]]",
                              "+zeit_je_kategorie(von: date, bis: date): Dict[str, int]"]),
    "WochenzielRepository": ("", "WochenzielRepository",
                             ["-_verbindung: Connection"],
                             ["+__init__(verbindung: Connection)",
                              "+speichern(montag: date, ziel_minuten: int): None",
                              "+laden(montag: date): Optional[int]",
                              "+loeschen(montag: date): None"]),
    "datenbank": ("«utility»", "datenbank", [],
                  ["+verbindung_oeffnen(dateipfad: str): Connection",
                   "+tabellen_anlegen(verbindung: Connection): None"]),
    # --- datenobjekte ---
    "Modul": ("«dataclass»", "Modul",
              ["+modul_id: int", "+name: str"], []),
    "Aktivitaet": ("«dataclass»", "Aktivitaet",
                   ["+aktivitaet_id: int", "+datum: date", "+dauer_minuten: int",
                    "+kategorie: str", "+modul_id: Optional[int]",
                    "+modulname: Optional[str]"], []),
    "Wochenuebersicht": ("«dataclass»", "Wochenuebersicht",
                         ["+montag: date", "+sonntag: date",
                          "+kw_jahr: int", "+kw_nummer: int",
                          "+lernzeit_je_modul: Tuple[Tuple[str, int], ...]",
                          "+zeit_je_kategorie: Tuple[Tuple[str, int], ...]",
                          "+lernzeit_minuten: int",
                          "+eintraege: Tuple[Aktivitaet, ...]",
                          "+ziel_minuten: Optional[int]",
                          "+fehlende_minuten: Optional[int]",
                          "+ziel_erreicht: Optional[bool]"], []),
}


def klassen_umbrechen(zeile: str) -> List[str]:
    """Bricht eine Signatur nach Parametern um (Einrückung 4 Zeichen)."""
    if len(zeile) <= KLASSEN_ZEICHEN:
        return [zeile]
    teile = teile_auf_ebene_null(zeile)
    zeilen: List[str] = []
    aktuell = ""
    for i, teil in enumerate(teile):
        stueck = teil + ("," if i < len(teile) - 1 else "")
        if aktuell and len(aktuell) + 1 + len(stueck) > KLASSEN_ZEICHEN:
            zeilen.append(aktuell)
            aktuell = "    " + stueck
        else:
            aktuell = (aktuell + " " + stueck) if aktuell else stueck
    zeilen.append(aktuell)
    return zeilen


def element_zeilen(name: str) -> Tuple[List[str], List[str], List[str]]:
    stereotyp, titel, attribute, operationen = ELEMENTE[name]
    kopf = ([stereotyp] if stereotyp else []) + [titel]
    a: List[str] = []
    for zeile in attribute:
        a.extend(klassen_umbrechen(zeile))
    o: List[str] = []
    for zeile in operationen:
        o.extend(klassen_umbrechen(zeile))
    return kopf, a, o


def element_hoehe(name: str) -> float:
    kopf, a, o = element_zeilen(name)
    return (len(kopf) * ZEILE + 2 * RAND + max(len(a), 1) * ZEILE + 2 * RAND
            + max(len(o), 1) * ZEILE + 2 * RAND)


def element_breite(name: str) -> float:
    kopf, a, o = element_zeilen(name)
    return max(breite(z) for z in kopf + a + o) + 2 * RAND


def element(name: str, x: float, y: float, b: float) -> List[str]:
    """Klassenkasten mit Namens-, Attribut- und Operationsabschnitt."""
    kopf, a, o = element_zeilen(name)
    stereotyp = ELEMENTE[name][0]
    fuellung = "#ffffff" if stereotyp in ("", "«dataclass»") else "#f2f2f2"
    h = element_hoehe(name)
    teile = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" '
             f'fill="{fuellung}" stroke="#000" stroke-width="1.3"/>']
    yy = y + RAND + GROESSE
    for i, zeile in enumerate(kopf):
        teile.append(text(x + b / 2, yy + i * ZEILE, zeile, "middle",
                          fett=(i == len(kopf) - 1)))
    yy = y + len(kopf) * ZEILE + 2 * RAND
    teile.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + b:.1f}" y2="{yy:.1f}" stroke="#000"/>')
    for i, zeile in enumerate(a):
        teile.append(text(x + RAND, yy + RAND + GROESSE + i * ZEILE, zeile))
    yy += max(len(a), 1) * ZEILE + 2 * RAND
    teile.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + b:.1f}" y2="{yy:.1f}" stroke="#000"/>')
    for i, zeile in enumerate(o):
        teile.append(text(x + RAND, yy + RAND + GROESSE + i * ZEILE, zeile))
    return teile


def assoziation(punkte: List[Tuple[float, float]]) -> List[str]:
    """Gerichtete Assoziation: durchgezogene Linie mit offener Pfeilspitze."""
    pfad = " ".join(f"{x:.1f},{y:.1f}" for x, y in punkte)
    return [f'<polyline points="{pfad}" fill="none" stroke="#000" '
            f'stroke-width="1.2" marker-end="url(#offen)"/>']


def komposition_raute(x: float, y: float) -> str:
    """Gefüllte Raute an der Seite des Ganzen (zeigt nach rechts in das Ganze)."""
    return (f'<polygon points="{x:.1f},{y:.1f} {x - 9:.1f},{y - 5:.1f} '
            f'{x - 18:.1f},{y:.1f} {x - 9:.1f},{y + 5:.1f}" fill="#000" stroke="#000"/>')


def paket_rahmen(x: float, y: float, b: float, h: float, name: str) -> List[str]:
    """UML-Paket: Rechteck mit Reiter oben links."""
    reiter_b = breite(name) + 2 * RAND
    return [
        f'<rect x="{x:.1f}" y="{y - 24:.1f}" width="{reiter_b:.1f}" height="24" '
        f'fill="#e9e9e9" stroke="#000" stroke-width="1.2"/>',
        text(x + RAND, y - 7, name, fett=True),
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" '
        f'fill="none" stroke="#000" stroke-width="1.2"/>',
    ]


# Zeilen des Diagramms: (Oberfläche, [Logik untereinander], Speicherung)
KLASSEN_ZEILEN = [
    ("Hauptfenster", ["WochenuebersichtService", "wochenauswertung", "kalenderwoche"], None),
    ("ModulAnsicht", ["ModulService", "module"], "ModulRepository"),
    ("AktivitaetAnsicht", ["AktivitaetService", "aktivitaeten"], "AktivitaetRepository"),
    ("WochenzielAnsicht", ["WochenzielService", "wochenziele"], "WochenzielRepository"),
    ("WochenuebersichtAnsicht", [], "datenbank"),
    ("dialoge", [], None),
    ("formatierung", [], None),
    # seit #74: Gestaltung und Navigation
    ("Navigation", [], None),
    ("gestaltung", [], None),
    ("bausteine", [], None),
    ("Tabelle", [], None),
    ("Fortschrittsbalken", [], None),
]


def klassendiagramm() -> str:
    abstand_zeile = 46.0      # senkrechter Abstand zwischen zwei Zeilen
    abstand_stapel = 30.0     # Abstand zwischen Service und Funktionsmodul
    luecke = 150.0            # waagerechter Abstand zwischen den Spalten
    innen = 60.0              # Rand im Paket links (Platz für die Komposition)
    rechts_bus = 80.0         # Platz rechts im Paket speicherung (Leitungen)

    spalte_a = [z[0] for z in KLASSEN_ZEILEN if z[0]]
    spalte_b = [n for z in KLASSEN_ZEILEN for n in z[1]]
    spalte_d = [z[2] for z in KLASSEN_ZEILEN if z[2]]
    b_a = max(element_breite(n) for n in spalte_a)
    b_b = max(element_breite(n) for n in spalte_b)
    b_d = max(element_breite(n) for n in spalte_d)

    y_start = 70.0 + element_hoehe("main") + 100.0
    x_paket_a = 30.0
    x_a = x_paket_a + innen
    x_paket_b = x_a + b_a + luecke / 2
    x_b = x_a + b_a + luecke
    x_paket_d = x_b + b_b + luecke / 2
    x_d = x_b + b_b + luecke

    # Lage jedes Elements bestimmen
    lage = {}          # name -> (x, y, b)
    y = y_start
    zeilen_y = []
    for ober, logik, speicher in KLASSEN_ZEILEN:
        zeilen_y.append(y)
        hoehen = [element_hoehe(ober)] if ober else []
        if ober:
            lage[ober] = (x_a, y, b_a)
        yy = y
        for n in logik:
            lage[n] = (x_b, yy, b_b)
            yy += element_hoehe(n) + abstand_stapel
        if logik:
            hoehen.append(yy - abstand_stapel - y)
        if speicher:
            lage[speicher] = (x_d, y, b_d)
            hoehen.append(element_hoehe(speicher))
        y += max(hoehen) + abstand_zeile
    y_ende = y - abstand_zeile

    def unten(n: str) -> float:
        return lage[n][1] + element_hoehe(n)

    def rechts(n: str) -> float:
        return lage[n][0] + lage[n][2]

    teile: List[str] = []
    # Pakete
    oben = y_start - 30
    h_paket = y_ende - oben + 30
    teile += paket_rahmen(x_paket_a, oben, x_paket_b - x_paket_a - 15, h_paket, "oberflaeche")
    teile += paket_rahmen(x_paket_b + 15, oben, x_paket_d - x_paket_b - 30, h_paket, "logik")
    b_paket_d = b_d + luecke / 2 + rechts_bus
    teile += paket_rahmen(x_paket_d + 15, oben, b_paket_d - 15, h_paket, "speicherung")

    for name, (x, y, b) in lage.items():
        teile += element(name, x, y, b)

    # Komposition Hauptfenster -> Ansichten (gemeinsame Raute, Baum links)
    hf_x, hf_y, _ = lage["Hauptfenster"]
    rumpf_x = x_paket_a + 25
    raute_y = hf_y + 40
    teile.append(komposition_raute(hf_x, raute_y))
    ansichten = ["ModulAnsicht", "AktivitaetAnsicht", "WochenzielAnsicht",
                 "WochenuebersichtAnsicht", "Navigation"]
    letzte_y = lage[ansichten[-1]][1] + 30
    teile.append(f'<polyline points="{hf_x - 18:.1f},{raute_y:.1f} {rumpf_x:.1f},{raute_y:.1f} '
                 f'{rumpf_x:.1f},{letzte_y:.1f}" fill="none" stroke="#000" stroke-width="1.2"/>')
    for n in ansichten:
        yy = lage[n][1] + 30
        teile.append(f'<line x1="{rumpf_x:.1f}" y1="{yy:.1f}" x2="{x_a:.1f}" y2="{yy:.1f}" '
                     f'stroke="#000" stroke-width="1.2"/>')
        teile.append(text(x_a - 12, yy - 5, "1", "end"))

    # Assoziationen Ansicht -> Service und Service -> Repository (gleiche Zeile)
    paare = [("Hauptfenster", "WochenuebersichtService"),
             ("ModulAnsicht", "ModulService"), ("ModulService", "ModulRepository"),
             ("AktivitaetAnsicht", "AktivitaetService"),
             ("AktivitaetService", "AktivitaetRepository"),
             ("WochenzielAnsicht", "WochenzielService"),
             ("WochenzielService", "WochenzielRepository")]
    for von, nach in paare:
        yy = lage[von][1] + 30
        teile += assoziation([(rechts(von), yy), (lage[nach][0], yy)])

    mitte_ab = x_a + b_a + luecke / 2
    mitte_bd = x_b + b_b + luecke / 2

    # Nutzung über Zeilen: AktivitaetAnsicht -> ModulService, AktivitaetService -> ModulRepository
    for von, nach, x_mitte in (("AktivitaetAnsicht", "ModulService", mitte_ab - 20),
                               ("AktivitaetService", "ModulRepository", mitte_bd - 20)):
        y_von = lage[von][1] + 14
        y_nach = lage[nach][1] + element_hoehe(nach) - 16
        teile += assoziation([(rechts(von), y_von), (x_mitte, y_von), (x_mitte, y_nach),
                              (lage[nach][0], y_nach)])

    # Abhängigkeiten auf Funktionsmodule (gestrichelt, «use»)
    for dienst, modul in (("WochenuebersichtService", "wochenauswertung"),
                          ("ModulService", "module"), ("AktivitaetService", "aktivitaeten"),
                          ("WochenzielService", "wochenziele")):
        xm = lage[dienst][0] + b_b / 2
        teile += abhaengigkeit([(xm, unten(dienst)), (xm, lage[modul][1])], "«use»",
                               xm + 8, (unten(dienst) + lage[modul][1]) / 2 + 4)
    # WochenuebersichtService -> kalenderwoche (rechts am Stapel vorbei)
    xs = rechts("WochenuebersichtService") + 24
    y1 = unten("WochenuebersichtService") - 14
    y2 = lage["kalenderwoche"][1] + 30
    teile += abhaengigkeit([(rechts("WochenuebersichtService"), y1), (xs, y1), (xs, y2),
                            (rechts("kalenderwoche"), y2)], "«use»", xs + 6, (y1 + y2) / 2)
    # WochenzielService -> kalenderwoche (Montagsprüfung, seit #21);
    # weiter außen als die Linie darüber, damit sie sich nicht kreuzen
    xz = rechts("WochenzielService") + 40
    yz1 = lage["WochenzielService"][1] + 14
    yz2 = lage["kalenderwoche"][1] + 60
    teile += abhaengigkeit([(rechts("WochenzielService"), yz1), (xz, yz1), (xz, yz2),
                            (rechts("kalenderwoche"), yz2)], "«use»", xz + 6, yz2 + 18)
    # Hauptfenster -> kalenderwoche
    y_hf = lage["kalenderwoche"][1] + element_hoehe("kalenderwoche") - 16
    y_hf_start = min(y_hf, unten("Hauptfenster") - 16)
    teile += abhaengigkeit([(rechts("Hauptfenster"), y_hf_start), (mitte_ab, y_hf_start),
                            (mitte_ab, y_hf), (lage["kalenderwoche"][0], y_hf)],
                           "«use»", rechts("Hauptfenster") + 8, y_hf_start - 6)
    # AktivitaetAnsicht -> aktivitaeten (KATEGORIEN); Beschriftung seit #52
    # direkt rechts der Ansicht wie bei Hauptfenster -> kalenderwoche, weil
    # links im Paket logik die Linie zu aktivitaeten (unten) verläuft
    y_k = lage["aktivitaeten"][1] + 30
    y_k_start = min(y_k, unten("AktivitaetAnsicht") - 16)
    teile += abhaengigkeit([(rechts("AktivitaetAnsicht"), y_k_start), (mitte_ab + 20, y_k_start),
                            (mitte_ab + 20, y_k), (lage["aktivitaeten"][0], y_k)],
                           "«use»", rechts("AktivitaetAnsicht") + 8,
                           y_k_start - 6)
    # WochenuebersichtService -> aktivitaeten (KATEGORIEN, KATEGORIE_LERNEN;
    # ergänzt mit #52): links im Paket logik am Stapel vorbei, weil rechts
    # die Linien zu kalenderwoche und ihre Beschriftungen liegen
    xl = lage["WochenuebersichtService"][0] - 50
    yl1 = unten("WochenuebersichtService") - 14
    yl2 = lage["aktivitaeten"][1] + 50
    x_ws = lage["WochenuebersichtService"][0]
    teile += abhaengigkeit([(x_ws, yl1), (xl, yl1), (xl, yl2),
                            (lage["aktivitaeten"][0], yl2)],
                           "«use»", xl + 6,
                           lage["wochenauswertung"][1] + 30)

    # WochenuebersichtService -> beide Repositories (rechts außen herum)
    x_aussen1 = x_d + b_d + 30
    x_aussen2 = x_d + b_d + 55
    ws_y = lage["WochenuebersichtService"][1]
    teile += assoziation([(rechts("WochenuebersichtService"), ws_y + 50), (x_aussen2, ws_y + 50),
                          (x_aussen2, lage["WochenzielRepository"][1] + 30),
                          (rechts("WochenzielRepository"), lage["WochenzielRepository"][1] + 30)])
    teile += assoziation([(rechts("WochenuebersichtService"), ws_y + 66), (x_aussen1, ws_y + 66),
                          (x_aussen1, lage["AktivitaetRepository"][1] + 30),
                          (rechts("AktivitaetRepository"), lage["AktivitaetRepository"][1] + 30)])

    # Paket datenobjekte unten
    y_daten = y_ende + 110
    namen = ["Modul", "Aktivitaet", "Wochenuebersicht"]
    b_daten = x_paket_d + b_paket_d - x_paket_a
    summe = sum(element_breite(n) for n in namen) + 2 * 90
    x = x_paket_a + (b_daten - summe) / 2
    lage_daten = {}
    for n in namen:
        b = element_breite(n)
        lage_daten[n] = (x, y_daten, b)
        x += b + 90
    h_daten = max(element_hoehe(n) for n in namen) + 50
    teile += paket_rahmen(x_paket_a, y_daten - 25, b_daten, h_daten, "datenobjekte (src/datenobjekte.py)")
    for n, (x, y, b) in lage_daten.items():
        teile += element(n, x, y, b)
    # Wochenuebersicht -> Aktivitaet (eintraege)
    xw, yw, _ = lage_daten["Wochenuebersicht"]
    xa, ya, ba = lage_daten["Aktivitaet"]
    teile += assoziation([(xw, yw + 40), (xa + ba, yw + 40)])
    teile.append(text(xw - 8, yw + 34, "0..*", "end"))
    # Pakete -> datenobjekte
    y_paket_unten = oben + h_paket
    for xm in (x_paket_a + 140, (x_paket_b + x_paket_d) / 2, x_paket_d + 15 + b_paket_d / 2):
        teile += abhaengigkeit([(xm, y_paket_unten), (xm, y_daten - 49)], "«use»",
                               xm + 8, y_paket_unten + 24)

    # main oben: nutzt alle drei Pakete
    teile += element("main", x_paket_a, 70, element_breite("main"))
    y_main = 70 + element_hoehe("main") / 2
    x_main = x_paket_a + element_breite("main")
    for xm in (x_paket_b + 60, x_paket_d + 60):
        teile += abhaengigkeit([(x_main, y_main), (xm, y_main), (xm, oben - 24)])
    xo = x_paket_a + element_breite("main") / 2
    teile += abhaengigkeit([(xo, 70 + element_hoehe("main")), (xo, oben - 24)], "«use»",
                           xo + 8, (70 + element_hoehe("main") + oben - 24) / 2 + 4)
    teile.append(text(x_paket_b + 68, y_main - 6, "«use»"))
    teile.append(text(x_paket_d + 68, y_main - 6, "«use»"))

    gesamt_b = x_paket_d + 15 + b_paket_d + 30
    y_legende = y_daten - 25 + h_daten + 40
    teile.append(text(30, 30, "UML-Klassendiagramm – Lernzeit-Tracker (nach ADR-004; "
                              "implementiert, Stand #74)", fett=True))
    teile.append(text(30, 50, "Pakete = Schichten; je Zeile eine fachliche Aufgabe: "
                              "Ansicht -> Service -> Repository"))
    legende = [
        "+ öffentlich, - intern (_name). Durchgezogener Pfeil = gerichtete Assoziation "
        "(Attribut der Klasse),",
        "gefüllte Raute = Komposition (Hauptfenster erzeugt und besitzt Ansichten und Navigation), "
        "gestrichelter Pfeil «use» = Abhängigkeit.",
        "«utility» = Python-Modul mit Funktionen, keine Klasse. "
        "«dataclass» = @dataclass(frozen=True) ohne Verhalten.",
        "Nicht gezeichnet: Ansichten -> dialoge und formatierung; formatierung und "
        "WochenzielAnsicht -> wochenziele (MINUTEN_JE_STUNDE);",
        "Hauptfenster -> Services nur im Konstruktor (siehe klassendiagramm.md);",
        "seit #74: Ansichten, Hauptfenster und Navigation -> gestaltung und bausteine; "
        "Ansichten -> Tabelle, Fortschrittsbalken.",
        "Tabelle und Fortschrittsbalken sind Klassen im Modul bausteine.",
        "Typen: date = datetime.date, Connection = sqlite3.Connection, "
        "Tk/Widget/Frame/PhotoImage/Canvas = tkinter, Notebook/Button/Label/Treeview = tkinter.ttk.",
    ]
    for i, zeile in enumerate(legende):
        teile.append(text(30, y_legende + i * ZEILE, zeile))
    gesamt_h = y_legende + len(legende) * ZEILE + 10
    return svg_datei(gesamt_b, gesamt_h, "UML-Klassendiagramm Lernzeit-Tracker", teile)


# ---------------------------------------------------------------------------
# 2. Komponentendiagramm
# ---------------------------------------------------------------------------

# Innere Teile je Komponente nach ADR-004, zeilenweise ausgerichtet.
# Jede Zeile: (Oberfläche, Anwendungslogik, Datenspeicherung); None = leer.
KOMPONENTEN_ZEILEN = [
    ("Hauptfenster", "kalenderwoche", None),
    ("ModulAnsicht", "ModulService", "ModulRepository"),
    ("AktivitaetAnsicht", "AktivitaetService", "AktivitaetRepository"),
    ("WochenuebersichtAnsicht", "WochenuebersichtService", None),
    ("WochenzielAnsicht", "WochenzielService", "WochenzielRepository"),
    ("dialoge", None, "datenbank"),
    ("formatierung", None, None),
]
# Angebotene Schnittstellen: (Zeile des Anbieters, Name)
LOGIK_SCHNITTSTELLEN = [(0, "Kalenderwoche"), (1, "Modulverwaltung"),
                        (2, "Aktivitaetserfassung"), (3, "Wochenuebersicht"),
                        (4, "Wochenziele")]
SPEICHER_SCHNITTSTELLEN = [(1, "Moduldaten"), (2, "Aktivitaetsdaten"), (4, "Wochenzieldaten")]
# Zusätzliche Nutzung einer Schnittstelle aus einer anderen Zeile:
# (Spalte des Nutzers, Zeile des Nutzers, Zeile der Schnittstelle)
QUER_NUTZUNGEN = [
    (0, 2, 1),   # AktivitaetAnsicht -> Modulverwaltung (Modulauswahl)
    (1, 2, 1),   # AktivitaetService -> Moduldaten (Modul vorhanden?)
    (1, 3, 2),   # WochenuebersichtService -> Aktivitaetsdaten (Summen)
    (1, 3, 4),   # WochenuebersichtService -> Wochenzieldaten (Zielvergleich)
]
# Schnittstellen, die der Teil in derselben Zeile nicht selbst nutzt: (Spalte, Zeile).
# Die Wochenuebersicht nutzt das Hauptfenster (berechnen); es gibt das Ergebnis an die
# WochenuebersichtAnsicht weiter (Klassendiagramm).
NUR_ANGEBOTEN = {(0, 3)}
HAUPTFENSTER_NUTZT = 3           # Zeile der Schnittstelle Wochenuebersicht

TEIL_B, TEIL_H = 250.0, 54.0     # inneres Teil
ZEILENABSTAND = 92.0
LUECKE = 210.0                   # Platz zwischen zwei Komponenten
KOPF = 72.0                      # Kopf der äußeren Komponente


def komponenten_symbol(x: float, y: float) -> List[str]:
    """UML-Komponentensymbol (Rechteck mit zwei kleinen Rechtecken)."""
    return [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="14" height="18" fill="#fff" stroke="#000"/>',
        f'<rect x="{x - 4:.1f}" y="{y + 3:.1f}" width="8" height="4" fill="#fff" stroke="#000"/>',
        f'<rect x="{x - 4:.1f}" y="{y + 11:.1f}" width="8" height="4" fill="#fff" stroke="#000"/>',
    ]


def komponente(x: float, y: float, b: float, h: float, name: str,
               innen: bool = False) -> List[str]:
    fuellung = "#ffffff" if innen else "#f2f2f2"
    teile = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" '
             f'fill="{fuellung}" stroke="#000" stroke-width="{1.1 if innen else 1.4}"/>']
    oben = y + 20 if innen else y + 26
    teile.append(text(x + b / 2 - (8 if innen else 0), oben, "«component»", "middle"))
    teile.append(text(x + b / 2 - (8 if innen else 0), oben + ZEILE, name, "middle", fett=True))
    teile += komponenten_symbol(x + b - 24, y + 8)
    return teile


def port(x: float, y: float) -> str:
    return (f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" '
            f'fill="#fff" stroke="#000" stroke-width="1.1"/>')


def ball_und_socket(x_anbieter: float, x_nutzer: float, y: float, name: str,
                    ball_x: float, beschriftung_unten: bool = False) -> List[str]:
    """Assembly-Konnektor: Lollipop des Anbieters (rechts) im Socket des Nutzers (links)."""
    r = 8.0
    ty = y + r + 22 if beschriftung_unten else y - r - 10
    return [
        f'<line x1="{x_anbieter:.1f}" y1="{y:.1f}" x2="{ball_x + r:.1f}" y2="{y:.1f}" stroke="#000" stroke-width="1.2"/>',
        f'<circle cx="{ball_x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="#000" stroke-width="1.2"/>',
        f'<line x1="{x_nutzer:.1f}" y1="{y:.1f}" x2="{ball_x - r - 5:.1f}" y2="{y:.1f}" stroke="#000" stroke-width="1.2"/>',
        f'<path d="M {ball_x:.1f},{y - r - 5:.1f} A {r + 5:.1f},{r + 5:.1f} 0 0 0 {ball_x:.1f},{y + r + 5:.1f}" '
        f'fill="none" stroke="#000" stroke-width="1.2"/>',
        text(ball_x, ty, name, "middle"),
    ]


def komponentendiagramm() -> str:
    titel = ["Benutzeroberfläche", "Anwendungslogik", "Datenspeicherung"]
    pakete = ["src/oberflaeche/", "src/logik/", "src/speicherung/"]
    rand_innen = 22.0
    aussen_b = TEIL_B + 2 * rand_innen
    x_aussen = [30.0 + i * (aussen_b + LUECKE) for i in range(3)]
    x_innen = [x + rand_innen for x in x_aussen]
    y_aussen = 80.0
    zeilen = len(KOMPONENTEN_ZEILEN)
    aussen_h = KOPF + (zeilen - 1) * ZEILENABSTAND + TEIL_H + 24

    def y_mitte(zeile: int) -> float:
        return y_aussen + KOPF + zeile * ZEILENABSTAND + TEIL_H / 2

    teile: List[str] = []
    for i in range(3):
        teile += komponente(x_aussen[i], y_aussen, aussen_b, aussen_h, titel[i])
        teile.append(text(x_aussen[i] + aussen_b / 2, y_aussen + 26 + 2 * ZEILE,
                          pakete[i], "middle", kursiv=True))
    for z, reihe in enumerate(KOMPONENTEN_ZEILEN):
        for s, name in enumerate(reihe):
            if name:
                teile += komponente(x_innen[s], y_mitte(z) - TEIL_H / 2, TEIL_B, TEIL_H,
                                    name, innen=True)

    # Lage der Lollipops in den beiden Lücken
    ball = [x_aussen[0] + aussen_b + LUECKE / 2 + 12, x_aussen[1] + aussen_b + LUECKE / 2 + 12]
    unten = {4}   # Beschriftung unter dem Ball, damit der Pfeil von oben frei bleibt

    for spalte, schnittstellen in ((0, LOGIK_SCHNITTSTELLEN), (1, SPEICHER_SCHNITTSTELLEN)):
        x_nutzer = x_innen[spalte] + TEIL_B
        x_anbieter = x_innen[spalte + 1]
        for zeile, name in schnittstellen:
            y = y_mitte(zeile)
            nutzer_da = (KOMPONENTEN_ZEILEN[zeile][spalte] is not None
                         and (spalte, zeile) not in NUR_ANGEBOTEN)
            if nutzer_da:
                teile += ball_und_socket(x_anbieter, x_nutzer, y, name, ball[spalte],
                                         zeile in unten)
                teile.append(port(x_aussen[spalte] + aussen_b, y))
            else:
                # nur angeboten; genutzt über einen Pfeil aus einer anderen Zeile
                r = 8.0
                teile.append(f'<line x1="{x_anbieter:.1f}" y1="{y:.1f}" x2="{ball[spalte] + r:.1f}" '
                             f'y2="{y:.1f}" stroke="#000" stroke-width="1.2"/>')
                teile.append(f'<circle cx="{ball[spalte]:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" '
                             f'stroke="#000" stroke-width="1.2"/>')
                ty = y + r + 22 if zeile in unten else y - r - 10
                teile.append(text(ball[spalte], ty, name, "middle"))
            teile.append(port(x_aussen[spalte + 1], y))

    # Nutzung einer Schnittstelle aus einer anderen Zeile: gestrichelter «use»-Pfeil
    for spalte, zeile, ziel in QUER_NUTZUNGEN:
        nach_oben = ziel < zeile
        x_start = x_innen[spalte] + TEIL_B - 40
        y_start = y_mitte(zeile) + (-TEIL_H / 2 if nach_oben else TEIL_H / 2)
        y_quer = (y_mitte(zeile) + y_mitte(ziel)) / 2
        # senkrecht neben dem Ball, zuletzt schräg auf den Rand des Balls
        x_seite = ball[spalte] + 18
        richtung = 1 if nach_oben else -1
        y_vor = y_mitte(ziel) + richtung * 18
        y_rand = y_mitte(ziel) + richtung * 5.7
        teile += abhaengigkeit([(x_start, y_start), (x_start, y_quer), (x_seite, y_quer),
                                (x_seite, y_vor), (ball[spalte] + 5.7, y_rand)])
        teile.append(port(x_aussen[spalte] + aussen_b, y_quer))
        teile.append(text(x_aussen[spalte] + aussen_b + 12, y_quer - 6, "«use»"))

    # Hauptfenster -> Wochenuebersicht: links an den Ansichten vorbei und unter der
    # WochenuebersichtAnsicht nach rechts, damit der Pfeil keine andere Linie kreuzt
    ziel = HAUPTFENSTER_NUTZT
    x_links = x_innen[0] - rand_innen / 2
    y_quer = (y_mitte(ziel) + y_mitte(ziel + 1)) / 2
    x_seite = ball[0] + 18
    teile += abhaengigkeit([(x_innen[0], y_mitte(0)), (x_links, y_mitte(0)),
                            (x_links, y_quer), (x_seite, y_quer),
                            (x_seite, y_mitte(ziel) + 18), (ball[0] + 5.7, y_mitte(ziel) + 5.7)])
    teile.append(port(x_aussen[0] + aussen_b, y_quer))
    teile.append(text(x_aussen[0] + aussen_b + 12, y_quer - 6, "«use»"))

    gesamt_b = x_aussen[2] + aussen_b + 30
    y_legende = y_aussen + aussen_h + 34
    teile.append(text(30, 30, "UML-Komponentendiagramm – Lernzeit-Tracker (nach ADR-004)", fett=True))
    teile.append(text(30, 50, "Drei Schichten als Komponenten; innen je eine Ansicht, ein Service "
                              "oder ein Repository pro Aufgabe."))
    legende = [
        "Lollipop = angebotene Schnittstelle, Halbkreis = benötigte Schnittstelle, "
        "Quadrat am Rand = Port,",
        "gestrichelter Pfeil «use» = Nutzung einer Schnittstelle aus einer anderen Zeile.",
        "Abhängigkeiten innerhalb einer Schicht (z. B. Ansichten -> dialoge, "
        "Services -> kalenderwoche) zeigt das Klassendiagramm.",
        "Das Startmodul main.py ist keine Komponente: Es erzeugt und verbindet alle Teile "
        "(ADR-004).",
        "Das neutrale Modul datenobjekte.py (Modul, Aktivitaet, Wochenuebersicht) liegt "
        "außerhalb der Schichten; alle dürfen es nutzen (ADR-004).",
    ]
    for i, zeile in enumerate(legende):
        teile.append(text(30, y_legende + i * ZEILE, zeile))
    gesamt_h = y_legende + len(legende) * ZEILE + 10
    return svg_datei(gesamt_b, gesamt_h, "UML-Komponentendiagramm Lernzeit-Tracker", teile)


# ---------------------------------------------------------------------------
# 3. Verteilungsdiagramm
# ---------------------------------------------------------------------------

def knoten(x: float, y: float, b: float, h: float, stereotyp: str, name: str,
           tiefe: float = 14.0) -> List[str]:
    """3D-Quader (UML-Knoten) mit Stereotyp und Name."""
    return [
        f'<polygon points="{x:.1f},{y:.1f} {x + tiefe:.1f},{y - tiefe:.1f} '
        f'{x + b + tiefe:.1f},{y - tiefe:.1f} {x + b:.1f},{y:.1f}" fill="#e9e9e9" stroke="#000" stroke-width="1.2"/>',
        f'<polygon points="{x + b:.1f},{y:.1f} {x + b + tiefe:.1f},{y - tiefe:.1f} '
        f'{x + b + tiefe:.1f},{y + h - tiefe:.1f} {x + b:.1f},{y + h:.1f}" fill="#dcdcdc" stroke="#000" stroke-width="1.2"/>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" fill="#f7f7f7" stroke="#000" stroke-width="1.2"/>',
        text(x + 12, y + 22, stereotyp),
        text(x + 12, y + 22 + ZEILE, name, fett=True),
    ]


def artefakt(x: float, y: float, b: float, name: str) -> List[str]:
    h = 46.0
    teile = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" fill="#ffffff" stroke="#000" stroke-width="1.1"/>']
    # Dokumentsymbol mit Eselsohr
    ix, iy = x + b - 22, y + 7
    teile.append(f'<path d="M {ix:.1f},{iy:.1f} h 9 l 5,5 v 12 h -14 z" fill="#fff" stroke="#000"/>')
    teile.append(f'<path d="M {ix + 9:.1f},{iy:.1f} v 5 h 5" fill="none" stroke="#000"/>')
    teile.append(text(x + 10, y + 19, "«artifact»"))
    teile.append(text(x + 10, y + 19 + ZEILE, name, fett=True))
    return teile


# Programmdateien je Paket nach ADR-004 (ohne __init__.py)
PAKET_DATEIEN = [
    ("oberflaeche/", ["hauptfenster.py", "modul_ansicht.py", "aktivitaet_ansicht.py",
                      "wochenziel_ansicht.py", "wochenuebersicht_ansicht.py",
                      "dialoge.py", "formatierung.py", "gestaltung.py",
                      "bausteine.py", "navigation.py"]),
    ("logik/", ["module.py", "aktivitaeten.py", "wochenziele.py",
                "wochenauswertung.py", "kalenderwoche.py"]),
    ("speicherung/", ["datenbank.py", "modul_repository.py",
                      "aktivitaet_repository.py", "wochenziel_repository.py"]),
]


def paket_artefakt(x: float, y: float, b: float, name: str, dateien: List[str]) -> List[str]:
    """Artefakt für ein Paket mit der Liste seiner Programmdateien."""
    h = 52.0 + len(dateien) * ZEILE + 8
    teile = artefakt(x, y, b, name)
    teile[0] = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" '
                f'fill="#ffffff" stroke="#000" stroke-width="1.1"/>')
    teile.append(f'<line x1="{x:.1f}" y1="{y + 50:.1f}" x2="{x + b:.1f}" y2="{y + 50:.1f}" stroke="#000"/>')
    for i, datei in enumerate(dateien):
        teile.append(text(x + 10, y + 50 + 16 + i * ZEILE, datei))
    return teile


def verteilungsdiagramm() -> str:
    teile: List[str] = []
    ab = 245.0
    luecke = 15.0
    x_pc, y_pc = 30.0, 70.0
    x_py, y_py = x_pc + 25, y_pc + 75
    b_py = 3 * ab + 2 * luecke + 90
    max_dateien = max(len(d) for _, d in PAKET_DATEIEN)
    h_paket = 52.0 + max_dateien * ZEILE + 8
    h_py = 70 + 46 + 20 + h_paket + 45
    b_pc = b_py + 330
    h_pc = h_py + 105
    teile += knoten(x_pc, y_pc, b_pc, h_pc, "«device»", "Windows-PC")
    teile += knoten(x_py, y_py, b_py, h_py, "«executionEnvironment»", "Python 3.9 (mit Tkinter und sqlite3)")

    # Einzeldateien direkt in src/
    y_oben = y_py + 70
    teile += artefakt(x_py + 20, y_oben, ab, "main.py")
    teile += artefakt(x_py + 20 + ab + luecke, y_oben, ab, "datenobjekte.py")

    # Pakete nebeneinander
    y_pakete = y_oben + 46 + 20
    for i, (name, dateien) in enumerate(PAKET_DATEIEN):
        teile += paket_artefakt(x_py + 20 + i * (ab + luecke), y_pakete, ab, name, dateien)
    teile.append(text(x_py + 20, y_py + h_py - 18,
                      "Paket-Artefakte = vereinfachte Gruppierung der Programmdateien in src/ (je Paket zusätzlich __init__.py)"))

    # Datenbankdatei auf dem PC, genutzt vom Paket speicherung/
    x_db = x_py + b_py + 90
    y_db = y_pakete + 30
    teile += artefakt(x_db, y_db, 170.0, "lernzeit.db")
    sx = x_py + 20 + 2 * (ab + luecke) + ab
    teile += abhaengigkeit([(sx, y_db + 23), (x_db, y_db + 23)], "«use»", sx + 20, y_db + 15)
    teile.append(text(x_db, y_db + 70, "SQLite-Datei im"))
    teile.append(text(x_db, y_db + 70 + ZEILE, "Projektstammverzeichnis"))

    teile.append(text(30, 30, "UML-Verteilungsdiagramm – Lernzeit-Tracker (Paketstruktur nach ADR-004)",
                      fett=True))
    teile.append(text(30, 50, "ein Rechner; die Anwendung benötigt keine Netzwerkverbindung und keinen Server"))
    return svg_datei(x_pc + b_pc + 50, y_pc + h_pc + 30,
                     "UML-Verteilungsdiagramm Lernzeit-Tracker", teile)


def main() -> None:
    ziele = {
        HIER / "klassendiagramm.svg": klassendiagramm(),
        ARCHITEKTUR / "komponentendiagramm.svg": komponentendiagramm(),
        ARCHITEKTUR / "verteilungsdiagramm.svg": verteilungsdiagramm(),
    }
    for pfad, inhalt in ziele.items():
        pfad.write_text(inhalt, encoding="utf-8")
        print("geschrieben:", pfad)


if __name__ == "__main__":
    main()
