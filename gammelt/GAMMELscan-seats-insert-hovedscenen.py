import sys
import sqlite3
from datetime import date
import time

dato = date.today().strftime("%Y-%m-%d")
tid = time.strftime("%H:%M", time.localtime())
print(dato)
print(tid)

con = sqlite3.connect("egenDummy.db")
cursor = con.cursor()


def clearAllTables():
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    # For each table, execute a DELETE statement to remove all rows
    for table in tables:
        table_name = table[0]
        cursor.execute(f"DELETE FROM {table_name};")


def setup():
    # SLETTE OMRAADE I DB BROWSER
    # PRØVE Å KJØRE PÅ NYTT
    #! Lage standardKunde hvis den ikke finnes
    try:
        print("---------prøver å lage tabeller---------")
        with open("Oppretting-og-innsetting/createDB.sql", "r") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
        print("--------ferdig laget----------")

        print("---------prøver å sette inn i tabeller---------")
        with open("Oppretting-og-innsetting/insert-db.sql", "r") as f:
            innhold = f.read()
            innhold = innhold.split(";")
        for linje in innhold:
            cursor.execute(linje)
        print("--------ferdig med innsetting----------")

        print("Prøver å lage kunde")
        # cursor.execute("""INSERT INTO Kunde VALUES (0,"Forhåndskjøpt",NULL,NULL)""")
        print("Lagde standardKunde")

    except sqlite3.IntegrityError:
        print("standardKunde og setup finnes allerede")


standardKundeID = 0


# ! Lese fra riktig fil ved input-kjøring
file = sys.argv[1]
saler = {"gamle-scene.txt": 2, "hovedscenen.txt": 1}
salID = saler[file]


# Begynner ikke på nytt for hver rad.
# Parkett har 1-28, 29-56 osv. helt opp til 504

startBillettID = 1
lopendeBilletID = 1


def getNesteBillettID():
    try:
        # print("Prøver å hente ut billettID")
        cursor.execute(
            """SELECT BillettID
                FROM Billett
                WHERE BillettID >= (SELECT max(B.BillettID)
                                        FROM Billett AS B)
                    """
        )
        # print("Kjørte SQL")
        hoyesteBillettID = cursor.fetchone()
        return hoyesteBillettID + 1
        # print("Fikk hentet ut: ", hoyesteBillettID)
    except Exception as e:
        # print("Gikk ikke an å hente ut fra tabell")
        print(e)
        return startBillettID


def gjorForHvertOmraade(omraade, rader, kumulativtStolNr):
    # print(omraade)
    # print(len(rader))
    for radNr in range(len(rader)):
        # print(rader[radNr])
        rad = rader[radNr]
        print(rad)
        for stolNr in range(len(rad)):
            print("INNE STOLNR")

            # ! Hvis Stol er KJØPT
            if rad[stolNr] == "1":
                # Koble til Kunde
                print("her for:", kumulativtStolNr + 1)
                Stykkenavn = "Kongsemnene"
                TypeNavn = "Ordinær"
                pris = 120
                cursor.execute(
                    """INSERT INTO Stol VALUES(?,?,?,?);""",
                    (salID, omraade, kumulativtStolNr + 1, radNr + 1),
                )
                billettID = getNesteBillettID()
                cursor.execute(
                    "INSERT INTO Billett VALUES (?,?,?,?,?,?);",
                    (billettID, pris, kumulativtStolNr + 1, radNr + 1, omraade, salID),
                )
                cursor.execute(
                    "INSERT INTO BillettForForestilling VALUES (?,?,?,?);",
                    (billettID, Stykkenavn, dato, tid),
                )
                cursor.execute(
                    "INSERT INTO AvType VALUES (?,?);", (billettID, TypeNavn)
                )
                #       Billettype er "Ordinær"
                cursor.execute(
                    """INSERT INTO KjoptBillett VALUES (?, ?, ?, ?)""",
                    (billettID, standardKundeID, dato, tid),
                )

                print("Satt inn:", kumulativtStolNr + 1, "for kunde:", standardKundeID)
                # Sette inn Billett
                kumulativtStolNr += 1
                continue

            elif rad[stolNr] == "x":
                # Sette inn Billett
                kumulativtStolNr += 1
                continue

            # ! Ellers er Stol er LEDIG
            cursor.execute(
                """INSERT INTO Stol VALUES(?,?,?,?);""",
                (salID, omraade, kumulativtStolNr + 1, radNr + 1),
            )
            print("Satt inn:", kumulativtStolNr + 1)
            kumulativtStolNr += 1

            # ! TESTE FØRST
            # cursor.execute(
            #     """INSERT INTO Stol VALUES(?,?,?,?)""",
            #     (salID, omraade, stolNr + 1, radNr + 1),
            # )
            # INSERT INTO Stol VALUES(SalID,omrade,stolNr,radNr
            # print(char)
    return kumulativtStolNr


