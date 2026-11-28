def modultabelle_anlegen(verbindung):
    verbindung.execute("""
        CREATE TABLE IF NOT EXISTS modul (
            modul_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)


def modul_speichern(verbindung, name):
    with verbindung:
        verbindung.execute("BEGIN IMMEDIATE")
        for zeile in verbindung.execute("SELECT name FROM modul"):
            vorhandener_name = zeile[0]
            if vorhandener_name.casefold() == name.casefold():
                raise ValueError("Dieses Modul gibt es bereits.")

        verbindung.execute("INSERT INTO modul (name) VALUES (?)", (name,))