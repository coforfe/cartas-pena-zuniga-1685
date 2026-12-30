"""Buscador de tablas mixtas (letras, sílabas, nulos). Enfriamiento lento: en cada paso se prueban TODOS los valores de un signo y se sortea según lo bien que encajan.
La nota es la probabilidad de cada trozo según las cuatro letras anteriores (Quijote), menos el coste de repartir un valor entre varios signos."""
import re, sys
from pathlib import Path
import numpy as np
from numba import njit, prange
sys.path.insert(0, str(Path(__file__).resolve().parent))
from buscador_letras import quijote, modelo, ABC, N

CONS = "bcdfghjlmnpqrstxyz"


def unidades(vc=False, extra=(), nulo=True):
    U = list(ABC) + [c + v for c in CONS for v in "aeiou" if not (c == "q" and v != "u")]
    if vc:
        U += ["an", "en", "in", "on", "un", "as", "es", "is", "os", "us", "ar", "er", "or", "al", "el"]
    U += [e for e in extra if e not in U]
    return U + ([""] if nulo else [])


def codificar(U):
    L = np.full((len(U), 6), -1, np.int64)
    n = np.zeros(len(U), np.int64)
    for i, u in enumerate(U):
        n[i] = len(u)
        for j, c in enumerate(u):
            L[i, j] = ABC.index(c)
    return L, n


@njit
def contrib(seq, val, i, UL, Un, L5, lognulo, logs, uni):
    """Nota del trozo i según las cuatro letras anteriores."""
    u = val[seq[i]]
    if Un[u] == 0:
        return lognulo
    c = np.empty(4, np.int64)
    k, j = 3, i - 1
    while k >= 0 and j >= 0:
        s = seq[j]
        if s == -99:
            break
        if s < 0:
            c[k] = -s - 1
            k -= 1
        else:
            v = val[s]
            for z in range(Un[v] - 1, -1, -1):
                if k >= 0:
                    c[k] = UL[v, z]
                    k -= 1
        j -= 1
    f = logs[Un[u]]
    for z in range(Un[u]):
        a = UL[u, z]
        if k >= 0:                       # contexto incompleto: letra suelta
            f += uni[a]
            for y in range(k, 3):
                c[y] = c[y + 1] if y + 1 <= 3 else c[y]
            c[3] = a
            k -= 1
        else:
            f += L5[(((c[0] * N + c[1]) * N + c[2]) * N + c[3]) * N + a]
            c[0], c[1], c[2], c[3] = c[1], c[2], c[3], a
    return f


@njit
def total(seq, val, kk, qq, UL, Un, L5, lognulo, logs, uni):
    f = 0.0
    for i in range(len(seq)):
        if seq[i] >= 0:
            f += contrib(seq, val, i, UL, Un, L5, lognulo, logs, uni)
    for u in range(len(kk)):
        if kk[u] > 0:
            f -= qq[u] * np.log(kk[u])
    return f


@njit
def una(seq, m, fijo, UL, Un, L5, lognulo, logs, uni, p0, sem, vueltas, T0, T1):
    np.random.seed(sem)
    n, V = len(seq), len(Un)
    r = np.zeros(m, np.int64)
    for s in seq:
        if s >= 0:
            r[s] += 1
    # posiciones afectadas por cada signo: él y los cinco trozos siguientes
    ini = np.zeros(m + 1, np.int64)
    marca = np.full(n, -1, np.int64)
    af = np.empty(n * 6, np.int64)
    w = 0
    for s in range(m):
        for i in range(n):
            if seq[i] == s:
                for j in range(i, min(n, i + 6)):
                    if seq[j] == -99:
                        break
                    if seq[j] >= 0 and marca[j] != s:
                        marca[j] = s
                        af[w] = j
                        w += 1
        ini[s + 1] = w
    ac = np.cumsum(p0)
    val = np.empty(m, np.int64)
    kk, qq = np.zeros(V, np.int64), np.zeros(V, np.int64)
    for s in range(m):
        val[s] = fijo[s] if fijo[s] >= 0 else min(V - 1, np.searchsorted(ac, np.random.random()))
        kk[val[s]] += 1
        qq[val[s]] += r[s]
    libres = np.array([s for s in range(m) if fijo[s] < 0])
    mejor, mv = -1e18, val.copy()
    e = np.empty(V)
    for t in range(vueltas):
        T = T0 * (T1 / T0) ** (t / max(1, vueltas - 1))
        for _ in range(len(libres)):
            s = libres[np.random.randint(len(libres))]
            a = val[s]
            kk[a] -= 1
            qq[a] -= r[s]
            mx = -1e18
            for u in range(V):
                val[s] = u
                f = 0.0
                for z in range(ini[s], ini[s + 1]):
                    f += contrib(seq, val, af[z], UL, Un, L5, lognulo, logs, uni)
                f -= (qq[u] + r[s]) * np.log(kk[u] + 1)
                if kk[u] > 0:
                    f += qq[u] * np.log(kk[u])
                e[u] = f
                if f > mx:
                    mx = f
            su = 0.0
            for u in range(V):
                e[u] = np.exp((e[u] - mx) / T)
                su += e[u]
            x, b = np.random.random() * su, 0
            while b < V - 1 and x > e[b]:
                x -= e[b]
                b += 1
            val[s] = b
            kk[b] += 1
            qq[b] += r[s]
        if T < 1.6 or t == vueltas - 1:
            f = total(seq, val, kk, qq, UL, Un, L5, lognulo, logs, uni)
            if f > mejor:
                mejor = f
                mv[:] = val
    return mejor, mv


@njit(parallel=True)
def varias(seq, m, fijo, UL, Un, L5, lognulo, logs, uni, p0, sem, A, vueltas, T0, T1):
    E, W = np.empty(A), np.empty((A, m), np.int64)
    for a in prange(A):
        E[a], W[a] = una(seq, m, fijo, UL, Un, L5, lognulo, logs, uni, p0, sem + a, vueltas, T0, T1)
    return E, W


class Lengua:
    def __init__(self, root, U, pnulo=0.03):
        self.txt = quijote(root); self.L5 = modelo(self.txt)
        self.U = U; self.num = {u: i for i, u in enumerate(U)}
        self.UL, self.Un = codificar(U)
        self.uni = np.log(np.array([self.txt.count(c) for c in ABC]) / len(self.txt))
        self.lognulo = float(np.log(pnulo))
        self.logs = np.log(np.array([1, 0.5, 0.6, 0.5, 0.5, 0.5, 0.5]))
        p = np.array([max(1, self.txt.count(u)) if u else pnulo * len(self.txt) for u in U], float)
        self.p0 = p / p.sum()

    def buscar(self, seq, m, fijo, sem, A, vueltas, T0=9.0, T1=0.8):
        E, W = varias(seq, m, fijo, self.UL, self.Un, self.L5, self.lognulo, self.logs, self.uni, self.p0, sem, A, vueltas, T0, T1)
        o = np.argsort(-E)
        return E[o], W[o]

    def nota(self, seq, val):
        r = np.bincount(seq[seq >= 0], minlength=len(val))
        k, q = np.bincount(val, minlength=len(self.U)), np.bincount(val, weights=r, minlength=len(self.U)).astype(np.int64)
        return total(seq, val, k, q, self.UL, self.Un, self.L5, self.lognulo, self.logs, self.uni)
