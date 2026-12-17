"""fase 16: ¿cuánto infla E suponer nombre y apellido independientes?

el modelo de las fases 2b-3c multiplica P(nombre) × P(apellido). así un nombre anglosajón con apellido hispano
(GEORGE CAICEDO, CHARLIE RIVERA) pesa como si el origen no importara. aquí estratificamos por origen hispano:

    P(nombre, apellido) = P(nombre) · [h(nombre) · P(apellido | hispano) + (1 - h(nombre)) · P(apellido | no hispano)]

datos públicos (ver data/FUENTES.md):
- apellidos: censo de EE. UU. de 2010 (Names_2010Census.csv) con pcthispanic por apellido. P(apellido | hispano) ∝ count · pcthispanic.
  los valores suprimidos «(S)» se imputan repartiendo a partes iguales lo que falta hasta 100 entre las columnas suprimidas
- nombres: h(nombre) = probabilidad de ser hispano dado el nombre de pila (Tzioumis 2018, datos de hipotecas 2007-10,
  4250 nombres; copia del paquete de R predictrace). los nombres que no están toman el valor de «all other first names»

variantes:
- independiente: el modelo de siempre (con los recuentos del mismo fichero del censo)
- estratificado: la fórmula de arriba con h de Tzioumis
- binario (extremo): h = 1 si Tzioumis da > 50 % hispano y 0 si no; es la segregación total, cota del efecto máximo

además se rehace el nulo de la fase 3c (nombre + apellido) con el modelo estratificado: las mismas reordenaciones al azar
(semilla 1970, las N_AZAR primeras) y p(máx) de la familia de 156 saltos, para ver si la corrección cambia la conclusión.

aviso: h viene de adultos de 2007-10 (muchos inmigrantes); entre los varones nacidos en EE. UU. en 1920-50 la proporción
hispana era menor, así que para nombres anglosajones el h real es probablemente aún más bajo (el efecto sería algo mayor).
"""
import csv
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import leer
from fase3_escitala import Z13
from fase3c_familia_completa import familias
from fase14_formatos_escitala import recorrer, trie

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
LECTURAS = {
    "estándar": Z13,
    "salto 6 desde 1": "A0MKA0Nz[N0EM",
    "salto 6 desde 4": "z[N0EMA0MKA0N",
    "salto 2 desde 9": "0NMEzKM[AAN00",
}
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
SEMILLA = 1970
COLS = ["pctwhite", "pctblack", "pctapi", "pctaian", "pct2prace", "pcthispanic"]


