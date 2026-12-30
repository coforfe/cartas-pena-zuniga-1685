"""Tabla provisional, 2026-12-30. Filas de cinco (a e i o u) y letras sueltas. None = sin decidir."""
FILAS = {  # (marca, primer número, paso): consonante
 "ca ce ci co cu que": "1 2 3 4 5 6", "ha he hi ho hu": "2- 3- 4- 5- 6-", "pa pe pi po pu": "2= 3= 4= 5= 6=", "fa fe fi fo fu": "1. 2. 3. 4. 5.",
 "ba be bi bo bu": "10 11 12 13 14", "da de di do du": "10. 11. 12. 13. 14.", "va ve vi vo vu": "10= 11= 12= 13= 14=", "ya ye yi yo yu": "10- 11- 12- 13- 14-",
 "la le li lo lu": "15 25 35 45 55", "ra re ri ro ru": "15- 25- 35- 45- 55-",
 "ga ge gi go gu": "20 21 22 23 24", "ma me mi mo mu": "20- 21- 22- 23- 24-", "sa se si so su": "20= 21= 22= 23= 24=",
 "ja je ji jo ju": "30 31 32 33 34", "na ne ni no nu": "30- 31- 32- 33- 34-", "ta te ti to tu": "30= 31= 32= 33= 34=",
 "za ze zi zo zu": "ba be bi bo bu", "an en in on un": "da de di do du"}
T = {s: v for vs, ss in FILAS.items() for v, s in zip(vs.split(), ss.split())}
T.update({"t": "n", "a^": "n", "m": "s", "f^": "s", "z": "r", "e^": "r", "z-": "r", "f": "a", "f-": "a", "J": "e", "y^": "e", "q^": "l", "e": "l", "n": "t"})
