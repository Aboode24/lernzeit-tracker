"""Erzeugt die drei UML-Diagramme des Lernzeit-Trackers als SVG-Dateien.

Bearbeitbare Quelle für:
- docs/design/moduldiagramm.svg               (UML-Moduldiagramm, P-10)
- docs/architecture/komponentendiagramm.svg   (UML-Komponentendiagramm, P-06; ab 05.12.2026 nach ADR-004)
- docs/architecture/verteilungsdiagramm.svg   (UML-Verteilungsdiagramm, P-07; ab 05.12.2026 nach ADR-004)

Aufruf aus dem Projektordner:  py -3.9 docs/design/diagramme_erzeugen.py

Das Skript nutzt nur die Python-Standardbibliothek. Es gehört nicht zur Anwendung.
Die Signaturen müssen mit docs/design/schnittstellen.md übereinstimmen.
"""

from pathlib import Path
from typing import List, Tuple
from xml.sax.saxutils import escape

SCHRIFT = "DejaVu Sans Mono, Consolas, Menlo, monospace"
GROESSE = 13            # Schriftgröße in Pixel
ZEICHENBREITE = 7.9     # obere Grenze für eine Monospace-Schrift bei 13 px
ZEILE = 18              # Zeilenhöhe in Pixel
RAND = 10               # Innenabstand in Pixel
MAX_ZEICHEN = 74        # längere Signaturen werden umbrochen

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


def umbrechen(zeile: str) -> List[str]:
    """Bricht eine lange Signatur nach Parametern um (Einrückung 4 Zeichen)."""
    if len(zeile) <= MAX_ZEICHEN:
        return [zeile]
    teile = teile_auf_ebene_null(zeile)
    zeilen: List[str] = []
    aktuell = ""
    for i, teil in enumerate(teile):
        stueck = teil + ("," if i < len(teile) - 1 else "")
        if aktuell and len(aktuell) + 1 + len(stueck) > MAX_ZEICHEN:
            zeilen.append(aktuell)
            aktuell = "    " + stueck
        else:
            aktuell = (aktuell + " " + stueck) if aktuell else stueck
    zeilen.append(aktuell)
    return zeilen


# ---------------------------------------------------------------------------
# 1. Moduldiagramm
# ---------------------------------------------------------------------------

