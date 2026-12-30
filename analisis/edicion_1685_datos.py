"""Datos de la edición: signos sin valor, signos sin leer y enmiendas. (renglón, lugar): (signo escrito, signo que se esperaba, palabra y motivo).
El signo escrito no se cambia en el consenso."""
NULOS = {"7", "8", "9", "300", "320.", "360.", "400", "400.", "w"}
ADORNO = {"#", "ZZ", "/"}
SIN_LEER = {"206", "x-"}
ENMIENDAS = {("10.4.2", 6): ("15", "15-", "querrán: falta la raya"), ("10.4.4", 7): ("31-", "31=", "este: raya cruzada en vez de encima"),
             ("11.4.6", 3): ("15", "15-", "grandes: falta la raya"), ("11.4.12", 6): ("s", "f", "continuase: ese por efe, sin la barra"),
             ("10.5.1", 6): ("e^", "f^", "este: una letra por la siguiente"),
             ("11.5.4", 13): ("12", "12.", "día: falta el punto"), ("11.5.7", 3): ("k", "k^", "engreydo y con: falta el circunflejo"),
             ("11.5.7", 8): ("5-", "o-", "afeite: un 5 por una o"), ("11.5.10", 2): ("e-", "z", "por: signo tapado por un borrón"),
             ("12.1.4", 8): ("32", "32=", "último: falta la raya"), ("12.1.8", 12): ("x^", "", "pueblos: signo de más, emborronado encima"),
             ("12.2.3", 1): ("23", "22=", "Burgesía: escrita así, en claro, en la carta del 5 de septiembre"), ("12.3.1", 9): ("13", "13.", "obrado: falta el punto")}
