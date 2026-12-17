"""fase 3: ¿y si el Z13 lleva además una transposición tipo escítala?

una escítala (tira enrollada en un bastón) es una transposición: no cambia los símbolos, solo el orden.
probamos todas las reordenaciones "de escítala" de 13 símbolos y, para cada una, cuántas personas reales
encajarían con sustitución simple (mismo cálculo que la fase 2b):

- salto de k en k módulo 13 (tira que da vueltas a un bastón; con 13 primo recorre todo), k = 2..12
- columnas: escribir en filas de c símbolos y leer por columnas (escítala clásica), c = 2..6, y la operación inversa
- cada una, también leída al revés

aviso de comparaciones múltiples: se prueban ~50 lecturas, así que un resultado "bueno" en una sola no vale
salvo que destaque mucho sobre las demás.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
Z13 = leer_seq("z13.txt")
N = len(Z13)


def por_columnas(s: str, c: int) -> str:
    filas = [s[i:i + c] for i in range(0, len(s), c)]
    return "".join("".join(f[j] for f in filas if j < len(f)) for j in range(c))


def inversa_columnas(s: str, c: int) -> str:
    #la permutación inversa de por_columnas
    idx = por_columnas("".join(chr(65 + i) for i in range(len(s))), c)
    res = [""] * len(s)
    for pos, ch in enumerate(idx):
        res[ord(ch) - 65] = s[pos]
    return "".join(res)


def lecturas() -> dict[str, str]:
    out = {"original": Z13}
    for k in range(2, N):
        out[f"salto {k} (mód 13)"] = "".join(Z13[(i * k) % N] for i in range(N))
    for c in range(2, 7):
        out[f"columnas de {c}"] = por_columnas(Z13, c)
        out[f"columnas de {c} (inversa)"] = inversa_columnas(Z13, c)
    for nombre, s in list(out.items()):
        out[nombre + ", al revés"] = s[::-1]
    #quitamos duplicados (algunas reordenaciones coinciden)
    vistos, unicas = set(), {}
    for nombre, s in out.items():
        if s not in vistos:
            vistos.add(s)
            unicas[nombre] = s
    return unicas


def main() -> None:
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    filas = []
    for nombre, s in lecturas().items():
        r = analizar(s, nom, ape, tot_nom, tot_ape, inic)
        filas.append((nombre, s, tot_nom * r[0][2], tot_nom * r[1][2], tot_nom * r[0][3]))
    filas.sort(key=lambda f: -(f[2] + f[3]))
    out = ["# Fase 3: escítala (transposición) + sustitución simple", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase3_escitala.py`", "",
           f"Se prueban {len(filas)} reordenaciones distintas del Z13. Para cada una: personas esperadas (entre {tot_nom:,} varones "
           "nacidos en EE. UU. entre 1920 y 1950) cuyo nombre encaja con sustitución simple. Ordenado de más a menos.", "",
           "| Lectura | Símbolos reordenados | nombre+apellido | nombre+inicial+apellido | nombre+apellido (homof. ligera) |",
           "|---|---|---|---|---|"]
    for nombre, s, a, b, c in filas:
        out.append(f"| {nombre} | `{s}` | {a:.2f} | {b:.2f} | {c:.2f} |")
    out.append("")
    (RAIZ / "resultados" / "fase3_escitala.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
