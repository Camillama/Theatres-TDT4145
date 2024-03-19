from datetime import date
import sqlite3
import time

con = sqlite3.connect("teaterDB.db")

cursor = con.cursor()

dagensDato = date.today().strftime("%Y-%m-%d")
naaTid = time.strftime("%H:%M", time.localtime())


priserKongsemnene = {
    "Ordinær": 450,
    "Honnør": 380,
    "Student": 280,
    "Gruppe 10": 420,
    "Gruppe honnør 10": 360,
    "Teaterkort ung medlem": 150
}

priserStorstAvAltErKjaerligheten = {
    "Ordinær": 350,
    "Honnør": 300,
    "Student": 220,
    "Barn": 220,
    "Gruppe 10": 320,
    "Gruppe honnør 10": 270,
    "Teaterkort ung medlem": 130
}

# Funksjon som henter ut neste ledige billettID vha. sql
def getNesteBillettID(startID):
    try:
        cursor.execute(
            """SELECT BillettID
                FROM Billett
                WHERE BillettID >= (SELECT max(B.BillettID)
                                        FROM Billett AS B)
                    """
        )
        hoyesteBillettID = cursor.fetchone()
    except Exception as e:
        print(e)
    if hoyesteBillettID == None:
        return startID
    hoyesteBillettID = int(hoyesteBillettID[0])
    return hoyesteBillettID + 1


def kjopBillett(kundeID, stykkeNavn, dato, tid, billettype, antall):
    #Sjekker at teaterstykket har billettypen som forsøkes kjøpt og at kunden kan kjøpe billettypen
    if (not (harType(stykkeNavn, dato, tid, billettype) and kanKjope(kundeID, billettype))):
        print("Ugyldig billettype")
        return
    
    #Setter pris-variabelen basert på hvilket stykke som kjøpes billett til og hvilken billettype det er
    if (stykkeNavn == "Kongsemnene"):
        pris = priserKongsemnene.get(billettype)

    if (stykkeNavn == "Størst av alt er kjærligheten"):
        pris = priserStorstAvAltErKjaerligheten.get(billettype)

    # Spørring som finner alle rader som har minst antall (9 i usecaset) ledige seter for forestillingen
    try:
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
        # Henter salID, område og radNr for en av radene gitt av spørringen over
        rad = cursor.fetchone()
        salID = int(rad[0])
        omraade = rad[1]
        radNr = int(rad[2])
    except Exception as e:
        print(e)
    
    
    # Spørring som henter ut alle ledige seter på den gitte raden
    try:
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
        seter = cursor.fetchmany(antall) # Henter ut et gitt antall (9 i usecaset) seter fra spørringen over
    except Exception as e:
        print(e)
    
    # For alle setene settes data inn i databasen for å registrere at det er kjøpt en billett for dette setet for den gitte forestillingen
    for seteNr in seter:
        try:
            seteNr = int(seteNr[0])
            id = getNesteBillettID(1)
            cursor.execute("INSERT INTO Billett VALUES (?, ?, ?, ?, ?, ?);", (id, pris, seteNr, radNr, omraade, salID)) # Setter inn i billett-tabellen for å registrere at stolen nå er opptatt for forestillingen
            cursor.execute("INSERT INTO BillettForForestilling VALUES (?, ?, ?, ?);", (id, stykkeNavn, dato, tid)) # Registrerer at billetten tilhører den gitte forestillingen
            cursor.execute("INSERT INTO AvType VALUES (?, ?);", (id, billettype)) # Registrerer billettypen til billetten
            cursor.execute("INSERT INTO KjoptBillett VALUES (?, ?, ?, ?);", (id, kundeID, dagensDato, naaTid)) # Registrerer at kunden som ble sendt inn i funksjonen har kjøpt billetten
        except Exception as e:
            print(e)
    
    # Printer ut resultatet
    print(f"Det ble kjøpt {antall} billetter til den oppsatte forestillingen av {stykkeNavn} {dato} kl. {tid}")
    print(f"Total pris ble: {pris*antall}kr")
    

# Sjekker om teaterstykket til forestillingen har den gitte billettypen 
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
    return billettype in typer

# Sjekker om kunden kan kjøpe den gitte billettypen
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
    return billettype in typer


def main():
    kjopBillett(0, "Størst av alt er kjærligheten", "2024-02-03", "18:30", "Ordinær", 9)

if __name__ == "__main__":
    main()


con.commit()
con.close()

