"""Escribe transcripcion/consenso_v1.txt: la copia A con los cinco cambios decididos al volver a mirar los sitios en que difiere de la copia B. Uso: python3 -I analisis/hacer_consenso.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]) / "transcripcion"
# (renglón, lugar contando desde 1): (antes, ahora, motivo)
CAMBIOS = {("10.4.2", 12): ("J", "J", "A dudaba («J?»); la foto ampliada da J, como en B"),
           ("10.4.4", 2): ("3", "J", "la foto ampliada da J, como en B («viera»)"),
           ("11.4.12", 6): ("J", "s", "la foto ampliada da una ese pequeña; B dudaba («s?»)"),
           ("12.1.10", 14): ("14-", "14", "la foto ampliada no enseña la raya; B dudaba («14?»); «buen»"),
           ("12.1.11", 1): ("4", "t", "la foto ampliada da t, como en B («t?»)")}
MANTIENE = "12.1.3 «6=» (B 6-) · 12.1.5 «32-» (B 38-?; el trazo admite 32 y 38, y ningún otro número pasa de 35, salvo 45 y 55) · 12.1.8 «x^» (B x?; el signo está emborronado encima, como anulado) · 12.2.3 «6=» (B 6=.?) · 12.3.2 «t-» (B t)"
out = ["# Consenso v1, 2026-12-30: la copia A con los cambios de abajo. Las copias A y B no se tocan. Lo escribe analisis/hacer_consenso.py.",
       "# Copias iguales en 874 de 883 signos, sin contar adornos (analisis/comparar.py).", "# Cambios: renglón · lugar · antes → ahora · motivo"]
out += [f"#   {r} · {i} · {a} → {b} · {m}" for (r, i), (a, b, m) in CAMBIOS.items()] + ["# Se mantiene A en: " + MANTIENE]
for l in (R / "copia_A_v1.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("# D."): out.append(l)
    if not l or l.startswith("# "): continue
    r, s = l.split("\t"); s = s.replace("?", "").split()
    for (rr, i), (a, b, _) in CAMBIOS.items():
        if rr == r:
            assert s[i - 1] == a, (rr, i, s); s[i - 1] = b
    out.append(r + "\t" + " ".join(s))
(R / "consenso_v1.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
