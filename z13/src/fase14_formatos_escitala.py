"""fase 14: formatos de nombre que faltaban, combinados con las transposiciones de la fase 3c.

formatos nuevos (todos con sustitución simple: mismo símbolo = misma letra y viceversa):
- MR + nombre + apellido y DR + nombre + apellido (el prefijo fijo ocupa 2 letras)
- nombre + segundo nombre completo + apellido (el segundo nombre sale de la misma lista de nombres, independiente)
- apellido + nombre (orden de listín)
más el control nombre + apellido, que tiene que reproducir la fase 3c.

E = personas esperadas entre los varones de EE. UU. nacidos en 1920-50 si todos escribieran su nombre en ese formato.
nulo: las mismas reordenaciones al azar de las 13 posiciones que en 3c (semilla 1970, las 1000 primeras)
y p(máx) por familia (40 clásicas de la fase 3, 156 saltos con todos los puntos de partida, 12 vallas).
p(máx) se da de dos formas: remuestreando bloques del nulo, como en 3c (da 0 si el observado supera el máximo del nulo),
y la cota conservadora 1 - (1 - q)^k con q = (1 + reordenaciones con E ≥ observado) / (1 + reordenaciones).

en vez del índice de la fase 2b usamos tries de las listas: se recorren letra a letra respetando la sustitución,
lo que permite encadenar cualquier número de piezas (prefijo, nombre, segundo nombre, apellido).
"""
import random
import sys
from multiprocessing import Pool
from pathlib import Path

from fase2b_sensibilidad import leer
from fase3_escitala import Z13
from fase3c_familia_completa import familias

RAIZ = Path(__file__).resolve().parent.parent
N = len(Z13)
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
SEMILLA = 1970
FIN = "$"


def trie(palabras: dict[str, float]) -> dict:
    #cada nodo es un dict letra -> hijo; FIN guarda la probabilidad de la palabra que acaba ahí
    raiz = {}
    for w, p in palabras.items():
        nodo = raiz
        for ch in w:
            nodo = nodo.setdefault(ch, {})
        nodo[FIN] = nodo.get(FIN, 0.0) + p
    return raiz


def recorrer(s: str, partes: list[dict], recoger=None) -> float:
    """probabilidad total de que la concatenación de una palabra de cada parte encaje con s bajo sustitución simple.

    si recoger es una lista, añade (cortes, texto, probabilidad) por cada encaje."""
    n, ult = len(s), len(partes) - 1
    m, usadas = {}, set()
    total = 0.0

    def rec(i, j, nodo, peso, cortes):
        nonlocal total
        if FIN in nodo:
            w = peso * nodo[FIN]
            if j == ult:
                if i == n:
                    total += w
                    if recoger is not None:
                        recoger.append((cortes, "".join(m[c] for c in s), w))
            elif i < n:
                rec(i, j + 1, partes[j + 1], w, cortes + (i,))
        if i == n:
            return
        c = s[i]
        if c in m:
            hijo = nodo.get(m[c])
            if hijo is not None:
                rec(i + 1, j, hijo, peso, cortes)
            return
        for l, hijo in nodo.items():
            if l == FIN or l in usadas:
                continue
            m[c] = l
            usadas.add(l)
            rec(i + 1, j, hijo, peso, cortes)
            usadas.discard(l)
            del m[c]

    rec(0, 0, partes[0], 1.0, ())
    return total


#se construyen al importar el módulo (en el padre y en cada proceso hijo)
NOM, APE = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
TOT_NOM, TOT_APE = sum(NOM.values()), sum(APE.values())
T_NOM = trie({k: v / TOT_NOM for k, v in NOM.items()})
T_APE = trie({k: v / TOT_APE for k, v in APE.items()})
FORMATOS = {
    "nombre + apellido (control 3c)": [T_NOM, T_APE],
    "MR + nombre + apellido": [trie({"MR": 1.0}), T_NOM, T_APE],
    "DR + nombre + apellido": [trie({"DR": 1.0}), T_NOM, T_APE],
    "nombre + segundo nombre + apellido": [T_NOM, T_NOM, T_APE],
    "apellido + nombre": [T_APE, T_NOM],
}


