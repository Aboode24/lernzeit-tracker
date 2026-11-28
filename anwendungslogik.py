from speicherung import modul_speichern

def modulname_pruefen(name):
    bereinigter_name = name.strip()
    if bereinigter_name == "":
        raise ValueError("Bitte gib einen Modulnamen ein.")
    return bereinigter_name
    
def modul_anlegen(verbindung, name):
    bereinigter_name = modulname_pruefen(name)
    modul_speichern(verbindung, bereinigter_name)