"""fase 8: ¿cuánta gente «está» en una carta como anagrama?

los Case Breakers (2021) dicen que todas las letras de GARY FRANCIS POSTE están en la tarjeta de Halloween
(27/10/1970) y que con las que sobran se forma otro mensaje. lo medimos con el censo: qué fracción de varones
nacidos en EE. UU. entre 1920 y 1950 tiene todas las letras de su nombre (con repeticiones) dentro del texto.
formatos: nombre + apellido y nombre + segundo nombre + apellido (segundo nombre sacado de la misma lista de
nombres, independiente). muestreo de 200 000 personas.
también lo aplicamos a las 18 letras finales del Z408 (EBEORIETEMETHHPITI): subconjunto y anagrama exacto.
"""
import random
from collections import Counter
from pathlib import Path

from fase2b_sensibilidad import leer

RAIZ = Path(__file__).resolve().parent.parent
MANO = "PARADICE SLAVES BY FIRE BY GUN BY KNIFE BY ROPE 4-TEEN PEEK-A-BOO YOU ARE DOOMED Z"
IMPRESO = "FROM YOUR SECRET PAL I FEEL IT IN MY BONES YOU ACHE TO KNOW MY NAME AND SO ILL CLUE YOU IN BUT THEN WHY SPOIL THE GAME BOO HAPPY HALLOWEEN"
Z408_18 = "EBEORIETEMETHHPITI"
TEXTOS = {"tarjeta entera": MANO + " " + IMPRESO, "solo lo escrito a mano": MANO, "18 letras finales del Z408": Z408_18}
N = 200_000


def letras(t):
    return Counter(c for c in t.upper() if c.isalpha())


def cabe(nombre: Counter, texto: Counter) -> bool:
    return all(texto[c] >= n for c, n in nombre.items())


def main():
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    rng = random.Random(1970)
    ln, wn = zip(*nom.items())
    la, wa = zip(*ape.items())
    #sacamos todo de golpe: con choices uno a uno se recalculan los pesos acumulados cada vez
    gente = list(zip(rng.choices(ln, wn, k=N), rng.choices(ln, wn, k=N), rng.choices(la, wa, k=N)))
    out = ["# Fase 8: nombres escondidos como anagrama", "", "↑ [Informe](INFORME.md) · Generado por `src/fase8_anagramas_nombre.py`", "",
           f"Muestra de {N:,} varones (nombre, segundo nombre y apellido con sus frecuencias, independientes). "
           "«Cabe» = todas las letras del nombre, con repeticiones, están en el texto.", "",
           "| Texto | letras | GARY FRANCIS POSTE cabe | nombre + apellido: fracción que cabe | con segundo nombre: fracción que cabe |",
           "|---|---|---|---|---|"]
    for nt, t in TEXTOS.items():
        c = letras(t)
        poste = "sí" if cabe(letras("GARYFRANCISPOSTE"), c) else "no"
        f2 = sum(cabe(letras(a + b), c) for a, _, b in gente) / N
        f3 = sum(cabe(letras(a + m + b), c) for a, m, b in gente) / N
        out.append(f"| {nt} | {sum(c.values())} | {poste} | {f2:.1%} (≈{f2 * 38_259_246:,.0f} personas) | {f3:.1%} (≈{f3 * 38_259_246:,.0f}) |")
    #anagrama exacto de las 18 letras del Z408
    c18 = letras(Z408_18)
    ex2 = sum(letras(a + b) == c18 for a, _, b in gente) / N
    ex3 = sum(letras(a + m + b) == c18 for a, m, b in gente) / N
    out += ["", f"Anagrama exacto de las 18 letras del Z408: nombre + apellido {ex2:.4%}, con segundo nombre {ex3:.4%} de la muestra.", ""]
    (RAIZ / "resultados" / "fase8_anagramas_nombre.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