MODULE = {
    "main": {
        "stereotyp": "«module»",
        "attribute": ['+DATENBANKDATEI: str = "lernzeit.db"'],
        "operationen": ["+main(): None"],
    },
    "oberflaeche": {
        "stereotyp": "«module»",
        "attribute": [
            "-_verbindung: Optional[Connection]",
            "-_angezeigter_montag: Optional[date]",
        ],
        "operationen": [
            "+starten(verbindung: Connection): None",
            "-_modul_anlegen_klicken(): None",
            "-_modul_umbenennen_klicken(): None",
            "-_aktivitaet_speichern_klicken(): None",
            "-_aktivitaet_loeschen_klicken(): None",
            "-_wochenziel_speichern_klicken(): None",
            "-_wochenziel_loeschen_klicken(): None",
            "-_woche_wechseln_klicken(anzahl_wochen: int): None",
            "-_wochenuebersicht_anzeigen(): None",
            "-_sicherheitsabfrage_zeigen(frage: str): bool",
            "-_meldung_zeigen(text: str): None",
        ],
    },
    "anwendungslogik": {
        "stereotyp": "«module»",
        "attribute": ["+KATEGORIEN: Tuple[str, str, str, str]"],
        "operationen": [
            "+modulname_pruefen(name: str): str",
            "+modul_anlegen(verbindung: Connection, name: str): None",
            "+modul_umbenennen(verbindung: Connection, modul_id: int, neuer_name: str): None",
            "+module_laden(verbindung: Connection): List[Tuple[int, str]]",
            "+dauer_pruefen(eingabe: str): int",
            "+datum_pruefen(eingabe: str, heute: date): date",
            "+aktivitaet_eintragen(verbindung: Connection, datum_eingabe: str, "
            "dauer_eingabe: str, kategorie: str, modul_id: Optional[int], heute: date): date",
            "+aktivitaet_loeschen(verbindung: Connection, aktivitaet_id: int): None",
            "+wochenbeginn_bestimmen(datum: date): date",
            "+woche_wechseln(montag: date, anzahl_wochen: int): date",
            "+wochenziel_pruefen(eingabe: str): int",
            "+wochenziel_festlegen(verbindung: Connection, montag: date, eingabe: str): None",
            "+wochenziel_loeschen(verbindung: Connection, montag: date): None",
            "+fehlende_minuten_berechnen(lernzeit_minuten: int, ziel_minuten: int): int",
            "+wochenuebersicht_berechnen(verbindung: Connection, montag: date): Dict[str, Any]",
            "+stunden_text_erzeugen(minuten: int): str",
        ],
    },
    "speicherung": {
        "stereotyp": "«module»",
        "attribute": [],
        "operationen": [
            "+verbindung_oeffnen(dateipfad: str): Connection",
            "+tabellen_anlegen(verbindung: Connection): None",
            "+modultabelle_anlegen(verbindung: Connection): None",
            "-_modulname_verfuegbar_pruefen(verbindung: Connection, name: str, "
            "eigene_modul_id: Optional[int] = None): None",
            "+modul_speichern(verbindung: Connection, name: str): None",
            "+modulname_aendern(verbindung: Connection, modul_id: int, neuer_name: str): None",
            "+module_laden(verbindung: Connection): List[Tuple[int, str]]",
            "+aktivitaet_speichern(verbindung: Connection, datum: date, dauer_minuten: int, "
            "kategorie: str, modul_id: Optional[int]): None",
            "+aktivitaet_loeschen(verbindung: Connection, aktivitaet_id: int): None",
            "+aktivitaeten_laden(verbindung: Connection, von: date, bis: date): "
            "List[Tuple[int, date, int, str, Optional[str]]]",
            "+lernzeit_je_modul_laden(verbindung: Connection, von: date, bis: date): "
            "List[Tuple[str, int]]",
            "+zeit_je_kategorie_laden(verbindung: Connection, von: date, bis: date): "
            "Dict[str, int]",
            "+wochenziel_speichern(verbindung: Connection, montag: date, ziel_minuten: int): None",
            "+wochenziel_laden(verbindung: Connection, montag: date): Optional[int]",
            "+wochenziel_loeschen(verbindung: Connection, montag: date): None",
        ],
    },
    "Kategorie": {
        "stereotyp": "«enumeration»",
        "attribute": ["Lernen", "Arbeit", "Freizeit", "Sonstiges"],
        "operationen": None,  # Aufzählung ohne Operationsabschnitt
    },
}


def kasten_zeilen(name: str) -> Tuple[List[str], List[str], List[str]]:
    daten = MODULE[name]
    kopf = [daten["stereotyp"], name]
    attribute: List[str] = []
    for zeile in daten["attribute"]:
        attribute.extend(umbrechen(zeile))
    operationen: List[str] = []
    for zeile in daten["operationen"] or []:
        operationen.extend(umbrechen(zeile))
    return kopf, attribute, operationen


def kasten_hoehe(name: str) -> float:
    kopf, attribute, operationen = kasten_zeilen(name)
    hoehe = len(kopf) * ZEILE + 2 * RAND
    hoehe += max(len(attribute), 1) * ZEILE + 2 * RAND
    if MODULE[name]["operationen"] is not None:
        hoehe += max(len(operationen), 1) * ZEILE + 2 * RAND
    return hoehe


def kasten_breite(name: str) -> float:
    kopf, attribute, operationen = kasten_zeilen(name)
    return max(breite(z) for z in kopf + attribute + operationen) + 2 * RAND


def kasten(name: str, x: float, y: float, b: float) -> List[str]:
    kopf, attribute, operationen = kasten_zeilen(name)
    h = kasten_hoehe(name)
    teile = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{h:.1f}" '
             f'fill="#f7f7f7" stroke="#000" stroke-width="1.3"/>']
    yy = y + RAND + GROESSE
    teile.append(text(x + b / 2, yy, kopf[0], "middle"))
    teile.append(text(x + b / 2, yy + ZEILE, kopf[1], "middle", fett=True))
    yy = y + len(kopf) * ZEILE + 2 * RAND
    teile.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + b:.1f}" y2="{yy:.1f}" stroke="#000"/>')
    for i, zeile in enumerate(attribute):
        teile.append(text(x + RAND, yy + RAND + GROESSE + i * ZEILE, zeile))
    yy += max(len(attribute), 1) * ZEILE + 2 * RAND
    if MODULE[name]["operationen"] is not None:
        teile.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + b:.1f}" y2="{yy:.1f}" stroke="#000"/>')
        for i, zeile in enumerate(operationen):
            teile.append(text(x + RAND, yy + RAND + GROESSE + i * ZEILE, zeile))
    return teile


