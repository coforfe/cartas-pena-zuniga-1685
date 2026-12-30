"""Trozos casi iguales en dos sitios: el signo que cambia probablemente vale lo mismo. Uso: python3 -I analisis/casi_repeticiones.py . transcripcion/copia_A_v1.txt"""
import sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
P = cc.pasajes(Path(sys.argv[1]) / sys.argv[2])
seq = [s for p in P for s in p + [None]]
n = len(seq); f = Counter(seq)
# alineamiento local de la copia consigo misma
import math
def w(s): return math.log(n / f[s]) if s else 0
vistos = []
H = {}
mejor = []
prev = [0.0] * (n + 1)
import itertools
M = [[0.0] * (n + 1) for _ in range(2)]
tb = {}
for i in range(1, n + 1):
    cur = [0.0] * (n + 1)
    for j in range(i + 1, n + 1):
        a, b = seq[i - 1], seq[j - 1]
        if a is None or b is None: continue
        m = prev[j - 1] + (w(a) if a == b else -2.2)
        d, e = prev[j] - 3.0, cur[j - 1] - 3.0
        v = max(0, m, d, e)
        cur[j] = v
        if v > 0:
            tb[i, j] = 0 if v == m else 1 if v == d else 2
            H[i, j] = v
    prev = cur
usados = set()
for (i, j), v in sorted(H.items(), key=lambda t: -t[1]):
    if v < 9.5: break
    a, b, x, y, ok = i, j, [], [], True
    while (a, b) in H:
        if (a, b) in usados: ok = False; break
        usados.add((a, b))
        t = tb[a, b]
        if t == 0: x.append(seq[a - 1]); y.append(seq[b - 1]); a -= 1; b -= 1
        elif t == 1: x.append(seq[a - 1]); y.append("~"); a -= 1
        else: x.append("~"); y.append(seq[b - 1]); b -= 1
    if not ok: continue
    x, y = x[::-1], y[::-1]
    print(round(v, 1)); print("   ", " ".join(s.ljust(4) for s in x)); print("   ", " ".join(s.ljust(4) for s in y))
