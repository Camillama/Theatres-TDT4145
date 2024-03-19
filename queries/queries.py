import sqlite3

con = sqlite3.connect("teaterDB.db")
cursor = con.cursor()

# Oppgave 4
def getForestillingerOgSolgteForDato(dato):
    # Henter ut alle forestillinger og antall solgte billetter for en gitt dato
    try:
        cursor.execute(
            """
        SELECT F.StykkeNavn, F.Dato, F.Tid, count(DISTINCT B.BillettID) AS AntallSolgteBilletter
        FROM Forestilling AS F LEFT OUTER JOIN BillettForForestilling AS BF USING (StykkeNavn, Dato, Tid)
            LEFT OUTER JOIN Billett AS B USING (BillettID)
        WHERE F.Dato = ?
        GROUP BY F.StykkeNavn, F.Dato, F.Tid
        """, (dato,))
        
        forestillingOgBilletter = cursor.fetchall()
    except Exception as e:
        print("Noe gikk galt med oppgave 4")
        print(e)
        return

    if (len(forestillingOgBilletter) == 0):
        print(f"Ingen forestillinger for {dato}")
        return

    print(f"Forestillinger for {dato}:")
    for elem in forestillingOgBilletter:
        print(
        f"Forestilling for stykket {elem[0]} på dato {elem[1]} klokken {elem[2]} har solgt: {elem[3]} antall billetter"
        )


# Oppgave 5
def getSkuespillerNavnForStykker():
    # Finner alle skuespillere og hvilke roller de har i teaterstykkene
    try:
        cursor.execute(
            """
        SELECT DISTINCT P.Navn, R.Navn, A.StykkeNavn
        FROM Person AS P INNER JOIN SpillerRolle AS SR ON (P.PersonID=SR.SkuespillerID)
            INNER JOIN Rolle AS R ON (SR.RolleNavn = R.Navn)
            INNER JOIN HarRolle AS HR ON (R.Navn = HR.RolleNavn)
            INNER JOIN Akt AS A ON (HR.StykkeNavn = A.StykkeNavn AND HR.Nummer = A.Nummer)
        """
        )
        skuespillerRolleOgStykkeListe = cursor.fetchall()
    except Exception as e:
        print("Noe gikk galt med oppgave 5")
        print(e)
        return
    
    print(f"Alle skuespillere og rollene de spiller:")

    kongsemnene = []
    storstAvAltErKjerligheten = []
    for tuppel in skuespillerRolleOgStykkeListe:
        if (tuppel[2] == "Kongsemnene"):
            kongsemnene.append(tuppel)
        elif (tuppel[2] == "Størst av alt er kjærligheten"):
            storstAvAltErKjerligheten.append(tuppel)
    
    print(f"Skuespillerne og rollene deres i teaterstykket Kongsemnene:")
    for elem in kongsemnene:
        print(f"\t{elem[0]} spiller rollen som {elem[1]}")
    
    print(f"Skuespillerne og rollene deres i teaterstykket Størst av alt er kjærligheten:")
    for elem in storstAvAltErKjerligheten:
        print(f"\t{elem[0]} spiller rollen som {elem[1]}")

# Oppgave 6
def getForestillingerSortertPåAntallSolgte():
    # Henter ut alle forestillinger sortert på antall solgte billetter
    try: 
        cursor.execute(
            """
            SELECT F.StykkeNavn, F.Dato, F.Tid, count(B.BillettID) AS AntallSolgteBilletter
            FROM Forestilling AS F LEFT OUTER JOIN BillettForForestilling AS BF ON (F.StykkeNavn=BF.StykkeNavn AND F.Dato = BF.Dato)
                LEFT OUTER JOIN Billett AS B ON (BF.BillettID = B.BillettID)
            GROUP BY F.StykkeNavn, F.Dato, F.Tid
            ORDER BY AntallSolgteBilletter DESC
        """
        )
        alleForestillingerOGSolgte = cursor.fetchall()
    except Exception as e:
        print("Noe gikk galt med oppgave 6")
        print(e)
        return

    print("Alle forestillinger sortert på antall solgte billetter:")
    for elem in alleForestillingerOGSolgte:
        print(f"\tForestillingen: {elem[0]}, {elem[1]}, {elem[2]} med {elem[3]} solgte billetter")


# Oppgave 7
def getSkuespillereISammeAkt(skuespillerNavn):
    # Henter ut navn og akt (stykkenavn og nummer) for alle skuespillere som som har spilt i samme akt som skuespillerNavn
    try:
        cursor.execute("""
        SELECT DISTINCT P.Navn, A.StykkeNavn, A.Nummer
        FROM Person AS P 
            INNER JOIN SpillerRolle AS SR ON P.PersonID = SR.SkuespillerID
            INNER JOIN HarRolle AS HR ON SR.RolleNavn=HR.RolleNavn
            INNER JOIN Akt AS A ON (HR.StykkeNavn=A.StykkeNavn AND HR.Nummer=A.Nummer)
        WHERE (A.StykkeNavn, A.Nummer) IN (SELECT A2.StykkeNavn, A2.Nummer
                    FROM Person AS P2 
                        INNER JOIN SpillerRolle AS SR2 ON P2.PersonID=SR2.SkuespillerID
                        INNER JOIN HarRolle AS HR2 ON SR2.RolleNavn=HR2.RolleNavn
                        INNER JOIN Akt AS A2 ON (HR2.StykkeNavn=A2.StykkeNavn AND HR2.Nummer=A2.Nummer)
                    WHERE P2.Navn = ?)
        ORDER BY P.Navn ASC, A.StykkeNavn ASC, A.Nummer ASC 
        """, (skuespillerNavn,))

        medskuespillereOgAkt = cursor.fetchall()
    
    except Exception as e:
        print("Noe gikk galt med oppgave 7")
        print(e)
        return
    
    if (len(medskuespillereOgAkt) == 0):
        print(f"{skuespillerNavn} har dessverre ikke spilt med noen andre skuespillere")
        return
    
    print(f"{skuespillerNavn} har spilt med de følgende skuespillerene:")
    for skuespiller in medskuespillereOgAkt:
        if (skuespiller[0] == skuespillerNavn):
            continue
        print(f"\t{skuespiller[0]} i teaterstykket {skuespiller[1]}, akt {skuespiller[2]}") 
    

def printPretty(funksjon, oppgaveNr):
    print("")
    print(f"______ OPPGAVE {oppgaveNr} ______")
    funksjon()


def main():
    inntastetDato = input("Skriv inn en dato på formatet YYYY-MM-DD: ")
    printPretty(lambda: getForestillingerOgSolgteForDato(inntastetDato), 4)
    
    printPretty(getSkuespillerNavnForStykker, 5)
    
    printPretty(getForestillingerSortertPåAntallSolgte, 6)

    inntastetSkuespillerNavn = input("Skriv inn et skuespillernavn: ")
    printPretty(lambda: getSkuespillereISammeAkt(inntastetSkuespillerNavn), 7)


if __name__ == "__main__":
    main()
