def modulname_pruefen(name):
    bereinigter_name = name.strip()
    if bereinigter_name == "":
        raise ValueError("Bitte gib einen Modulnamen ein.")
    return bereinigter_name