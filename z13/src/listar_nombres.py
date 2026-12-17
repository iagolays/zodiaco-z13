"""lista los nombres concretos que encajan con una lectura del Z13 (sustitución simple o homofónica ligera).

uso: python3 listar_nombres.py [lectura] [simple|debil]   (por defecto: la lectura estándar, simple)
"""
import sys
from collections import defaultdict

from fase2b_sensibilidad import leer, patron
from modelo import leer_seq


def listar(z: str, modo: str = "simple"):
    nom, ape = leer("nombres_hombre_1920_1950.csv"), leer("apellidos_censo_2010.csv")
    tn, ta = sum(nom.values()), sum(ape.values())
    inic = defaultdict(int)
    for x, n in nom.items():
        inic[x[0]] += n
    N, P = len(z), patron(z)

    def consistente(t, d):
        m = {}
        return all(m.setdefault(z[d + i], l) == l for i, l in enumerate(t))

    apl = defaultdict(list)
    for a, n in ape.items():
        apl[len(a)].append((a, n))
    indice = {}
    for k in range(1, N - 1):
        lig = [i for i in range(k, N) if z[i] in z[:k]]
        idx = defaultdict(list)
        for a, an in apl.get(N - k, []):
            if consistente(a, k):
                idx[tuple(a[i - k] for i in lig)].append((a, an))
        indice[k] = (lig, idx)
    res = []
    for fmt, pre in [("nombre + apellido", list(nom.items())),
                     ("nombre + inicial + apellido", [(x + i, n * inic[i] / tn) for x, n in nom.items() for i in inic])]:
        for p, pn in pre:
            k = len(p)
            if N - k < 2 or not consistente(p, 0):
                continue
            lig, idx = indice[k]
            m = {z[i]: p[i] for i in range(k)}
            for a, an in idx.get(tuple(m[z[i]] for i in lig), []):
                if modo == "debil" or patron(p + a) == P:
                    res.append((pn * an / ta, fmt, p, a))
    res.sort(reverse=True)
    return res


if __name__ == "__main__":
    z = sys.argv[1] if len(sys.argv) > 1 else leer_seq("z13.txt")
    modo = sys.argv[2] if len(sys.argv) > 2 else "simple"
    r = listar(z, modo)
    print(f"{z} ({modo}): {len(r)} combinaciones")
    for w, f, p, a in r[:40]:
        print(f"  {p} {a}  [{f}]  ~{w:.3f} personas")
