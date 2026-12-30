"""Prepara la carta para el buscador: signos con número, texto en claro intercalado y nulos."""
import re, unicodedata, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
import buscador_amplio as ba

ANTES = {"10.1.1": "despues de no hauer tenido la acetacion de los dos propuestos", "10.1.9": "tales andan las cosas que todo se puede creer",
         "10.2.3": "por los medios que dije a uuestra excelencia en mis antecedentes han entrado en la confianza", "10.2.12": "deste modo se hara de un mal ministro dos malos pudiendose hauer hecho un bueno de",
         "10.4.1": "los de amberes han concedido el subsidio andenhouen queda en plena posesion de su presidencia y siendo este el mas estrecho confidente de", "10.4.2": "andara esto del modo que uuestra excelencia conocera pero",
         "10.4.5": "porque todo lo que es quitar estas", "10.5.1": "parecera impraticable y uiolento creo que durara su achaque mientras estuuiere", "11.4.1": "con que esto ha parecido ridiculo a muchos",
         "11.4.10": "y ay quien cree que lo del duque de uillahermosa y de balbases no ha sido mas que hauer querido dar algun color a este intento porque ya se tenia entendido no acetarian", "11.4.14": "añadiendo estas palabras parece que es un hombre muy honesto",
         "11.5.1": "acerca deste quento tengo que dezir a uuestra excelencia tiene orden de hacer la ropa blanca para sus magestades", "12.2.1": "la enfermedad del principe y el tributo de los siete y medio por ciento sobre las casas",
         "12.2.5": "tanto puede en esta gente la blandura queda su excelencia muy satisfecho y aun se cree que", "12.3.1": "aplica su cuydado en las materias de finanzas de las que se han assentado con fonseca"}
DENTRO = {"10.2.8": "se muestra con el muy diferente de lo que ha sido pero todos desconfian unos de otros y solo", "10.2.10": "se entiende bien con", "12.3.2": "es achaque destos hombres"}
NULOS = {"7", "8", "9", "300", "320.", "360.", "400", "400.", "#", "ZZ"}


def llano(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    return re.sub("[^a-z]", "", t.replace("v", "u"))


def palabras(root):
    t = (Path(root) / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8-sig")
    t = re.split(r"\*\*\* (?:START|END) OF THE PROJECT[^\n]*", t)[1].lower()
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).replace("v", "u")
    return re.findall("[a-z]+", t)


def modelo(pal, nword=250, ncvc=80):
    """Como ba.preparar, con 26 valores más («claro:a»...) que solo dan contexto."""
    U = ba.inventario(pal, ncvc=ncvc, nword=nword)
    P, p1, lon, cod = ba.modelo(pal, U)
    z = 26
    U = U + ["claro:" + chr(97 + i) for i in range(z)]
    P = np.hstack([P, np.zeros((P.shape[0], z), P.dtype)])
    return {"U": U, "P": P, "p1": np.r_[p1, np.zeros(z)], "lon": np.r_[lon, np.ones(z, lon.dtype)], "cod": np.r_[cod, np.arange(z)], "num": {u: i for i, u in enumerate(U)}}


def montar(root, M, copia="transcripcion/copia_A_v1.txt", nulos=NULOS, claro=True, apartado=False, extra=None):
    """x (signos numerados), nombres y valor sabido. Los nulos se quitan. extra: valores ya fijados {signo: valor}."""
    x, noms, num, sab = [], [], {}, []

    def pon(s, v=-1):
        if s not in num:
            num[s] = len(noms); noms.append(s); sab.append(v)
        x.append(num[s])

    def pontexto(t):
        for c in llano(t):
            pon("claro:" + c, M["num"]["claro:" + c])
    lineas = cc.leer(Path(root) / copia, apartado)
    for r, ss in lineas:
        if claro and r in ANTES:
            pontexto(ANTES[r])
        for s in ss:
            if s == "/":
                if claro and r in DENTRO:
                    pontexto(DENTRO[r])
            elif s not in nulos:
                pon(s, M["num"][extra[s]] if extra and s in extra else -1)
    return np.array(x, np.int64), noms, np.array(sab, np.int64)


def leer_con(root, tabla, copia="transcripcion/copia_A_v1.txt", apartado=False):
    """Renglón a renglón con los valores de la tabla (dict)."""
    out = []
    for r, ss in cc.leer(Path(root) / copia, apartado):
        if r in ANTES: out.append("      [" + ANTES[r][-70:] + "]")
        out.append(r.ljust(8) + " ".join({"/": "//"}.get(s, "·" if s in NULOS else tabla.get(s, "<" + s + ">") or "_") for s in ss))
        if r in DENTRO: out.append("      [" + DENTRO[r] + "]")
    return "\n".join(out)
