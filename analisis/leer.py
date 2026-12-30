"""Lee la copia con una tabla. Uso: python3 -I analisis/leer.py . tabla_modulo copia [apartado]"""
import importlib, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta
T = importlib.import_module(sys.argv[2]).T
ap = len(sys.argv) > 4
print(carta.leer_con(sys.argv[1], T, sys.argv[3], ap))
if not ap:
    c = defaultdict(list)
    tok = [(r, s) for r, ss in carta.cc.leer(Path(sys.argv[1]) / sys.argv[3]) for s in ss]
    for i, (r, s) in enumerate(tok):
        if s not in T and s not in carta.NULOS and s != "/":
            f = lambda k: "".join(T.get(x, "<" + x + ">") for _, x in tok[max(0, k[0]):k[1]])
            c[s].append(r + ": " + f((i - 7, i)) + " [" + s + "] " + f((i + 1, i + 8)))
    for s in sorted(c): print("\n".join(c[s]))
