"""fase 6b: robustez del resultado de las vallas en el Z32 (otras puntuaciones y control con trozos del Z340)."""
import sys, math, random
sys.path.insert(0, "/home/iagoleis/Proyectos/zodiaco/z13/src")
from collections import Counter
from pathlib import Path
import fase6_z32_escitala as f6
from fase1_sistema import mapa
from modelo import leer_seq

RAIZ = Path("/home/iagoleis/Proyectos/zodiaco/z13")
palabras = (RAIZ / "src" / "palabras_10000.txt").read_text().split()

def modelo(n, con_zodiac=True):
    c = Counter()
    for r, w in enumerate(palabras, 1):
        w = "".join(x for x in w.upper() if x.isalpha())
        for i in range(len(w) - n + 1):
            c[w[i:i+n]] += 1000.0 / r
    if con_zodiac:
        for f in ("z408_plain.txt", "z340_plain.txt"):
            t = "".join(x for x in leer_seq(f).upper() if x.isalpha())
            for i in range(len(t) - n + 1):
                c[t[i:i+n]] += 5.0
    tot = sum(c.values())
    return {k: math.log(v / tot) for k, v in c.items()}, math.log(0.01 / tot), n

def punt(t, M):
    tab, suelo, n = M
    v = [tab.get(t[i:i+n], suelo) for i in range(len(t) - n + 1) if "?" not in t[i:i+n]]
    return sum(v) / len(v) if v else suelo

def p_familia(z, fam, clave, M, nazar, rng):
    ap = lambda s, k: "".join(k.get(c, "?") for c in s)
    obs = max(punt(ap(s, clave), M) for s in fam)
    sim = [c for c in set(z) if c in clave]; let = [clave[c] for c in sim]
    cnt = 0
    for _ in range(nazar):
        rng.shuffle(let); k = dict(zip(sim, let))
        cnt += max(punt(ap(s, k), M) for s in fam) >= obs
    return cnt / nazar

k408 = mapa(leer_seq("z408.txt"), leer_seq("z408_plain.txt"))
vallas = f6.familias()["vallas"]
rng = random.Random(7)
print("== robustez: vallas del Z32 con clave del Z408 ==")
for nombre, M in [("bigramas", modelo(2)), ("trigramas", modelo(3)), ("trigramas sin textos del Zodiaco", modelo(3, False)), ("cuatrigramas", modelo(4))]:
    print(f"{nombre}: p = {p_familia(f6.Z32, vallas, k408, M, 3000, rng):.4f}")

#control: trozos de 32 símbolos del Z340 cifrado, donde no hay valla, con la clave del Z408
print("== control: trozos del Z340 con clave del Z408, familia de vallas (trigramas) ==")
z340 = leer_seq("z340.txt"); M = modelo(3)
ps = []
for ini in range(0, 340 - 32, 10):
    z = z340[ini:ini+32]
    f6.Z32 = z
    fam = f6.familias()["vallas"]
    ps.append(p_familia(z, fam, k408, M, 500, rng))
print(f"{len(ps)} trozos; p mínima {min(ps):.3f}; trozos con p <= 0.004: {sum(p <= 0.004 for p in ps)}; con p <= 0.02: {sum(p <= 0.02 for p in ps)}")
