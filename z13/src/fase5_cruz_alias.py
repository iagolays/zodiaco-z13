"""fase 5: el ⊕ (mira, posición 4) como alias o firma, no como letra.

si la mira no es una letra, el nombre está en los otros 12 símbolos: AEN + 0K0M0[NAM.
12 no es primo, así que una escítala de verdad llena rejillas completas (2x6, 3x4, 4x3, 6x2).
probamos:
- sin transponer (12 símbolos seguidos; nombre + apellido ya incluye el corte en la mira: 3 + 9)
- columnas de c = 2, 3, 4, 6 y su inversa, y cada una al revés
- saltos k coprimos con 12 (5, 7, 11) desde los 12 puntos de partida
y lo comparamos con reordenaciones al azar de los 12 símbolos, igual que en la fase 3c.
"""
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from fase3_escitala import Z13, por_columnas

RAIZ = Path(__file__).resolve().parent.parent
Z12 = Z13.replace("z", "")
N = len(Z12)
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
    r = analizar(s, nom, ape, tot_nom, tot_ape, inic)
    return tot_nom * r[0][2], tot_nom * r[1][2], tot_nom * r[0][3]


def inversa_col(s: str, c: int) -> str:
    idx = por_columnas("".join(chr(65 + i) for i in range(len(s))), c)
    res = [""] * len(s)
    for pos, ch in enumerate(idx):
        res[ord(ch) - 65] = s[pos]
    return "".join(res)


def familias() -> dict[str, dict[str, str]]:
    col = {}
    for c in (2, 3, 4, 6):
        for nombre, s in ((f"columnas de {c}", por_columnas(Z12, c)), (f"columnas de {c} (inversa)", inversa_col(Z12, c))):
            col.setdefault(s, nombre)
            col.setdefault(s[::-1], nombre + ", al revés")
    col.setdefault(Z12[::-1], "sin ⊕, al revés")
    saltos = {}
    for k in (1, 5, 7, 11):
        for j in range(N):
            s = "".join(Z12[(j + i * k) % N] for i in range(N))
            saltos.setdefault(s, f"salto {k} desde {j + 1}")
    return {"rejillas completas (columnas)": col, "saltos con todos los puntos de partida": saltos}


def main() -> None:
    rng = random.Random(SEMILLA)
    azar = []
    for _ in range(N_AZAR):
        p = list(range(N))
        rng.shuffle(p)
        azar.append("".join(Z12[i] for i in p))
    fam = familias()
    todas = sorted({Z12} | {s for f in fam.values() for s in f})
    with Pool(initializer=iniciar) as pool:
        e_azar = pool.map(es, azar, chunksize=20)
        e = dict(zip(todas, pool.map(es, todas, chunksize=4)))
    metricas = [("nombre + apellido (simple)", 0), ("nombre + inicial + apellido (simple)", 1), ("nombre + apellido (homofónica ligera)", 2)]
    o = e[Z12]
    out = ["# Fase 5: el ⊕ como alias (12 símbolos)", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase5_cruz_alias.py`", "",
           f"Z13 sin la mira: `{Z12}`. Nulo: {N_AZAR} reordenaciones al azar de los 12 símbolos (semilla {SEMILLA}).", "",
           "## Sin transponer", "",
           f"E = {o[0]:.3f} (nombre + apellido) / {o[1]:.3f} (nombre + inicial + apellido) / {o[2]:.3f} (homofónica ligera). "
           "Fracción al azar con E ≥: " + " / ".join(f"{sum(x[m] >= o[m] for x in e_azar)/N_AZAR:.3f}" for _, m in metricas), "",
           "## Nulo", "", "| Métrica | media | mediana | p95 | p99 |", "|---|---|---|---|---|"]
    for et, m in metricas:
        v = sorted(x[m] for x in e_azar)
        out.append(f"| {et} | {sum(v)/len(v):.2f} | {v[len(v)//2]:.2f} | {v[int(.95*len(v))]:.2f} | {v[int(.99*len(v))]:.2f} |")
    out.append("")
    for nf, f in fam.items():
        out += [f"## {nf} ({len(f)} lecturas)", "", "| Métrica | máximo | lectura | fracción al azar con E ≥ | p(máx) |", "|---|---|---|---|---|"]
        for et, m in metricas:
            s = max(f, key=lambda x: e[x][m])
            v = [x[m] for x in e_azar]
            bloques = [max(rng.sample(v, len(f))) for _ in range(3000)]
            out.append(f"| {et} | {e[s][m]:.2f} | {f[s]} (`{s}`) | {sum(t >= e[s][m] for t in v)/len(v):.3f} | "
                       f"{sum(b >= e[s][m] for b in bloques)/len(bloques):.3f} |")
        out.append("")
    (RAIZ / "resultados" / "fase5_cruz_alias.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
