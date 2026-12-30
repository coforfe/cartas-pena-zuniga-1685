"""Hipótesis de filas: los números van de cinco en cinco (1-5, 10-14, 20-24, 30-34), con la misma marca, y valen una consonante con a, e, i, o, u.
Los demás signos (letras sueltas, 6, 15, 25, 35, 45, sílabas escritas) quedan libres.
Uso: python3 -I analisis/buscador_filas.py . semilla arranques vueltas modo   (modo: orden | barajado | vocales)"""
import re, sys
from pathlib import Path
import numpy as np
from numba import njit, prange
sys.path.insert(0, str(Path(__file__).resolve().parent))
import buscador_silabas as bs, carta
from control_silabas import esqueleto
from buscador_silabas import contrib, total

INI = list("bcdfghjlmnpqrstxyz") + ["ch", "ll", "br", "cr", "dr", "fr", "gr", "pr", "tr", "bl", "cl", "fl", "gl", "pl", "qu", "gu", ""]


def fila_de(s):
    m = re.fullmatch(r"(\d{1,2})([=\-.]?)", s)
    if not m: return None
    n = int(m[1])
    if 1 <= n <= 5: return ("0" + m[2], n - 1)
    if n in (10, 11, 12, 13, 14, 20, 21, 22, 23, 24, 30, 31, 32, 33, 34): return (m[1][0] + m[2], n % 10)
    return None


@njit
def una(seq, m, gr, col, ng, fijo, RV, UL, Un, L5, lognulo, logs, uni, p0, sem, vueltas, T0, T1):
    """gr[s] = fila del signo o -1. Se mueve un signo libre o una fila entera."""
    np.random.seed(sem)
    n, V, F = len(seq), len(Un), len(RV)
    r = np.zeros(m, np.int64)
    for s in seq:
        if s >= 0: r[s] += 1
    libres = np.array([s for s in range(m) if gr[s] < 0 and fijo[s] < 0])
    nb = len(libres) + ng                                   # bloques: signos libres y filas
    mie = np.full((nb, 5), -1, np.int64)
    for b in range(len(libres)): mie[b, 0] = libres[b]
    for s in range(m):
        if gr[s] >= 0: mie[len(libres) + gr[s], col[s]] = s
    ini = np.zeros(nb + 1, np.int64)
    marca = np.full(n, -1, np.int64)
    af = np.empty(n * 12, np.int64)
    w = 0
    for b in range(nb):
        for i in range(n):
            es = False
            for z in range(5):
                if mie[b, z] >= 0 and seq[i] == mie[b, z]: es = True
            if es:
                for j in range(i, min(n, i + 6)):
                    if seq[j] == -99: break
                    if seq[j] >= 0 and marca[j] != b:
                        marca[j] = b
                        af[w] = j
                        w += 1
        ini[b + 1] = w
    ac = np.cumsum(p0)
    val, fil = np.empty(m, np.int64), np.empty(ng, np.int64)
    for g in range(ng): fil[g] = np.random.randint(F)
    for s in range(m):
        val[s] = fijo[s] if fijo[s] >= 0 else RV[fil[gr[s]], col[s]] if gr[s] >= 0 else min(V - 1, np.searchsorted(ac, np.random.random()))
    kk, qq = np.zeros(V, np.int64), np.zeros(V, np.int64)
    for s in range(m):
        kk[val[s]] += 1
        qq[val[s]] += r[s]
    mejor, mv, mf = -1e18, val.copy(), fil.copy()
    e = np.empty(max(V, F))
    for t in range(vueltas):
        T = T0 * (T1 / T0) ** (t / max(1, vueltas - 1))
        for _ in range(nb):
            b = np.random.randint(nb)
            esfila = b >= len(libres)
            K = F if esfila else V
            for z in range(5):
                s = mie[b, z]
                if s >= 0:
                    kk[val[s]] -= 1
                    qq[val[s]] -= r[s]
            mx = -1e18
            for u in range(K):
                f = 0.0
                for z in range(5):
                    s = mie[b, z]
                    if s >= 0: val[s] = RV[u, z] if esfila else u
                for z in range(ini[b], ini[b + 1]):
                    f += contrib(seq, val, af[z], UL, Un, L5, lognulo, logs, uni)
                for z in range(5):
                    s = mie[b, z]
                    if s >= 0:
                        v = val[s]
                        f -= (qq[v] + r[s]) * np.log(kk[v] + 1)
                        if kk[v] > 0: f += qq[v] * np.log(kk[v])
                e[u] = f
                mx = max(mx, f)
            su = 0.0
            for u in range(K):
                e[u] = np.exp((e[u] - mx) / T)
                su += e[u]
            x, c = np.random.random() * su, 0
            while c < K - 1 and x > e[c]:
                x -= e[c]
                c += 1
            if esfila: fil[b - len(libres)] = c
            for z in range(5):
                s = mie[b, z]
                if s >= 0:
                    val[s] = RV[c, z] if esfila else c
                    kk[val[s]] += 1
                    qq[val[s]] += r[s]
        if T < 1.8 or t == vueltas - 1:
            f = total(seq, val, kk, qq, UL, Un, L5, lognulo, logs, uni)
            if f > mejor:
                mejor = f
                mv[:] = val
                mf[:] = fil
    return mejor, mv, mf


