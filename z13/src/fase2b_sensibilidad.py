"""fase 2b: ¿cuántas personas reales encajan? y ¿cambia si la transcripción del Z13 es otra?

lecturas alternativas (las dudas de data/FUENTES.md e ideas/01-02):
- estándar: los tres círculos (pos. 5, 7, 9) son el mismo símbolo
- círculos distintos: los tres son símbolos diferentes
- círculo 9 distinto: el de la posición 9 es otro (el más dudoso)
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LECTURAS = {
    "estándar  AENz0K0M0[NAM": "AENz0K0M0[NAM",
    "círculos distintos": "AENz1K2M3[NAM",
    "círculo de la pos. 9 distinto": "AENz0K0M3[NAM",
}


def patron(s):
    v = {}
    return tuple(v.setdefault(c, len(v)) for c in s)


def leer(nombre):
    with open(RAIZ / "nombres" / nombre, encoding="utf-8") as f:
        return {r["name"]: int(r["n"]) for r in csv.DictReader(f) if re.fullmatch(r"[A-Z]+", r["name"])}


def analizar(z13, nom, ape, tot_nom, tot_ape, inic):
    N, PAT = len(z13), patron(z13)
    ape_len = defaultdict(list)
    for a, n in ape.items():
        ape_len[len(a)].append((a, n))
    suma_len = {L: sum(n for _, n in v) for L, v in ape_len.items()}

    def consistente(t, d):
        m = {}
        return all(m.setdefault(z13[d + i], l) == l for i, l in enumerate(t))

    indice = {}
    for k in range(1, N - 1):
        lig = [i for i in range(k, N) if z13[i] in z13[:k]]
        idx = defaultdict(list)
        for a, an in ape_len.get(N - k, []):
            if consistente(a, k):
                idx[tuple(a[i - k] for i in lig)].append((a, an))
        indice[k] = (lig, idx)
    filas = []
    for fmt in ["NOMBRE+APELLIDO", "NOMBRE+INICIAL+APELLIDO"]:
        pre = list(nom.items()) if fmt == "NOMBRE+APELLIDO" else [(x + i, n * inic[i] / tot_nom) for x, n in nom.items() for i in inic]
        p13 = ps = pd = 0.0
        for p, pn in pre:
            k = len(p)
            if N - k < 2:
                continue
            p13 += (pn / tot_nom) * suma_len.get(N - k, 0) / tot_ape
            if not consistente(p, 0):
                continue
            lig, idx = indice[k]
            m = {z13[i]: p[i] for i in range(k)}
            for a, an in idx.get(tuple(m[z13[i]] for i in lig), []):
                w = (pn / tot_nom) * (an / tot_ape)
                pd += w
                if patron(p + a) == PAT:
                    ps += w
        filas.append((fmt, p13, ps, pd))
    return filas


def main():
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    out = ["# Fase 2b: personas reales y sensibilidad a la transcripción", "",
           "↑ [Fase 2](fase2_patron.md) · Generado por `src/fase2b_sensibilidad.py`", "",
           f"Población de referencia: {tot_nom:,} varones nacidos en EE. UU. entre 1920 y 1950 (SSA). "
           "«Personas esperadas» = población × fracción con nombre de 13 letras en ese formato × fracción de esas que encajan. "
           "Supone nombre y apellido independientes y usa los apellidos de 2010 como aproximación.", "",
           "| Lectura del Z13 | Formato | % con 13 letras | personas esperadas H-simple | personas esperadas H-débil |",
           "|---|---|---|---|---|"]
    for nombre, z in LECTURAS.items():
        for fmt, p13, ps, pd in analizar(z, nom, ape, tot_nom, tot_ape, inic):
            out.append(f"| {nombre} | {fmt} | {100 * p13:.1f} % | {tot_nom * ps:.2f} | {tot_nom * pd:.2f} |")
    out.append("")
    (RAIZ / "resultados" / "fase2b_sensibilidad.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
