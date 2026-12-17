"""fase 17: el Z13 como clave de una transposición por columnas del Z32.

el Z13 (abril de 1970) llega antes que el Z32 (junio de 1970). idea: que sus 13 símbolos sean la palabra clave
de una transposición por columnas: el Z32 se escribe en filas de 13 (13 + 13 + 6) y las columnas se leen en el
orden que marca la clave. reglas para ordenar los símbolos, fijadas antes de mirar:
- R1: letras latinas (A, E, K, M, N) por orden alfabético, luego los símbolos por orden de aparición
- R2: por orden de primera aparición
- R3: el Z13 traducido con la clave del Z408, por orden alfabético (huecos al final)
- R4: lo mismo con la clave del Z340
empates de izquierda a derecha. cada regla en las dos direcciones (cifrar/descifrar) y al derecho y al revés.
puntuación: trigramas de inglés tras aplicar la clave del Z408 o del Z340 (como la fase 6).
nulos: (a) claves de sustitución al azar, máximo de la familia; (b) claves de columnas al azar de longitud 13.
"""
import random
import sys
from pathlib import Path

from fase1_sistema import mapa
from fase6_z32_escitala import Z32, aplicar, puntuar
from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
Z13 = leer_seq("z13.txt")
N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
CLAVES = {n: mapa(leer_seq(f"z{n}.txt"), leer_seq(f"z{n}_plain.txt")) for n in ("408", "340")}


def rangos(claves_orden: list) -> list[int]:
    #orden de lectura de las columnas: estable, empates de izquierda a derecha
    return sorted(range(len(claves_orden)), key=lambda i: (claves_orden[i], i))


def reglas() -> dict[str, list[int]]:
    aparicion = {}
    for c in Z13:
        aparicion.setdefault(c, len(aparicion))
    latinas = set("AEKMN")
    r = {"R1 alfabética + símbolos": rangos([(0, c) if c in latinas else (1, aparicion[c]) for c in Z13]),
         "R2 primera aparición": rangos([aparicion[c] for c in Z13])}
    for n in ("408", "340"):
        r[f"R{3 if n == '408' else 4} clave del Z{n}"] = rangos([CLAVES[n].get(c, "~") for c in Z13])
    return r


def columnas(s: str, orden: list[int], w: int = 13) -> str:
    filas = [s[i:i + w] for i in range(0, len(s), w)]
    return "".join("".join(f[j] for f in filas if j < len(f)) for j in orden)


def inversa(f, s):
    idx = f("".join(chr(0x100 + i) for i in range(len(s))))
    res = [""] * len(s)
    for pos, ch in enumerate(idx):
        res[ord(ch) - 0x100] = s[pos]
    return "".join(res)


def lecturas(orden: list[int]) -> dict[str, str]:
    a = columnas(Z32, orden)
    b = inversa(lambda x: columnas(x, orden), Z32)
    return {"cifrar": a, "cifrar, al revés": a[::-1], "descifrar": b, "descifrar, al revés": b[::-1]}


def main():
    rng = random.Random(1970)
    fam = {}
    for nr, orden in reglas().items():
        for nl, s in lecturas(orden).items():
            fam.setdefault(s, f"{nr}, {nl}")
    out = ["# Fase 17: el Z13 como clave de columnas del Z32", "", "↑ [Informe](INFORME.md) · Generado por `src/fase17_z13_clave_z32.py`", "",
           f"{len(fam)} lecturas distintas. Nulo (a): {N_AZAR} claves de sustitución al azar (máximo de la familia). "
           f"Nulo (b): {N_AZAR} órdenes de columnas al azar de longitud 13 (cada uno con sus 4 lecturas).", "",
           "| Clave | mejor lectura | puntuación | texto | p (a) | p (b) |", "|---|---|---|---|---|---|"]
    for n, clave in CLAVES.items():
        obs = {s: puntuar(aplicar(s, clave)) for s in fam}
        s_max = max(obs, key=obs.get)
        sim = [c for c in set(Z32) if c in clave]
        let = [clave[c] for c in sim]
        cnt_a = 0
        for _ in range(N_AZAR):
            rng.shuffle(let)
            k = dict(zip(sim, let))
            cnt_a += max(puntuar(aplicar(s, k)) for s in fam) >= obs[s_max]
        #nulo b: misma familia de tamaño, con órdenes de columnas al azar en vez de los sacados del Z13
        n_ord = len(reglas())
        cnt_b = 0
        for _ in range(N_AZAR):
            m = max(puntuar(aplicar(s, clave)) for _ in range(n_ord) for s in lecturas(rng.sample(range(13), 13)).values())
            cnt_b += m >= obs[s_max]
        out.append(f"| Z{n} | {fam[s_max]} | {obs[s_max]:.2f} | `{aplicar(s_max, clave)}` | {cnt_a / N_AZAR:.3f} | {cnt_b / N_AZAR:.3f} |")
    out += ["", "Con 2 claves, cada p se corrige ×2."]
    texto = "\n".join(out)
    (RAIZ / "resultados" / "fase17_z13_clave_z32.md").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
