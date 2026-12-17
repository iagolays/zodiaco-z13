"""fase 19: ¿se sostiene la teoría del radián de Gareth Penn?

pista del 26/07/1970: «The Mt. Diablo code concerns Radians & # inches along the radians». Penn (1980-81) dijo que
sus ataques forman un ángulo de un radián (57,3°). hay dos versiones:
- zodiackillerfacts: el ángulo une Blue Rock Springs (BRS) y la escena de Stine (Washington y Cherry)
- Wikipedia: desde el monte Diablo, Lake Herman Road (LHR) y BRS en un brazo y Stine en el otro
coordenadas: monte Diablo de Wikipedia (NGS); el resto, geocodificado con OpenStreetMap (Nominatim) el 17/12/2026.
LHR es el punto medio de la carretera (±3 km) y Berryessa el centro del lago (±5 km): son aproximadas.
nulo: 4 puntos al azar en la misma zona (la caja que contiene los ataques) con el monte Diablo fijo; miramos con qué
frecuencia algún ángulo queda tan cerca de un radián como el mejor observado.
"""
import itertools
import math
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIABLO = (37.8817, -121.9142)
SITIOS = {"Lake Herman Road": (38.0877, -122.1180), "Blue Rock Springs": (38.1264, -122.1889),
          "Lake Berryessa": (38.5958, -122.2382), "Stine (SF)": (37.7889, -122.4571)}
RAD = math.degrees(1)
LAT0 = 38.1


def xy(p):
    #proyección equirrectangular local, en km
    return (p[1] * 111.32 * math.cos(math.radians(LAT0)), p[0] * 110.57)


def angulo(v, a, b):
    (vx, vy), (ax, ay), (bx, by) = xy(v), xy(a), xy(b)
    t = math.degrees(math.atan2(ay - vy, ax - vx) - math.atan2(by - vy, bx - vx))
    t = abs((t + 180) % 360 - 180)
    return t


def mejor_desvio(puntos: dict, solo_diablo: bool):
    #el ángulo más cercano a un radián entre todos los tríos (vértice en Diablo, o en cualquier punto)
    todos = dict(puntos, **{"monte Diablo": DIABLO})
    vertices = ["monte Diablo"] if solo_diablo else list(todos)
    mejor = (999, None)
    for v in vertices:
        otros = [k for k in todos if k != v]
        for a, b in itertools.combinations(otros, 2):
            d = abs(angulo(todos[v], todos[a], todos[b]) - RAD)
            if d < mejor[0]:
                mejor = (d, (v, a, b))
    return mejor


def main():
    S, D = SITIOS, DIABLO
    out = ["# Fase 19: la teoría del radián de Penn", "", "↑ [Informe](INFORME.md) · Generado por `src/fase19_radian.py`", "",
           "## Ángulos de las dos versiones", "",
           f"- Versión zodiackillerfacts (BRS y Stine): vértice en Diablo {angulo(D, S['Blue Rock Springs'], S['Stine (SF)']):.1f}°, "
           f"vértice en Stine {angulo(S['Stine (SF)'], S['Blue Rock Springs'], D):.1f}°, vértice en BRS {angulo(S['Blue Rock Springs'], S['Stine (SF)'], D):.1f}° "
           f"(un radián = {RAD:.1f}°).",
           f"- Versión Wikipedia: desde Diablo, LHR y BRS separados {angulo(D, S['Lake Herman Road'], S['Blue Rock Springs']):.1f}° "
           f"(0° sería una línea perfecta); LHR-Stine {angulo(D, S['Lake Herman Road'], S['Stine (SF)']):.1f}°, BRS-Stine {angulo(D, S['Blue Rock Springs'], S['Stine (SF)']):.1f}°.", ""]
    rng = random.Random(1970)
    lats = [p[0] for p in S.values()] + [D[0]]
    lons = [p[1] for p in S.values()] + [D[1]]
    caja = (min(lats), max(lats), min(lons), max(lons))
    out += ["## Nulo: 4 puntos al azar en la misma zona", "",
            f"Caja: lat {caja[0]:.2f}-{caja[1]:.2f}, lon {caja[2]:.2f}-{caja[3]:.2f}; 20 000 conjuntos.", "",
            "| Vértices permitidos | mejor desvío observado | trío | fracción al azar con desvío ≤ |", "|---|---|---|---|"]
    for solo in (True, False):
        obs, trio = mejor_desvio(S, solo)
        n, cnt = 20000, 0
        for _ in range(n):
            pts = {f"p{i}": (rng.uniform(caja[0], caja[1]), rng.uniform(caja[2], caja[3])) for i in range(4)}
            cnt += mejor_desvio(pts, solo)[0] <= obs
        out.append(f"| {'solo el monte Diablo' if solo else 'cualquier punto'} | {obs:.2f}° | {trio[1]} – {trio[0]} – {trio[2]} | {cnt / n:.3f} |")
    texto = "\n".join(out)
    (RAIZ / "resultados" / "fase19_radian.md").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
