"""Escribe la clave en los dos README, desde analisis/tabla_1685.py, entre las marcas <!-- tablas --> y <!-- /tablas -->. En cursiva, los valores que no salen en las cartas y solo se deducen del orden.
Uso: python3 -I analisis/clave_en_readme.py ."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis"))
import tabla_1685 as tab
from edicion_1685_datos import ENMIENDAS
vistos = set()
for l in (R / "transcripcion/consenso_v1.txt").read_text(encoding="utf-8").splitlines():
    if l and not l.startswith("# "):
        r, ss = l.split("\t"); vistos |= {s for i, s in enumerate(ss.split(), 1) if (r, i) not in ENMIENDAS}
FIL = {tuple(ss.split()): vs.split() for vs, ss in tab.FILAS.items()}
def fila(ns, m):
    for ss, vs in FIL.items():
        d = dict(zip(ss, vs))
        if m == "" and ns == "1–6" and "1" in d: return cel(ss, vs)
        if ns == "1–6" and m and ss[0].endswith(m) and ss[0].rstrip("-=.") in ("1", "2") and len(ss[0]) == 2: return cel(ss, vs)
        if ns != "1–6" and ss[0] == ns.split("–")[0].split(",")[0] + m: return cel(ss, vs)
    return "—"
def cel(ss, vs): return " ".join(v if s in vistos else f"*{v}*" for s, v in zip(ss, vs))
def desde(m): return {"": "1–6", "-": "2–6", "=": "2–6", ".": "1–5"}[m]
MARCAS = ("", "-", "=", ".")
for f, en in (("README.es.md", 0), ("README.md", 1)):
    o = [("**Números: sílabas en filas de cinco**", "**Numbers: syllables in rows of five**")[en], "",
         ("| Números | Sin marca | Tachado | Raya encima | Punto detrás |", "| Numbers | No mark | Struck through | Stroke above | Dot after |")[en], "|:---:|:---:|:---:|:---:|:---:|"]
    for ns in ("1–6", "10–14", "15,25,35,45,55", "20–24", "30–34"):
        o.append("| " + ns.replace(",", ", ") + " | " + " | ".join((f"{fila(ns, m)}" + (f" ({desde(m)})" if ns == "1–6" else "")) for m in MARCAS) + " |")
    o += ["", ("**Sílabas escritas que valen otra**", "**Written syllables that stand for another**")[en], "",
          ("| Escrito | Vale |", "| Written | Stands for |")[en], "|:---:|:---:|"]
    for ss, vs in FIL.items():
        if ss[0].isalpha(): o.append(f"| {' '.join(ss)} | {cel(ss, vs)} |")
    AB = "a b c d e f g h i j l m n o p q r s t u x y z".split()
    o += ["", ("**Letras sueltas: el abecedario, dos veces**", "**Single letters: the alphabet, twice**")[en], "", "| " + ("Vale", "Stands for")[en] + " | " + " | ".join(AB) + " |", "|:---:" * 24 + "|"]
    for d, n in ((tab.LISO, ("Letra lisa", "Plain letter")), (tab.ACENTO, ("Con circunflejo", "With circumflex"))):
        inv = {v: k for k, v in d.items()}
        o.append(f"| {n[en]} | " + " | ".join((lambda k: k.replace("v^", "r̂").replace("^", "\u0302") if k in vistos else "*" + k.replace("^", "\u0302") + "*")(inv[v]) for v in AB) + " |")
    o += ["", ("Tachadas: ", "Struck through: ")[en] + ", ".join(f"{k[0]}̶ = {v}" for k, v in tab.RAYA.items()) + "."]
    p = R / f; s = p.read_text(encoding="utf-8")
    s = re.sub(r"(<!-- tablas -->\n).*?(<!-- /tablas -->)", lambda m: m[1] + "\n".join(o) + "\n" + m[2], s, flags=re.S); p.write_text(s, encoding="utf-8")
print("\n".join(o))
