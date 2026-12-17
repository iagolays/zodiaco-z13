"""fase 2: búsqueda por patrón (prerregistrada en resultados/fase2_prerregistro.md)."""
import csv
import random
import re
from collections import defaultdict
from pathlib import Path

from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
Z13 = leer_seq("z13.txt")
N = len(Z13)


def patron(s: str) -> tuple:
    vistos: dict = {}
    return tuple(vistos.setdefault(c, len(vistos)) for c in s)


PAT = patron(Z13)


def cumple_simple(c: str) -> bool:
    """sustitución simple: mismo patrón exacto"""
    return len(c) == N and patron(c) == PAT


def cumple_debil(c: str) -> bool:
    """homofónica: símbolo igual -> letra igual (letras iguales pueden venir de símbolos distintos)"""
    if len(c) != N:
        return False
    m: dict = {}
    return all(m.setdefault(s, l) == l for s, l in zip(Z13, c))


def distancia_simple(c: str) -> int:
    """cuántas posiciones hay que cambiar como mínimo para cumplir el patrón (exacto por búsqueda voraz acotada)"""
    if len(c) != N:
        return -1
    #agrupamos posiciones por símbolo; en cada grupo nos quedamos la letra mayoritaria, sin repetir letras entre grupos
    grupos = defaultdict(list)
    for i, s in enumerate(Z13):
        grupos[s].append(i)
    import itertools
    mejores = None
    gs = list(grupos.values())
    #opciones por grupo: letras que aparecen en el grupo (más "otra")
    opciones = [sorted({c[i] for i in g}) + ["*"] for g in gs]
    for elec in itertools.product(*opciones):
        letras = [e for e in elec if e != "*"]
        if len(letras) != len(set(letras)):
            continue
        coste = sum(sum(1 for i in g if e == "*" or c[i] != e) for g, e in zip(gs, elec))
        mejores = coste if mejores is None else min(mejores, coste)
    return mejores


def leer_freq(nombre: str) -> dict[str, int]:
    with open(RAIZ / "nombres" / nombre, encoding="utf-8") as f:
        return {r["name"]: int(r["n"]) for r in csv.DictReader(f) if re.fullmatch(r"[A-Z]+", r["name"])}


