# Fase 14: formatos de nombre que faltaban × transposiciones

↑ [Informe](INFORME.md) · [Fase 3c](fase3c_familia_completa.md) · Generado por `src/fase14_formatos_escitala.py`

Nulo: 1000 reordenaciones al azar de las 13 posiciones (semilla 1970, las mismas que las primeras de la fase 3c). E = personas esperadas entre 38,259,246 varones de EE. UU. nacidos en 1920-50 si todos escribieran su nombre en ese formato (sustitución simple; nombre, segundo nombre y apellido independientes; apellidos de 2010). «p(máx)» = probabilidad de que el máximo de una familia del mismo tamaño formada por reordenaciones al azar llegue al máximo observado. La fila de control (nombre + apellido) debe coincidir con la fase 3c.

## Nulo (reordenaciones al azar)

| Formato | media | mediana | p95 | p99 | máximo |
|---|---|---|---|---|---|
| nombre + apellido (control 3c) | 0.552 | 0.006 | 0.693 | 10.956 | 94.82 |
| MR + nombre + apellido | 0.695 | 0.001 | 0.730 | 13.414 | 284.70 |
| DR + nombre + apellido | 0.998 | 0.001 | 0.558 | 5.118 | 701.86 |
| nombre + segundo nombre + apellido | 0.040 | 0.011 | 0.172 | 0.539 | 1.59 |
| apellido + nombre | 0.758 | 0.006 | 1.026 | 11.486 | 218.89 |

Lectura original `AENz0K0M0[NAM`: nombre + apellido (control 3c) E = 0.000 (fracción al azar con E ≥: 0.743); MR + nombre + apellido E = 0.000 (fracción al azar con E ≥: 1.000); DR + nombre + apellido E = 0.002 (fracción al azar con E ≥: 0.461); nombre + segundo nombre + apellido E = 0.002 (fracción al azar con E ≥: 0.761); apellido + nombre E = 0.003 (fracción al azar con E ≥: 0.563)

## fase 3 (40 lecturas) (40 lecturas)

| Formato | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (control 3c) | 9.99 | salto 6 (mód 13) (`A0MKA0Nz[N0EM`) | 0.011 | 0.355 |
| MR + nombre + apellido | 2.87 | salto 10 (mód 13), al revés (`z0[MNK0AE0MNA`) | 0.024 | 0.632 |
| DR + nombre + apellido | 14.30 | salto 6 (mód 13) (`A0MKA0Nz[N0EM`) | 0.004 | 0.135 |
| nombre + segundo nombre + apellido | 0.90 | salto 4 (mód 13) (`A00MzMAN0NEK[`) | 0.005 | 0.185 |
| apellido + nombre | 95.35 | salto 7 (mód 13), al revés (`0MKA0Nz[N0EMA`) | 0.002 | 0.076 |

## saltos con todos los puntos de partida (156 lecturas)

| Formato | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (control 3c) | 95.07 | salto 6 desde 4 (`z[N0EMA0MKA0N`) | 0.000 | 0.000 |
| MR + nombre + apellido | 22.27 | salto 3 desde 6 (`K0AE0MNAz0[MN`) | 0.005 | 0.583 |
| DR + nombre + apellido | 24.10 | salto 3 desde 6 (`K0AE0MNAz0[MN`) | 0.004 | 0.520 |
| nombre + segundo nombre + apellido | 2.99 | salto 10 desde 3 (`NM[0zANM0EA0K`) | 0.000 | 0.000 |
| apellido + nombre | 95.35 | salto 6 desde 7 (`0MKA0Nz[N0EMA`) | 0.002 | 0.296 |

## vallas de 3, 4 y 5 raíles (12 lecturas)

| Formato | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (control 3c) | 4.50 | valla 3 (inversa), al revés (`z[M0NMA0EKN0A`) | 0.018 | 0.188 |
| MR + nombre + apellido | 1.41 | valla 3, al revés (`N0NA[MKzEM00A`) | 0.032 | 0.312 |
| DR + nombre + apellido | 1.68 | valla 3, al revés (`N0NA[MKzEM00A`) | 0.025 | 0.258 |
| nombre + segundo nombre + apellido | 0.11 | valla 5 (inversa), al revés (`MNM0Ez0[A0KNA`) | 0.081 | 0.655 |
| apellido + nombre | 0.74 | valla 5, al revés (`M0AKzN0N[ME0A`) | 0.059 | 0.531 |

## Ejemplos (los encajes de más peso en la mejor lectura de cada formato, todas las familias)

- **nombre + apellido (control 3c)**: `z[N0EMA0MKA0N` E = 95.07 → CHARLIE RIVERA (94.61), CHARLIE RIBERA (0.43), DEWAIN HANSHAW (0.00), EDNA MCLACHLAN (0.00), JARED CLECKLER (0.00), HAYES CLECKLEY (0.00)
- **MR + nombre + apellido**: `K0AE0MNAz0[MN` E = 22.27 → MR BYRON BURTON (7.36), MR CHRIS CURTIS (4.59), MR BYRON BARTON (4.54), MR LOREN LARSEN (3.88), MR BYRON BURSON (0.34), MR CAREY CORLEY (0.22)
- **DR + nombre + apellido**: `K0AE0MNAz0[MN` E = 24.10 → DR BYRON BURTON (7.36), DR CHRIS CURTIS (4.59), DR BYRON BARTON (4.54), DR LOREN LARSEN (3.88), DR MYRON MARION (1.00), DR BYRON BURSON (0.34)
- **nombre + segundo nombre + apellido**: `NM[0zANM0EA0K` E = 2.99 → JOSEPH JOE CHEN (2.41), JOSEPH JOE CHEW (0.13), JOSEPH JOE RHEA (0.12), JOSEPH JOE CHEA (0.06), JOSEPH JOE ZHEN (0.05), JOSEPH JOEL HER (0.03)
- **apellido + nombre**: `0MKA0Nz[N0EMA` E = 95.35 → RIVERA CHARLIE (94.61), RIBERA CHARLIE (0.43), MEHLMAN SAMUEL (0.30), SEARSON FOSTER (0.01), LAPSLEY DELMAS (0.00), RIVERON DORSIE (0.00)
