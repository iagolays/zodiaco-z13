"""fase 7: lectura «informática» del Z13 y del Z32 (binario, hexadecimal, complementos a 1 y a 2).

lo que se aplica letra a letra (binario -> complemento -> letra) es otra sustitución simple, y para el Z13 la
fase 2 ya cubre todas. aquí probamos lo que no es sustitución: el mensaje como un flujo de bits.
1. letras con la clave del Z408 o del Z340
2. letra -> bits: A1Z26 en 5 bits (como el télex), ASCII en 7 u 8 bits
3. flujo: tal cual, complemento a 1 (invertir todo) o a 2 (invertir y sumar 1), y cada uno también al revés
4. volver a cortar en trozos de 4 (BCD/hex), 5, 6, 7 u 8 bits
5. puntuación = fracción de trozos que dan algo legible: con 4 bits, dígito 0-9 (BCD); con 5, letra A-Z
   (A1Z26); con 6, 7 u 8, letra, dígito o espacio en ASCII. trozos con bits desconocidos no cuentan
nulo: claves al azar con la misma distribución de letras; corregimos por el número total de pruebas.
"""
import random
import sys
from pathlib import Path

from fase1_sistema import mapa
from modelo import leer_seq

N_AZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 500
CIFRADOS = {"Z13": leer_seq("z13.txt"), "Z32": leer_seq("z32.txt")}


def bits_de(letra: str, cod: str) -> str:
    if letra == "?":
        return "x" * {"5": 5, "7": 7, "8": 8}[cod]
    n = ord(letra) - 64 if cod == "5" else ord(letra)
    return format(n, f"0{cod}b")


def complemento(b: str, tipo: str) -> str:
    if tipo == "sin":
        return b
    inv = "".join({"0": "1", "1": "0", "x": "x"}[c] for c in b)
    if tipo == "C1":
        return inv
    #complemento a 2: invertir y sumar 1 (el acarreo se para en el primer 0; si hay una x por medio, queda desconocido)
    l = list(inv)
    for i in range(len(l) - 1, -1, -1):
        if l[i] == "x":
            break
        if l[i] == "0":
            l[i] = "1"
            break
        l[i] = "0"
    return "".join(l)


def legible(trozo: str, w: int):
    if "x" in trozo:
        return None
    n = int(trozo, 2)
    if w == 4:
        return n <= 9
    if w == 5:
        return 1 <= n <= 26
    return chr(n).isalnum() and chr(n).isascii() or n == 32


def puntuar(texto: str, cod: str, comp: str, rev: bool, w: int) -> float:
    b = complemento("".join(bits_de(c, cod) for c in texto), comp)
    if rev:
        b = b[::-1]
    v = [legible(b[i:i + w], w) for i in range(0, len(b) - w + 1, w)]
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else 0.0


def decodificar(texto, cod, comp, rev, w):
    b = complemento("".join(bits_de(c, cod) for c in texto), comp)
    b = b[::-1] if rev else b
    out = ""
    for i in range(0, len(b) - w + 1, w):
        t = b[i:i + w]
        if "x" in t:
            out += "?"
            continue
        n = int(t, 2)
        out += str(n) if w == 4 and n <= 9 else chr(64 + n) if w == 5 and 1 <= n <= 26 else chr(n) if w > 5 and (chr(n).isalnum() and chr(n).isascii() or n == 32) else "·"
    return out


def main():
    rng = random.Random(1970)
    pruebas = []
    for nc, z in CIFRADOS.items():
        for nk in ("408", "340"):
            clave = mapa(leer_seq(f"z{nk}.txt"), leer_seq(f"z{nk}_plain.txt"))
            texto = "".join(clave.get(c, "?") for c in z)
            sim = [c for c in set(z) if c in clave]
            let = [clave[c] for c in sim]
            azar = []
            for _ in range(N_AZAR):
                rng.shuffle(let)
                k = dict(zip(sim, let))
                azar.append("".join(k.get(c, "?") for c in z))
            for cod in ("5", "7", "8"):
                for comp in ("sin", "C1", "C2"):
                    for rev in (False, True):
                        for w in (4, 5, 6, 7, 8):
                            obs = puntuar(texto, cod, comp, rev, w)
                            p = sum(puntuar(t, cod, comp, rev, w) >= obs for t in azar) / N_AZAR
                            pruebas.append((p, obs, nc, nk, cod, comp, rev, w, decodificar(texto, cod, comp, rev, w)))
    pruebas.sort()
    n = len(pruebas)
    out = ["# Fase 7: binario, hexadecimal y complementos", "", "↑ [Informe](INFORME.md) · Generado por `src/fase7_binario.py`", "",
           f"{n} pruebas (2 cifrados × 2 claves × 3 codificaciones × 3 complementos × 2 sentidos × 5 anchos), {N_AZAR} claves al azar cada una. "
           f"Con {n} pruebas, por azar se esperan unas {n * 0.01:.1f} con p ≤ 0,01 y {n * 0.05:.0f} con p ≤ 0,05.", "",
           f"Observadas: {sum(x[0] <= 0.01 for x in pruebas)} con p ≤ 0,01 y {sum(x[0] <= 0.05 for x in pruebas)} con p ≤ 0,05.", "",
           "Las 10 mejores:", "", "| p | legible | cifrado | clave | bits/letra | complemento | al revés | ancho | resultado |", "|---|---|---|---|---|---|---|---|---|"]
    for p, obs, nc, nk, cod, comp, rev, w, dec in pruebas[:10]:
        out.append(f"| {p:.3f} | {obs:.2f} | {nc} | Z{nk} | {cod} | {comp} | {'sí' if rev else 'no'} | {w} | `{dec}` |")
    texto = "\n".join(out)
    (Path(__file__).resolve().parent.parent / "resultados" / "fase7_binario.md").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
