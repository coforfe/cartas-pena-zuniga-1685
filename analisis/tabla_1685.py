"""Tabla de la cifra de Peña Zúñiga, 1685. Versión 1, cerrada el 2026-12-30 ANTES de abrir el pasaje apartado (12.1.1-12.1.11). No se cambia; las correcciones van en un archivo nuevo.
Obtenida solo con el resto de las tres cartas. Los signos marcados en PREDICHOS no salen fuera del apartado: su valor viene del orden de la tabla."""
FILAS = {  # valores: signos
 "ca ce ci co cu que": "1 2 3 4 5 6", "ha he hi ho hu": "2- 3- 4- 5- 6-", "pa pe pi po pu": "2= 3= 4= 5= 6=", "fa fe fi fo fu": "1. 2. 3. 4. 5.",
 "ba be bi bo bu": "10 11 12 13 14", "da de di do du": "10. 11. 12. 13. 14.", "va ve vi vo vu": "10= 11= 12= 13= 14=", "ya ye yi yo yu": "10- 11- 12- 13- 14-",
 "la le li lo lu": "15 25 35 45 55", "ra re ri ro ru": "15- 25- 35- 45- 55-",
 "ga ge gi go gu": "20 21 22 23 24", "ma me mi mo mu": "20- 21- 22- 23- 24-", "sa se si so su": "20= 21= 22= 23= 24=",
 "ja je ji jo ju": "30 31 32 33 34", "na ne ni no nu": "30- 31- 32- 33- 34-", "ta te ti to tu": "30= 31= 32= 33= 34=",
 "za ze zi zo zu": "ba be bi bo bu", "an en in on un": "da de di do du", "lla lle lli llo llu": "fa fe fi fo fu"}
T = {s: v for vs, ss in FILAS.items() for v, s in zip(vs.split(), ss.split())}
# letras: dos alfabetos corridos; v^ es la r con acento de esta mano
LISO = dict(zip("f g h i J k a b c d e s t v x y z m n o p q r".split(), "a b c d e f g h i j l m n o p q r s t u x y z".split()))
ACENTO = dict(zip("s^ t^ u^ x^ y^ z^ m^ n^ o^ p^ q^ v^ a^ b^ c^ d^ e^ f^ g^ h^ i^ k^ l^".split(), "a b c d e f g h i j l m n o p q r s t u x y z".split()))
RAYA = {"f-": "a", "a-": "e", "o-": "i", "e-": "o", "y-": "s", "z-": "r", "t-": "n"}
T.update(LISO); T.update(ACENTO); T.update(RAYA)
T.update({"w": ""})
PALABRAS = {"165": "[gobernador]", "170": "[gobierno]", "170.": "[gobierno]", "172": "[general]", "215.": "[Rey]", "216": "[Reina]", "126": "[correo?]"}
T.update(PALABRAS)
