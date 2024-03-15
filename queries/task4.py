import sqlite3

con = sqlite3.connect("createAndInsert/dummy.db")
cursor = con.cursor()


# 4. Her skal du implementere et Pythonprogram (med bruk av SQL) som tar inn
# en dato og skriver ut hvilke forestillinger som finnes på denne datoen og lister
# opp hvor mange billetter (dvs. stoler) som er solgt. Ta også med forestillinger
# hvor det ikke er solgt noen billetter.


def getForestillingerOgSolgteForDato(dato):
    cursor.execute(
        """
    SELECT F.StykkeNavn, F.Dato, F.Tid, count(DISTINCT B.BillettID)
    FROM Forestilling AS F LEFT OUTER JOIN BillettForForestilling AS BF USING (StykkeNavn, Dato, Tid)
        LEFT OUTER JOIN Billett AS B USING (BillettID)
    WHERE F.Dato = ?
    GROUP BY F.StykkeNavn, F.Dato, F.Tid
    """,
        (dato),
    )
    # Forestilling,Billett(er)/NULL
    forestillingOgBilletter = cursor.fetchall()
    print(f"Forestillinger for {dato}:")
    for elem in forestillingOgBilletter:
        print(
            f"Forestilling for stykket {elem[0]} på dato {elem[1]} klokken {elem[2]} har solgt: {elem[3]} antall billetter"
        )


# 5. Vi ønsker å lage et query i SQL som finner hvilke (navn på) skuespillere som
# opptrer i de forskjellige teaterstykkene. Skriv ut navn på teaterstykke, navn på
# skuespiller og rolle.


def getSkuespillerNavnForStykker():
    # Person spiller rolle. ROlle i akt. akt i Stykke
    cursor.execute(
        """
    SELECT P.Navn, R.Navn, A.StykkeNavn
    FROM Person AS P INNER JOIN SpillerRolle AS SR ON (P.PersonID=SR.SkuespillerID)
        INNER JOIN Rolle AS R ON (SR.RolleNavn = R.Navn)
        INNER JOIN HarRolle AS HR ON (R.Navn = HR.RolleNavn)
        INNER JOIN Akt AS A ON (HR.StykkeNavn = A.StykkeNavn AND HR.Nummer = A.Nummer)
    """
    )
    skuespillerRolleOgStykkeListe = cursor.fetchall()
    for tuppel in skuespillerRolleOgStykkeListe:
        print(f"Personen {tuppel[0]} spiller rollen {tuppel[1]} i stykket {tuppel[2]}")


# 6. Vi ønsker å lage et query i SQL som finner hvilke forestillinger som har solgt
# best. Skriv ut navn på forestilling og dato og antall solgte plasser sortert på
# antall plasser i synkende rekkefølge.


def getForestillingerSortertPåAntallSolgte():
    cursor.execute(
        """
    SELECT F.StykkeNavn, F.Dato, F.Tid, count(DISTINCT B.BillettID) AS AntallSolgteBilletter
    FROM Forestilling AS F LEFT OUTER JOIN BillettForForestilling AS BF USING (StykkeNavn, Dato, Tid)
        LEFT OUTER JOIN Billett AS B USING (BillettID)
    GROUP BY F.StykkeNavn, F.Dato, F.Tid
    ORDER BY AntallSolgteBilletter DESC
    """
    )
    alleForestillingerOGSolgte = cursor.fetchall()

    print("Alle forestillinger sortert på antall solgte billetter")
    for elem in alleForestillingerOGSolgte:
        print(f"Forestillingen: {elem[0]}, {elem[1]}, {elem[2]} med {elem[3]}")


def printPretty(funksjon, oppgaveNr):
    print("\n\n\n")
    print(f"______ OPPGAVE {oppgaveNr} ______")
    funksjon()


def main():
    # getForestillingerOgSolgteForDato("2024-02-03")
    printPretty(getSkuespillerNavnForStykker, 5)
    printPretty(getForestillingerSortertPåAntallSolgte, 6)


if __name__ == "__main__":
    main()

# 7. Du skal lage et Pythonprogram (og SQL) som tar et skuespillernavn og finner
# hvilke skuespilllere de har spilt med i samme akt. Skriv ut navn på begge og
# hvilket skuespill det skjedde.
