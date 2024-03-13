-- Oppgave 1 
-- Sette inn de to salene, stoler, teaterstykker, forestillinger, akter, roller, skuespillere og andre medvirkende,

INSERT INTO Sal VALUES (2, "Gamle scene", "Størst av alt er kjærligheten");

INSERT INTO TeaterStykke VALUES ("Størst av alt er kjærligheten");


INSERT INTO Forestilling VALUES
("Størst av alt er kjærligheten", "2024-02-03" , "18:30", 2),
("Størst av alt er kjærligheten", "2024-02-06" , "18:30", 2),
("Størst av alt er kjærligheten", "2024-02-07" , "18:30", 2),
("Størst av alt er kjærligheten", "2024-02-12" , "18:30", 2),
("Størst av alt er kjærligheten", "2024-02-13" , "18:30", 2),
("Størst av alt er kjærligheten", "2024-02-14" , "18:30", 2);

INSERT INTO Omraade
(2, "Parkett"),
(2, "Balkong"),
(2, "Galleri");

INSERT INTO Billett
();

INSERT INTO AvType
();

INSERT INTO BillettForForestilling
();

INSERT INTO KjoptBillett
();

INSERT INTO Billettype
();

INSERT INTO HarType
();

INSERT INTO Kunde
();

INSERT INTO KanKjope
();

INSERT INTO Akt
("Størst av alt er kjærligheten", 1, NULL);

INSERT INTO HarRolle
("Sunniva Du Mond Nordal", "Størst av alt er kjærligheten", 1),
("Jo Saberniak", "Størst av alt er kjærligheten", 1),
("Marte M. Steinholt", "Størst av alt er kjærligheten", 1),
("Tor Ivar Hagen", "Størst av alt er kjærligheten", 1),
("Trond-Ove Skrødal", "Størst av alt er kjærligheten", 1),
("Natalie Grøndahl Tangen", "Størst av alt er kjærligheten", 1),
("Åsmund Flaten", "Størst av alt er kjærligheten", 1);

INSERT INTO Person VALUES
(1, "Sunniva Du Mond Nordal", "sunnivanordal@gmail.com", "Fast"),
(2, "Jo Saberniak", "josaberniak@gmail.com", "Fast"),
(3, "Marte M. Steinholt", "martesteinholt@gmail.com", "Fast"),
(4, "Tor Ivar Hagen", "torhagen@gmail.com", "Fast"),
(5, "Trond-Ove Skrødal", "trondoveskrodal@gmail.com", "Fast"),
(6, "Natalie Grøndahl Tangen", "natalietange@gmail.com", "Fast"),
(7, "Åsmund Flaten", "Åsmund Flaten", "asmundflaten@gmail.com", "Fast"),
(8, "Jonas Corell Petersen", "jonascorellpetersen@gmail.com", "Fast"),
(9, "David Gehrt", "davidgehrt@gmail.com", "Fast"),
(10, "Gaute Tønder", "gautetonder@gmail.com", "Fast"),
(11, "Magnus Mikaelsen", "magnusmikaelsen@gmail.com", "Fast"),
(12, "Kristoffer Spender", "kristofferspender@gmail.com", "Fast"),
(13, "Line Åmli", "lineamli@gmail.com", "Fast"),
(14, "Lars Magnus Krogh Utne", "larsmagnuskroghutne@gmail.com", "Fast"),
(15, "Livinger Ferner Diesen", "livingerfernerdiesen@gmail.com", "Fast"),
(16, "Espen Høyem", "espenhoyem@gmail.com", "Fast"),
(17, "Kjersti Eckhoff", "kjerstieckhoff@gmail.com", "Fast"),
(18, "Ida Marie Brønstad", "idamariebronstad@gmail.com", "Fast"),
(19, "Jan Magne Høynes", "janmagnehoynes@gmail.com", "Fast"),
(20, "Siril Gaare", "sirilgaare@gmail.com", "Fast"),
(21, "Stein Jørgen Øien", "steinjorgenoien@gmail.com", "Fast"),
(22, "Steffen Telstad", "steffentelstad@gmail.com", "Fast"),
(23, "Erik Chan", "erikchan@gmail.com", "Fast"),
(24, "Olav Rui", "olavrui@gmail.com", "Fast"),
(25, "Toril Skipsnes", "torilskipsnes@gmail.com", "Fast"),
(26, "Anita Gundersen", "anitagundersen@gmail.com", "Fast"),
(27, "Per Arne Johansen", "perarnejohansen@gmail.com", "Fast");

