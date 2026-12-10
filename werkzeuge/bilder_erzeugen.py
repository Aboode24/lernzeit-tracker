"""Erzeugt das Anwendungsicon und die Navigationssymbole (Issue #74).

Hilfsskript, gehört nicht zur Anwendung. Alle Bilder entstehen aus
einfachen geometrischen Formen (Kreise, Rechtecke, Vielecke), die hier
berechnet werden; es gibt keine fremden Vorlagen, Schriftsymbole oder
Bibliotheken außer der Standardbibliothek. Jedes Pixel wird 4 × 4-mal
abgetastet, damit die Kanten geglättet sind.

Aufruf im Projektordner:
    py -3.9 werkzeuge/bilder_erzeugen.py

Erzeugt in src/oberflaeche/bilder/:
    anwendungsicon_16.png, _32, _48, _256 (Buch und Uhr)
    navigation_aktivitaet.png (Stift), navigation_wochenuebersicht.png
    (Balken), navigation_module.png (Bücherstapel), je 20 × 20
"""
import math
import struct
import zlib
from pathlib import Path

ZIELORDNER = (
    Path(__file__).resolve().parent.parent / "src" / "oberflaeche" / "bilder"
)

# Abtastungen je Pixel und Richtung (Kantenglättung)
ABTASTUNG = 4

# Farben als (Rot, Grün, Blau, Deckkraft) wie im Gestaltungskonzept
NAVIGATION = (20, 36, 60, 255)
AKZENT = (68, 121, 237, 255)
AKZENT_DUNKEL = (47, 98, 214, 255)
WEISS = (255, 255, 255, 255)
SEITE_HELL = (220, 231, 253, 255)
TUERKIS = (20, 163, 139, 255)
SYMBOL = (233, 239, 248, 255)


def abgerundetes_rechteck(x1, y1, x2, y2, radius):
    """Liefert eine Prüffunktion für ein Rechteck mit runden Ecken."""
    def innen(x, y):
        dx = max(x1 + radius - x, 0, x - (x2 - radius))
        dy = max(y1 + radius - y, 0, y - (y2 - radius))
        if not (x1 <= x <= x2 and y1 <= y <= y2):
            return False
        return dx * dx + dy * dy <= radius * radius
    return innen


def kreis(mx, my, radius):
    """Liefert eine Prüffunktion für eine Kreisfläche."""
    return lambda x, y: (x - mx) ** 2 + (y - my) ** 2 <= radius ** 2


def ring(mx, my, innen_radius, aussen_radius):
    """Liefert eine Prüffunktion für einen Kreisring."""
    def innen(x, y):
        abstand = (x - mx) ** 2 + (y - my) ** 2
        return innen_radius ** 2 <= abstand <= aussen_radius ** 2
    return innen


def vieleck(punkte):
    """Liefert eine Prüffunktion für ein Vieleck (Strahlverfahren)."""
    def innen(x, y):
        drin = False
        anzahl = len(punkte)
        for i in range(anzahl):
            xa, ya = punkte[i]
            xb, yb = punkte[(i + 1) % anzahl]
            if (ya > y) != (yb > y):
                schnitt = xa + (y - ya) * (xb - xa) / (yb - ya)
                if x < schnitt:
                    drin = not drin
        return drin
    return innen


def strich(xa, ya, xb, yb, breite):
    """Liefert eine Prüffunktion für eine Linie mit runden Enden."""
    laenge2 = (xb - xa) ** 2 + (yb - ya) ** 2

    def innen(x, y):
        t = ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / laenge2
        t = max(0.0, min(1.0, t))
        px, py = xa + t * (xb - xa), ya + t * (yb - ya)
        return (x - px) ** 2 + (y - py) ** 2 <= (breite / 2) ** 2
    return innen


def verlauf(oben, unten):
    """Liefert eine Farbfunktion mit senkrechtem Farbverlauf."""
    def farbe(_x, y):
        return tuple(
            round(a + (b - a) * y) for a, b in zip(oben, unten)
        )
    return farbe


def rastern(groesse, formen):
    """Berechnet die Pixel eines Bildes als Zeilen von RGBA-Werten.

    formen ist eine Liste aus (Prüffunktion, Farbe); spätere Formen
    liegen oben. Koordinaten laufen von 0 bis 1.
    """
    zeilen = []
    schritt = 1 / (groesse * ABTASTUNG)
    for py in range(groesse):
        zeile = bytearray()
        for px in range(groesse):
            summe = [0.0, 0.0, 0.0, 0.0]
            for sy in range(ABTASTUNG):
                for sx in range(ABTASTUNG):
                    x = (px * ABTASTUNG + sx + 0.5) * schritt
                    y = (py * ABTASTUNG + sy + 0.5) * schritt
                    farbe = (0, 0, 0, 0)
                    for innen, fuellung in formen:
                        if innen(x, y):
                            farbe = (
                                fuellung(x, y) if callable(fuellung)
                                else fuellung
                            )
                    deckkraft = farbe[3] / 255
                    for kanal in range(3):
                        summe[kanal] += farbe[kanal] * deckkraft
                    summe[3] += deckkraft
            anzahl = ABTASTUNG * ABTASTUNG
            deckkraft = summe[3] / anzahl
            if deckkraft > 0:
                rgb = [round(summe[k] / summe[3]) for k in range(3)]
            else:
                rgb = [0, 0, 0]
            zeile += bytes(rgb + [round(deckkraft * 255)])
        zeilen.append(bytes(zeile))
    return zeilen


