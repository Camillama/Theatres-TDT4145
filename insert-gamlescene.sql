-- Oppgave 1 
-- Sette inn de to salene, stoler, teaterstykker, forestillinger, akter, roller, skuespillere og andre medvirkende,

INSERT INTO Sal VALUES (2, "Gamle scene", "Størst av alt er kjærligheten");

INSERT INTO TeaterStykke VALUES ("Størst av alt er kjærligheten");

-- Dato er åååå-mm-dd
-- Begynner 18:30
-- Stykkenavn, dato ,tid, salid
INSERT INTO Forestilling VALUES ("Størst av alt er kjærligheten", "2024-02-01" , "18:30", 2);
INSERT INTO Forestilling VALUES ("Størst av alt er kjærligheten", "2024-02-02" , "18:30", 2);
INSERT INTO Forestilling VALUES ("Størst av alt er kjærligheten", "2024-02-03" , "18:30", 2);
INSERT INTO Forestilling VALUES ("Størst av alt er kjærligheten", "2024-02-05" , "18:30", 2);
INSERT INTO Forestilling VALUES ("Størst av alt er kjærligheten", "2024-02-06" , "18:30", 2);



INSERT INTO Akt VALUES ("Størst av alt er kjærligheten", 1, 1 );


INSERT INTO Rolle VALUE
("Sunniva Du Mond Nordal"),
("Jo Saberniak"),
("Marte M. Steinholt"),
("Tor Ivar Hagen"),
("Trond-Ove Skrødal"),
("Natalie Grøndahl Tangen"),
("Åsmund Flaten");

-- PersonID, Navn, Epost, AnsattStatus

--Skuespillere
INSERT INTO Person VALUES
(1, "Sunniva Du Mond Nordal", "sunnivanordal@gmail.com", "Fast"),
(2, "Jo Saberniak", "josaberniak@gmail.com", "Fast"),
(3, "Marte M. Steinholt", "martesteinholt@gmail.com", "Fast"),
(4, "Tor Ivar Hagen", "torhagen@gmail.com", "Fast"),
(5, "Trond-Ove Skrødal", "trondoveskrodal@gmail.com", "Fast"),
(6, "Natalie Grøndahl Tangen", "natalietange@gmail.com", "Fast"),
(7, "Åsmund Flaten", "Åsmund Flaten", "asmundflaten@gmail.com", "Fast"),
(8, 'Jonas Corell Petersen', 'jonascorellpetersen@gmail.com', 'Fast'),
(9, 'David Gehrt', 'davidgehrt@gmail.com', 'Fast'),
(10, 'Gaute Tønder', 'gautetonder@gmail.com', 'Fast'),
(11, 'Magnus Mikaelsen', 'magnusmikaelsen@gmail.com', 'Fast'),
(12, 'Kristoffer Spender', 'kristofferspender@gmail.com', 'Fast'),
(13, 'Line Åmli', 'lineamli@gmail.com', 'Fast'),
(14, 'Lars Magnus Krogh Utne', 'larsmagnuskroghutne@gmail.com', 'Fast'),
(15, 'Livinger Ferner Diesen', 'livingerfernerdiesen@gmail.com', 'Fast'),
(16, 'Espen Høyem', 'espenhoyem@gmail.com', 'Fast'),
(17, 'Kjersti Eckhoff', 'kjerstieckhoff@gmail.com', 'Fast'),
(18, 'Ida Marie Brønstad', 'idamariebronstad@gmail.com', 'Fast'),
(19, 'Jan Magne Høynes', 'janmagnehoynes@gmail.com', 'Fast'),
(20, 'Siril Gaare', 'sirilgaare@gmail.com', 'Fast'),
(21, 'Stein Jørgen Øien', 'steinjorgenoien@gmail.com', 'Fast'),
(22, 'Steffen Telstad', 'steffentelstad@gmail.com', 'Fast'),
(23, 'Erik Chan', 'erikchan@gmail.com', 'Fast'),
(24, 'Olav Rui', 'olavrui@gmail.com', 'Fast'),
(25, 'Toril Skipsnes', 'torilskipsnes@gmail.com', 'Fast'),
(26, 'Anita Gundersen', 'anitagundersen@gmail.com', 'Fast'),
(27, 'Per Arne Johansen', 'perarnejohansen@gmail.com', 'Fast');

-- SalID, Navn
INSERT INTO Omraade(2, "Parkett");
INSERT INTO Omraade(2, "Balkong");
INSERT INTO Omraade(2, "Galleri");



INSERT INTO Stol

