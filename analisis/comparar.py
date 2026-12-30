"""Compara las dos copias, renglón a renglón. Uso: python3 -I analisis/comparar.py ."""
import difflib, re, sys
from pathlib import Path
r = Path(sys.argv[1]) / "transcripcion"
def lee(f):
    d = {}
    for l in (r / f).read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("# "):
            k, s = l.split("\t", 1); c, i, _ = k.split(".")
            d.setdefault((c, i), []).append([k, s.split()])
    return d
A, B = lee("copia_A_v1.txt"), lee("lector_B/copia_B_v1.txt")
adorno = {"/", "#", "ZZ"}
tot = ig = 0
for p in A:
    a = [(k, s) for k, ss in A[p] for s in ss if s not in adorno]
    b = [(k, s) for k, ss in B.get(p, []) for s in ss if s not in adorno]
    x, y = [s.replace("?", "") for _, s in a], [s.replace("?", "") for _, s in b]
    tot += len(x)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == "equal": ig += i2 - i1
        else: print((a[i1][0] if i1 < len(a) else "fin").ljust(8), "A:", " ".join(s for _, s in a[i1:i2]).ljust(18), "B:", " ".join(s for _, s in b[j1:j2]).ljust(18), "| antes:", " ".join(x[max(0, i1 - 3):i1]))
print(ig, "iguales de", tot)
