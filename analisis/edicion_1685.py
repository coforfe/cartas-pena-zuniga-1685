"""Edición de las tres cartas: consenso v1 + tabla v1 (cerrada antes del apartado) + enmiendas a la vista.
Escribe resultados/lectura_por_signos_v1.txt y resultados/recuento_v1.json, y comprueba que transcripcion/lectura_v1.txt dice lo mismo, letra a letra.
Uso: python3 -I analisis/edicion_1685.py ."""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis"))
from tabla_1685 import T as T1
T = dict(T1); T["126"] = "[correo]"; T["214"] = "[respuesta]"
from edicion_1685_datos import NULOS, ADORNO, SIN_LEER, ENMIENDAS
C = Counter(); fuera = []; vistos = Counter(); val = {}
for l in (R / "transcripcion/consenso_v1.txt").read_text(encoding="utf-8").splitlines():
    if not l or l.startswith("# "):
        if l.startswith("# D."): fuera.append("\n" + l)
        continue
    r, ss = l.split("\t"); a, b, t = [], [], ""
    for i, s in enumerate(ss.split(), 1):
        if s in ADORNO: a.append(s); b.append(""); C["adornos"] += 1; continue
        C["signos"] += 1; vistos[s] += 1
        if s in NULOS: C["nulos"] += 1; v = "·"
        elif (r, i) in ENMIENDAS:
            e, n, _ = ENMIENDAS[r, i]; assert e == s, (r, i, s)
            C["con enmienda"] += 1; v = (T[n] if n else "") ; t += v; v = "{" + v + "}"
        elif s in SIN_LEER: C["sin leer"] += 1; v = "<" + s + ">"; t += v
        else:
            v = T[s]; t += v; C["palabra entera" if v[0] == "[" else "tal cual"] += 1
        a.append(s); b.append(v)
    w = [max(len(x), len(y)) for x, y in zip(a, b)]
    fuera += [r.ljust(9) + " ".join(x.ljust(k) for x, k in zip(a, w)).rstrip(), " " * 9 + " ".join(y.ljust(k) for y, k in zip(b, w)).rstrip()]
    val[r] = t
C["llevan sentido"] = C["signos"] - C["nulos"]
C["signos distintos"] = len(vistos)
leidos = C["tal cual"] + C["palabra entera"]
C = dict(C) | {"% leido sin tocar nada": round(100 * leidos / C["llevan sentido"], 1), "% leido con enmiendas": round(100 * (leidos + C["con enmienda"]) / C["llevan sentido"], 1)}
cab = ["Signo a signo. Encima, lo escrito; debajo, su valor. «·» signo sin valor; {…} enmienda (ver ENMIENDAS en analisis/edicion_1685_datos.py); [palabra] código de palabra; <…> sin leer. La ñ se escribe como n."]
(R / "resultados/lectura_por_signos_v1.txt").write_text("\n".join(cab + fuera) + "\n", encoding="utf-8")
(R / "resultados/recuento_v1.json").write_text(json.dumps(C, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps(C, ensure_ascii=False))
# la lectura en palabras ha de decir lo mismo que los signos
llano = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
lee = {l.split("\t")[0]: l.split("\t")[1] for l in (R / "transcripcion/lectura_v1.txt").read_text(encoding="utf-8").splitlines() if "\t" in l and l[0] != "#"}
mal = 0
for p, t in lee.items():
    a, b = p.split("-"); ks = list(val); q = "".join(val[k] for k in ks[ks.index(a):ks.index(b) + 1])
    x = re.sub(r"[^a-z0-9\[\]<>\-|]", "", llano(t)).replace("|", ""); y = llano(q)
    if x != y:
        mal += 1; n = next((i for i, (c, d) in enumerate(zip(x, y)) if c != d), min(len(x), len(y))); print("DISTINTO", p, "| lectura:", x[max(0, n - 15):n + 20], "| signos:", y[max(0, n - 15):n + 20])
print("pasajes que coinciden:", len(lee) - mal, "de", len(lee))
sys.exit(bool(mal))
