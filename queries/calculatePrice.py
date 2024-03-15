from datetime import date
import sqlite3
import time
# import sys
# sys.path.append('/Users/camillahop/Desktop/Databaser/tdt4145-prosjekt')
# from createAndInsert.scanSeatsInsertHovedscenen import getNesteBillettID as getNesteBillettIDHovedscenen
# from createAndInsert.scanSeatsInsertGamlescene import getNesteBillettID as getNesteBillettIDGamleScene



con = sqlite3.connect("createAndInsert/dummy.db")

cursor = con.cursor()

dagensDato = date.today().strftime("%Y-%m-%d")
naaTid = time.strftime("%H:%M", time.localtime())

priser1 = {
    "Ordinær": 450,
    "Honnør": 380,
    "Student": 280,
    "Gruppe 10": 420,
    "Gruppe honnør 10": 360,
    "Teaterkort ung medlem": 150
}

priser2 = {
    "Ordinær": 350,
    "Honnør": 300,
    "Student": 220,
    "Barn": 220,
    "Gruppe 10": 320,
    "Gruppe honnør 10": 270,
    "Teaterkort ung medlem": 130
}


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


def getNesteKundeID(startID):
    try:
        print("Prøver å hente ut KundeID")
        cursor.execute(
            """SELECT KundeID
                FROM Kunde
                WHERE KundeID >= (SELECT max(K.KundeID)
                                        FROM Kunde AS K)
                    """
        )
        # print("Kjørte SQL")
        hoyesteKundeID = cursor.fetchone()
        # print("Fikk hentet ut: ", hoyesteBillettID)
    except Exception as e:
        # print("Gikk ikke an å hente ut fra tabell")
        print(e)
    if hoyesteKundeID == None:
        return startID
    hoyesteKundeID = int(hoyesteKundeID[0])  # Må konvertere fra tuple til int
    return hoyesteKundeID + 1

# kundeID = getNesteKundeID(1)
kundeID = 1
navn = "John Doe"
mobilNr = "113"
adresse = "Andeby 2"
cursor.execute("INSERT INTO Kunde VALUES (?, ?, ?, ?)", (kundeID, navn, mobilNr, adresse))
try:
    cursor.execute('''INSERT INTO KanKjope VALUES (?, "Ordinær");''', (kundeID,))
except Exception as e:
    print("Error:", e)


def kjopBillett(kundeID, stykkeNavn, dato, tid, billettype, antall):
    if (not (harType(stykkeNavn, dato, tid, billettype) and kanKjope(kundeID, billettype))):
        print("Her gikk det galt")
        return
    
    if (stykkeNavn == "Kongsemnene"):
        pris = priser1.get(billettype)

    if (stykkeNavn == "Størst av alt er kjærligheten"):
        pris = priser2.get(billettype)

    #Spørring som finner alle rader i forestillingen hvor det er minst antall ledige stoler
    # cursor.execute(
    #     '''
    #     SELECT S.SalID, S.OmraadeNavn, S.RadNr, S.SeteNr
    #     FROM 
    #     Stol AS S LEFT OUTER JOIN Billett AS B ON (S.SalID = B.SalID AND S.OmraadeNavn = B.OmraadeNavn AND S.SeteNr = B.SeteNr AND S.RadNr = B.RadNr)
    #     INNER JOIN Sal USING (SalID)
    #     INNER JOIN Forestilling ON (Forestilling.StykkeNavn = Sal.StykkeNavn)
    #     WHERE Forestilling.StykkeNavn = ? AND Forestilling.Dato = ? AND Forestilling.Tid = ?
    #     GROUP BY S.OmraadeNavn, S.RadNr
    #     HAVING COUNT(*) - COUNT(B.BillettID) >= ?
    #     ''', (stykkeNavn, dato, tid, antall)
    # )
    cursor.execute(
        '''
        SELECT S.SalID, S.OmraadeNavn, S.RadNr
        FROM Stol AS S 
        LEFT OUTER JOIN Billett AS B ON (S.SalID = B.SalID AND S.OmraadeNavn = B.OmraadeNavn AND S.SeteNr = B.SeteNr AND S.RadNr = B.RadNr)
        INNER JOIN Sal USING (SalID)
        INNER JOIN Forestilling USING (StykkeNavn)
        WHERE Forestilling.StykkeNavn = ?
        AND Forestilling.Dato = ?
        AND Forestilling.Tid = ?
        AND B.BillettID IS NULL
        GROUP BY S.SalID, S.OmraadeNavn, S.RadNr
        HAVING count(*) >= ?
        ''', (stykkeNavn, dato, tid, antall)
    )
    rad = cursor.fetchone()
    salID = int(rad[0])
    omraade = rad[1]
    radNr = int(rad[2])
    print(salID)
    print(omraade)
    print(radNr)

    cursor.execute(
        '''
        SELECT S.SeteNr
        FROM Stol AS S 
        LEFT OUTER JOIN Billett AS B ON (S.SalID = B.SalID AND S.OmraadeNavn = B.OmraadeNavn AND S.SeteNr = B.SeteNr AND S.RadNr = B.RadNr)
        INNER JOIN Sal USING (SalID)
        INNER JOIN Forestilling USING (StykkeNavn)
        WHERE Forestilling.StykkeNavn = ?
        AND Forestilling.Dato = ?
        AND Forestilling.Tid = ?
        AND B.BillettID IS NULL
        AND S.OmraadeNavn = ?
        AND S.RadNr = ?
        ''', (stykkeNavn, dato, tid, omraade, radNr)
    )
    seter = cursor.fetchmany(antall)

    for seteNr in seter:
        seteNr = int(seteNr[0])
        print(seteNr)
        id = getNesteBillettID(1)
        cursor.execute("INSERT INTO Billett VALUES (?, ?, ?, ?, ?, ?);", (id, pris, seteNr, radNr, omraade, salID))
        cursor.execute("INSERT INTO BillettForForestilling VALUES (?, ?, ?, ?);", (id, stykkeNavn, dato, tid))
        cursor.execute("INSERT INTO AvType VALUES (?, ?);", (id, billettype))
        cursor.execute("INSERT INTO KjoptBillett VALUES (?, ?, ?, ?);", (id, kundeID, dagensDato, naaTid))
    
    return pris*antall
    

    
def harType(stykkeNavn, dato, tid, billettype):
    cursor.execute(
        '''
        SELECT HarType.TypeNavn
        FROM HarType INNER JOIN Forestilling USING(StykkeNavn)
        WHERE Forestilling.StykkeNavn = ? AND Forestilling.Dato = ? AND Forestilling.Tid = ?
        ''', (stykkeNavn, dato, tid)
    )
    typer = cursor.fetchall()
    typer = [type[0] for type in typer]
    print("Billettypene til forestillingen: ")
    print(typer)
    return billettype in typer


def kanKjope(kundeID, billettype):
    cursor.execute(
        '''
        SELECT TypeNavn
        FROM Kunde INNER JOIN KanKjope USING(KundeID)
        WHERE Kunde.KundeID = ?
        ''', (kundeID,)
    )

    typer = cursor.fetchall()
    typer = [type[0] for type in typer]
    print("Billettypene kunden kan kjøpe: ")
    print(typer)
    return billettype in typer


def main():
    print("Totalpris: "+kjopBillett(kundeID, "Størst av alt er kjærligheten", "2024-02-03", "18:30", "Ordinær", 9))

if __name__ == "__main__":
    main()


con.commit()
con.close()

