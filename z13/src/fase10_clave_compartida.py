"""fase 10: ¿comparten clave el Z13 y el Z32?

hipótesis: si los dos mensajes cortos usan la misma clave, el nombre escondido en el Z13 fija la letra de
los símbolos que tienen en común (A, E, M, z, [), y al ponerlas en el Z32 deberían salir trozos de inglés.

para cada nombre compatible con el Z13 (lectura estándar AENz0K0M0[NAM; modos simple y débil de
listar_nombres, formatos nombre + apellido y nombre + inicial + apellido) leemos las letras de esos 5
símbolos y las ponemos en el Z32. puntuamos con trigramas (puntuar de la fase 6) de tres formas:
- huecos: el resto de símbolos es "?" (solo cuentan los trigramas completos; en el Z32 eso es [AM y poco más)
- clave Z408: el resto de símbolos con la letra que les da la clave del Z408 ("?" si no tiene)
- clave Z340: igual con la clave del Z340
nulo: las 5 letras al azar, independientes, con la frecuencia de letras de los textos en claro del Z408 y
del Z340. p de un candidato = fracción del nulo con puntuación ≥. p corregida = fracción de veces que el
máximo de M asignaciones al azar iguala o supera al máximo de los candidatos, con M = nº de asignaciones
distintas que dan los candidatos (varios nombres dan las mismas 5 letras).
"""
import random
from collections import Counter
from pathlib import Path

from fase1_sistema import mapa
from fase6_z32_escitala import puntuar
from listar_nombres import listar
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
SEMILLA = 1970
Z13, Z32 = leer_seq("z13.txt"), leer_seq("z32.txt")
COMUNES = [s for s in dict.fromkeys(Z13) if s in Z32]   #A E z M [
N_POOL = 50000
N_MAX = 2000


def texto(asig, base):
    #ponemos en el Z32 las letras de los símbolos comunes y la base en el resto ("?" si no hay)
    return "".join(asig.get(s) or base.get(s) or "?" for s in Z32)


def main():
    rng = random.Random(SEMILLA)
    claro = "".join(c for f in ("z408_plain.txt", "z340_plain.txt") for c in leer_seq(f).upper() if c.isalpha())
    frec = Counter(claro)
    letras, pesos = list(frec), [frec[l] for l in frec]
    bases = {"huecos": {},
             "clave Z408": mapa(leer_seq("z408.txt"), leer_seq("z408_plain.txt").upper()),
             "clave Z340": mapa(leer_seq("z340.txt"), leer_seq("z340_plain.txt").upper())}
    #el símbolo "?" del Z32 no puede confundirse con un hueco: nunca lo rellenamos con letra de las claves
    for b in bases.values():
        b.pop("?", None)

    #nulo: pool de puntuaciones al azar por base
    pool = {nb: [] for nb in bases}
    for _ in range(N_POOL):
        a = dict(zip(COMUNES, rng.choices(letras, pesos, k=len(COMUNES))))
        for nb, b in bases.items():
            pool[nb].append(puntuar(texto(a, b)))

    out = ["# Fase 10: ¿comparten clave el Z13 y el Z32?", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase10_clave_compartida.py`", "",
           f"Símbolos comunes: {' '.join(COMUNES)} (posiciones en el Z32: "
           + ", ".join(f"{s}→{Z32.index(s)}" for s in COMUNES) + "). "
           f"Semilla {SEMILLA}; nulo con {N_POOL:,} asignaciones al azar; p corregida con {N_MAX} máximos.", ""]
    resumen = []
    for modo in ("simple", "debil"):
        cands = listar(Z13, modo)
        asigs = {}
        for w, fmt, p, a in cands:
            m = dict(zip(Z13, p + a))
            clave = tuple(m[s] for s in COMUNES)
            asigs.setdefault(clave, []).append((w, p, a))
        M = len(asigs)
        out += [f"## Modo {modo}: {len(cands)} nombres, {M} asignaciones distintas", ""]
        for nb, b in bases.items():
            pl = pool[nb]
            punt = sorted(((puntuar(texto(dict(zip(COMUNES, k)), b)), k) for k in asigs), reverse=True)
            mejor = punt[0][0]
            p1 = sum(x >= mejor for x in pl) / len(pl)
            maximos = [max(rng.choices(pl, k=M)) for _ in range(N_MAX)]
            pc = sum(x >= mejor for x in maximos) / N_MAX
            out += [f"### {nb}", "",
                    f"Mejor puntuación {mejor:.3f}; p sin corregir = {p1:.4f}; **p corregida (M = {M}) = {pc:.3f}**. "
                    f"Mediana del nulo {sorted(pl)[len(pl) // 2]:.3f}; mediana de los máximos al azar {sorted(maximos)[N_MAX // 2]:.3f}.", "",
                    "| # | letras " + " ".join(COMUNES) + " | puntuación | p | Z32 resultante | nombre más frecuente (nº nombres) |",
                    "|---|---|---|---|---|---|"]
            for i, (s, k) in enumerate(punt[:10], 1):
                ps = sum(x >= s for x in pl) / len(pl)
                w, p, a = max(asigs[k])
                out.append(f"| {i} | {''.join(k)} | {s:.3f} | {ps:.4f} | `{texto(dict(zip(COMUNES, k)), b)}` | {p} {a} ({len(asigs[k])}) |")
            out.append("")
            resumen.append((modo, nb, M, mejor, p1, pc, punt[0][1], max(asigs[punt[0][1]])))
    out += ["## Resumen", "", "| modo | base | M | mejor | letras | nombre | p | p corregida |", "|---|---|---|---|---|---|---|---|"]
    for modo, nb, M, mejor, p1, pc, k, (w, p, a) in resumen:
        out.append(f"| {modo} | {nb} | {M} | {mejor:.3f} | {''.join(k)} | {p} {a} | {p1:.4f} | {pc:.3f} |")
    pcs = [r[5] for r in resumen]
    out += ["", "## Conclusión", "",
            f"Las p corregidas van de {min(pcs):.2f} a {max(pcs):.2f}. "
            + ("Ninguna es significativa: " if min(pcs) > 0.05 else "Alguna baja de 0.05, pero con 6 pruebas a la vez hay que tomarlo con cautela: ")
            + "el mejor nombre puesto en el Z32 no da más inglés que el mejor de otras tantas asignaciones al azar. "
            "Además, con huecos solo se puntúa prácticamente el trigrama [AM, así que la prueba tiene muy poca potencia: "
            "5 símbolos de 32 no bastan para confirmar ni descartar una clave compartida."]
    (RAIZ / "resultados" / "fase10_clave_compartida.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