def es(s: str) -> tuple[float, ...]:
    return tuple(TOT_NOM * recorrer(s, p) for p in FORMATOS.values())


def main() -> None:
    rng = random.Random(SEMILLA)
    azar = []
    for _ in range(N_AZAR):
        p = list(range(N))
        rng.shuffle(p)
        azar.append("".join(Z13[i] for i in p))
    fam = familias()
    todas = sorted({s for f in fam.values() for s in f} | {Z13})
    with Pool() as pool:
        e_azar = pool.map(es, azar, chunksize=10)
        e_todas = dict(zip(todas, pool.map(es, todas, chunksize=2)))

    rng_b = random.Random(SEMILLA + 1)
    out = ["# Fase 14: formatos de nombre que faltaban × transposiciones", "",
           "↑ [Informe](INFORME.md) · [Fase 3c](fase3c_familia_completa.md) · Generado por `src/fase14_formatos_escitala.py`", "",
           f"Nulo: {N_AZAR} reordenaciones al azar de las 13 posiciones (semilla {SEMILLA}, las mismas que las primeras de la fase 3c). "
           f"E = personas esperadas entre {TOT_NOM:,} varones de EE. UU. nacidos en 1920-50 si todos escribieran su nombre en ese formato "
           "(sustitución simple; nombre, segundo nombre y apellido independientes; apellidos de 2010). "
           "«p(máx)» = probabilidad de que el máximo de una familia del mismo tamaño formada por reordenaciones al azar llegue al máximo observado. "
           "La fila de control (nombre + apellido) debe coincidir con la fase 3c.", ""]
    out += ["## Nulo (reordenaciones al azar)", "", "| Formato | media | mediana | p95 | p99 | máximo |", "|---|---|---|---|---|---|"]
    for m, etiqueta in enumerate(FORMATOS):
        v = sorted(e[m] for e in e_azar)
        out.append(f"| {etiqueta} | {sum(v)/len(v):.3f} | {v[len(v)//2]:.3f} | {v[int(.95*len(v))]:.3f} | {v[int(.99*len(v))]:.3f} | {v[-1]:.2f} |")
    o = e_todas[Z13]
    out += ["", "Lectura original `" + Z13 + "`: " + "; ".join(
        f"{et} E = {o[m]:.3f} (fracción al azar con E ≥: {sum(e[m] >= o[m] for e in e_azar)/N_AZAR:.3f})" for m, et in enumerate(FORMATOS)), ""]
    for nf, f in fam.items():
        out += [f"## {nf} ({len(f)} lecturas)", "", "| Formato | máximo observado | lectura | fracción al azar con E ≥ | p(máx) remuestreo | p(máx) cota |", "|---|---|---|---|---|---|"]
        for m, etiqueta in enumerate(FORMATOS):
            s_max = max(f, key=lambda s: e_todas[s][m])
            x = e_todas[s_max][m]
            v = [e[m] for e in e_azar]
            bloques = [max(rng_b.sample(v, len(f))) for _ in range(3000)]
            p_max = sum(b >= x for b in bloques) / len(bloques)
            q = (1 + sum(t >= x for t in v)) / (1 + len(v))
            out.append(f"| {etiqueta} | {x:.2f} | {f[s_max]} (`{s_max}`) | {sum(t >= x for t in v)/len(v):.4f} | {p_max:.3f} | {1 - (1 - q) ** len(f):.3f} |")
        out.append("")
    #ejemplos de encajes en las mejores lecturas de cada formato nuevo
    out += ["## Ejemplos (los encajes de más peso en la mejor lectura de cada formato, todas las familias)", ""]
    for m, (etiqueta, partes) in enumerate(FORMATOS.items()):
        s_max = max(todas, key=lambda s: e_todas[s][m])
        enc = []
        recorrer(s_max, partes, enc)
        enc.sort(key=lambda x: -x[2])
        ej = ", ".join(" ".join(t[a:b] for a, b in zip((0,) + c, c + (N,))) + f" ({TOT_NOM * w:.2f})" for c, t, w in enc[:6])
        out.append(f"- **{etiqueta}**: `{s_max}` E = {e_todas[s_max][m]:.2f} → {ej or '—'}")
    out.append("")
    (RAIZ / "resultados" / "fase14_formatos_escitala.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
