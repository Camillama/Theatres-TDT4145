import sys
import sqlite3
from datetime import date
import time

dato = date.today().strftime("%Y-%m-%d")
tid = time.strftime("%H:%M", time.localtime())
print(dato)
print(tid)

con = sqlite3.connect("createAndInsert/dummy.db")
cursor = con.cursor()


def clearAllTables():
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    # For each table, execute a DELETE statement to remove all rows
    for table in tables:
        table_name = table[0]
        cursor.execute(f"DELETE FROM {table_name};")


def dropAllTables():
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    # For each table, execute a DELETE statement to remove all rows
    for table in tables:
        table_name = table[0]
        cursor.execute(f"DROP TABLE IF EXISTS {table_name};")


def createAllTables():
    try:
        print("---------prøver å lage tabeller---------")
        with open("createAndInsert/createDB.sql", "r", encoding="utf-8") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
        print("--------ferdig laget----------")
    except Exception as e:
        print("Fikk ikke laget tabeller. Feilmelding: ", e)


def insertIntoAllTables():
    try:
        print("---------prøver å sette inn i tabeller---------")
        with open("createAndInsert/insert-db.sql", "r", encoding="utf-8") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
        print("--------ferdig med innsetting----------")
    except Exception as e:
        print("Fikk ikke satt inn. Feilmelding: ", e)


def createStandardCustomer():
    try:
        print("Prøver å lage kunde")
        cursor.execute("""INSERT INTO Kunde VALUES (0,"Forhåndskjøpt",NULL,NULL)""")
        cursor.execute("""INSERT INTO KanKjope VALUES (0, "Ordinær");""")
        print("Lagde standardKunde")

    except Exception as e:
        print("standardKunde og setup finnes allerede. Feilmelding: ", e)


def setup():
    # con.execute('pragma encoding="UTF-8"')  # Endre til at norske bokstaver kan lagres
    dropAllTables()
    # clearAllTables()
    createAllTables()
    insertIntoAllTables()
    #! Lage standardKunde hvis den ikke finnes
    createStandardCustomer()


standardKundeID = 0


def readFromFile():
    with open(file, "r") as f:
        try:
            linjer = f.readlines()[1:]  # Fjerner første første element som er Dato

            # FOr element i linjer:
            #       fjern newline
            for i in range(len(linjer)):
                linjer[i] = linjer[i].replace("\n", "")

            # print(linjer)

            indekser = []
            for i in range(len(linjer)):
                # ! Antar at ingen dato eller områdenavn i input-filer kan inneholde en x.
                # ! Altså har KUN rader hvor det mangler et sete en liten "x"
                if not linjer[i].isdigit() and linjer[i].find("x") == -1:
                    indekser.append(i)
                    #       lagre indeks for de som har bokstaver
            print(indekser)
            print("---------")

            radForOmraade = {}
            for i in range(len(indekser)):
                if i + 1 == len(indekser):
                    radForOmraade[linjer[indekser[i]]] = linjer[indekser[i] + 1 :]
                else:
                    radForOmraade[linjer[indekser[i]]] = linjer[
                        indekser[i] + 1 : indekser[i + 1]
                    ]
        except Exception as e:
            print("Gikk ikke", e)

        return radForOmraade


file = sys.argv[1]
saler = {"gamle-scene.txt": 2, "hovedscenen.txt": 1}
# saler = {"testeFil.txt": 2, "hovedscenen.txt": 1}
salID = saler[file]


def getNesteBillettID(startID):
    try:
        print("Prøver å hente ut billettID")
        cursor.execute(
            """SELECT BillettID
                FROM Billett
                WHERE BillettID >= (SELECT max(B.BillettID)
                                        FROM Billett AS B)
                    """
        )
        # print("Kjørte SQL")
        hoyesteBillettID = cursor.fetchone()
        # print("Fikk hentet ut: ", hoyesteBillettID)
    except Exception as e:
        # print("Gikk ikke an å hente ut fra tabell")
        print(e)
    if hoyesteBillettID == None:
        return startID
    hoyesteBillettID = int(hoyesteBillettID[0])  # Må konvertere fra tuple til int
    return hoyesteBillettID + 1


