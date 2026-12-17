"""fase 13: ¿es el Z13 un dibujo? simetría y regularidad frente a dos nulos.

idea: si el Z13 no es un mensaje sino una composición visual (símbolos colocados por cómo quedan), debería
ser más simétrico o regular de lo que sale al azar. medidas (posiciones 1..13, espejo de i = 14 - i):
- M1 espejo_igual: nº de pares espejo (i, 14-i), i = 1..6, con el mismo símbolo (0..6)
- M2 espejo_clase: nº de pares espejo con la misma clase, «letra latina» (mayúscula A-Z en la notación de
  Oranchak) o «símbolo» (todo lo demás: z = ⊕, 0 = círculo con X, [ = ⊥ curvado…) (0..6)
- M3 equiespaciadas: nº de ternas (i, i+d, i+2d), d ≥ 1, con el mismo símbolo (como 5, 7, 9)
- M4 conjunta: M2 = 6 y M1 ≥ observado (palíndromo de clases perfecto con al menos tantos iguales)
- M5 repetición: nº de pares de posiciones con el mismo símbolo (contexto: cuánta repetición hay)

nulos (100 000 secuencias cada uno, semilla fija):
- A: 13 símbolos independientes con las frecuencias de símbolos del Z408 + Z340 juntos
- B: permutaciones al azar del propio Z13 (conserva su multiconjunto: mismas letras y símbolos, mismas
  repeticiones, mismas clases; solo cambia el orden)
p = fracción de secuencias del nulo con medida ≥ la del Z13.

honestidad sobre la elección: estas medidas NO se fijaron a ciegas. conocíamos el Z13 de antes, la terna
5, 7, 9 es justo lo que motivó M3, y M2 (clases en espejo) se eligió sabiendo que el Z13 empieza y acaba
con letras latinas y tiene los símbolos en el centro. M2 y M4 son, por tanto, medidas a posteriori: un p
pequeño en ellas no es prueba, solo una descripción. M1 y M5 son las más «genéricas». la definición de
clase por mayúscula es una aproximación (en la notación de Oranchak algunos glifos tipo letra van en
minúscula o con signos).
"""
import random
from collections import Counter
from pathlib import Path

from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
SEMILLA = 1970
N_SIM = 100_000
Z13 = "AENz0K0M0[NAM"
N = len(Z13)


def clase(c):
    return "L" if "A" <= c <= "Z" else "S"


def medidas(s):
    m1 = sum(s[i] == s[N - 1 - i] for i in range(N // 2))
    m2 = sum(clase(s[i]) == clase(s[N - 1 - i]) for i in range(N // 2))
    m3 = sum(s[i] == s[i + d] == s[i + 2 * d] for d in range(1, N // 2 + 1) for i in range(N - 2 * d))
    m5 = sum(s[i] == s[j] for i in range(N) for j in range(i + 1, N))
    return m1, m2, m3, m5


def main():
    rng = random.Random(SEMILLA)
    pool = Counter(leer_seq("z408.txt") + leer_seq("z340.txt"))
    simbolos, pesos = list(pool), list(pool.values())
    obs = medidas(Z13)
    nombres = ["M1 espejo_igual", "M2 espejo_clase", "M3 equiespaciadas", "M5 repetición"]
    nulos = {"A: frecuencias Z408+Z340": lambda: rng.choices(simbolos, pesos, k=N),
             "B: permutaciones del Z13": lambda: rng.sample(Z13, N)}
    out = ["# Fase 13: ¿es el Z13 un dibujo? (simetría y regularidad)", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase13_simetria.py`", "",
           f"Z13 = `{Z13}`, clases `{''.join(clase(c) for c in Z13)}` (L = letra latina, S = símbolo). "
           f"{N_SIM:,} secuencias por nulo, semilla {SEMILLA}. p = fracción del nulo con medida ≥ la observada.", "",
           "**Aviso:** las medidas se eligieron conociendo el Z13. M3 la sugirió la terna 5, 7, 9 y M2/M4 la "
           "forma «letras fuera, símbolos dentro»; son a posteriori y su p no es una prueba. M1 y M5 son genéricas.", "",
           "| Medida | Z13 | " + " | ".join(f"{n} (media · p)" for n in nulos) + " |", "|---|---|" + "---|" * len(nulos)]
    res = {}
    for nn, gen in nulos.items():
        v = [medidas(gen()) for _ in range(N_SIM)]
        res[nn] = v
    for k, nm in enumerate(nombres):
        celdas = []
        for nn in nulos:
            col = [x[k] for x in res[nn]]
            celdas.append(f"{sum(col)/N_SIM:.2f} · {sum(c >= obs[k] for c in col)/N_SIM:.4f}")
        out.append(f"| {nm} | {obs[k]} | " + " | ".join(celdas) + " |")
    celdas = [f"— · {sum(x[1] == 6 and x[0] >= obs[0] for x in res[nn])/N_SIM:.4f}" for nn in nulos]
    out.append(f"| M4 conjunta (M2 = 6 y M1 ≥ {obs[0]}) | sí | " + " | ".join(celdas) + " |")
    #m3 condicionado: en el nulo A casi nunca hay un símbolo tres veces, así que también lo damos condicionado
    for nn in nulos:
        con3 = [x for x in res[nn] if x[3] >= obs[3]]
        if con3:
            out.append(f"\nNulo {nn}, solo secuencias con repetición ≥ {obs[3]} ({len(con3):,}): "
                       f"p(M1 ≥ {obs[0]}) = {sum(x[0] >= obs[0] for x in con3)/len(con3):.4f}, "
                       f"p(M3 ≥ {obs[2]}) = {sum(x[2] >= obs[2] for x in con3)/len(con3):.4f}")
    out.append("")
    (RAIZ / "resultados" / "fase13_simetria.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
