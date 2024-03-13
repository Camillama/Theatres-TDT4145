CREATE TABLE Sal (
    SalID INTEGER NOT NULL,
    Salnavn VARCHAR(30),
    StykkeNavn VARCHAR(30) UNIQUE,
    CONSTRAINT Sal_PK PRIMARY KEY (SalID),
    CONSTRAINT Sal_FK FOREIGN KEY (StykkeNavn) REFERENCES TeaterStykke(Navn)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

CREATE TABLE TeaterStykke (
    Navn VARCHAR(30) NOT NULL,
    CONSTRAINT TeaterStykke_PK PRIMARY KEY (Navn)
);

CREATE TABLE Forestilling (
    StykkeNavn VARCHAR(30) NOT NULL,
    Dato VARCHAR(30) NOT NULL,
    Tid VARCHAR(30) NOT NULL,
    SalID INTEGER NOT NULL,
    CONSTRAINT Forestilling_PK PRIMARY KEY (StykkeNavn, Dato, Tid),
    CONSTRAINT Forestilling_FK1 FOREIGN KEY (StykkeNavn) REFERENCES TeaterStykke(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT Forestilling_FK2 FOREIGN KEY (SalID) REFERENCES Sal(SalID)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Omraade (
    SalID INTEGER NOT NULL,
    Navn VARCHAR(30) NOT NULL,
    CONSTRAINT Omraade_PK PRIMARY KEY (SalID, Navn),
    CONSTRAINT Omraade_FK FOREIGN KEY (SalID) REFERENCES Sal(SalID)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Stol (
    SalID INTEGER NOT NULL,
    OmraadeNavn VARCHAR(30) NOT NULL,
    SeteNr INTEGER NOT NULL,
    RadNr INTEGER NOT NULL,
    CONSTRAINT Stol_PK PRIMARY KEY (SalID, OmraadeNavn, SeteNr, RadNr),
    CONSTRAINT Stol_FK FOREIGN KEY (SalID, OmraadeNavn) REFERENCES Omraade(SalID, Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Billett (
    BillettID INTEGER NOT NULL,
    Pris INTEGER, 
    SeteNr INTEGER NOT NULL,
    RadNr INTEGER NOT NULL,
    OmraadeNavn VARCHAR(30) NOT NULL,
    SalID INTEGER NOT NULL,
    CONSTRAINT Billett_PK PRIMARY KEY (BillettID),
    CONSTRAINT Billett_FK FOREIGN KEY (SeteNr, RadNr, OmraadeNavn, SalID) REFERENCES Stol(SalID, OmraadeNavn, SeteNr, RadNr)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE AvType (
    BillettID INTEGER NOT NULL,
    TypeNavn VARCHAR(30) NOT NULL,
    CONSTRAINT Billett_PK PRIMARY KEY (BillettID),
    CONSTRAINT Billett_FK1 FOREIGN KEY (BillettID) REFERENCES Billett(BillettID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT Billett_FK2 FOREIGN KEY (TypeNavn) REFERENCES Billettype(TypeNavn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE BillettForForestilling (
    BillettID INTEGER NOT NULL,
    StykkeNavn VARCHAR(30) NOT NULL,
    Dato VARCHAR(30) NOT NULL,
    Tid VARCHAR(30) NOT NULL,
    CONSTRAINT BillettForForestilling_PK PRIMARY KEY (BillettID),
    CONSTRAINT BillettForForestilling_FK1 FOREIGN KEY (StykkeNavn, Dato, Tid) REFERENCES Forestilling(StykkeNavn, Dato, Tid)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT BillettForForestilling_FK2 FOREIGN KEY (BillettID) REFERENCES Billett(BillettID)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE KjoptBillett (
    BillettID INTEGER NOT NULL,
    KundeID INTEGER NOT NULL,
    Dato VARCHAR(30),
    Tid VARCHAR(30),
    CONSTRAINT KjoptBillet_PK PRIMARY KEY (BillettID),
    CONSTRAINT KjoptBillet_FK1 FOREIGN KEY (BillettID) REFERENCES Billett(BillettID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT KjoptBillet_FK2 FOREIGN KEY (KundeID) REFERENCES Kunde(KundeID)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Billettype (
    TypeNavn VARCHAR(30) NOT NULL,
    CONSTRAINT Billettype_PK PRIMARY KEY (TypeNavn)
);

CREATE TABLE HarType (
    StykkeNavn VARCHAR(30) NOT NULL,
    TypeNavn VARCHAR(30) NOT NULL,
    CONSTRAINT HarType_PK PRIMARY KEY (StykkeNavn, TypeNavn),
    CONSTRAINT HarType_FK1 FOREIGN KEY (StykkeNavn) REFERENCES TeaterStykke(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT HarType_FK2 FOREIGN KEY (TypeNavn) REFERENCES Billettype(TypeNavn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Kunde (
    KundeID INTEGER NOT NULL,
    Navn VARCHAR(30),
    MobilNr INTEGER UNIQUE,
    Adresse VARCHAR(30),
    CONSTRAINT Kunde_PK PRIMARY KEY (KundeID)
);

CREATE TABLE KanKjope (
    KundeID INTEGER NOT NULL,
    TypeNavn VARCHAR(30) NOT NULL,
    CONSTRAINT KanKjope_PK PRIMARY KEY (KundeID, TypeNavn),
    CONSTRAINT KanKjope_FK1 FOREIGN KEY (KundeID) REFERENCES Kunde(KundeID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT KanKjope_FK2 FOREIGN KEY (TypeNavn) REFERENCES Billettype(TypeNavn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Akt (
    StykkeNavn VARCHAR(30) NOT NULL,
    Nummer INTEGER NOT NULL,
    Navn VARCHAR(30),
    CONSTRAINT Akt_PK PRIMARY KEY (StykkeNavn, Nummer),
    CONSTRAINT Akt_FK FOREIGN KEY (StykkeNavn) REFERENCES TeaterStykke(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE HarRolle (
    RolleNavn VARCHAR(30) NOT NULL,
    StykkeNavn VARCHAR(30) NOT NULL,
    Nummer INTEGER NOT NULL,
    CONSTRAINT HarRolle_PK PRIMARY KEY (RolleNavn, StykkeNavn, Nummer),
    CONSTRAINT HarRolle_FK1 FOREIGN KEY (RolleNavn) REFERENCES Rolle(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT HarRolle_FK2 FOREIGN KEY (StykkeNavn, Nummer) REFERENCES Akt(StykkeNavn, Nummer)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Person (
    PersonID INTEGER NOT NULL,
    Navn VARCHAR(30),
    Epost VARCHAR(30) UNIQUE,
    AnsattStatus VARCHAR(30),
    CONSTRAINT Person_PK PRIMARY KEY (PersonID)
);

CREATE TABLE SpillerRolle (
    SkuespillerID INTEGER NOT NULL,
    RolleNavn VARCHAR(30) NOT NULL,
    CONSTRAINT SpillerRolle_PK PRIMARY KEY (SkuespillerID, RolleNavn),
    CONSTRAINT SpillerRolle_FK1 FOREIGN KEY (SkuespillerID) REFERENCES Person(PersonID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT SpillerRolle_FK2 FOREIGN KEY (RolleNavn) REFERENCES Rolle(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE Rolle (
    Navn VARCHAR(30) NOT NULL,
    CONSTRAINT Rolle_PK PRIMARY KEY (Navn)
);

CREATE TABLE Oppgave (
    OppgaveBeskrivelse VARCHAR(30) NOT NULL,
    CONSTRAINT Oppgave_PK PRIMARY KEY (OppgaveBeskrivelse)
);

CREATE TABLE HarOppgave (
    PersonID INTEGER NOT NULL,
    OppgaveBeskrivelse VARCHAR(30) NOT NULL,
    CONSTRAINT HarOppgave_PK PRIMARY KEY (PersonID, OppgaveBeskrivelse),
    CONSTRAINT HarOppgave_FK1 FOREIGN KEY (PersonID) REFERENCES Person(PersonID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT HarOppgave_FK2 FOREIGN KEY (OppgaveBeskrivelse) REFERENCES Oppgave(OppgaveBeskrivelse)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE OppgaveForStykke (
    StykkeNavn VARCHAR(30) NOT NULL,
    OppgaveBeskrivelse VARCHAR(30) NOT NULL,
    CONSTRAINT OppgaveForStykke_PK PRIMARY KEY (StykkeNavn, OppgaveBeskrivelse),
    CONSTRAINT OppgaveForStykke_FK1 FOREIGN KEY (StykkeNavn) REFERENCES TeaterStykke(Navn)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT OppgaveForStykke_FK2 FOREIGN KEY (OppgaveBeskrivelse) REFERENCES Oppgave(OppgaveBeskrivelse)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);