"""Dibujo esquemático: un mismo número con cuatro marcas, y otras tres clases de signo. En español y en inglés.   python3 -I analisis/figura_signos.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve() / "docs/img"; R.mkdir(parents=True, exist_ok=True)
A, N, K = "#1f3a5f", "#b3541e", "#111"
# base, marca, valor, rótulo en español, rótulo en inglés
S = [("3", "", "ci", "sin marca", "no mark"), ("3", "-", "hi", "tachado", "struck through"), ("3", "=", "pi", "raya encima", "stroke above"), ("3", ".", "fi", "punto detrás", "dot after"),
     ("m", "", "s", "letra", "letter"), ("ba", "", "za", "sílaba", "syllable"), ("215", "", "Rey", "palabra", "word")]
for k, f in ((0, "signos.svg"), (1, "signs.svg")):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 230" width="900" height="230" font-family="Georgia, \'Times New Roman\', serif" role="img" aria-label="3 = ci; 3 '
         + ("tachado = hi; 3 con raya encima = pi; 3 con punto = fi; m = s; ba = za; 215 = Rey" if k == 0 else "struck through = hi; 3 with a stroke above = pi; 3 with a dot = fi; m = s; ba = za; 215 = Rey, the King") + '">',
         '<rect width="900" height="230" rx="10" fill="#fbf7ee"/>', '<g text-anchor="middle">']
    for i, (b, m, v, es, en) in enumerate(S):
        x = 72 + i * 126; c = f'stroke="{N}" stroke-width="4" stroke-linecap="round" fill="none"'
        o.append(f'<text x="{x}" y="105" font-size="56" fill="{A}">{b}</text>')
        if m == "-": o.append(f'<path d="M{x-24} 88 h48" {c}/>')
        if m == "=": o.append(f'<path d="M{x-20} 52 h40" {c}/>')
        if m == ".": o.append(f'<circle cx="{x+24}" cy="102" r="4.5" fill="{N}"/>')
        o += [f'<text x="{x}" y="146" font-size="15" fill="{N}">{es if k == 0 else en}</text>', f'<text x="{x}" y="198" font-size="32" fill="{K}">{v}</text>']
    (R / f).write_text("\n".join(o + ["</g></svg>"]) + "\n", encoding="utf-8")
