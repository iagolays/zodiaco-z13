"""fase 6c: ¿habla el Z32 de la bomba o de su ubicación?

en vez de puntuar «parecido al inglés», buscamos palabras de un léxico cerrado sacado de sus propias cartas:
el diagrama de la bomba del 20/04/1970, el mapa del monte Diablo y la pista de los radianes. «?» (símbolo sin
letra en la clave) puede ser cualquier letra. puntuación = letras cubiertas por palabras del léxico (sin solaparse).
nulo y corrección por familia, igual que en la fase 6.
"""
import random
import re
import sys

from fase1_sistema import mapa
from fase6_z32_escitala import Z32, familias, aplicar
from modelo import leer_seq

LEXICO = """BOMB BOMBS STRING TIMER CAR BAT BATTERY PHOTO ELECTRIC SWITCH SWITCHES SUN BEAM BUS CIRCUIT CLOSES OPENS
ACCIDENT CLOUDY DAY SCHOOL KIDS BLAST EXPLODE DYNAMITE FUSE WIRE GAS FERTILIZER OIL NITRATE AMMONIUM
RADIANS RADIAN INCHES INCH ALONG NORTH SOUTH EAST WEST MAGNETIC MOUNT DIABLO MT PEAK ROAD HILL BURIED BURY
UNDER NEAR FEET MILES ZERO ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN TWELVE THIRTEEN DEGREES
HERE IS THE BOMB""".split()
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2000


def cubiertas(t: str) -> tuple[int, list[str]]:
    #programación dinámica: máximo de letras cubiertas por palabras del léxico sin solaparse
    n = len(t)
    mejor = [(0, [])] * (n + 1)
    for i in range(n - 1, -1, -1):
        mejor[i] = mejor[i + 1]
        for w in LEXICO:
            if len(w) >= 3 and i + len(w) <= n and all(c == "?" or c == x for c, x in zip(t[i:i + len(w)], w)):
                c, ws = mejor[i + len(w)]
                if c + len(w) > mejor[i][0]:
                    mejor[i] = (c + len(w), [w] + ws)
    return mejor[0]


def main():
    fam = familias()
    rng = random.Random(1970)
    for n in ("408", "340"):
        clave = mapa(leer_seq(f"z{n}.txt"), leer_seq(f"z{n}_plain.txt"))
        sim = [c for c in set(Z32) if c in clave]
        let = [clave[c] for c in sim]
        azar = []
        for _ in range(N_AZAR):
            rng.shuffle(let)
            azar.append(dict(zip(sim, let)))
        print(f"## Clave del Z{n}")
        for nf, f in fam.items():
            obs = {s: cubiertas(aplicar(s, clave)) for s in f}
            s_max = max(obs, key=lambda s: obs[s][0])
            maxs = [max(cubiertas(aplicar(s, k))[0] for s in f) for k in azar]
            p = sum(m >= obs[s_max][0] for m in maxs) / len(maxs)
            print(f"{nf} ({len(f)}): {obs[s_max][0]} letras {obs[s_max][1]} en {f[s_max]} `{aplicar(s_max, clave)}`  p(máx) = {p:.3f}")


if __name__ == "__main__":
    main()
