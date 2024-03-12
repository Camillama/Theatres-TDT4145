import sqlite3
import sys

#! Koble til databasen
# con = sqlite3.connect("teaterDB.db")
# cursor = con.cursor()

# #FORMAT FOR SPØRRINGER/INSERTIONS
# # cursor.execute("SELECT * FROM person WHERE navn =:navn", {"navn" = navn})
# # values = ""

# cursor.execute("INSERT INTO Område VALUES (:SalID, :Navn)", {"SalID" = 2}, {"Navn" = "SJEKK"})

# # cursor.execute("INSERT INTO Stol VALUES (:SalID, :OmrådeNavn)", {"val" = navn})


# #! Lukke når ferdig
# con.close()

def main():
    con = sqlite3.connect("teaterDB.db")
    cursor = con.cursor()

    #FORMAT FOR SPØRRINGER/INSERTIONS
    # cursor.execute("SELECT * FROM person WHERE navn =:navn", {"navn" = navn})
    # values = ""

    cursor.execute("INSERT INTO Omraade VALUES (?, ?)", (2, "SJEKK"))

    # cursor.execute("INSERT INTO Stol VALUES (:SalID, :OmrådeNavn)", {"val" = navn})


    #! Lukke når ferdig
    con.close()


def main2():
    # Check if the correct number of command-line arguments is provided
    if len(sys.argv) != 2:
        print("Usage: python3 scan-seats-hovedscenen.py <input_file>")
        sys.exit(1)

    # Get the filename from the command-line argument
    input_file = sys.argv[1]

    # Open and read the contents of the input file
    try:
        with open(input_file, 'r') as file:
            content = file.read()
            # TODO Gjør noe her
    
            print("Content of the file:")
            print(content)
    
    except FileNotFoundError:
        print(f"File '{input_file}' not found.")
        sys.exit(1)

if __name__ == "__main__":
    main()

