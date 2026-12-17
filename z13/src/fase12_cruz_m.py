"""fase 12: ¿⊕ = 13 = M?

idea: el Zodiaco firmaba con ⊕ (z en la notación de Oranchak) y en una carta escribió «⊕ = 13»
(Zodiac 13, Z13 = 13 letras… y M es la 13.ª letra). si ⊕ significa M, en el Z13 el símbolo z y la letra M
serían la misma letra en claro: sustituimos z por M y recalculamos las personas esperadas con el mismo
modelo de sustitución que la fase 2b (analizar), en la lectura estándar. listamos los nombres que encajan.
comparamos con la lectura estándar sin la sustitución. cálculo exacto, sin muestreo (semilla fija solo
por coherencia).
"""
import random
from collections import defaultdict
from pathlib import Path

from fase2b_sensibilidad import analizar, leer
from listar_nombres import listar

RAIZ = Path(__file__).resolve().parent.parent
SEMILLA = 1970
Z13 = "AENz0K0M0[NAM"


def main():
    random.seed(SEMILLA)
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tot_nom, tot_ape = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    lecturas = {"estándar (z ≠ M)": Z13, "⊕ = M (z sustituido por M)": Z13.replace("z", "M")}
    out = ["# Fase 12: ⊕ = 13 = M", "", "↑ [Informe](INFORME.md) · Generado por `src/fase12_cruz_m.py`", "",
           "Si la mira ⊕ (z) es la letra M, el Z13 queda `AENM0K0M0[NAM`: el patrón de repeticiones gana una ligadura "
           "(posiciones 4, 8 y 13 iguales). E = personas esperadas entre "
           f"{tot_nom:,} varones; H-simple = sustitución simple (símbolos distintos, letras distintas), "
           "H-débil = homofónica ligera (solo se exige que símbolos iguales sean letras iguales).", "",
           "| Lectura | Formato | E H-simple | E H-débil |", "|---|---|---|---|"]
    for nl, z in lecturas.items():
        for fmt, p13, ps, pd in analizar(z, nom, ape, tot_nom, tot_ape, inic):
            out.append(f"| {nl} `{z}` | {fmt} | {tot_nom * ps:.3f} | {tot_nom * pd:.3f} |")
    z = lecturas["⊕ = M (z sustituido por M)"]
    for modo in ("simple", "debil"):
        r = listar(z, modo)
        out += ["", f"## Nombres que encajan con `{z}` ({'H-simple' if modo == 'simple' else 'H-débil'}): {len(r)} combinaciones", ""]
        #listar ya devuelve personas (pob. del nombre × fracción del apellido)
        out += [f"- {p[:-1] + ' ' + p[-1] + '.' if 'inicial' in f else p} {a} [{f}] — ~{w:.4f} personas" for w, f, p, a in r[:30]] or ["Ninguno."]
    out.append("")
    (RAIZ / "resultados" / "fase12_cruz_m.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
