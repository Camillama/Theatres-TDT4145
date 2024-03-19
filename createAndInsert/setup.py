import sqlite3

con = sqlite3.connect("teaterDB.db")
cursor = con.cursor()


# Sletter alle tabeller i databasen
def slettAlleTabeller():
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tabeller = cursor.fetchall()

    for tabell in tabeller:
        tabell_navn = tabell[0]
        cursor.execute(f"DROP TABLE IF EXISTS {tabell_navn};")


# Oppretter alle tabeller ved å kjøre createDB.sql
def opprettAlleTabeller():
    try:
        with open("createDB.sql", "r", encoding="utf-8") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
    except Exception as e:
        print("Fikk ikke laget tabeller. Feilmelding: ", e)


# Innsetting i alle tabeller ved å kjøre insertDB.sql
def innsettingForAlleTabeller():
    try:
        with open("insertDB.sql", "r", encoding="utf-8") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
    except Exception as e:
        print("Fikk ikke satt inn i tabeller. Feilmelding: ", e)


# Lager en standard kunde
def lagStandardKunde():
    try:
        cursor.execute("""INSERT INTO Kunde VALUES (0,"Forhåndskjøpt",NULL,NULL)""")
        cursor.execute("""INSERT INTO KanKjope VALUES (0, "Ordinær");""")

    except Exception as e:
        print("standardKunde og setup finnes allerede. Feilmelding: ", e)

# Setup-funksjonen
def main():
    slettAlleTabeller()
    opprettAlleTabeller()
    innsettingForAlleTabeller()
    lagStandardKunde()

if __name__=="__main__":
    main()

con.commit()
con.close()