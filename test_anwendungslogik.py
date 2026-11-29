import unittest
from anwendungslogik import modulname_pruefen


class TestModulname(unittest.TestCase):

    def test_leerer_name(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("")
    def test_nur_leerzeichen(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("   ")

    def test_leerzeichen_entfernen(self):
        self.assertEqual(
            modulname_pruefen("  Mathematik  "),
            "Mathematik"
        )
