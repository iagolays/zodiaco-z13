"""fase 3b: nulo para la escítala.

en la fase 3 la mejor de las 40 escítalas (salto 6) deja ~10 personas compatibles. ¿es mucho?
lo comparamos con reordenaciones al azar de las 13 posiciones: para cada una calculamos las mismas E
que en la fase 3 y miramos (1) en qué percentil cae cada escítala y (2) cuántas veces el máximo de
40 reordenaciones al azar supera el máximo de nuestras 40 escítalas (corrige las comparaciones múltiples).
"""
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from fase3_escitala import Z13, lecturas

RAIZ = Path(__file__).resolve().parent.parent
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
SEMILLA = 1970

nom = ape = inic = None
tot_nom = tot_ape = 0


def iniciar():
    global nom, ape, inic, tot_nom, tot_ape
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n


def es(s: str) -> tuple[float, float]:
    r = analizar(s, nom, ape, tot_nom, tot_ape, inic)
    return tot_nom * r[0][2], tot_nom * r[1][2]


def main() -> None:
    rng = random.Random(SEMILLA)
    azar = []
    for _ in range(N_AZAR):
        p = list(range(13))
        rng.shuffle(p)
        azar.append("".join(Z13[i] for i in p))
    esc = lecturas()
    with Pool(initializer=iniciar) as pool:
        e_azar = pool.map(es, azar, chunksize=20)
        e_esc = dict(zip(esc, pool.map(es, list(esc.values()))))

    #suma de los dos formatos, igual que el orden de la fase 3
    tot_azar = sorted(a + b for a, b in e_azar)
    def percentil(x):
        return sum(t >= x for t in tot_azar) / len(tot_azar)

    media = sum(tot_azar) / len(tot_azar)
    max_esc = max(a + b for a, b in e_esc.values())
    #máximo de 40 al azar, por remuestreo de bloques de 40
    bloques = [max(rng.sample(tot_azar, len(esc))) for _ in range(5000)]
    p_max = sum(b >= max_esc for b in bloques) / len(bloques)
    media_esc = sum(a + b for a, b in e_esc.values()) / len(e_esc)

    out = ["# Fase 3b: nulo para la escítala", "",
           "↑ [Informe](INFORME.md) · [Fase 3](fase3_escitala.md) · Generado por `src/fase3b_nulo_escitala.py`", "",
           f"{N_AZAR} reordenaciones al azar de las 13 posiciones del Z13 (semilla {SEMILLA}). E = personas esperadas "
           "(nombre + apellido más nombre + inicial + apellido, sustitución simple).", "",
           f"- E media de una reordenación al azar: **{media:.2f}**; mediana {tot_azar[len(tot_azar)//2]:.2f}; "
           f"percentil 95: {tot_azar[int(0.95*len(tot_azar))]:.2f}; percentil 99: {tot_azar[int(0.99*len(tot_azar))]:.2f}; máximo: {tot_azar[-1]:.2f}.",
           f"- E media de las 40 escítalas: **{media_esc:.2f}**.",
           f"- Fracción de reordenaciones al azar con E ≥ lectura original ({sum(e_esc['original']):.2f}): **{percentil(sum(e_esc['original'])):.3f}**.",
           f"- Mejor escítala: E = {max_esc:.2f}. Fracción de bloques de 40 reordenaciones al azar cuyo máximo llega a eso: **{p_max:.3f}**.", "",
           "| Lectura | E total | fracción al azar con E ≥ |", "|---|---|---|"]
    for nombre, (a, b) in sorted(e_esc.items(), key=lambda kv: -sum(kv[1]))[:10]:
        out.append(f"| {nombre} | {a + b:.2f} | {percentil(a + b):.3f} |")
    out.append("")
    (RAIZ / "resultados" / "fase3b_nulo_escitala.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
