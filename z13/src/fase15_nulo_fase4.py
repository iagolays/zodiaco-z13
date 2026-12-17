"""fase 15: el nulo de la fase 4 (escítala + clave del Z340), rehecho con 10 000 claves y corrección de Holm.

la fase 4 comparaba cada lectura con solo 60 claves al azar (el texto decía 300), así que su p mínimo posible era 1/60
y no corregía por las 40 lecturas. aquí:
- mismo procedimiento: clave del Z340 en A E N z K M, las 676 combinaciones para 0 y [, y «frase» = texto que se parte
  entero en palabras de las 10 000 más comunes (de 1-2 letras solo las reales)
- nulo: N_CLAVES claves al azar para los 6 símbolos (letras con frecuencias del inglés, como en la fase 4; las 300
  primeras son las mismas que allí). la misma clave se aplica a las 40 lecturas, así se conserva la dependencia entre ellas
- p por lectura = (1 + claves con tantas frases o más) / (1 + N_CLAVES); corrección de Holm por las 40 lecturas
- además, dos pruebas globales con la misma clave para todas: máximo de frases en una lectura y total de frases
"""
import random
import sys
from multiprocessing import Pool
from pathlib import Path

from fase1_sistema import mapa
from fase3_escitala import lecturas
from fase4_escitala_clave340 import AB, FREQ, PAL, frase
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
N_CLAVES = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
SEMILLA = 1970
LECT = list(lecturas().items())
MAXL = 15  #la misma ventana que frase() de la fase 4


def es_frase(t: str) -> bool:
    #equivale a frase(t) > 0 pero solo sigue las posiciones alcanzables (mucho más rápido)
    n = len(t)
    alc = [False] * (n + 1)
    alc[0] = True
    for i in range(n):
        if alc[i]:
            for j in range(i + 1, min(n, i + MAXL) + 1):
                if t[i:j] in PAL:
                    alc[j] = True
    return alc[n]


def n_frases(z: str, clave: dict) -> int:
    libres = sorted({c for c in z if c not in clave})
    assert len(libres) == 2
    a_, b_ = libres
    plantilla = [clave.get(c) for c in z]
    pos_a = [i for i, c in enumerate(z) if c == a_]
    pos_b = [i for i, c in enumerate(z) if c == b_]
    f = 0
    for a in AB:
        for i in pos_a:
            plantilla[i] = a
        for b in AB:
            for i in pos_b:
                plantilla[i] = b
            f += es_frase("".join(plantilla))
    return f


def tarea(claves: list[dict]) -> list[list[int]]:
    return [[n_frases(z, k) for _, z in LECT] for k in claves]


def holm(ps: list[float]) -> list[float]:
    orden = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, acum = [0.0] * len(ps), 0.0
    for r, i in enumerate(orden):
        acum = max(acum, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = acum
    return adj


def main() -> None:
    k340 = mapa(leer_seq("z340.txt"), leer_seq("z340_plain.txt"))
    z13 = leer_seq("z13.txt")
    comunes = sorted({c for c in z13 if c in k340})
    clave = {c: k340[c] for c in comunes}
    rng = random.Random(SEMILLA)
    nulas = [dict(zip(comunes, rng.choices(AB, FREQ, k=len(comunes)))) for _ in range(N_CLAVES)]
    #comprobación: la versión rápida da lo mismo que frase() de la fase 4
    for t in ("READADODGEDOD", "DREAMAMOMBEDO", "ROADREADERROD", "AENZOKOMOXNAM", "DUOADUEAMEURO"):
        assert es_frase(t) == (frase(t) > 0), t
    obs = tarea([clave])[0]
    trozos = [nulas[i:i + 50] for i in range(0, N_CLAVES, 50)]
    with Pool() as pool:
        nulo = [fila for r in pool.map(tarea, trozos) for fila in r]

    p = [(1 + sum(f[j] >= obs[j] for f in nulo)) / (1 + N_CLAVES) for j in range(len(LECT))]
    p_holm = holm(p)
    max_obs, tot_obs = max(obs), sum(obs)
    p_max = (1 + sum(max(f) >= max_obs for f in nulo)) / (1 + N_CLAVES)
    p_tot = (1 + sum(sum(f) >= tot_obs for f in nulo)) / (1 + N_CLAVES)
    con_frase = [sum(f[j] > 0 for f in nulo) / N_CLAVES for j in range(len(LECT))]

    out = ["# Fase 15: nulo de la fase 4 con 10 000 claves y corrección de Holm", "",
           "↑ [Informe](INFORME.md) · [Fase 4](fase4_escitala_clave340.md) · Generado por `src/fase15_nulo_fase4.py`", "",
           f"Clave del Z340 en {', '.join(f'`{c}`→{clave[c]}' for c in comunes)}; `0` y `[` libres (676 textos por lectura). "
           f"Nulo: {N_CLAVES:,} claves al azar para esos 6 símbolos con frecuencias del inglés (semilla {SEMILLA}); la misma clave para las 40 lecturas. "
           "p = (1 + claves con tantas frases o más) / (1 + claves). Holm corrige por las 40 lecturas. "
           "La fase 4 usaba solo 60 claves por lectura.", "",
           "## Pruebas globales (misma clave para las 40 lecturas)", "",
           f"- Máximo de frases en una lectura: observado {max_obs}; p = {p_max:.4f}",
           f"- Total de frases en las 40 lecturas: observado {tot_obs}; p = {p_tot:.4f}",
           f"- Nulo: media del total {sum(map(sum, nulo))/N_CLAVES:.1f}, media del máximo {sum(map(max, nulo))/N_CLAVES:.2f}", "",
           "## Por lectura", "",
           "| Lectura | Símbolos | frases | fracción de claves al azar con ≥1 frase | media al azar | p | p Holm |",
           "|---|---|---|---|---|---|---|"]
    for j in sorted(range(len(LECT)), key=lambda j: p[j]):
        nl, z = LECT[j]
        out.append(f"| {nl} | `{z}` | {obs[j]} | {con_frase[j]:.3f} | {sum(f[j] for f in nulo)/N_CLAVES:.2f} | {p[j]:.4f} | {p_holm[j]:.4f} |")
    out.append("")
    (RAIZ / "resultados" / "fase15_nulo_fase4.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