def moduldiagramm() -> str:
    links = 90.0           # Platz links für den Pfeil main -> speicherung
    abstand = 70.0
    b = max(kasten_breite(n) for n in ("oberflaeche", "anwendungslogik", "speicherung"))
    b_kat = kasten_breite("Kategorie") + 20
    b_main = kasten_breite("main") + 20

    y_main = 40.0
    x_main = links + (b - b_main) / 2
    y_ober = y_main + kasten_hoehe("main") + abstand
    y_logik = y_ober + kasten_hoehe("oberflaeche") + abstand
    y_speicher = y_logik + kasten_hoehe("anwendungslogik") + abstand
    x_kat = links + b + 90
    y_kat = y_logik + 40

    gesamt_b = x_kat + max(b_kat, breite("Connection = sqlite3.Connection")) + 30
    gesamt_h = y_speicher + kasten_hoehe("speicherung") + 30

    teile: List[str] = []
    teile += kasten("main", x_main, y_main, b_main)
    teile += kasten("oberflaeche", links, y_ober, b)
    teile += kasten("anwendungslogik", links, y_logik, b)
    teile += kasten("speicherung", links, y_speicher, b)
    teile += kasten("Kategorie", x_kat, y_kat, b_kat)

    mitte = links + b / 2
    # main -> oberflaeche
    teile += abhaengigkeit([(mitte, y_main + kasten_hoehe("main")), (mitte, y_ober)],
                           "«use»", mitte + 8, y_ober - abstand / 2 + 4)
    # oberflaeche -> anwendungslogik
    teile += abhaengigkeit([(mitte, y_ober + kasten_hoehe("oberflaeche")), (mitte, y_logik)],
                           "«use»", mitte + 8, y_logik - abstand / 2 + 4)
    # anwendungslogik -> speicherung
    teile += abhaengigkeit([(mitte, y_logik + kasten_hoehe("anwendungslogik")), (mitte, y_speicher)],
                           "«use»", mitte + 8, y_speicher - abstand / 2 + 4)
    # main -> speicherung (links außen herum)
    y_m = y_main + kasten_hoehe("main") / 2
    teile += abhaengigkeit([(x_main, y_m), (40, y_m), (40, y_speicher + 30), (links, y_speicher + 30)],
                           "«use»", 46, y_speicher - 20)
    # anwendungslogik -> Kategorie
    y_k = y_kat + 30
    teile += abhaengigkeit([(links + b, y_k), (x_kat, y_k)], "«use»", links + b + 22, y_k - 8)

    # Legende
    teile.append(text(x_kat, y_kat + kasten_hoehe("Kategorie") + 40,
                      "Typen: date = datetime.date,"))
    teile.append(text(x_kat, y_kat + kasten_hoehe("Kategorie") + 40 + ZEILE,
                      "Connection = sqlite3.Connection"))
    teile.append(text(x_kat, y_kat + kasten_hoehe("Kategorie") + 40 + 2 * ZEILE,
                      "+ öffentlich, - intern (_name)"))
    return svg_datei(gesamt_b, gesamt_h, "UML-Moduldiagramm Lernzeit-Tracker", teile)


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
            nutzer_da = KOMPONENTEN_ZEILEN[zeile][spalte] is not None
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
                      "dialoge.py", "formatierung.py"]),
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
        HIER / "moduldiagramm.svg": moduldiagramm(),
        ARCHITEKTUR / "komponentendiagramm.svg": komponentendiagramm(),
        ARCHITEKTUR / "verteilungsdiagramm.svg": verteilungsdiagramm(),
    }
    for pfad, inhalt in ziele.items():
        pfad.write_text(inhalt, encoding="utf-8")
        print("geschrieben:", pfad)


if __name__ == "__main__":
    main()
