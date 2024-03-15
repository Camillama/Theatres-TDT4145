import sqlite3

con = sqlite3.connect("createAndInsert/dummy.db")
cursor = con.cursor()


# 4. Her skal du implementere et Pythonprogram (med bruk av SQL) som tar inn
# en dato og skriver ut hvilke forestillinger som finnes på denne datoen og lister
# opp hvor mange billetter (dvs. stoler) som er solgt. Ta også med forestillinger
# hvor det ikke er solgt noen billetter.


#! FERDIG MED oppgave 4
def getForestillingerOgSolgteForDato(dato):
    cursor.execute(
        """
    SELECT F.StykkeNavn, F.Dato, F.Tid, count(DISTINCT B.BillettID) AS AntallSolgteBilletter
    FROM Forestilling AS F LEFT OUTER JOIN BillettForForestilling AS BF USING (StykkeNavn, Dato, Tid)
        LEFT OUTER JOIN Billett AS B USING (BillettID)
    WHERE F.Dato = ?
    GROUP BY F.StykkeNavn, F.Dato, F.Tid
    """, (dato,))
    
    forestillingOgBilletter = cursor.fetchall()
    print(f"Forestillinger for {dato}:")
    for elem in forestillingOgBilletter:
        print(
        f"Forestilling for stykket {elem[0]} på dato {elem[1]} klokken {elem[2]} har solgt: {elem[3]} antall billetter"
        )


#! FERDIG MED oppgave 5
# 5. Vi ønsker å lage et query i SQL som finner hvilke (navn på) skuespillere som
# opptrer i de forskjellige teaterstykkene. Skriv ut navn på teaterstykke, navn på
# skuespiller og rolle.


def getSkuespillerNavnForStykker():
    # Person spiller rolle. ROlle i akt. akt i Stykke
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
    for tuppel in skuespillerRolleOgStykkeListe:
        print(
            f"For teaterstykket {tuppel[2]} spiller skuespilleren {tuppel[0]} rollen som {tuppel[1]}"
        )


# 6. Vi ønsker å lage et query i SQL som finner hvilke forestillinger som har solgt
# best. Skriv ut navn på forestilling og dato og antall solgte plasser sortert på
# antall plasser i synkende rekkefølge.


#! FERDIG oppgave 6
def getForestillingerSortertPåAntallSolgte():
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

    print("Alle forestillinger sortert på antall solgte billetter")
    for elem in alleForestillingerOGSolgte:
        print(f"Forestillingen: {elem[0]}, {elem[1]}, {elem[2]} med {elem[3]}")


# 7. Du skal lage et Pythonprogram (og SQL) som tar et skuespillernavn og finner
# hvilke skuespilllere de har spilt med i samme akt. Skriv ut navn på begge og
# hvilket skuespill det skjedde.

def getSkuespillereISammeAkt(skuespillerNavn):
    cursor.execute("""
    /*Alle som har en rolle 
    WHERE rolle er i aktene til PERSON*/

    SELECT P.Navn, A.StykkeNavn, A.Nummer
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
    """, (skuespillerNavn,))

    medskuespillereOgAkt = cursor.fetchall()
    
    print(f"{skuespillerNavn} har spilt med de følgende skuespillerene:")
    for skuespiller in medskuespillereOgAkt:
        if (skuespiller[0] == skuespillerNavn):
            continue
        print(f"{skuespiller[0]} i teaterstykket {skuespiller[1]}, akt {skuespiller[2]}") 
    



def printPretty(funksjon, oppgaveNr):
    print("\n\n\n")
    print(f"______ OPPGAVE {oppgaveNr} ______")
    funksjon()


def main():
    printPretty(lambda: getForestillingerOgSolgteForDato("2024-02-03"), 4)
    printPretty(getSkuespillerNavnForStykker, 5)
    printPretty(getForestillingerSortertPåAntallSolgte, 6)
    printPretty(lambda: getSkuespillereISammeAkt("Arturo Scotti"), 7)


if __name__ == "__main__":
    main()
