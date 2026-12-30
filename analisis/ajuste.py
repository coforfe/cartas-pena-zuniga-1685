"""Uso: python3 -I analisis/ajuste.py . semilla rondas"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta, buscador_amplio as ba
root, sem, rondas = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
M = carta.modelo(carta.palabras(root))
x, noms, sab = carta.montar(root, M)
print(len(x), "con el claro;", len(noms) - 26, "signos")
v, t = ba.buscar(x, M, sem, arranques=12, rondas=rondas, sabido=sab)
print(np.round(v, 4))
for i in range(3):
    print(i, round(float(v[i]), 4)); print(carta.leer_con(root, {noms[s]: M["U"][t[i][s]] for s in range(len(noms))}))
cif = np.array([not n.startswith("claro") for n in noms])[x]
print("acuerdo entre las mejores:", [round(float(np.array([M["U"][a] == M["U"][b] for a, b in zip(t[0], t[j])])[x][cif].mean()), 2) for j in range(1, 6)])
