"""Primera hipótesis: cada signo vale una letra (varios signos pueden valer la misma). Ajusta la tabla para que el resultado se parezca al castellano del Quijote.

Uso:  python3 -I analisis/buscador_letras.py . control      (texto del Quijote escrito con una tabla inventada, mismo tamaño que la copia)
      python3 -I analisis/buscador_letras.py . carta
"""
import re, sys, unicodedata
from collections import Counter
from pathlib import Path
import numpy as np
from numba import njit, prange
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc

ABC = "abcdefghijlmnopqrstuxyz"
N = len(ABC)


def quijote(root):
    t = (Path(root) / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8-sig")
    t = re.split(r"\*\*\* (?:START|END) OF THE PROJECT[^\n]*", t)[1].lower()
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).replace("v", "u").replace("k", "c").replace("w", "u")
    return re.sub("[^a-z]", "", t)


def modelo(txt):
    x = np.array([ABC.index(c) for c in txt], np.int64)
    p = np.full(N, 1 / N)
    ant = None
    for k in range(1, 6):
        idx = np.zeros(len(x) - k + 1, np.int64)
        for i in range(k):
            idx = idx * N + x[i:len(x) - k + 1 + i]
        c = np.bincount(idx, minlength=N ** k).reshape(-1, N).astype(np.float64)
        base = p if k == 1 else np.tile(ant, (N, 1)) if k > 2 else np.tile(ant, (N, 1))
        a = 1.0 if k == 1 else 6.0
        ant = (c + a * base) / (c.sum(1, keepdims=True) + a)
    return np.log(ant).ravel().astype(np.float32)


@njit(fastmath=True)
def nota(x, val, L):
    f = 0.0
    for i in range(4, len(x)):
        j, ok = 0, True
        for k in range(i - 4, i + 1):
            if x[k] < 0:
                ok = False
                break
            j = j * N + val[x[k]]
        if ok:
            f += L[j]
    return f


@njit(parallel=True, fastmath=True)
def buscar(x, m, L, p1, sem, copias, pasos, T0, T1):
    n = len(x)
    out, E = np.zeros((copias, m), np.int64), np.zeros(copias)
    ac = np.cumsum(p1)
    # lista de posiciones por signo
    c = np.zeros(m + 1, np.int64)
    for s in x:
        if s >= 0:
            c[s + 1] += 1
    ini = np.cumsum(c)
    pos, w = np.zeros(ini[m], np.int64), ini.copy()
    for i in range(n):
        if x[i] >= 0:
            pos[w[x[i]]] = i
            w[x[i]] += 1
    for r in prange(copias):
        np.random.seed(sem + r)
        val = np.empty(m, np.int64)
        q = np.zeros(N)
        for s in range(m):
            val[s] = min(N - 1, np.searchsorted(ac, np.random.random()))
            q[val[s]] += ini[s + 1] - ini[s]
        tot = q.sum()
        marca, sello = np.full(n, -1, np.int64), 0
        e = nota(x, val, L)
        mej, mv = -1e18, val.copy()
        peso = 1.0
        for t in range(pasos):
            T = T0 * (T1 / T0) ** (t / pasos)
            s = np.random.randint(m)
            a = val[s]
            b = min(N - 1, np.searchsorted(ac, np.random.random()))
            s2, a2 = -1, 0
            if np.random.random() < 0.3:
                s2 = np.random.randint(m)
                a2 = val[s2]
                b = a2
            if a == b:
                continue
            d = 0.0
            for vuelta in range(2):
                if vuelta:
                    val[s] = b
                    if s2 >= 0:
                        val[s2] = a
                sello += 1
                f = 0.0
                for u in (s, s2):
                    if u < 0:
                        continue
                    for j in range(ini[u], ini[u + 1]):
                        for i in range(max(4, pos[j]), min(n, pos[j] + 5)):
                            if marca[i] != sello:
                                marca[i] = sello
                                h, ok = 0, True
                                for k in range(i - 4, i + 1):
                                    if x[k] < 0:
                                        ok = False
                                        break
                                    h = h * N + val[x[k]]
                                if ok:
                                    f += L[h]
                d += f if vuelta else -f
            # frecuencia de letras: penalización de tipo multinomial
            n1 = ini[s + 1] - ini[s]
            n2 = ini[s2 + 1] - ini[s2] if s2 >= 0 else 0
            dq = n1 - n2
            g = 0.0
            for u, dd in ((a, -dq), (b, dq)):
                esp = p1[u] * tot
                g += ((q[u] - esp) ** 2 - (q[u] + dd - esp) ** 2) / (2 * (esp + 2))
            d += peso * g
            if d >= 0 or np.random.random() < np.exp(d / T):
                q[a] -= dq
                q[b] += dq
                e += d
                if e > mej:
                    mej = e
                    mv[:] = val
            else:
                val[s] = a
                if s2 >= 0:
                    val[s2] = a2
        out[r] = mv
        E[r] = nota(x, mv, L)
    return out, E


