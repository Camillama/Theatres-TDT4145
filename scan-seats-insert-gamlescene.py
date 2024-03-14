import sys
import sqlite3

con = sqlite3.connect("teaterDB.db")
cursor = con.cursor()


#! Lage standardKunde hvis den ikke finnes
try:
    print("Prøver å lage kunde")
    cursor.execute("""INSERT INTO Kunde VALUES (0,"Forhåndskjøpt",NULL,NULL)""")
    print("Lagde standardKunde")

except sqlite3.IntegrityError:
    print("standardKunde finnes allerede")


file = sys.argv[1]
saler = {"gamle-scene.txt": 2, "hovedscenen.txt": 1}
salID = saler[file]


def main():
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
            print("----------------")
            for omraade in radForOmraade.keys():
                rader = radForOmraade[omraade][::-1]  # Reversert radene
                for radNr in range(len(rader)):
                    rad = rader[radNr]
                    for stolNr in range(len(rad)):

                        # ! Hvis Stol er KJØPT
                        if rad[stolNr] == "1":
                            # Sette inn Billett
                            continue

                        # ! Ellers er Stol er LEDIG
                        print(
                            f"INSERT INTO Stol VALUES({salID}, {omraade}, {stolNr+1}, {radNr+1})"
                        )
                        # ! TESTE FØRST
                        # cursor.execute(
                        #     """INSERT INTO Stol VALUES(?,?,?,?)""",
                        #     (salID, omraade, stolNr + 1, radNr + 1),
                        # )
                        # INSERT INTO Stol VALUES(SalID,omrade,stolNr,radNr);

                        pass
                        # print(char)

        except:
            print("Gikk ikke")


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