@njit(parallel=True)
def varias(seq, m, gr, col, ng, fijo, RV, UL, Un, L5, lognulo, logs, uni, p0, sem, A, vueltas, T0, T1):
    E, W, Fi = np.empty(A), np.empty((A, m), np.int64), np.empty((A, ng), np.int64)
    for a in prange(A):
        E[a], W[a], Fi[a] = una(seq, m, gr[a], col[a], ng, fijo, RV, UL, Un, L5, lognulo, logs, uni, p0, sem + a, vueltas, T0, T1)
    return E, W, Fi


def preparar(root, extra=(), vc=False):
    U = bs.unidades(vc=vc, extra=[c + v for c in INI for v in "aeiou"] + list(extra))
    G = bs.Lengua(root, U)
    # valores posibles de un signo libre: letras y sílabas corrientes; los grupos largos solo por filas
    for i, u in enumerate(U):
        if len(u) > 2: G.p0[i] *= 0.1
    G.p0 /= G.p0.sum()
    G.RV = np.array([[G.num[c + v] for v in "aeiou"] for c in INI])
    return G


def montar(root, unir=()):
    jefe = {s: g[0] for g in unir for s in g}
    esq = [jefe.get(s, s) if isinstance(s, str) else s for s in esqueleto(root)]
    noms = list(dict.fromkeys(s for s in esq if isinstance(s, str)))
    num = {s: i for i, s in enumerate(noms)}
    return np.array([num[s] if isinstance(s, str) else s for s in esq], np.int64), noms


if __name__ == "__main__":
    root, sem, A, vueltas, modo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    G = preparar(root)
    seq, noms = montar(root)
    m = len(noms)
    fl = [fila_de(s) for s in noms]
    claves = sorted({f[0] for f in fl if f})
    gr, col = np.full((A, m), -1), np.zeros((A, m), int)
    en = [i for i, f in enumerate(fl) if f]
    rng = np.random.default_rng(sem)
    ordenes = []
    for a in range(A):
        sitios = [(claves.index(fl[i][0]), fl[i][1]) for i in en]
        if modo == "barajado": sitios = [sitios[j] for j in rng.permutation(len(sitios))]
        p = list(range(5))
        if modo == "vocales":
            while p == list(range(5)): p = rng.permutation(5).tolist()
        ordenes.append("".join("aeiou"[j] for j in p))
        for i, (g, c) in zip(en, sitios): gr[a, i], col[a, i] = g, p[c]
    E, W, F = varias(seq, m, gr, col, len(claves), np.full(m, -1), G.RV, G.UL, G.Un, G.L5, G.lognulo, G.logs, G.uni, G.p0, sem, A, vueltas, 12.0, 0.8)
    o = np.argsort(-E)
    print(modo, np.round(E[o], 1), [ordenes[i] for i in o] if modo == "vocales" else "", flush=True)
    if modo == "orden":
        for i in o[:2]:
            print(round(E[i], 1), {c: INI[F[i][g]] for g, c in enumerate(claves)})
            print({noms[s]: G.U[W[i][s]] for s in range(m) if not fl[s]})
            print(carta.leer_con(root, {noms[s]: G.U[W[i][s]] for s in range(m)}))
