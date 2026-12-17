"""fase 1 (sin mirar ningún candidato): ¿qué sistema de cifrado es compatible con el Z13?

1. símbolos distintos y repeticiones en ventanas de 13 del Z408 y del Z340 (homofónica real del autor)
   frente a ventanas de 13 letras de texto en claro (= lo que daría una sustitución simple).
2. conservación de la clave: para los símbolos comunes, ¿cuántas veces dan la misma letra?
   control: mitades del Z408 entre sí y mitades del Z340 entre sí.
"""
from collections import Counter
from pathlib import Path

from modelo import leer_seq

SALIDA = Path(__file__).resolve().parent.parent / "resultados"
Z13 = leer_seq("z13.txt")


def firma(v: str) -> tuple[int, int]:
    """(símbolos distintos, posiciones repetidas)"""
    return len(set(v)), len(v) - len(set(v))


def ventanas(s: str, n: int = 13) -> list[str]:
    return [s[i:i + n] for i in range(len(s) - n + 1)]


def distribucion(nombre: str, seq: str) -> list[str]:
    vs = ventanas(seq)
    dist = Counter(len(set(v)) for v in vs)
    le = sum(c for k, c in dist.items() if k <= len(set(Z13)))
    lineas = [f"### {nombre} ({len(vs)} ventanas)", "",
              "| distintos | ventanas | % |", "|---|---|---|"]
    for k in sorted(dist):
        lineas.append(f"| {k} | {dist[k]} | {100 * dist[k] / len(vs):.1f} |")
    lineas += ["", f"**Ventanas con ≤ {len(set(Z13))} distintos (como el Z13): {le} de {len(vs)} = {100 * le / len(vs):.2f} %**", ""]
    return lineas


def mapa(cif: str, pla: str) -> dict[str, str]:
    m: dict[str, Counter] = {}
    for s, l in zip(cif, pla):
        m.setdefault(s, Counter())[l] += 1
    return {s: c.most_common(1)[0][0] for s, c in m.items()}


def conservacion(nombre: str, a: dict, b: dict) -> str:
    comunes = sorted(set(a) & set(b))
    iguales = [s for s in comunes if a[s] == b[s]]
    return f"| {nombre} | {len(comunes)} | {len(iguales)} | {100 * len(iguales) / max(len(comunes), 1):.0f} % |"


def main() -> None:
    z408, p408 = leer_seq("z408.txt"), leer_seq("z408_plain.txt")
    z340, p340 = leer_seq("z340.txt"), leer_seq("z340_plain.txt")
    out = ["# Fase 1: ¿qué sistema usó el Z13?", "",
           "↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md) · Generado por `src/fase1_sistema.py`. No usa ningún candidato.", "",
           f"Z13 = `{Z13}`: {len(set(Z13))} símbolos distintos, {13 - len(set(Z13))} posiciones repetidas.", "",
           "## 1. Símbolos distintos en ventanas de 13", ""]
    out += distribucion("Z408 cifrado (homofónica del autor)", z408)
    out += distribucion("Z340 cifrado, orden de lectura (homofónica + transposición)", z340)
    out += distribucion("Z408 texto en claro (= sustitución simple de su inglés)", p408)
    out += distribucion("Z340 texto en claro (= sustitución simple de su inglés)", p340)
    #el z340 está transpuesto: miramos también el cifrado en el orden del texto en claro
    out += ["## 2. Conservación de la clave entre cifrados", "",
            "| Comparación | símbolos comunes | misma letra | % |", "|---|---|---|---|"]
    m408, m340 = mapa(z408, p408), mapa(z340, p340)
    out.append(conservacion("Z408 frente a Z340", m408, m340))
    h, g = len(z408) // 2, len(z340) // 2
    out.append(conservacion("Z408 1.ª mitad frente a 2.ª (control)", mapa(z408[:h], p408[:h]), mapa(z408[h:], p408[h:])))
    out.append(conservacion("Z340 1.ª mitad frente a 2.ª (control)", mapa(z340[:g], p340[:g]), mapa(z340[g:], p340[g:])))
    out.append("")
    SALIDA.mkdir(exist_ok=True)
    (SALIDA / "fase1_sistema.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
