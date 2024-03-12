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