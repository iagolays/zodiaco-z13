"""modelo de puntuación para el Z13.

la idea: P(cifrado | candidato) = producto de P(símbolo_i | letra_i), con P(símbolo | letra) sacada de
cómo usó cada símbolo el autor en el Z408 y el Z340, mezclada con una parte "símbolo nuevo / errata"
para no dar probabilidad cero. además, en una sustitución homofónica un mismo símbolo es siempre la
misma letra dentro de un mensaje: si el candidato rompe eso, se penaliza con una probabilidad de errata.
"""
from __future__ import annotations

import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def leer_rejilla(nombre: str) -> list[str]:
    """leemos un fichero de cifrado o texto alineado: una fila por línea, sin espacios al final"""
    filas = [l.rstrip("\n") for l in (DATA / nombre).read_text(encoding="utf-8").splitlines()]
    return [f for f in filas if f.strip()]


def leer_seq(nombre: str) -> str:
    return "".join(leer_rejilla(nombre))


@dataclass
class Clave:
    """cuantas veces se usó cada símbolo para cada letra"""
    cuenta: dict[str, Counter]          # símbolo -> Counter(letra)
    por_letra: Counter                   # letra -> veces cifrada

    @staticmethod
    def desde(pares: list[tuple[str, str]]) -> "Clave":
        cuenta: dict[str, Counter] = defaultdict(Counter)
        por_letra: Counter = Counter()
        for simbolo, letra in pares:
            if letra in LETRAS:
                cuenta[simbolo][letra] += 1
                por_letra[letra] += 1
        return Clave(dict(cuenta), por_letra)

    def simbolos_de(self, letra: str) -> Counter:
        return Counter({s: c[letra] for s, c in self.cuenta.items() if c[letra]})


def pares_alineados(cifrado: str, plano: str) -> list[tuple[str, str]]:
    if len(cifrado) != len(plano):
        raise ValueError(f"longitudes distintas: {len(cifrado)} vs {len(plano)}")
    return list(zip(cifrado, plano.upper()))


@dataclass
class Modelo:
    clave: Clave
    simbolos_alfabeto: int   # nº de símbolos distintos posibles (para la parte "nuevo/errata")
    lam: float = 0.9         # peso de la clave conocida frente a "cualquier símbolo"
    alfa: float = 0.5        # suavizado aditivo dentro de la clave
    eps_consistencia: float = 0.05  # prob. de que el autor rompa "mismo símbolo = misma letra"

    def p_simbolo(self, simbolo: str, letra: str) -> float:
        """P(símbolo | letra)"""
        usados = self.clave.simbolos_de(letra)
        total = sum(usados.values())
        n_homof = max(len(usados), 1)
        #parte de la clave: frecuencia con la que eligió ese símbolo para esa letra, suavizada
        p_clave = (usados.get(simbolo, 0) + self.alfa * (simbolo in usados)) / (total + self.alfa * n_homof) if total else 0.0
        #parte residual: cualquier símbolo del alfabeto (cambió la clave, errata, símbolo nuevo)
        p_resto = 1.0 / self.simbolos_alfabeto
        return self.lam * p_clave + (1 - self.lam) * p_resto

    def log_verosimilitud(self, cifrado: str, candidato: str) -> float:
        if len(candidato) != len(cifrado):
            return float("-inf")
        lv = sum(math.log(self.p_simbolo(s, l)) for s, l in zip(cifrado, candidato))
        #consistencia: dentro del mensaje, un símbolo debería ser siempre la misma letra
        vistos: dict[str, set] = defaultdict(set)
        for s, l in zip(cifrado, candidato):
            vistos[s].add(l)
        roturas = sum(len(v) - 1 for v in vistos.values())
        lv += roturas * math.log(self.eps_consistencia)
        return lv
