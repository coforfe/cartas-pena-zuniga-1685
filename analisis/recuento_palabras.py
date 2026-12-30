"""Recuento por palabras: una palabra cuenta como limpia si todos sus signos se leen con la tabla tal como están escritos.
Hueco: palabra con una enmienda, con un signo sin leer o con el código 214 (solo probable). Los códigos de palabra se cuentan aparte.
Escribe resultados/palabras_v1.tsv. Uso: python3 -I analisis/recuento_palabras.py ."""
import re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis"))
from tabla_1685 import T as T1
from edicion_1685_datos import NULOS, ADORNO, SIN_LEER, ENMIENDAS
T = dict(T1); T["126"] = "[correo]"; T["214"] = "[respuesta]"
llano = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
filas = {}
for l in (R / "transcripcion/consenso_v1.txt").read_text(encoding="utf-8").splitlines():
    if not l or l.startswith("# "): continue
    r, ss = l.split("\t"); filas[r] = []
    for i, s in enumerate(ss.split(), 1):
        if s in ADORNO or s in NULOS: continue
        if (r, i) in ENMIENDAS: v, q = (T[ENMIENDAS[r, i][1]] if ENMIENDAS[r, i][1] else ""), "enmienda"
        elif s in SIN_LEER: v, q = "<" + s + ">", "sin leer"
        else: v, q = T[s], "probable" if s == "214" else "codigo" if T[s][:1] == "[" else "tabla"
        filas[r].append((s, llano(v), q))
ks = list(filas); C = Counter(); sale = ["renglones\tpalabra\tsignos\testado"]
for l in (R / "transcripcion/lectura_v1.txt").read_text(encoding="utf-8").splitlines():
    if "\t" not in l or l[0] == "#": continue
    p, t = l.split("\t")[:2]; a, b = p.split("-")
    letras = [(c, n) for n, (s, v, q) in enumerate(sum((filas[k] for k in ks[ks.index(a):ks.index(b) + 1]), [])) for c in (v or "\0")]
    signos = sum((filas[k] for k in ks[ks.index(a):ks.index(b) + 1]), []); j = 0
    for w in t.replace("|", " ").split():
        x = re.sub(r"[^a-z0-9\[\]<>\-]", "", llano(w))
        if not x: continue
        usa = []
        for c in x:
            while letras[j][0] == "\0": usa.append(letras[j][1]); j += 1
            assert letras[j][0] == c, (p, w, c, letras[j]); usa.append(letras[j][1]); j += 1
        while j < len(letras) and letras[j][0] == "\0": usa.append(letras[j][1]); j += 1
        usa = sorted(set(usa)); qs = {signos[n][2] for n in usa}
        e = next((q for q in ("sin leer", "enmienda", "probable", "codigo") if q in qs), "limpia")
        C[e] += 1; sale.append(f"{p}\t{w}\t{' '.join(signos[n][0] for n in usa)}\t{e}")
    assert j == len(letras), (p, j, len(letras))
(R / "resultados/palabras_v1.tsv").write_text("\n".join(sale) + "\n", encoding="utf-8")
n = sum(C.values()); print(dict(C), "total", n)
print("limpias, con los códigos seguros:", C["limpia"] + C["codigo"], round(100 * (C["limpia"] + C["codigo"]) / n, 1), "% · solo con la tabla de sílabas y letras:", C["limpia"], round(100 * C["limpia"] / n, 1), "%")
