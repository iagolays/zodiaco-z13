"""fase 6: escítala en el Z32.

el Z32 es homofónico (29 símbolos distintos de 32) y no es un nombre, así que la medida E no vale.
pero las claves del Z408 y del Z340 dan letra a 27 y 30 de sus 32 símbolos. para cada transposición
aplicamos cada clave y puntuamos cuánto se parece el resultado a inglés (trigramas). el nulo son claves
al azar con la misma distribución de letras; corregimos por el tamaño de cada familia comparando máximos.

familias (32 = 2^5, así que caben rejillas completas):
- original y al revés
- columnas de c = 2, 4, 8, 16 y su inversa, cada una al revés
- vallas en zigzag de 3, 4 y 5 raíles, inversa, al revés
- saltos k impares (coprimos con 32) desde los 32 puntos de partida
"""
import math
import random
import sys
from collections import Counter
from pathlib import Path

from fase1_sistema import mapa
from fase3_escitala import por_columnas
from fase3c_familia_completa import valla
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
Z32 = leer_seq("z32.txt")
N = len(Z32)
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
SEMILLA = 1970


def modelo_trigramas():
    #corpus: las 10 000 palabras más comunes con peso de Zipf, más los textos en claro del Z408 y del Z340
    palabras = (RAIZ / "src" / "palabras_10000.txt").read_text().split()
    cuenta = Counter()
    for r, w in enumerate(palabras, 1):
        w = "".join(c for c in w.upper() if c.isalpha())
        peso = 1000.0 / r
        for i in range(len(w) - 2):
            cuenta[w[i:i + 3]] += peso
    for f in ("z408_plain.txt", "z340_plain.txt"):
        t = "".join(c for c in leer_seq(f).upper() if c.isalpha())
        for i in range(len(t) - 2):
            cuenta[t[i:i + 3]] += 5.0
    total = sum(cuenta.values())
    suelo = math.log(0.01 / total)
    return {k: math.log(v / total) for k, v in cuenta.items()}, suelo


TRI, SUELO = modelo_trigramas()


def puntuar(texto: str) -> float:
    #media de log-prob de los trigramas sin huecos
    v = [TRI.get(texto[i:i + 3], SUELO) for i in range(len(texto) - 2) if "?" not in texto[i:i + 3]]
    return sum(v) / len(v) if v else SUELO


def inversa(f, s):
    idx = f("".join(chr(65 + i) for i in range(len(s))))
    res = [""] * len(s)
    for pos, ch in enumerate(idx):
        res[ord(ch) - 65] = s[pos]
    return "".join(res)


def familias():
    base = {Z32: "original", Z32[::-1]: "al revés"}
    col = {}
    for c in (2, 4, 8, 16):
        for nombre, s in ((f"columnas de {c}", por_columnas(Z32, c)), (f"columnas de {c} (inversa)", inversa(lambda x: por_columnas(x, c), Z32))):
            col.setdefault(s, nombre)
            col.setdefault(s[::-1], nombre + ", al revés")
    val = {}
    for r in (3, 4, 5):
        for nombre, s in ((f"valla {r}", valla(Z32, r)), (f"valla {r} (inversa)", inversa(lambda x: valla(x, r), Z32))):
            val.setdefault(s, nombre)
            val.setdefault(s[::-1], nombre + ", al revés")
    sal = {}
    for k in range(3, N, 2):
        for j in range(N):
            s = "".join(Z32[(j + i * k) % N] for i in range(N))
            sal.setdefault(s, f"salto {k} desde {j + 1}")
    return {"original y al revés": base, "rejillas completas (columnas)": col, "vallas": val, "saltos con todos los puntos de partida": sal}


def aplicar(s, clave):
    return "".join(clave.get(c, "?") for c in s)


def main() -> None:
    claves = {n: mapa(leer_seq(f"z{n}.txt"), leer_seq(f"z{n}_plain.txt")) for n in ("408", "340")}
    fam = familias()
    rng = random.Random(SEMILLA)
    out = ["# Fase 6: escítala en el Z32", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase6_z32_escitala.py`", "",
           f"Z32: `{Z32}` (32 símbolos, 29 distintos). Puntuación = media del log-prob de los trigramas sin huecos "
           "(más alta = más parecido a inglés). Nulo: claves al azar con la misma distribución de letras que la clave real "
           f"y los mismos símbolos sin letra ({N_AZAR} por clave, semilla {SEMILLA}). «p(máx)» compara el máximo de la familia "
           "con el máximo de la misma familia con claves al azar.", "",
           f"Referencia: inglés de verdad (ventanas de 32 letras del Z408 en claro) puntúa en torno a "
           f"{sum(puntuar(t[i:i+32]) for t in [''.join(c for c in leer_seq('z408_plain.txt').upper() if c.isalpha())] for i in range(0, 360, 12)) / 30:.2f}.", ""]
    for n, clave in claves.items():
        simbolos = [c for c in set(Z32) if c in clave]
        letras = [clave[c] for c in simbolos]
        azar = []
        for _ in range(N_AZAR):
            rng.shuffle(letras)
            azar.append(dict(zip(simbolos, letras)))
        out += [f"## Clave del Z{n} ({len(simbolos)} de 29 símbolos con letra)", "",
                "| Familia | lecturas | mejor puntuación | lectura | texto | p(máx) |", "|---|---|---|---|---|---|"]
        for nf, f in fam.items():
            obs = {s: puntuar(aplicar(s, clave)) for s in f}
            s_max = max(obs, key=obs.get)
            maxs = [max(puntuar(aplicar(s, k)) for s in f) for k in azar]
            p = sum(m >= obs[s_max] for m in maxs) / len(maxs)
            out.append(f"| {nf} | {len(f)} | {obs[s_max]:.2f} | {f[s_max]} | `{aplicar(s_max, clave)}` | {p:.3f} |")
        out.append("")
    (RAIZ / "resultados" / "fase6_z32_escitala.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
