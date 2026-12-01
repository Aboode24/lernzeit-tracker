from .speicherung import modul_speichern, modulname_aendern
from .speicherung import module_laden as gespeicherte_module_laden
def modulname_pruefen(name):
    bereinigter_name = name.strip()
    if bereinigter_name == "":
        raise ValueError("Bitte gib einen Modulnamen ein.")
    return bereinigter_name
    
def modul_anlegen(verbindung, name):
    bereinigter_name = modulname_pruefen(name)
    modul_speichern(verbindung, bereinigter_name)

def modul_umbenennen(verbindung, modul_id, neuer_name):
    bereinigter_name = modulname_pruefen(neuer_name)
    modulname_aendern(verbindung, modul_id, bereinigter_name)

def module_laden(verbindung):
    return gespeicherte_module_laden(verbindung)