def preparar(pas, nulos):
    """x con -1 en los cortes; los nulos se quitan; los números de tres cifras cortan."""
    x, noms, num = [], [], {}
    for p in pas:
        for s in p:
            if s in nulos:
                continue
            if re.match(r"\d{3}", s):
                x.append(-1)
                continue
            if s not in num:
                num[s] = len(noms)
                noms.append(s)
            x.append(num[s])
        x.append(-1)
    return np.array(x, np.int64), noms


if __name__ == "__main__":
    root = Path(sys.argv[1])
    txt = quijote(root)
    L = modelo(txt)
    p1 = np.array([txt.count(c) for c in ABC], float)
    p1 /= p1.sum()
    pas = cc.pasajes(root / "transcripcion/copia_A_v1.txt")
    x, noms = preparar(pas, {"7", "8", "9"})
    cuenta = np.bincount(x[x >= 0])
    print(len(x), len(noms))
    verdad = None
    if sys.argv[2] == "control":
        rng = np.random.default_rng(20285100)
        # misma cantidad de signos y mismo reparto de frecuencias, con cortes en los mismos sitios
        frag = txt[500000:500000 + len(x)]
        letras = [ABC.index(c) for c in frag]
        # reparte los signos entre letras según su frecuencia
        hom = {u: [] for u in range(N)}
        orden = np.argsort(-cuenta)
        falta = p1 * cuenta.sum()
        for s in orden:
            u = int(np.argmax(falta)); hom[u].append(int(s)); falta[u] -= cuenta[s]
        for u in hom:
            if not hom[u]:
                hom[u] = [int(rng.integers(len(noms)))]
        verdad = np.zeros(len(noms), int)
        for u in hom:
            for s in hom[u]:
                verdad[s] = u
        x = np.array([-1 if x[i] < 0 else rng.choice(hom[letras[i]], p=cuenta[hom[letras[i]]] / cuenta[hom[letras[i]]].sum()) for i in range(len(x))], np.int64)
    val, E = buscar(x, len(noms), L, p1, 20285000, 48, int(sys.argv[3]) if len(sys.argv) > 3 else 4_000_000, 6.0, 0.6)
    usable = sum(all(x[k] >= 0 for k in range(i - 4, i + 1)) for i in range(4, len(x)))
    print("nota por letra del Quijote (referencia, dentro):", round(float(L.reshape(-1)[0]) * 0 + nota(np.array([ABC.index(c) for c in txt[500000:520000]]), np.arange(N), L) / 19996, 3))
    for r in np.argsort(-E)[:4]:
        print(round(E[r] / usable, 3), "aciertos" if verdad is not None else "", round(float((val[r][x[x >= 0]] == verdad[x[x >= 0]]).mean()), 3) if verdad is not None else "")
        print("".join("|" if s < 0 else ABC[val[r][s]] for s in x))