def main() -> None:
    nom, ape = leer_freq("nombres_hombre_1920_1950.csv"), leer_freq("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    ape_por_len = defaultdict(list)
    for a, n in ape.items():
        ape_por_len[len(a)].append((a, n))
    suma_len = {L: sum(n for _, n in v) for L, v in ape_por_len.items()}
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n

    formatos = {
        "NOMBRE+APELLIDO": [(x, n) for x, n in nom.items()],
        "INICIAL+APELLIDO": list(inic.items()),
        "NOMBRE+INICIAL+APELLIDO": None,
    }
    res = []
    ejemplos = {}

    def consistente(trozo: str, desde: int) -> bool:
        """el trozo, colocado en la posición 'desde', no rompe 'mismo símbolo -> misma letra'"""
        m: dict = {}
        return all(m.setdefault(Z13[desde + i], l) == l for i, l in enumerate(trozo))

    #índice de apellidos por longitud: solo los que son consistentes por sí mismos, agrupados por las letras
    #que caen en posiciones cuyo símbolo también sale antes (esas letras las fija el prefijo)
    indice = {}
    for k in range(2, N - 1):
        L = N - k
        ligadas = [i for i in range(k, N) if Z13[i] in Z13[:k]]
        idx = defaultdict(list)
        for a, an in ape_por_len.get(L, []):
            if consistente(a, k):
                idx[tuple(a[i - k] for i in ligadas)].append((a, an))
        indice[k] = (ligadas, idx)

    for fmt in formatos:
        peso_tot = peso_s = peso_d = 0.0
        n_comb = n_s = n_d = 0
        ej = []
        if fmt == "NOMBRE+INICIAL+APELLIDO":
            primeros = [(x + i, n * inic[i] / tot_nom) for x, n in nom.items() for i in inic]
        else:
            primeros = formatos[fmt]
        for pre, pn in primeros:
            k = len(pre)
            resto = N - k
            if resto < 2 or k < 1:
                continue
            lista = ape_por_len.get(resto, [])
            #el total se cuenta entero (también lo que no encaja) para que p_pob sea una fracción de toda la población
            n_comb += len(lista)
            peso_tot += (pn / tot_nom) * suma_len.get(resto, 0) / tot_ape
            if not lista or not consistente(pre, 0) or k not in indice:
                continue
            ligadas, idx = indice[k]
            m = {Z13[i]: pre[i] for i in range(k)}
            for a, an in idx.get(tuple(m[Z13[i]] for i in ligadas), []):
                c = pre + a
                w = (pn / tot_nom) * (an / tot_ape)
                if cumple_debil(c):
                    n_d += 1
                    peso_d += w
                    if cumple_simple(c):
                        n_s += 1
                        peso_s += w
                        ej.append((w, pre, a))
        ej.sort(reverse=True)
        ejemplos[fmt] = ej[:25]
        res.append((fmt, n_comb, n_s, peso_s / peso_tot, n_d, peso_d / peso_tot, len(ej)))

    #lista temática
    sosp = ["ARTHUR LEIGH ALLEN", "LAWRENCE KANE", "EARL VAN BEST", "GARY FRANCIS POSTE", "RICHARD GAIKOWSKI",
            "RICHARD MARSHALL", "ROSS SULLIVAN", "PAUL DOERR", "GIUSEPPE BEVILACQUA"]
    tema = []
    for s in sosp:
        p = s.split()
        tema += ["".join(p), p[0] + p[-1], p[0][0] + p[-1], p[0] + p[1][0] + p[-1] if len(p) > 2 else p[0] + p[-1]]
    texto = (RAIZ / "ideas" / "02 Ideas - pensamiento lateral e historia.md").read_text(encoding="utf-8")
    seccion = texto.split("## Cadenas candidatas para puntuar")[1].split("\n## ")[0]
    tema += re.findall(r"`([A-Z]+)`", seccion)
    tema = list(dict.fromkeys(tema))

    #comprobación del código: un nombre al azar cifrado con sustitución simple debe cumplir el patrón de su propio cifrado
    random.seed(1)
    ok = True
    for _ in range(1000):
        letras = random.sample("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 26)
        palabra = "".join(random.choice("ABCDEFGH") for _ in range(N))
        clave = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", letras))
        cif = "".join(clave[c] for c in palabra)
        ok &= patron(cif) == patron(palabra)
    out = ["# Fase 2: búsqueda por patrón", "",
           "↑ [Prerregistro](fase2_prerregistro.md) · Generado por `src/fase2_patron.py`", "",
           f"Patrón del Z13 `{Z13}`: `{' '.join(str(x + 1) for x in PAT)}`. Comprobación del código: {'OK' if ok else 'FALLO'}.", "",
           "## Población (SSA 1920-1950 × censo 2010)", "",
           "| Formato | combinaciones de 13 letras | cumplen H-simple | p_pob simple | cumplen H-débil | p_pob débil |",
           "|---|---|---|---|---|---|"]
    for fmt, nc, ns, ps, nd, pd, _ in res:
        out.append(f"| {fmt} | {nc:,} | {ns:,} | {ps:.2e} | {nd:,} | {pd:.2e} |")
    out += ["", "*p_pob = fracción de la población (ponderada por frecuencia) con nombre de 13 letras en ese formato que encaja.*", ""]
    for fmt, ej in ejemplos.items():
        if ej:
            out += [f"### Los nombres más frecuentes que cumplen H-simple: {fmt}", "",
                    ", ".join(f"{p} {a}" for _, p, a in ej), ""]
    out += ["## Lista temática", "", "| Candidato | letras | H-simple | H-débil | cambios para cumplir |", "|---|---|---|---|---|"]
    for c in tema:
        d = distancia_simple(c)
        out.append(f"| {c} | {len(c)} | {'✔' if cumple_simple(c) else '✘'} | {'✔' if cumple_debil(c) else '✘'} | {d if d >= 0 else 'otra longitud'} |")
    out.append("")
    (RAIZ / "resultados" / "fase2_patron.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
