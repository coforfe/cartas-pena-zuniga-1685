"""Control: un trozo del Quijote escrito con una tabla inventada de letras (con variantes) y sílabas, con tantos signos como la copia y los mismos cortes en claro.
Uso: python3 -I analisis/control.py . semilla rondas parte_silabas arranques"""
import re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta, buscador_amplio as ba


def fabricar(root, M, pal, sem, parte, distintos=115):
    rng = np.random.default_rng(sem)
    x0, noms, sab0 = carta.montar(root, M)
    cif = np.array([not n.startswith("claro") for n in noms])[x0]
    n = int(cif.sum())
    i = int(rng.integers(0, len(pal) - 6000))
    t = "".join(pal[i:i + 3000])
    sil = [c + v for c in ba.CON for v in ba.VOC]
    usa = {s for s in sil if rng.random() < parte}
    tro, j = [], 0
    while len(tro) < n:
        s = t[j:j + 2]
        if s in usa: tro.append(s); j += 2
        else: tro.append(t[j]); j += 1
    from collections import Counter
    c = Counter(tro)
    k = {u: 1 for u in c}
    while sum(k.values()) < distintos:                       # más variantes a lo más usado
        u = max(sorted(c), key=lambda u: c[u] / k[u]); k[u] += 1
    ini, m = {}, 0
    for u in sorted(c): ini[u] = m; m += k[u]
    y, sab, ver, nn = [], {}, {}, {}
    def num(z):
        return nn.setdefault(z, len(nn))
    it = iter(tro); x = []
    for a, es in zip(x0, cif):
        if es:
            u = next(it); s = num(("s", ini[u] + int(rng.integers(k[u])))); ver[s] = u; sab[s] = -1
        else:
            s = num(("c", int(a))); sab[s] = int(sab0[a]); ver[s] = None
        x.append(s)
    return np.array(x, np.int64), np.array([sab[i] for i in range(len(nn))], np.int64), [ver[i] for i in range(len(nn))]


if __name__ == "__main__":
    root, sem, rondas, parte, arr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    pal = carta.palabras(root); M = carta.modelo(pal)
    x, sab, ver = fabricar(root, M, pal, sem, parte)
    v, t = ba.buscar(x, M, sem, arranques=arr, rondas=rondas, sabido=sab)
    cif = np.array([a is not None for a in ver])[x]
    for i in range(3):
        ok = np.array([M["U"][a] == b for a, b in zip(t[i], ver)])
        print("sem", sem, "parte", parte, "nota", round(float(v[i]), 4), "aciertos", round(float(ok[x][cif].mean()), 3))
    val = np.array([M["num"].get(u, 0) if u is not None else s for u, s in zip(ver, sab)])
    k, q = np.bincount(val, minlength=len(M["U"])), np.bincount(val[x], minlength=len(M["U"]))
    print("   nota de la verdad", round(float(ba.total(x, val, k, q, M["P"], M["lon"], M["cod"], ba.POT) / len(x)), 4))
