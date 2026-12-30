"""Búsqueda con signos unidos y valores fijados. Uso: python3 -I analisis/ajuste2.py . semilla rondas arranques "t a^;z e^;J y^" "t=e,4=qu" [muestras]"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta, buscador_amplio as ba
root, sem, rondas, arr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
grupos = [g.split() for g in sys.argv[5].split(";") if g.strip()]
fijos = dict(p.split("=>") for p in sys.argv[6].split(",") if p) if len(sys.argv) > 6 else {}
muestras = int(sys.argv[7]) if len(sys.argv) > 7 else 1
nw = int(sys.argv[8]) if len(sys.argv) > 8 else 250
cvc = int(sys.argv[9]) if len(sys.argv) > 9 else 80
M = carta.modelo(carta.palabras(root), nword=nw, ncvc=cvc)
x, noms, sab = carta.montar(root, M, extra=fijos)
jefe = {s: g[0] for g in grupos for s in g}
nuevo, num, sab2 = [], {}, []
for i in x:
    n = jefe.get(noms[i], noms[i])
    if n not in num:
        num[n] = len(num); sab2.append(-1)
    sab2[num[n]] = max(sab2[num[n]], sab[i]); nuevo.append(num[n])
y, sab2 = np.array(nuevo), np.array(sab2)
v, t = ba.buscar(y, M, sem, arranques=arr, rondas=rondas, sabido=sab2)
print("signos", len(num) - 26, "notas", np.round(v, 4))
for i in range(muestras):
    tab = {n: M["U"][t[i][num[jefe.get(n, n)]]] for n in noms}
    print(i, round(float(v[i]), 4)); print(carta.leer_con(root, tab))
cif = np.array([not n.startswith("claro") for n in num])[y]
print("acuerdo:", [round(float(np.array([M["U"][a] == M["U"][b] for a, b in zip(t[0], t[j])])[y][cif].mean()), 2) for j in range(1, arr)])
