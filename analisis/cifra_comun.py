"""Lee la copia y separa la parte apartada."""
from pathlib import Path
APARTADO = {f"12.1.{i}" for i in range(1, 12)}


def leer(ruta, apartado=False):
    """Lista de (renglón, signos). Por defecto, sin la parte apartada."""
    out = []
    for l in Path(ruta).read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("# "):
            continue
        r, s = l.split("\t")
        if (r in APARTADO) == apartado:
            out.append((r, s.replace("?", "").split()))
    return out


def pasajes(ruta, apartado=False):
    """Pasajes seguidos de cifra, cortados en el texto claro (/) y en los adornos (#, ZZ)."""
    out, act = [], []
    for _, ss in leer(ruta, apartado):
        for s in ss:
            if s in ("/", "#", "ZZ"):
                if act:
                    out.append(act)
                act = []
            else:
                act.append(s)
    return out + ([act] if act else [])
