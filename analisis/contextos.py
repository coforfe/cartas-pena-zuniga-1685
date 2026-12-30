"""Qué va antes y después de cada signo frecuente, con los signos ya unidos. Uso: python3 -I analisis/contextos.py . copia minimo"""
import sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
U = {"a^": "t", "e^": "z", "k^": "q", "y-": "6"}
P = [[U.get(s, s) for s in p if s not in ("7", "8", "9")] for p in cc.pasajes(Path(sys.argv[1]) / sys.argv[2])]
A, D, c = defaultdict(Counter), defaultdict(Counter), Counter()
for p in P:
    c.update(p)
    for a, b in zip(p, p[1:]):
        D[a][b] += 1; A[b][a] += 1
for s, n in c.most_common():
    if n < int(sys.argv[3]): break
    f = lambda C: " ".join(f"{a}:{k}" if k > 1 else a for a, k in C.most_common())
    print(f"{s} ({n})\n   antes:   {f(A[s])}\n   después: {f(D[s])}")
