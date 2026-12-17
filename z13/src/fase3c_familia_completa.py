"""fase 3c: la familia de escítalas completa y su nulo.

los revisores señalaron dos huecos de la fase 3:
- el salto de k en k solo se probó empezando por el primer símbolo; con 13 puntos de partida son 12 x 13 = 156
  lecturas (el salto k al revés es el salto 13-k desde otro punto, así que ya quedan dentro)
- faltaba la valla en zigzag (rail fence) de 3 y 4 raíles, típica de los libros de pasatiempos

calculamos E para cada familia y la comparamos con reordenaciones al azar de las 13 posiciones:
percentil de cada lectura y probabilidad de que el máximo de una familia de ese tamaño, al azar, llegue al observado.
"""
import json
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from fase3_escitala import Z13, lecturas

RAIZ = Path(__file__).resolve().parent.parent
N = len(Z13)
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


def es(s: str) -> tuple[float, float, float]:
    #nombre+apellido simple, nombre+inicial+apellido simple, nombre+apellido homofónica ligera
    r = analizar(s, nom, ape, tot_nom, tot_ape, inic)
    return tot_nom * r[0][2], tot_nom * r[1][2], tot_nom * r[0][3]


def valla(s: str, r: int) -> str:
    #rail fence: escribimos en zigzag por r raíles y leemos raíl a raíl
    railes = [[] for _ in range(r)]
    fila, paso = 0, 1
    for ch in s:
        railes[fila].append(ch)
        if r > 1:
            if fila == 0:
                paso = 1
            elif fila == r - 1:
                paso = -1
            fila += paso
    return "".join("".join(x) for x in railes)


def inversa(f, s: str) -> str:
    idx = f("".join(chr(65 + i) for i in range(len(s))))
    res = [""] * len(s)
    for pos, ch in enumerate(idx):
        res[ord(ch) - 65] = s[pos]
    return "".join(res)


def familias() -> dict[str, dict[str, str]]:
    saltos = {}
    for k in range(1, N):
        for j in range(N):
            s = "".join(Z13[(j + i * k) % N] for i in range(N))
            saltos.setdefault(s, f"salto {k} desde {j + 1}")
    vallas = {}
    for r in (3, 4, 5):
        for nombre, s in ((f"valla {r}", valla(Z13, r)), (f"valla {r} (inversa)", inversa(lambda x: valla(x, r), Z13))):
            vallas.setdefault(s, nombre)
            vallas.setdefault(s[::-1], nombre + ", al revés")
    fase3 = {s: n for n, s in lecturas().items()}
    return {"fase 3 (40 lecturas)": fase3, "saltos con todos los puntos de partida": saltos, "vallas de 3, 4 y 5 raíles": vallas}


def main() -> None:
    rng = random.Random(SEMILLA)
    azar = []
    for _ in range(N_AZAR):
        p = list(range(N))
        rng.shuffle(p)
        azar.append("".join(Z13[i] for i in p))
    fam = familias()
    todas = sorted({s for f in fam.values() for s in f})
    with Pool(initializer=iniciar) as pool:
        e_azar = pool.map(es, azar, chunksize=20)
        e_todas = dict(zip(todas, pool.map(es, todas, chunksize=4)))
    (RAIZ / "resultados" / "fase3c_nulo.json").write_text(json.dumps({"azar": e_azar, "lecturas": e_todas}), encoding="utf-8")

    out = ["# Fase 3c: familia completa de escítalas y nulo", "",
           "↑ [Informe](INFORME.md) · [Fase 3](fase3_escitala.md) · Generado por `src/fase3c_familia_completa.py`", "",
           f"Nulo: {N_AZAR} reordenaciones al azar de las 13 posiciones (semilla {SEMILLA}). "
           "E = personas esperadas entre 38 M de varones de EE. UU. 1920-50. «p(máx)» = probabilidad de que el máximo de "
           "una familia del mismo tamaño formada por reordenaciones al azar llegue al máximo observado (corrige comparaciones múltiples).", ""]
    metricas = [("nombre + apellido (simple)", 0), ("nombre + inicial + apellido (simple)", 1), ("nombre + apellido (homofónica ligera)", 2)]
    out += ["## Nulo (reordenaciones al azar)", "", "| Métrica | media | mediana | p95 | p99 | máximo |", "|---|---|---|---|---|---|"]
    for etiqueta, m in metricas:
        v = sorted(e[m] for e in e_azar)
        out.append(f"| {etiqueta} | {sum(v)/len(v):.2f} | {v[len(v)//2]:.2f} | {v[int(.95*len(v))]:.2f} | {v[int(.99*len(v))]:.2f} | {v[-1]:.2f} |")
    orig = e_todas[Z13]
    out += ["", f"Lectura original: E = {orig[0]:.2f} / {orig[1]:.2f} / {orig[2]:.2f}; fracción al azar con E ≥ original: "
            + " / ".join(f"{sum(e[m] >= orig[m] for e in e_azar)/N_AZAR:.3f}" for _, m in metricas), ""]
    for nf, f in fam.items():
        out += [f"## {nf} ({len(f)} lecturas)", "", "| Métrica | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |", "|---|---|---|---|---|"]
        for etiqueta, m in metricas:
            s_max = max(f, key=lambda s: e_todas[s][m])
            x = e_todas[s_max][m]
            v = [e[m] for e in e_azar]
            bloques = [max(rng.sample(v, len(f))) for _ in range(3000)] if len(f) <= len(v) else []
            p_max = sum(b >= x for b in bloques) / len(bloques) if bloques else float("nan")
            out.append(f"| {etiqueta} | {x:.2f} | {f[s_max]} (`{s_max}`) | {sum(t >= x for t in v)/len(v):.3f} | {p_max:.3f} |")
        out.append("")
    (RAIZ / "resultados" / "fase3c_familia_completa.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