def main():
    clearAllTables()
    setup()


def main2():
    setup()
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
                # 00000xxxx0000 gir nå:
                #       false->True AND false => false
                # print(linjer[i])
                # print(not linjer[i].isdigit())
                # print(linjer[i].find("x") == -1)
                if not linjer[i].isdigit() and linjer[i].find("x") == -1:
                    indekser.append(i)
                    #       lagre indeks for de som har bokstaver
            print(indekser)
            print("---------")

            radForOmraade = {}
            for i in range(len(indekser)):
                if i + 1 == len(indekser):
                    # Sette omraade : rader
                    radForOmraade[linjer[indekser[i]]] = linjer[indekser[i] + 1 :]
                    # print(linjer[indekser[i] + 1 :])
                else:
                    radForOmraade[linjer[indekser[i]]] = linjer[
                        indekser[i] + 1 : indekser[i + 1]
                    ]
                    # print(linjer[indekser[i] + 1 : indekser[i + 1]])

            # TODO Har nå lister med radene for alle områdene
            # print(radForOmraade)
            # TODO For hvert område(key) må vi nå inserte Stol ved å se på om 0 eller 1
            # TODO Antar at 1 betyr kjøpt og 0 betyr ledig
            # TODO Gå over radene i reversert rekkefølge (Rad 1 er siste element i listen)
            # for key, value in radForOmraade.items():
            #     print(key, " : ", len(value))
            print("----------------")
            kumulativtStolNr = 0

            tall = gjorForHvertOmraade("Parkett", radForOmraade["Parkett"][::-1], 0)
            nyttTall = gjorForHvertOmraade(
                "Galleri", radForOmraade["Galleri"][::-1], tall
            )

        except Exception as e:
            print("Gikk ikke", e)


if __name__ == "__main__":
    main()

#! Teste at connection er satt opp
# cursor.execute("SELECT 1")
# row = cursor.fetchall()
# print(row)


# cursor.execute('''INSERT INTO Omraade VALUES(2, "Galleri");''')
# cursor.execute('''INSERT INTO Omraade VALUES(2, "Balkong");''')
# cursor.execute('''INSERT INTO Omraade VALUES(2, "Parkett");''')


# # SalID, OmradeNavn, StolNr, RadNr
# def skrivForOmrade(omrade, raderMedSeter):
#     for i in range(len(raderMedSeter)):
#         # print(i)
#         for j in range(raderMedSeter[i]):
#         #     insertStol = '''INSERT INTO Omraade VALUES(" +SalID +","+omrade+","+str(j+1)+","+str(i+1)+");'''
#             cursor.execute('''INSERT INTO Stol VALUES(?,?,?,?);''', (SalID, omrade, j+1, i+1) )


# SalID = "2"
# omrader = {"Galleri" : [33, 18, 17],
#             "Parkett" : [18,16,17,18,18,17,18,17,17,14],
#             "Balkong" : [28, 27, 22, 17]}

# print("INSERT INTO Stol VALUES")
# skrivForOmrade("Galleri", omrader["Galleri"])
# skrivForOmrade("Parkett", omrader["Parkett"])
# skrivForOmrade("Balkong", omrader["Balkong"])
con.commit()
con.close()


# file = "insert-db.sql"
# # SalID, OmradeNavn, StolNr, RadNr

# def skrivForOmrade(omrade, raderMedSeter):
#     # f.write("INSERT INTO Stol VALUES")

#     for i in range(len(raderMedSeter)):
#         print(i)
#         for j in range(raderMedSeter[i]):
#             stol = SalID +","+omrade+","+str(j+1)+","+str(i+1)
#             f.write("("+stol+"),"+"\n")

# try:
#     with open(file, "w") as f:
#         print("OK")
#         # f.write("JPAODJPAOSJ")
#         SalID = "2"
#         omrader = {"Galleri" : [33, 18, 17],
#                    "Parkett" : [18,16,17,18,18,17,18,17,17,14],
#                    "Balkong" : [28, 27, 22, 17]}

#         f.write("INSERT INTO Stol VALUES")
#         skrivForOmrade("Galleri", omrader["Galleri"])
#         skrivForOmrade("Parkett", omrader["Parkett"])
#         skrivForOmrade("Balkong", omrader["Balkong"])


#         # raderMedSeter =
#         # print(len(raderMedSeter))
#         # for i in range(len(raderMedSeter)):
#         #     print(i)
#         #     for j in range(raderMedSeter[i]):
#         #         stol = SalID +","+OmradeNavn+","+str(j+1)+","+str(i+1)
#         #         f.write("("+stol+"),"+"\n")
