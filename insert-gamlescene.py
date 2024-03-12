import sqlite3
con = sqlite3.connect("tdt4145-prosjekt/teaterDB.db")
cursor = con.cursor()

cursor.execute("SELECT * From Sal")
row = cursor.fetchone()
print(row)

cursor.execute('''INSERT INTO Omraade VALUES(2, "Galleri");''')
cursor.execute('''INSERT INTO Omraade VALUES(2, "Balkong");''')
cursor.execute('''INSERT INTO Omraade VALUES(2, "Parkett");''')


# SalID, OmradeNavn, StolNr, RadNr
def skrivForOmrade(omrade, raderMedSeter):
    for i in range(len(raderMedSeter)):
        # print(i)
        for j in range(raderMedSeter[i]):
        #     insertStol = '''INSERT INTO Omraade VALUES(" +SalID +","+omrade+","+str(j+1)+","+str(i+1)+");'''
            cursor.execute('''INSERT INTO Stol VALUES(?,?,?,?);''', (SalID, omrade, j+1, i+1) )

    
SalID = "2"
omrader = {"Galleri" : [33, 18, 17], 
            "Parkett" : [18,16,17,18,18,17,18,17,17,14],
            "Balkong" : [28, 27, 22, 17]}

print("INSERT INTO Stol VALUES")
skrivForOmrade("Galleri", omrader["Galleri"])
skrivForOmrade("Parkett", omrader["Parkett"])
skrivForOmrade("Balkong", omrader["Balkong"])
con.commit()
con.close()


# raderMedSeter = 
        # print(len(raderMedSeter))
        # for i in range(len(raderMedSeter)):
        #     print(i)
        #     for j in range(raderMedSeter[i]):
        #         stol = SalID +","+OmradeNavn+","+str(j+1)+","+str(i+1)
        #         f.write("("+stol+"),"+"\n")

        

# except IOError as e:
#     print("Feilen: ", str(e))


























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

        

# except IOError as e:
#     print("Feilen: ", str(e))