def png_schreiben(datei, zeilen):
    """Schreibt RGBA-Zeilen als PNG-Datei (Farbtyp 6, 8 Bit)."""
    def block(typ, daten):
        inhalt = typ + daten
        return (
            struct.pack(">I", len(daten)) + inhalt
            + struct.pack(">I", zlib.crc32(inhalt) & 0xFFFFFFFF)
        )
    hoehe = len(zeilen)
    breite = len(zeilen[0]) // 4
    kopf = struct.pack(">IIBBBBB", breite, hoehe, 8, 6, 0, 0, 0)
    rohdaten = b"".join(b"\x00" + zeile for zeile in zeilen)
    datei.write_bytes(
        b"\x89PNG\r\n\x1a\n" + block(b"IHDR", kopf)
        + block(b"IDAT", zlib.compress(rohdaten, 9)) + block(b"IEND", b"")
    )


def icon_formen():
    """Formen des Anwendungsicons: Buch und Uhr auf blauem Grund."""
    formen = [
        (abgerundetes_rechteck(0.02, 0.02, 0.98, 0.98, 0.22),
         verlauf(AKZENT_DUNKEL, NAVIGATION)),
        # Aufgeschlagenes Buch: zwei leicht geneigte Seiten
        (vieleck([(0.13, 0.47), (0.485, 0.53), (0.485, 0.86),
                  (0.13, 0.80)]), WEISS),
        (vieleck([(0.515, 0.53), (0.87, 0.47), (0.87, 0.80),
                  (0.515, 0.86)]), SEITE_HELL),
    ]
    # Zeilen auf den Seiten
    for stufe in (0.0, 0.08, 0.16):
        formen.append((strich(0.20, 0.585 + stufe, 0.42, 0.62 + stufe,
                              0.025), SEITE_HELL))
        formen.append((strich(0.58, 0.62 + stufe, 0.80, 0.585 + stufe,
                              0.025), (180, 198, 236, 255)))
    # Uhr oben rechts: weißes Zifferblatt, türkiser Ring, Zeiger
    mx, my = 0.66, 0.30
    formen += [
        (kreis(mx, my, 0.205), NAVIGATION),
        (kreis(mx, my, 0.175), WEISS),
        (ring(mx, my, 0.145, 0.175), TUERKIS),
        (strich(mx, my, mx, my - 0.10, 0.04), NAVIGATION),
        (strich(mx, my, mx + 0.075, my + 0.04, 0.04), NAVIGATION),
        (kreis(mx, my, 0.03), TUERKIS),
    ]
    return formen


def stift_formen():
    """Navigationssymbol „Aktivität eintragen“: Stift mit Linie."""
    winkel = math.radians(45)
    dx, dy = math.cos(winkel), -math.sin(winkel)
    nx, ny = -dy, dx
    ax, ay = 0.24, 0.76
    laenge, halb = 0.62, 0.085

    def punkt(t, s):
        return (ax + dx * t + nx * s, ay + dy * t + ny * s)
    schaft = vieleck([punkt(0.14, -halb), punkt(laenge, -halb),
                      punkt(laenge, halb), punkt(0.14, halb)])
    spitze = vieleck([punkt(0.0, 0.0), punkt(0.12, -halb),
                      punkt(0.12, halb)])
    return [
        (schaft, SYMBOL),
        (spitze, SYMBOL),
        (strich(0.12, 0.90, 0.88, 0.90, 0.07), SYMBOL),
    ]


def balken_formen():
    """Navigationssymbol „Wochenübersicht“: drei Balken."""
    return [
        (abgerundetes_rechteck(0.12, 0.52, 0.32, 0.86, 0.04), SYMBOL),
        (abgerundetes_rechteck(0.40, 0.18, 0.60, 0.86, 0.04), SYMBOL),
        (abgerundetes_rechteck(0.68, 0.38, 0.88, 0.86, 0.04), SYMBOL),
    ]


def buecher_formen():
    """Navigationssymbol „Module“: Stapel aus drei Büchern."""
    return [
        (abgerundetes_rechteck(0.10, 0.70, 0.90, 0.88, 0.05), SYMBOL),
        (abgerundetes_rechteck(0.18, 0.42, 0.86, 0.60, 0.05), SYMBOL),
        (abgerundetes_rechteck(0.12, 0.14, 0.80, 0.32, 0.05), SYMBOL),
    ]


def main():
    """Erzeugt alle Bilder im Zielordner."""
    ZIELORDNER.mkdir(parents=True, exist_ok=True)
    for groesse in (16, 32, 48, 256):
        png_schreiben(
            ZIELORDNER / f"anwendungsicon_{groesse}.png",
            rastern(groesse, icon_formen()),
        )
    for name, formen in (
        ("aktivitaet", stift_formen()),
        ("wochenuebersicht", balken_formen()),
        ("module", buecher_formen()),
    ):
        png_schreiben(
            ZIELORDNER / f"navigation_{name}.png", rastern(20, formen)
        )


if __name__ == "__main__":
    main()