def apellidos_censo() -> dict[str, tuple[int, float]]:
    """apellido -> (count, fracción hispana)"""
    out = {}
    with open(DATA / "censo2010_etnia" / "Names_2010Census.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            a = r["name"]
            if not a.isalpha() or not a.isascii() or a == "ALL OTHER NAMES":
                continue
            vals = {c: (None if r[c] == "(S)" else float(r[c])) for c in COLS}
            sup = [c for c in COLS if vals[c] is None]
            h = vals["pcthispanic"]
            if h is None:
                h = max(0.0, 100 - sum(v for v in vals.values() if v is not None)) / len(sup)
            out[a] = (int(r["count"]), h / 100)
    return out


def nombres_tzioumis() -> tuple[dict[str, float], float]:
    h, otros = {}, None
    with open(DATA / "tzioumis_nombres" / "first_names_race_predictrace.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["name"] == "all other first names":
                otros = float(r["probability_hispanic"])
            else:
                h[r["name"].upper()] = float(r["probability_hispanic"])
    return h, otros


def preparar() -> dict:
    nom = leer("nombres_hombre_1920_1950.csv")
    tot_nom = sum(nom.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    ape = apellidos_censo()
    tot_ape = sum(c for c, _ in ape.values())
    tot_h = sum(c * h for c, h in ape.values())
    tot_nh = tot_ape - tot_h
    h_nom, h_otros = nombres_tzioumis()
    cubiertos = sum(n for x, n in nom.items() if x in h_nom) / tot_nom

    def h_de(x):
        return h_nom.get(x, h_otros)

    frac_h_nombres = sum(n * h_de(x) for x, n in nom.items()) / tot_nom
    frac_h_bin = sum(n for x, n in nom.items() if h_de(x) > .5) / tot_nom
    t_nom = trie({k: v / tot_nom for k, v in nom.items()})
    t_ape = trie({k: c / tot_ape for k, (c, _) in ape.items()})
    t_ini = trie({k: v / tot_nom for k, v in inic.items()})

    def p_ape(a, h):
        c, ha = ape[a]
        return h * c * ha / tot_h + (1 - h) * c * (1 - ha) / tot_nh

    return locals()


CTX = {}


def iniciar() -> None:
    #los procesos hijos no heredan CTX (python 3.14 arranca con forkserver): lo rellenamos en cada uno
    if not CTX:
        CTX.update(preparar())


def encajes(s: str, con_inicial: bool = False) -> list[tuple]:
    """(nombre, inicial, apellido, h nombre, h apellido, peso indep., peso estrat., peso binario) de cada encaje"""
    c = CTX
    partes = [c["t_nom"], c["t_ini"], c["t_ape"]] if con_inicial else [c["t_nom"], c["t_ape"]]
    enc = []
    recorrer(s, partes, enc)
    filas = []
    for cortes, t, w in enc:
        n, a = t[:cortes[0]], t[cortes[-1]:]
        pi = w * c["tot_ape"] / c["ape"][a][0]  #parte del nombre (y la inicial), sin el apellido
        hn = c["h_de"](n)
        filas.append((n, t[cortes[0]:cortes[-1]], a, hn, c["ape"][a][1], w, pi * c["p_ape"](a, hn), pi * c["p_ape"](a, float(hn > .5))))
    return filas


def e3(s: str) -> tuple[float, float, float]:
    f = encajes(s)
    return tuple(CTX["tot_nom"] * sum(x[k] for x in f) for k in (5, 6, 7))


def main() -> None:
    iniciar()
    tot_nom, tot_ape, tot_h, cubiertos, h_otros, frac_h_nombres, frac_h_bin = (
        CTX[k] for k in ("tot_nom", "tot_ape", "tot_h", "cubiertos", "h_otros", "frac_h_nombres", "frac_h_bin"))
    out = ["# Fase 16: independencia nombre-apellido (estratificación por origen hispano)", "",
           "↑ [Informe](INFORME.md) · [Fase 3c](fase3c_familia_completa.md) · Generado por `src/fase16_independencia.py`", "",
           "Modelo estratificado: P(n, a) = P(n) · [h(n) · P(a | hispano) + (1 − h(n)) · P(a | no hispano)], con P(a | ·) del censo 2010 "
           "(pcthispanic) y h(n) = P(hispano | nombre) de Tzioumis (2018). «Binario» = h redondeado a 0/1 (segregación total, cota extrema). "
           f"Los nombres de Tzioumis cubren el {100 * cubiertos:.1f} % de los varones 1920-50; el resto toma h = {h_otros:.3f}. "
           f"Proporción hispana implícita en los nombres 1920-50: {100 * frac_h_nombres:.1f} % (binario: {100 * frac_h_bin:.1f} %); "
           f"en los apellidos de 2010: {100 * tot_h / tot_ape:.1f} %. "
           "Sustitución simple; E = personas esperadas entre los varones de EE. UU. nacidos en 1920-50.", "",
           "| Lectura | Formato | E independiente | E estratificado | E binario | estrat./indep. | binario/indep. |",
           "|---|---|---|---|---|---|---|"]
    detalle = []
    for nl, s in LECTURAS.items():
        for fmt, ci in (("nombre + apellido", False), ("nombre + inicial + apellido", True)):
            filas = encajes(s, ci)
            ei, ee, eb = (tot_nom * sum(f[k] for f in filas) for k in (5, 6, 7))
            out.append(f"| {nl} (`{s}`) | {fmt} | {ei:.2f} | {ee:.2f} | {eb:.2f} | {ee / ei if ei else float('nan'):.2f} | {eb / ei if ei else float('nan'):.2f} |")
            filas.sort(key=lambda f: -f[5])
            if filas and ei > 0.5:
                detalle += [f"### {nl} · {fmt}", "", "| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |", "|---|---|---|---|---|---|---|"]
                for n, i, a, hn, ha, w, we, wb in filas[:8]:
                    detalle.append(f"| {n}{' ' + i if i else ''} | {a} | {hn:.3f} | {100 * ha:.1f} | {tot_nom * w:.2f} | {tot_nom * we:.2f} | {tot_nom * wb:.2f} |")
                detalle.append("")
    #nulo de 3c con el modelo estratificado (solo nombre + apellido)
    rng = random.Random(SEMILLA)
    azar = []
    for _ in range(N_AZAR):
        p = list(range(len(Z13)))
        rng.shuffle(p)
        azar.append("".join(Z13[i] for i in p))
    saltos = familias()["saltos con todos los puntos de partida"]
    lista_s = sorted(saltos)
    with Pool(initializer=iniciar) as pool:
        e_azar = pool.map(e3, azar, chunksize=10)
        e_saltos = dict(zip(lista_s, pool.map(e3, lista_s, chunksize=2)))
    rng_b = random.Random(SEMILLA + 1)
    out += ["", f"## Nulo de la fase 3c con cada modelo (nombre + apellido; {N_AZAR} reordenaciones al azar, semilla {SEMILLA})", "",
            "| Modelo | media al azar | p99 al azar | máximo de los 156 saltos | lectura | fracción al azar con E ≥ | p(máx) familia de 156 (remuestreo) | p(máx) cota 1 − (1 − q)^156 |",
            "|---|---|---|---|---|---|---|---|"]
    for k, et in enumerate(("independiente", "estratificado", "binario")):
        v = sorted(e[k] for e in e_azar)
        s_max = max(lista_s, key=lambda s: e_saltos[s][k])
        x = e_saltos[s_max][k]
        bloques = [max(rng_b.sample(v, len(saltos))) for _ in range(3000)]
        out.append(f"| {et} | {sum(v)/len(v):.3f} | {v[int(.99*len(v))]:.2f} | {x:.2f} | {saltos[s_max]} (`{s_max}`) | "
                   f"{sum(t >= x for t in v)/len(v):.4f} | {sum(b >= x for b in bloques)/len(bloques):.3f} | "
                   f"{1 - (1 - (1 + sum(t >= x for t in v)) / (1 + len(v))) ** len(saltos):.3f} |")
    out += ["", "## Encajes de más peso", ""] + detalle
    (RAIZ / "resultados" / "fase16_independencia.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
