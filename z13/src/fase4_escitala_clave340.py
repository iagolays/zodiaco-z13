"""fase 4 (método 6 de ideas/03): escítala + clave del Z340.

para cada una de las 40 lecturas de la fase 3 aplicamos la clave del Z340 a los símbolos que comparte con el Z13
(A E N z K M) y probamos todas las letras para los dos que no tiene (0 y [): 26*26 = 676 textos por lectura.
cada texto se mira de dos formas:
- nombre real: nombre (SSA) + apellido (censo), o nombre + inicial + apellido
- frase: se puede partir entero en palabras de las 10 000 más comunes del inglés (1 letra solo A o I)
nulo: lo mismo con 300 claves al azar (letras con frecuencias del inglés para los 6 símbolos conocidos).
"""
import random
from pathlib import Path

from fase1_sistema import mapa
from fase2b_sensibilidad import leer
from fase3_escitala import lecturas
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
FREQ = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, .15, .77, 4.0, 2.4, 6.7, 7.5, 1.9, .095, 6.0, 6.3, 9.1, 2.8, .98, 2.4, .15, 2.0, .074]
#las palabras de 1-2 letras de la lista traen mucha basura (AA, OB...): solo dejamos las de verdad
CORTAS = set("A I AM AN AS AT BE BY DO GO HE IF IN IS IT ME MY NO OF OH OK ON OR SO TO UP US WE".split())
PAL = set()
for w in (Path(__file__).resolve().parent / "palabras_10000.txt").read_text().split():
    w = w.strip().upper()
    if w.isalpha() and (len(w) > 2 or w in CORTAS):
        PAL.add(w)
NOM, APE = set(leer("nombres_hombre_1920_1950.csv")), set(leer("apellidos_censo_2010.csv"))


def frase(s):
    """mínimo número de palabras en que se parte s (0 si no se puede)"""
    INF = 99
    best = [0] + [INF] * len(s)
    for i in range(1, len(s) + 1):
        best[i] = min([best[j] + 1 for j in range(max(0, i - 15), i) if best[j] < INF and s[j:i] in PAL] or [INF])
    return 0 if best[-1] == INF else best[-1]


def nombre(s):
    for k in range(2, len(s) - 1):
        if s[:k] in NOM and s[k:] in APE:
            return True
        if k < len(s) - 2 and s[:k] in NOM and s[k + 1:] in APE:
            return True
    return False


def textos(z, clave):
    libres = sorted({c for c in z if c not in clave})
    for a in AB:
        for b in AB:
            m = dict(clave)
            m.update(zip(libres, (a, b)))
            yield "".join(m[c] for c in z)


def contar(z, clave):
    f, n, ej = 0, 0, []
    for t in textos(z, clave):
        ff, nn = frase(t), nombre(t)
        f += ff > 0
        n += nn
        if ff or nn:
            ej.append((ff or 99, t))
    return f, n, [t for _, t in sorted(ej)]


def main():
    k340 = mapa(leer_seq("z340.txt"), leer_seq("z340_plain.txt"))
    z13 = leer_seq("z13.txt")
    comunes = sorted({c for c in z13 if c in k340})
    clave = {c: k340[c] for c in comunes}
    random.seed(1970)
    nulas = [dict(zip(comunes, random.choices(AB, FREQ, k=len(comunes)))) for _ in range(300)]
    out = ["# Fase 4: escítala + clave del Z340 (método 6)", "",
           "↑ [Informe](INFORME.md) · [Métodos sin probar](../ideas/03%20Métodos%20sin%20probar.md) · Generado por `src/fase4_escitala_clave340.py`", "",
           f"Clave del Z340 en los símbolos comunes: {', '.join(f'`{c}`→{clave[c]}' for c in comunes)}. "
           "Los símbolos `0` y `[` no están en el Z340: se prueban las 676 combinaciones. "
           "«Frases» = textos que se parten enteros en palabras de las 10 000 más comunes del inglés (de 1-2 letras solo las reales: A, I, AN, OF, TO…); los ejemplos van de menos a más palabras; "
           "«nombres» = nombre + apellido (o + inicial) de las listas. "
           "Percentil = fracción de 300 claves al azar con tantas frases o más (cuanto más bajo, más raro).", "",
           "| Lectura | Símbolos | frases | nombres | percentil frases | ejemplos |", "|---|---|---|---|---|---|"]
    tot_f = tot_n = 0
    for nom_l, z in lecturas().items():
        f, n, ej = contar(z, clave)
        tot_f += f
        tot_n += n
        nf = [contar(z, k)[0] for k in nulas[:60]]
        pct = sum(x >= f for x in nf) / len(nf)
        out.append(f"| {nom_l} | `{z}` | {f} | {n} | {pct:.2f} | {', '.join(ej[:6])} |")
        print(out[-1], flush=True)
    out += ["", f"Total: {tot_f} frases y {tot_n} nombres en {len(lecturas()) * 676:,} textos.", ""]
    (RAIZ / "resultados" / "fase4_escitala_clave340.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