# def insertPurchasedSeat(
#     salID, omraade, kumulativtStolNr, radNr, pris, Stykkenavn, TypeNavn, billettID
# ):
#     cursor.execute(
#         """INSERT INTO Stol VALUES(?,?,?,?);""",
#         (salID, omraade, kumulativtStolNr, radNr),
#     )
#     cursor.execute(
#         "INSERT INTO Billett VALUES (?,?,?,?,?,?);",
#         (billettID, pris, kumulativtStolNr, radNr, omraade, salID),
#     )
#     cursor.execute(
#         "INSERT INTO BillettForForestilling VALUES (?,?,?,?);",
#         (billettID, Stykkenavn, dato, tid),
#     )
#     cursor.execute("INSERT INTO AvType VALUES (?,?);", (billettID, TypeNavn))
#     #       Billettype er "Ordinær"
#     cursor.execute(
#         """INSERT INTO KjoptBillett VALUES (?, ?, ?, ?)""",
#         (billettID, standardKundeID, dato, tid),
#     )

#     print("Satt inn:", kumulativtStolNr, "for kunde:", standardKundeID)


def insertEmptySeat(salID, omraade, stolNr, radNr):
    cursor.execute(
        """INSERT INTO Stol VALUES(?, ?, ?, ?)""", (salID, omraade, stolNr, radNr)
    )
    print("Satt inn tomt sete: ", (stolNr, radNr))


def insertPurchasedSeat(salID, omraade, stolNr, radNr, pris, Stykkenavn, TypeNavn):
    cursor.execute(
        """INSERT INTO Stol VALUES(?,?,?,?);""",
        (salID, omraade, stolNr, radNr),
    )

    nextBillettID = getNesteBillettID(1)
    print("\t\tBillettID: ", nextBillettID)

    cursor.execute(
        "INSERT INTO Billett VALUES (?,?,?,?,?,?);",
        (nextBillettID, pris, stolNr, radNr, omraade, salID),
    )
    cursor.execute(
        "INSERT INTO BillettForForestilling VALUES (?,?,?,?);",
        (nextBillettID, Stykkenavn, dato, tid),
    )
    cursor.execute("INSERT INTO AvType VALUES (?,?);", (nextBillettID, TypeNavn))
    #       Billettype er "Ordinær"
    cursor.execute(
        """INSERT INTO KjoptBillett VALUES (?, ?, ?, ?)""",
        (nextBillettID, standardKundeID, dato, tid),
    )

    print("Satt inn:", stolNr, "for kunde:", standardKundeID)


def insertAllSeats(omraade, rader):
    Stykkenavn = "Kongsemnene"
    TypeNavn = "Ordinær"
    for radNr in range(len(rader)):
        rad = rader[radNr]
        for stolNr in range(len(rad)):
            print("----NÅ ER: ", omraade, (stolNr, radNr), "----")

            # ! Hvis Stol er KJØPT
            if rad[stolNr] == "1":
                # Sette inn Billett
                insertPurchasedSeat(
                    salID, omraade, stolNr + 1, radNr + 1, 120, Stykkenavn, TypeNavn
                )
                continue

            # ! Ellers er Stol er LEDIG
            insertEmptySeat(salID, omraade, stolNr + 1, radNr + 1)

            # ! TESTE FØRST
            # cursor.execute(
            #     """INSERT INTO Stol VALUES(?,?,?,?)""",
            #     (salID, omraade, stolNr + 1, radNr + 1),
            # )
            # INSERT INTO Stol VALUES(SalID,omrade,stolNr,radNr);
            # print(char)


def main():
    # setup()
    print("SETUP OK")
    radForOmraade = readFromFile()
    for omraade in radForOmraade.keys():
        insertAllSeats(omraade, radForOmraade[omraade][::-1])  # Må reversere radene


if __name__ == "__main__":
    main()

con.commit()
con.close()
