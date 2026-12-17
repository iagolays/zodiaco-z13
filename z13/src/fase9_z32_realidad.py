"""fase 9: ¿son normales 29 símbolos distintos de 32 en el Z32?

el Z32 tiene 32 símbolos y solo 3 repeticiones (29 distintos). la pregunta es si eso encaja con inglés
real cifrado como el autor cifró el Z408 y el Z340, o si parece más bien relleno.

simulamos su sistema:
- clave homofónica con el reparto de homófonos por letra del Z408 (E7 A5 I4 N4 O4 T4 ...) y con el del
  Z340, medidos con la alineación cifrado/plano; las letras que no aparecen llevan 1 homófono. el nº de
  símbolos distintos solo depende de cuántos homófonos tiene cada letra, no de qué símbolos son.
- alternancia de homófonos: cíclica (cada letra recorre sus homófonos en orden, empezando en un punto al
  azar), aleatoria (cada aparición elige homófono uniforme) o mixta (avanza en ciclo con prob. 0.85 y si
  no elige al azar), que deja la tasa de cambio sobre el texto completo cerca del 74-75 % real. medimos en la simulación la tasa de cambio
  de símbolo al repetir letra para compararla con el 74-75 % real.
- textos: todas las ventanas de 32 letras de los textos en claro del Z408 y del Z340 (cada una cifrada
  con varias claves y puntos de partida) y, como control, frases generadas con las 10 000 palabras más
  comunes con peso de Zipf.
contraste: 32 símbolos tomados al azar del alfabeto (uniforme sobre 54 o 63 símbolos, y con la
frecuencia de uso real de los símbolos del Z408 y del Z340), que sería un relleno o una burla.
"""
import random
from collections import Counter
from pathlib import Path

from modelo import leer_seq

RAIZ = Path(__file__).resolve().parent.parent
SEMILLA = 1970
N = 32
OBJ = len(set(leer_seq("z32.txt")))   #29
REPS = 8                               #claves por ventana real
N_FRASES = 4000
N_AZAR = 20000
P_MIX = 0.85                           #en modo mixto, prob. de avanzar en ciclo (si no, homófono al azar)
LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def reparto(cif, pla):
    #nº de homófonos por letra según la alineación cifrado/plano
    m = {}
    for s, l in zip(leer_seq(cif), leer_seq(pla).upper()):
        m.setdefault(l, set()).add(s)
    return {l: len(m.get(l, ())) or 1 for l in LETRAS}


def tasa_real(cif, pla):
    #fracción de repeticiones de letra en que cambia el símbolo
    last, ch, tot = {}, 0, 0
    for s, l in zip(leer_seq(cif), leer_seq(pla).upper()):
        if l in last:
            tot += 1
            ch += s != last[l]
        last[l] = s
    return ch / tot


def cifrar(texto, rep, modo, rng):
    #devolvemos la lista de símbolos (letra, índice de homófono)
    pos = {l: rng.randrange(k) for l, k in rep.items()}
    out = []
    for l in texto:
        k = rep[l]
        if modo == "cíclico" or (modo == "mixto" and rng.random() < P_MIX):
            i = pos[l]
            pos[l] = (i + 1) % k
        else:
            i = rng.randrange(k)
        out.append((l, i))
    return out


def cambio(sims):
    #tasa de cambio dentro de la ventana
    last, ch, tot = {}, 0, 0
    for l, i in sims:
        if l in last:
            tot += 1
            ch += i != last[l]
        last[l] = i
    return ch, tot


def texto_claro(f):
    return "".join(c for c in leer_seq(f).upper() if c in LETRAS)


def frases(rng, n):
    #frases de palabras comunes con peso de Zipf, cortadas a 32 letras
    pal = ["".join(c for c in w.upper() if c in LETRAS) for w in (RAIZ / "src" / "palabras_10000.txt").read_text().split()]
    pal = [w for w in pal if w]
    pesos = [1 / r for r in range(1, len(pal) + 1)]
    res = []
    for _ in range(n):
        t = ""
        while len(t) < N:
            t += "".join(rng.choices(pal, pesos, k=8))
        res.append(t[:N])
    return res


def resumen(dist, total):
    #percentil de 29: fracción con ≥29 y con ≤29
    ge = sum(v for k, v in dist.items() if k >= OBJ) / total
    le = sum(v for k, v in dist.items() if k <= OBJ) / total
    media = sum(k * v for k, v in dist.items()) / total
    return media, le, ge


