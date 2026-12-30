"""Control del buscador de sílabas. Uso: python3 -I analisis/control_silabas.py . semilla parte_silabas unir(0/1) arranques vueltas"""
import sys, time
from collections import Counter
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import buscador_silabas as bs, carta

def esqueleto(root):
    """La copia con el claro alrededor: signos como texto, letras fijas como números negativos, -99 en los cortes."""
    out = []
    for r, ss in carta.cc.leer(Path(root) / "transcripcion/copia_A_v1.txt"):
        if r in carta.ANTES:
            out.append(-99); out += [-(bs.ABC.index(c) + 1) for c in carta.llano(carta.ANTES[r]).replace("k", "c").replace("w", "u")]
        for s in ss:
            if s == "/":
                if r in carta.DENTRO: out += [-(bs.ABC.index(c) + 1) for c in carta.llano(carta.DENTRO[r])]
            elif s in carta.NULOS: continue
            elif len(s) > 2 and s[:3].isdigit(): out.append(-99)
            else: out.append(s)
    return out

if __name__ == "__main__":
    root, sem, parte, unir, A, vueltas = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    U = bs.unidades(); G = bs.Lengua(root, U)
    esq = esqueleto(root); n = sum(isinstance(s, str) for s in esq)
    rng = np.random.default_rng(sem)
    i = int(rng.integers(0, len(G.txt) - 5000)); t = G.txt[i:i + 4000]
    usa = {u for u in U if len(u) == 2 and rng.random() < parte}
    tro, j = [], 0
    while len(tro) < n:
        if t[j:j + 2] in usa: tro.append(t[j:j + 2]); j += 2
        else: tro.append(t[j]); j += 1
    c = Counter(tro); k = {u: 1 for u in c}
    while sum(k.values()) < 115:
        u = max(sorted(c), key=lambda u: c[u] / k[u]); k[u] += 1
    # si unir: los dos signos más usados de cuatro letras ya se saben iguales (como en la carta)
    it, num, ver, seq = iter(tro), {}, [], []
    juntas = [u for u, _ in c.most_common() if k[u] > 1][:4] if unir else []
    for s in esq:
        if isinstance(s, str):
            u = next(it); h = int(rng.integers(k[u]))
            if u in juntas and h == 1: h = 0
            if (u, h) not in num: num[u, h] = len(num); ver.append(u)
            seq.append(num[u, h])
        else: seq.append(s)
    seq = np.array(seq); ver_i = np.array([G.num[u] for u in ver]); m = len(ver)
    fijo = np.full(m, -1)
    if unir:
        for (u, h), z in num.items():
            if u in ("e", "qu") and h == 0: fijo[z] = G.num[u]
    t0 = time.time(); E, W = G.buscar(seq, m, fijo, sem, A, vueltas)
    y = seq[seq >= 0]
    print(f"sem {sem} parte {parte} unir {unir} signos {m} verdad {G.nota(seq, ver_i):.1f} | " + " ".join(f"{e:.1f}/{(w[y] == ver_i[y]).mean():.2f}" for e, w in zip(E, W)) + f" | {time.time() - t0:.0f}s", flush=True)
