"""Prueba de la tabla cerrada en el pasaje apartado. Uso: python3 -I analisis/prueba_apartado.py . fase   (fase: calibrar | comprobar)
calibrar: mide solo el resto de las cartas y las tablas barajadas. comprobar: abre el apartado."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
from buscador_letras import quijote, modelo, ABC, N
import tabla_1685 as tab
SEED = 20285101
root = Path(sys.argv[1])
L = modelo(quijote(root)).astype(float)


def nota(pas, T):
    """Media del logaritmo de la probabilidad por letra. Los signos de tres cifras cortan; un signo sin valor cuenta como corte."""
    f, n = 0.0, 0
    for p in pas:
        for trozo in "".join(T.get(s, "|") if not (len(s) > 2 and s[:3].isdigit()) else "|" for s in p if s not in ("7", "8", "9")).split("|"):
            x = [ABC.index(c) for c in trozo.replace("v", "u")]
            for i in range(4, len(x)):
                j = 0
                for k in x[i - 4:i + 1]: j = j * N + k
                f += L[j]; n += 1
    return f / max(n, 1), n


def barajada(rng):
    """Mismos signos y mismos valores: se cambian de sitio las consonantes de las filas y las letras."""
    T = dict(tab.T)
    fs = [(k.split(), v.split()) for k, v in tab.FILAS.items()]
    p = rng.permutation(len(fs))
    for (vs, ss), j in zip(fs, p):
        for i, s in enumerate(ss): T[s] = fs[j][0][min(i, len(fs[j][0]) - 1)]
    for d in (tab.LISO, tab.ACENTO, tab.RAYA):
        k = list(d); q = rng.permutation(len(k))
        for a, b in zip(k, q): T[a] = d[k[b]]
    return T

copia = root / "transcripcion/copia_A_v1.txt"
rng = np.random.default_rng(SEED)
abierto = sys.argv[2] == "comprobar"
P = cc.pasajes(copia, apartado=abierto)
v, n = nota(P, tab.T)
azar = np.array([nota(P, barajada(rng))[0] for _ in range(1000)])
r = {"fase": sys.argv[2], "nota_tabla": round(v, 3), "letras": n, "barajadas_media": round(float(azar.mean()), 3), "barajadas_mejor": round(float(azar.max()), 3), "barajadas_que_igualan": int((azar >= v).sum())}
print(r)
(root / f"resultados/prueba_apartado_{sys.argv[2]}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
