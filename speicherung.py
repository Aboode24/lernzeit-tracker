def modultabelle_anlegen(verbindung):
    verbindung.execute("""
        CREATE TABLE IF NOT EXISTS modul (
            modul_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)


def _modulname_verfuegbar_pruefen(verbindung, name, eigene_modul_id=None):
    for modul_id, vorhandener_name in verbindung.execute(
        "SELECT modul_id, name FROM modul"
    ):
        if modul_id != eigene_modul_id and vorhandener_name.casefold() == name.casefold():
            raise ValueError("Dieses Modul gibt es bereits.")


def modul_speichern(verbindung, name):
    with verbindung:
        verbindung.execute("BEGIN IMMEDIATE")
        _modulname_verfuegbar_pruefen(verbindung, name)
        verbindung.execute("INSERT INTO modul (name) VALUES (?)", (name,))


def modulname_aendern(verbindung, modul_id, neuer_name):
    with verbindung:
        verbindung.execute("BEGIN IMMEDIATE")
        _modulname_verfuegbar_pruefen(verbindung, neuer_name, modul_id)
        ergebnis = verbindung.execute(
            "UPDATE modul SET name = ? WHERE modul_id = ?",
            (neuer_name, modul_id),
        )
        if ergebnis.rowcount == 0:
            raise ValueError("Dieses Modul wurde nicht gefunden.")

def module_laden(verbindung):
    return verbindung.execute(
        "SELECT modul_id, name FROM modul ORDER BY modul_id"
    ).fetchall()
