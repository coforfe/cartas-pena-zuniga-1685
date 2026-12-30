"""Uso: python3 -I analisis/recuento.py . transcripcion/copia_A_v1.txt"""
import re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
P = cc.pasajes(Path(sys.argv[1]) / sys.argv[2])
S = [s for p in P for s in p]
c = Counter(S)
print(len(S), "signos,", len(c), "distintos,", len(P), "pasajes")
g = defaultdict(list)
for s, n in sorted(c.items()):
    b = re.sub(r"[=\-.^]$", "", s); g[b].append(f"{s}:{n}")
for b in sorted(g, key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0, x)):
    print(b.ljust(5), "  ".join(g[b]))
for k in (2, 3, 4, 5):
    r = Counter(tuple(p[i:i + k]) for p in P for i in range(len(p) - k + 1))
    print(k, [(" ".join(x), n) for x, n in r.most_common(45) if n > (2 if k == 2 else 1)])
