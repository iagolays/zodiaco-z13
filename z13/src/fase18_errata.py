"""fase 18: el precio de una errata en el Z13.

en el Z340 cometió errores al cifrar. si permitimos que un símbolo del Z13 esté mal, ¿cuánta gente encaja?
una errata en la posición i = el símbolo correcto era otro: uno de los otros 7 que ya usa el Z13 o uno nuevo
(lo marcamos con «#», distinto de todos). son 13 posiciones × 8 alternativas.
para cada lectura calculamos E como en la fase 2 y sumamos (cota superior del nº de personas compatibles con
alguna lectura). es un punto más de la curva libertad -> personas compatibles del paper.
"""
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
Z13 = leer_seq("z13.txt")

nom = ape = inic = None
tot_nom = tot_ape = 0


def iniciar():
    global nom, ape, inic, tot_nom, tot_ape
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n


def es(s):
    r = analizar(s, nom, ape, tot_nom, tot_ape, inic)
    return tot_nom * r[0][2], tot_nom * r[1][2]


def main():
    lect = {}
    for i, c in enumerate(Z13):
        for alt in sorted(set(Z13) - {c}) + ["#"]:
            s = Z13[:i] + alt + Z13[i + 1:]
            lect.setdefault(s, f"posición {i + 1}: {c} → {alt}")
    with Pool(initializer=iniciar) as pool:
        e = dict(zip(lect, pool.map(es, list(lect))))
    tot = [sum(v[m] for v in e.values()) for m in (0, 1)]
    top = sorted(e, key=lambda s: -(e[s][0] + e[s][1]))[:10]
    out = ["# Fase 18: el precio de una errata en el Z13", "", "↑ [Informe](INFORME.md) · Generado por `src/fase18_errata.py`", "",
           f"{len(lect)} lecturas con un símbolo cambiado (13 posiciones × otro símbolo del Z13 o uno nuevo «#»).", "",
           f"- Suma de personas compatibles (cota superior): **{tot[0]:.1f}** en nombre + apellido y **{tot[1]:.1f}** en nombre + inicial + apellido "
           "(sin errata: 0,0003 y 0,014).", "",
           "| Errata | lectura | nombre + apellido | nombre + inicial + apellido |", "|---|---|---|---|"]
    for s in top:
        out.append(f"| {lect[s]} | `{s}` | {e[s][0]:.2f} | {e[s][1]:.2f} |")
    texto = "\n".join(out)
    (RAIZ / "resultados" / "fase18_errata.md").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
