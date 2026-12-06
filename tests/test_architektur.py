"""Architekturtest: Importregeln zwischen den Schichten (NFR-05)."""
import ast
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"

# Verbotene Importziele je Schicht. Quelle: NFR-05; dazu "kein
# sqlite3 in logik" aus der Review-Checkliste (Coding-Standard,
# Abschnitt 13). main.py ist nach NFR-05 ausgenommen.
VERBOTEN = (
    ("src.oberflaeche", ("src.speicherung", "sqlite3")),
    ("src.logik", ("src.oberflaeche", "tkinter", "sqlite3")),
    ("src.speicherung", ("src.oberflaeche", "tkinter", "src.logik")),
)


def _modulname(datei: Path) -> str:
    """Liefert den Modulnamen, z. B. src.logik.module."""
    teile = datei.relative_to(SRC.parent).with_suffix("").parts
    return ".".join(teile)


def _importziele(modulname: str, quelltext: str) -> list:
    """Liefert alle importierten Module als absolute Namen.

    Relative Importe wie "from ..speicherung import x" werden vom
    Paket des Moduls aus aufgelöst.
    """
    paket = modulname.split(".")[:-1]
    ziele = []
    for knoten in ast.walk(ast.parse(quelltext)):
        if isinstance(knoten, ast.Import):
            ziele += [alias.name for alias in knoten.names]
        elif isinstance(knoten, ast.ImportFrom):
            if knoten.level == 0:
                ziele.append(knoten.module)
                continue
            basis = paket[:len(paket) - (knoten.level - 1)]
            if knoten.module:
                ziele.append(".".join(basis + [knoten.module]))
            else:
                # "from . import x": x ist ein Modul des Pakets
                ziele += [".".join(basis + [alias.name])
                          for alias in knoten.names]
    return ziele


def _gehoert_zu(name: str, praefix: str) -> bool:
    return name == praefix or name.startswith(praefix + ".")


def verstoesse_finden(modulname: str, quelltext: str) -> list:
    """Liefert die Verstöße eines Moduls gegen die Importregeln."""
    verstoesse = []
    for ziel in _importziele(modulname, quelltext):
        # datenobjekte darf nur die Standardbibliothek importieren
        if (modulname == "src.datenobjekte"
                and _gehoert_zu(ziel, "src")):
            verstoesse.append(f"{modulname} importiert {ziel}")
        for schicht, verbotene_ziele in VERBOTEN:
            if not _gehoert_zu(modulname, schicht):
                continue
            for verboten in verbotene_ziele:
                if _gehoert_zu(ziel, verboten):
                    verstoesse.append(f"{modulname} importiert {ziel}")
    return verstoesse


class TestArchitektur(unittest.TestCase):

    # TC-I-ARC-01 · NFR-05
    def test_importe_nur_von_oben_nach_unten(self):
        dateien = sorted(SRC.rglob("*.py"))
        modulnamen = [_modulname(datei) for datei in dateien]
        # Schutz vor einem leeren Lauf: die Pakete müssen gefunden
        # werden, sonst wären 0 Verstöße kein Nachweis.
        self.assertIn("src.logik.module", modulnamen)
        self.assertIn("src.speicherung.modul_repository", modulnamen)

        verstoesse = []
        for datei, modulname in zip(dateien, modulnamen):
            verstoesse += verstoesse_finden(
                modulname, datei.read_text(encoding="utf-8")
            )

        self.assertEqual(verstoesse, [], "\n".join(verstoesse))

    # Selbstprüfung zu TC-I-ARC-01: die Prüfung erkennt Verstöße
    def test_pruefung_erkennt_verstoesse(self):
        faelle = (
            ("src.speicherung.modul_repository",
             "from ..logik.module import ModulService"),
            ("src.oberflaeche.modul_ansicht", "import sqlite3"),
            ("src.logik.module", "from tkinter import Tk"),
            ("src.datenobjekte", "from .logik import module"),
        )
        for modulname, quelltext in faelle:
            with self.subTest(modulname=modulname, quelltext=quelltext):
                self.assertEqual(
                    len(verstoesse_finden(modulname, quelltext)), 1
                )
