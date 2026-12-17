"""fase 11: ¿y si las letras latinas del Z13 son texto en claro?

idea: en AENz0K0M0[NAM las letras A, E, N, K, M se leen tal cual (texto en claro) y solo los símbolos
0 (círculo con X), z (⊕) y [ (⊥ curvado) son cifrado. el nombre sería AEN?·K·M·?NAM:
- los tres 0 son el mismo símbolo, así que son la misma letra X
- variante «libre»: X puede ser cualquier letra, también A, E, N, K o M
- variante «distinta»: X no puede ser una de las letras que aparecen en claro (si fuera una de ellas,
  ¿para qué cifrarla?)
- z y [ son cualquier letra cada uno (aparecen una sola vez, no imponen nada)
también probamos la lectura al revés (MAN[0M0K0zNEA).

contamos personas esperadas = población × P(nombre) × P(apellido) (× P(segundo nombre) o P(inicial)),
suponiendo independencia, igual que en la fase 2b. para nombre + segundo nombre + apellido usamos la
misma lista de nombres de pila como segundos nombres (es una cota generosa: no todo el mundo tiene uno).
el cálculo es exacto (no hay muestreo), la semilla solo se fija por coherencia con el resto del proyecto.
"""
import random
import string
from collections import defaultdict
from pathlib import Path

from fase2b_sensibilidad import leer

RAIZ = Path(__file__).resolve().parent.parent
SEMILLA = 1970
Z13 = "AENz0K0M0[NAM"
LITERALES = set("AENKM")
VARIABLES = {"z", "[", "0"}  #símbolos que serían cifrado
COMPARTIDA = "0"  #única variable que liga segmentos entre sí


def plantilla(z):
    #cada posición: ("lit", letra) o ("var", símbolo)
    return [("var", c) if c in VARIABLES else ("lit", c) for c in z]


def encaja(palabra, tpl, prohibidas):
    #devuelve la letra que toma el 0 en este trozo (None si no aparece) o False si no encaja
    x = None
    for l, (t, c) in zip(palabra, tpl):
        if t == "lit":
            if l != c:
                return False
        elif c == COMPARTIDA:
            if l in prohibidas or (x is not None and x != l):
                return False
            x = l
    return x


def tabla(dicc, tot, tpl, prohibidas):
    #para un trozo de la plantilla: letra del 0 -> [(palabra, prob)]
    res = defaultdict(list)
    for w, n in dicc.items():
        if len(w) == len(tpl):
            x = encaja(w, tpl, prohibidas)
            if x is not False:
                res[x].append((w, n / tot))
    return res


def combinar(trozos):
    #trozos: lista de tablas; combinamos exigiendo la misma letra del 0 en todos
    combos = []
    letras = set(string.ascii_uppercase)
    for x in letras:
        listas = []
        for t in trozos:
            cand = t.get(x, []) + t.get(None, [])
            if not cand:
                break
            listas.append(cand)
        else:
            def rec(i, acc, p):
                if i == len(listas):
                    combos.append((p, acc))
                    return
                for w, q in listas[i]:
                    rec(i + 1, acc + [w], p * q)
            rec(0, [], 1.0)
    #las combinaciones sin 0 en ningún trozo se habrían contado 26 veces; aquí siempre hay 0, pero por si acaso
    vistos = {}
    for p, acc in combos:
        vistos[tuple(acc)] = p
    return [(p, list(a)) for a, p in vistos.items()]


def analizar_literal(z, nom, ape, tot_nom, tot_ape, inic, prohibidas):
    tpl, N = plantilla(z), len(z)
    resultados = {}
    #nombre + apellido
    combos = []
    for k in range(2, N - 1):
        combos += combinar([tabla(nom, tot_nom, tpl[:k], prohibidas), tabla(ape, tot_ape, tpl[k:], prohibidas)])
    resultados["nombre + apellido"] = combos
    #nombre + inicial + apellido
    ini = {l: n for l, n in inic.items()}
    combos = []
    for k in range(2, N - 2):
        combos += combinar([tabla(nom, tot_nom, tpl[:k], prohibidas), tabla(ini, tot_nom, tpl[k:k + 1], prohibidas),
                            tabla(ape, tot_ape, tpl[k + 1:], prohibidas)])
    resultados["nombre + inicial + apellido"] = combos
    #nombre + segundo nombre + apellido
    combos = []
    for k in range(2, N - 3):
        for j in range(k + 2, N - 1):
            combos += combinar([tabla(nom, tot_nom, tpl[:k], prohibidas), tabla(nom, tot_nom, tpl[k:j], prohibidas),
                                tabla(ape, tot_ape, tpl[j:], prohibidas)])
    resultados["nombre + segundo nombre + apellido"] = combos
    return resultados


def main():
    random.seed(SEMILLA)
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    out = ["# Fase 11: las letras latinas del Z13 como texto en claro", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase11_letras_literales.py`", "",
           "Hipótesis: A, E, N, K, M se leen tal cual; solo 0 (los tres iguales), z y [ son cifrado. "
           f"Personas esperadas entre {tot_nom:,} varones (EE. UU., 1920-50), suponiendo independencia entre partes. "
           "«Segundo nombre» usa la misma lista de nombres de pila (cota generosa).", ""]
    lecturas = {"estándar AEN z 0K0M0 [ NAM": Z13, "al revés MAN [ 0M0K0 z NEA": Z13[::-1]}
    variantes = {"0 libre (cualquier letra)": set(), "0 distinto de A, E, N, K, M": LITERALES}
    resumen = ["| Lectura | Variante del 0 | Formato | combinaciones | personas esperadas |", "|---|---|---|---|---|"]
    detalle = []
    for nl, z in lecturas.items():
        for nv, proh in variantes.items():
            res = analizar_literal(z, nom, ape, tot_nom, tot_ape, inic, proh)
            for fmt, combos in res.items():
                e = tot_nom * sum(p for p, _ in combos)
                resumen.append(f"| {nl} | {nv} | {fmt} | {len(combos)} | {e:.3f} |")
                if combos:
                    detalle += [f"### {nl} · {nv} · {fmt}", ""]
                    for p, ws in sorted(combos, reverse=True)[:25]:
                        detalle.append(f"- {' '.join(ws)} — ~{tot_nom * p:.4f} personas")
                    detalle.append("")
    #diagnóstico: cuántos nombres de pila y apellidos encajan por separado con el principio / el final
    diag = ["## Por qué (piezas que encajan por separado, 0 libre)", "",
            "| Lectura | nombres de pila que encajan con el principio | apellidos que encajan con el final |", "|---|---|---|"]
    for nl, z in lecturas.items():
        tpl = plantilla(z)
        n_ok = [w for w in nom if 2 <= len(w) <= 11 and encaja(w, tpl[:len(w)], set()) is not False]
        a_ok = [w for w in ape if 2 <= len(w) <= 11 and encaja(w, tpl[-len(w):], set()) is not False]
        diag.append(f"| {nl} | {len(n_ok)} ({', '.join(sorted(n_ok, key=lambda w: -nom[w])[:6])}) | "
                    f"{len(a_ok)} ({', '.join(sorted(a_ok, key=lambda w: -ape[w])[:6])}) |")
    out += ["## Resumen", ""] + resumen + [""] + diag + ["", "## Nombres concretos (hasta 25 por caso, ordenados por personas esperadas)", ""]
    out += detalle if detalle else ["Ninguna combinación encaja.", ""]
    (RAIZ / "resultados" / "fase11_letras_literales.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