INSERT INTO SpillerRolle VALUES
(1, "Sunniva Du Mond Nordal"),
(2, "Jo Saberniak"),
(3, "Marte M. Steinholt"),
(4, "Tor Ivar Hagen"),
(5, "Trond-Ove Skrødal"),
(6, "Natalie Grøndahl Tangen"),
(7, "Åsmund Flaten"),
(8, "Jonas Corell Petersen"),
(9, "David Gehrt"),
(10, "Gaute Tønder"),
(11, "Magnus Mikaelsen"),
(12, "Kristoffer Spender"),
(13, "Line Åmli"),
(14, "Lars Magnus Krogh Utne"),
(15, "Livinger Ferner Diesen"),
(16, "Espen Høyem"),
(17, "Kjersti Eckhoff"),
(18, "Ida Marie Brønstad"),
(19, "Jan Magne Høynes"),
(20, "Siril Gaare"),
(21, "Stein Jørgen Øien"),
(22, "Steffen Telstad"),
(23, "Erik Chan"),
(24, "Olav Rui"),
(25, "Toril Skipsnes"),
(26, "Anita Gundersen"),
(27, "Per Arne Johansen");

INSERT INTO Rolle VALUES
("Sunniva Du Mond Nordal"),
("Jo Saberniak"),
("Marte M. Steinholt"),
("Tor Ivar Hagen"),
("Trond-Ove Skrødal"),
("Natalie Grøndahl Tangen"),
("Åsmund Flaten");

INSERT INTO Oppgave VALUES
("Regi"),
("Scenografi"),
("Kostymer"),
("Musikalsk ansvarlig"),
("Lysdesign"),
("Dramaturg"),
("Inspisent"),
("Sufflør"),
("Maskeansvarlig"),
("Strykkeansvarlig rekvisitt"),
("Stykkeansvarlig kostyme"),
("Stykkeansvarlig påkledere"),
("Lyddesign"),
("Videodesign"),
("Lysbordoperatør"),
("Sceneansvarlig"),
("Snekker"),
("Metallarbeider"),
("Malersal");

INSERT INTO HarOppgave VALUES
(8, "Regi"),
(9, "Scenografi"),
(9, "Kostymer"),
(10, "Musikalsk ansvarlig"),
(11, "Lysdesign"),
(12, "Dramaturg"),
(13, "Inspisent"),
(14, "Sufflør"),
(15, "Maskeansvarlig"),
(16, "Strykkeansvarlig rekvisitt"),
(17, "Stykkeansvarlig kostyme"),
(18, "Stykkeansvarlig påkledere"),
(19, "Lyddesign"),
(20, "Lyddesign"),
(21, "Videodesign"),
(22, "Lysbordoperatør"),
(23, "Sceneansvarlig"),
(24, "Snekker"),
(27, "Metallarbeider"),
(25, "Malersal"),
(26, "Malersal");

INSERT INTO OppgaveForStykke VALUES
("Størst av alt er kjærligheten","Regi"),
("Størst av alt er kjærligheten","Scenografi"),
("Størst av alt er kjærligheten","Kostymer"),
("Størst av alt er kjærligheten","Musikalsk ansvarlig"),
("Størst av alt er kjærligheten","Lysdesign"),
("Størst av alt er kjærligheten","Dramaturg"),
("Størst av alt er kjærligheten","Inspisent"),
("Størst av alt er kjærligheten","Sufflør"),
("Størst av alt er kjærligheten","Maskeansvarlig"),
("Størst av alt er kjærligheten","Strykkeansvarlig rekvisitt"),
("Størst av alt er kjærligheten","Stykkeansvarlig kostyme"),
("Størst av alt er kjærligheten","Stykkeansvarlig påkledere"),
("Størst av alt er kjærligheten","Lyddesign"),
("Størst av alt er kjærligheten","Videodesign"),
("Størst av alt er kjærligheten","Lysbordoperatør"),
("Størst av alt er kjærligheten","Sceneansvarlig"),
("Størst av alt er kjærligheten","Snekker"),
("Størst av alt er kjærligheten","Metallarbeider"),
("Størst av alt er kjærligheten","Malersal");