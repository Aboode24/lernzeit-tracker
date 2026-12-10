"""Linke Navigationsleiste (Schicht Benutzeroberfläche, Issue #74).

Die Navigation zeigt Logo, Namen und die drei Bereiche. Die Bereiche
selbst liegen weiter in einem ttk.Notebook, dessen Reiterleiste
ausgeblendet ist. So bleiben Alt+A, Alt+W, Alt+M und Strg+Tab
erhalten; die Navigation liest Texte und Unterstreichung aus den
Reitern und markiert nach jedem Wechsel den aktiven Bereich.
"""
from tkinter import PhotoImage, Widget, ttk
from typing import List, Sequence

from . import gestaltung
from .dialoge import FENSTERTITEL

# Breite der Leiste in Pixeln; mit ihr passt die Wochenleiste auch in
# die kleinste Fenstergröße von 720 Pixeln
BREITE = 176
# Breite der blauen Markierung links am aktiven Bereich
MARKIERUNG_BREITE = 4
# Abstand zwischen Symbol und Text der Knöpfe in Pixeln
SYMBOL_ABSTAND = 10
LOGO = "anwendungsicon_48"
UNTERTITEL = "Lernzeit im Blick"
TASTATURHINWEIS = "Alt+A, Alt+W, Alt+M oder Strg+Tab wechseln den Bereich."


class Navigation:
    """Leiste mit Logo und den drei Bereichen (Issue #74, NFR-01)."""

    def __init__(
        self,
        eltern: Widget,
        bereiche: ttk.Notebook,
        knoepfe: Sequence[Sequence[str]],
    ) -> None:
        """Baut die Leiste links in eltern auf.

        Parameter:
            eltern: Fenster, in dem die Leiste links liegt.
            bereiche: Notebook mit den Bereichen, in Reihenfolge der
                Knöpfe.
            knoepfe: Je Bereich (Tk-Name des Knopfs, Bildname).
        """
        self._bereiche = bereiche
        # Bilder aufbewahren, sonst entfernt Python sie (bild_laden)
        self._bilder: List[PhotoImage] = []
        self._knoepfe: List[ttk.Button] = []
        self._markierungen: List[ttk.Frame] = []
        leiste = ttk.Frame(
            eltern, name="navigation", style="Navigation.TFrame",
            width=BREITE, padding=(0, gestaltung.ABSTAND_GROSS),
        )
        leiste.pack(side="left", fill="y")
        # Feste Breite, auch wenn die Texte schmaler sind
        leiste.pack_propagate(False)
        self._logo_aufbauen(leiste)
        for index, (name, bildname) in enumerate(knoepfe):
            self._knopf_aufbauen(leiste, index, name, bildname)
        ttk.Label(
            leiste, text=TASTATURHINWEIS, style="Navigationshinweis.TLabel",
            wraplength=BREITE - 2 * gestaltung.ABSTAND_GROSS,
        ).pack(side="bottom", anchor="w", padx=gestaltung.ABSTAND_GROSS)
        # Auch ein Wechsel per Tastatur markiert den richtigen Knopf.
        bereiche.bind("<<NotebookTabChanged>>", self._markieren, add="+")
        self._markieren()

    def _logo_aufbauen(self, leiste: ttk.Frame) -> None:
        logo = gestaltung.bild_laden(leiste, LOGO)
        self._bilder.append(logo)
        rand = gestaltung.ABSTAND_GROSS
        ttk.Label(
            leiste, name="logo", image=logo, style="Logotitel.TLabel"
        ).pack(anchor="w", padx=rand)
        ttk.Label(
            leiste, name="logo_titel", text=FENSTERTITEL,
            style="Logotitel.TLabel",
        ).pack(anchor="w", padx=rand, pady=(gestaltung.ABSTAND, 0))
        ttk.Label(
            leiste, text=UNTERTITEL, style="Logountertitel.TLabel"
        ).pack(anchor="w", padx=rand, pady=(0, 2 * rand))

    def _knopf_aufbauen(
        self, leiste: ttk.Frame, index: int, name: str, bildname: str
    ) -> None:
        """Knopf für einen Bereich mit Markierung, Symbol und Text."""
        zeile = ttk.Frame(leiste, style="Navigation.TFrame")
        zeile.pack(fill="x")
        markierung = ttk.Frame(
            zeile, style="Markierung.TFrame", width=MARKIERUNG_BREITE
        )
        markierung.pack(side="left", fill="y")
        bild = self._mit_abstand(gestaltung.bild_laden(leiste, bildname))
        knopf = ttk.Button(
            zeile, name=name, image=bild, compound="left",
            text=self._bereiche.tab(index, "text"),
            underline=self._bereiche.tab(index, "underline"),
            style="Navigation.TButton",
            command=lambda: self._bereiche.select(index),
        )
        knopf.pack(side="left", fill="x", expand=True)
        self._knoepfe.append(knopf)
        self._markierungen.append(markierung)

    def _mit_abstand(self, bild: PhotoImage) -> PhotoImage:
        """Setzt rechts neben das Symbol einen durchsichtigen Rand.

        ttk-Knöpfe haben keinen Abstand zwischen Bild und Text.
        """
        breiter = PhotoImage(
            master=self._bereiche, width=bild.width() + SYMBOL_ABSTAND,
            height=bild.height(),
        )
        breiter.tk.call(breiter, "copy", bild, "-to", 0, 0)
        self._bilder += [bild, breiter]
        return breiter

    def _markieren(self, _ereignis: object = None) -> None:
        """Hebt den aktiven Bereich hervor: Fläche, Schrift, Markierung."""
        aktiv = self._bereiche.index("current")
        for index, knopf in enumerate(self._knoepfe):
            ist_aktiv = index == aktiv
            knopf.configure(
                style="NavigationAktiv.TButton" if ist_aktiv
                else "Navigation.TButton"
            )
            self._markierungen[index].configure(
                style="MarkierungAktiv.TFrame" if ist_aktiv
                else "Markierung.TFrame"
            )
