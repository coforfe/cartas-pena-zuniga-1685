"""Pone la lectura en los dos README, desde transcripcion/lectura_dos_idiomas.tsv, entre las marcas <!-- lectura -->.   python3 -I analisis/lectura_en_readme.py ."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
F = [l.split("\t") for l in (R / "transcripcion/lectura_dos_idiomas.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
D = {"22-8": ("22 de agosto de 1685", "22 August 1685"), "5-9": ("5 de septiembre de 1685", "5 September 1685"), "19-9": ("19 de septiembre de 1685", "19 September 1685")}
for f, i in (("README.es.md", 0), ("README.md", 1)):
    o = []
    for d in D:
        o += [f"### {D[d][i]}", "", ("| Español | Inglés |", "| Spanish | English |")[i], "|:---|:---|"] + [f"| {e} | {g} |" for k, e, g in F if k == d] + [""]
    p = R / f; s = p.read_text(encoding="utf-8"); p.write_text(re.sub(r"(<!-- lectura -->\n).*?(<!-- /lectura -->)", lambda m: m[1] + "\n".join(o) + m[2], s, flags=re.S), encoding="utf-8")
