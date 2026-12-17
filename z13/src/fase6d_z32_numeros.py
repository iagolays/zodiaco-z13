"""fase 6d: ¿esconde el Z32 números (radianes y pulgadas) con un código letra -> dígito?

pista del 26/07/1970: «The Mt. Diablo code concerns Radians & # inches along the radians».
regla fijada antes de mirar:
- par = radianes (3 dígitos a,bc <= 6,28) + pulgadas (2 dígitos, 01-30), en ese orden o al revés
- puntuación = racha más larga de pares válidos seguidos, desde cualquier posición
- letras -> dígitos: disco del teléfono (ABC=2 ... WXYZ=9; Q y Z como 7 y 9) o A=1..Z=26 escrito seguido
- un símbolo sin letra («?») puede ser cualquier dígito (a favor de la hipótesis)
nulo: claves al azar con la misma distribución de letras, máximo por familia, como en la fase 6.
"""
import random
import sys

from fase1_sistema import mapa
from fase6_z32_escitala import Z32, familias, aplicar
from modelo import leer_seq

N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 300
TEL = {c: d for d, letras in zip("23456789", ["ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"]) for c in letras}


def a_digitos(t: str, codigo: str) -> str:
    if codigo == "teléfono":
        return "".join(TEL.get(c, "?") for c in t)
    return "".join("?" if c == "?" else str(ord(c) - 64) for c in t)


def ok_rad(s):
    if "?" in s:
        return s[0] in "?0123456"
    return int(s) <= 628


def ok_pul(s):
    if "?" in s:
        return s[0] in "?0123" and not (s[0] == "3" and s[1] not in "?0")
    return 1 <= int(s) <= 30


def racha(d: str) -> int:
    mejor = 0
    for orden in ((3, ok_rad, 2, ok_pul), (2, ok_pul, 3, ok_rad)):
        la, fa, lb, fb = orden
        for ini in range(len(d)):
            i, n = ini, 0
            while i + la + lb <= len(d) and fa(d[i:i + la]) and fb(d[i + la:i + la + lb]):
                n += 1
                i += la + lb
            mejor = max(mejor, n)
    return mejor


def main():
    fam = familias()
    rng = random.Random(1970)
    out = ["# Fase 6d: números escondidos en el Z32", "", "↑ [Fase 6](fase6_z32_escitala.md) · Generado por `src/fase6d_z32_numeros.py`", "",
           "| Clave | Código | Familia | racha máx. | lectura | dígitos | p(máx) |", "|---|---|---|---|---|---|---|"]
    for n in ("408", "340"):
        clave = mapa(leer_seq(f"z{n}.txt"), leer_seq(f"z{n}_plain.txt"))
        sim = [c for c in set(Z32) if c in clave]
        let = [clave[c] for c in sim]
        azar = []
        for _ in range(N_AZAR):
            rng.shuffle(let)
            azar.append(dict(zip(sim, let)))
        for codigo in ("teléfono", "A1Z26"):
            for nf, f in fam.items():
                obs = {s: racha(a_digitos(aplicar(s, clave), codigo)) for s in f}
                s_max = max(obs, key=obs.get)
                maxs = [max(racha(a_digitos(aplicar(s, k), codigo)) for s in f) for k in azar]
                p = sum(m >= obs[s_max] for m in maxs) / len(maxs)
                out.append(f"| Z{n} | {codigo} | {nf} ({len(f)}) | {obs[s_max]} | {f[s_max]} | `{a_digitos(aplicar(s_max, clave), codigo)}` | {p:.3f} |")
    print("\n".join(out))
    from pathlib import Path
    (Path(__file__).resolve().parent.parent / "resultados" / "fase6d_z32_numeros.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