def main():
    rng = random.Random(SEMILLA)
    reps = {"Z408": reparto("z408.txt", "z408_plain.txt"), "Z340": reparto("z340.txt", "z340_plain.txt")}
    reales = {"Z408": tasa_real("z408.txt", "z408_plain.txt"), "Z340": tasa_real("z340.txt", "z340_plain.txt")}
    claros = {"claro Z408": texto_claro("z408_plain.txt"), "claro Z340": texto_claro("z340_plain.txt")}
    #tasa de cambio de cada modo sobre el texto completo, comparable con la real
    completas = {}
    for rnom, rep in reps.items():
        for modo in ("cíclico", "mixto", "aleatorio"):
            ch = tot = 0
            for _ in range(50):
                c, t = cambio(cifrar(claros["claro " + rnom], rep, modo, rng))
                ch, tot = ch + c, tot + t
            completas[(rnom, modo)] = ch / tot
    ventanas = {nom: [t[i:i + N] for i in range(len(t) - N + 1)] for nom, t in claros.items()}
    ventanas["frases (10 000 palabras)"] = frases(rng, N_FRASES)

    filas, dists = [], {}
    for rnom, rep in reps.items():
        for modo in ("cíclico", "mixto", "aleatorio"):
            for tnom, vs in ventanas.items():
                dist, ch, tot, n = Counter(), 0, 0, 0
                veces = REPS if tnom.startswith("claro") else 1
                for v in vs:
                    for _ in range(veces):
                        s = cifrar(v, rep, modo, rng)
                        dist[len(set(s))] += 1
                        c, t = cambio(s)
                        ch, tot, n = ch + c, tot + t, n + 1
                media, le, ge = resumen(dist, n)
                filas.append((rnom, modo, tnom, n, media, ch / tot, le, ge))
                dists[(rnom, modo, tnom)] = (dist, n)

    #contraste: símbolos al azar del alfabeto
    azar = []
    for nom, cif in (("Z408", "z408.txt"), ("Z340", "z340.txt")):
        c = leer_seq(cif)
        alf, frec = list(Counter(c)), Counter(c)
        for modo, pesos in (("uniforme", None), ("frecuencia real", [frec[s] for s in alf])):
            dist = Counter(len(set(rng.choices(alf, pesos, k=N))) for _ in range(N_AZAR))
            media, le, ge = resumen(dist, N_AZAR)
            azar.append((f"alfabeto {nom} ({len(alf)} símbolos), {modo}", media, le, ge))
            dists[("azar", nom, modo)] = (dist, N_AZAR)

    out = ["# Fase 9: ¿son normales 29 distintos de 32 en el Z32?", "",
           "↑ [Informe](INFORME.md) · Generado por `src/fase9_z32_realidad.py`", "",
           f"Semilla {SEMILLA}. Ventanas de {N} letras; cada ventana real se cifra con {REPS} claves/puntos de partida; "
           f"{N_FRASES} frases generadas; {N_AZAR} muestras al azar por contraste.", "",
           f"Tasa real de cambio de símbolo al repetir letra: Z408 {100 * reales['Z408']:.1f} %, Z340 {100 * reales['Z340']:.1f} %.", "",
           "Reparto de homófonos usado: "
           + "; ".join(f"{k}: " + " ".join(f"{l}{n}" for l, n in sorted(r.items(), key=lambda x: -x[1]) if n > 1) for k, r in reps.items())
           + " (el resto, 1).", "",
           "Tasa simulada sobre el texto en claro completo (50 cifrados): "
           + "; ".join(f"clave {r} {m} {100 * v:.1f} %" for (r, m), v in completas.items())
           + ". La cíclica se pasa un poco (79-81 % frente a 74-75 %), la aleatoria se queda corta (58-61 %) y la mixta queda casi encima (73-76 %); dentro de una ventana de 32 letras la tasa sale más alta "
           "porque las repeticiones cercanas son casi siempre de letras con varios homófonos.", "",
           "## Inglés cifrado a su manera", "",
           "| clave | alternancia | texto | muestras | media distintos | cambio al repetir | P(≤29) | P(≥29) |",
           "|---|---|---|---|---|---|---|---|"]
    for rnom, modo, tnom, n, media, tasa, le, ge in filas:
        out.append(f"| {rnom} | {modo} | {tnom} | {n} | {media:.2f} | {100 * tasa:.1f} % | {100 * le:.1f} % | {100 * ge:.2f} % |")
    out += ["", "## Contraste: símbolos al azar (relleno)", "",
            "| fuente | media distintos | P(≤29) | P(≥29) |", "|---|---|---|---|"]
    for nom, media, le, ge in azar:
        out.append(f"| {nom} | {media:.2f} | {100 * le:.1f} % | {100 * ge:.2f} % |")
    out += ["", "## Distribuciones (casos de referencia)", ""]
    for clave in [("Z408", "cíclico", "claro Z408"), ("Z340", "cíclico", "claro Z340"),
                  ("Z408", "cíclico", "frases (10 000 palabras)"), ("azar", "Z408", "uniforme")]:
        dist, n = dists[clave]
        out.append(f"- {' / '.join(clave)}: " + ", ".join(f"{k}: {100 * dist[k] / n:.1f} %" for k in sorted(dist)))
    #conclusión con los números del caso principal
    ref = [f for f in filas if f[1] == "cíclico" and f[2].startswith("claro")]
    mix = [f[7] for f in filas if f[1] == "mixto" and f[2].startswith("claro")]
    ge_min, ge_max = min(f[7] for f in ref), max(f[7] for f in ref)
    le_min, le_max = min(f[6] for f in ref), max(f[6] for f in ref)
    az = [a[3] for a in azar]
    out += ["", "## Conclusión", "",
            f"Con la alternancia cíclica (algo por encima del ~75 % real) y textos reales, el Z32 cae en el centro de la "
            f"distribución: P(≥29) = {100 * ge_min:.0f}-{100 * ge_max:.0f} %, P(≤29) = {100 * le_min:.0f}-{100 * le_max:.0f} %. "
            "29 distintos de 32 es lo típico para inglés cifrado a su manera; no hace falta suponer nada raro. "
            f"Con la alternancia mixta, la que se acerca más al 74-75 %, P(≥29) = {100 * min(mix):.0f}-{100 * max(mix):.0f} %: "
            "más en la cola, pero lejos de ser raro. "
            f"En cambio, 32 símbolos al azar de su alfabeto dan ≥29 solo en un {100 * min(az):.1f}-{100 * max(az):.1f} % "
            "(y la alternancia aleatoria, en un ~1-2 %). El recuento es, por tanto, compatible con un mensaje real y poco "
            "compatible con relleno tomado al azar; solo no descarta un relleno escrito a propósito sin repetir símbolos."]
    (RAIZ / "resultados" / "fase9_z32_realidad.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
