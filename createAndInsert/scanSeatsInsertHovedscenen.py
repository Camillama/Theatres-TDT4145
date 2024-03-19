import sys
import sqlite3
from datetime import date
import time

kjoptDato = date.today().strftime("%Y-%m-%d")
kjoptTid = time.strftime("%H:%M", time.localtime())

con = sqlite3.connect("teaterDB.db")
cursor = con.cursor()


standardKundeID = 0

# Lese filnavn fra terminal-input
file = sys.argv[1]
salID = 1


# Leser fra filen som oppgis i terminalen. Gir ut en dictionary hvor hvert område har en liste med alle radene sine. Gir også ut forestillingsdato
def lesFraFil():
    with open(file, "r") as f:
        try:
            innhold = f.readlines()
            forestillingsDato = innhold[0].split(" ")[1].replace("\n", "")  # Fjerner linjeskift-tegn for at bokstaver KUN betyr at det er et områdenavn eller mangler et sete (liten x)

            linjer = innhold[1:]  # Fjerner første første element som er Dato

            for i in range(len(linjer)):
                linjer[i] = linjer[i].replace("\n", "")

            indekser = []
            for i in range(len(linjer)):
                # Antar at ingen dato eller områdenavn i input-filer kan inneholde en x.
                # Altså har KUN rader hvor det mangler et sete en liten "x"
                if not linjer[i].isdigit() and linjer[i].find("x") == -1:
                    indekser.append(i)  # lagre indeks for områdenavn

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

        return radForOmraade, forestillingsDato


# Henter ut neste ledige billettID fra databasen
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
        print("Gikk ikke an å hente ut fra tabell", e)
    
    if hoyesteBillettID == None:
        return startID
    hoyesteBillettID = int(hoyesteBillettID[0])  # Må konvertere fra tuple til int
    return hoyesteBillettID + 1


# Setter inn et tomt sete
def settInnLedigSete(salID, omraade, kumulativtStolNr, radNr):
    cursor.execute(
        """INSERT INTO Stol VALUES(?,?,?,?);""",
        (salID, omraade, kumulativtStolNr, radNr),
    )


# Setter inn et kjøpt sete og knytter det til standardKunde
def settInnKjøptSete( 
    salID,
    omraade,
    kumulativtStolNr,
    radNr,
    pris,
    Stykkenavn,
    forestillingsDato,
    forestillingsTid,
    TypeNavn,
):
    cursor.execute(
        """INSERT INTO Stol VALUES(?,?,?,?);""",
        (salID, omraade, kumulativtStolNr, radNr),
    )
    nextBillettID = getNesteBillettID(1)
    cursor.execute(
        "INSERT INTO Billett VALUES (?,?,?,?,?,?);",
        (nextBillettID, pris, kumulativtStolNr, radNr, omraade, salID),
    )
    cursor.execute(
        "INSERT INTO BillettForForestilling VALUES (?,?,?,?);",
        (nextBillettID, Stykkenavn, forestillingsDato, forestillingsTid),
    )
    cursor.execute("INSERT INTO AvType VALUES (?,?);", (nextBillettID, TypeNavn))

    cursor.execute(
        """INSERT INTO KjoptBillett VALUES (?, ?, ?, ?)""",
        (nextBillettID, standardKundeID, kjoptDato, kjoptTid),
    )


# Her håndteres all innsetting av seter
def settInnAlleSeter(
    salID, omraade, rader, forestillingsDato, kumulativtStolNr
):
    Stykkenavn = "Kongsemnene"
    TypeNavn = "Ordinær"
    pris = 450
    forestillingsTid = "19:00"

    for radNr in range(len(rader)):
        rad = rader[radNr]
        for stolNr in range(len(rad)):

            # Hvis Stol er kjøpt
            if rad[stolNr] == "1":
                settInnKjøptSete(
                    salID,
                    omraade,
                    kumulativtStolNr + 1,
                    radNr + 1,
                    pris,
                    Stykkenavn,
                    forestillingsDato,
                    forestillingsTid,
                    TypeNavn,
                )
                kumulativtStolNr += 1
                continue

            elif rad[stolNr] == "x":
                kumulativtStolNr += 1
                continue

            # Ellers er Stol er ledig
            settInnLedigSete(salID, omraade, kumulativtStolNr + 1, radNr + 1)
            kumulativtStolNr += 1

    return kumulativtStolNr


def main():
    omradeMedRader, forestillingsDato = lesFraFil()
    tall = settInnAlleSeter(
        1, "Parkett", omradeMedRader["Parkett"][::-1], forestillingsDato, 0
    )
    nyttTall = settInnAlleSeter(
        1, "Galleri", omradeMedRader["Galleri"][::-1], forestillingsDato, tall
    )


if __name__ == "__main__":
    main()

con.commit()
con.close()
