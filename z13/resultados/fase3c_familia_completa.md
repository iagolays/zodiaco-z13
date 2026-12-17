# Fase 3c: familia completa de escítalas y nulo

↑ [Informe](INFORME.md) · [Fase 3](fase3_escitala.md) · Generado por `src/fase3c_familia_completa.py`

Nulo: 2000 reordenaciones al azar de las 13 posiciones (semilla 1970). E = personas esperadas entre 38 M de varones de EE. UU. 1920-50. «p(máx)» = probabilidad de que el máximo de una familia del mismo tamaño formada por reordenaciones al azar llegue al máximo observado (corrige comparaciones múltiples).

## Nulo (reordenaciones al azar)

| Métrica | media | mediana | p95 | p99 | máximo |
|---|---|---|---|---|---|
| nombre + apellido (simple) | 0.56 | 0.01 | 0.81 | 7.85 | 276.97 |
| nombre + inicial + apellido (simple) | 0.78 | 0.03 | 1.63 | 6.89 | 227.00 |
| nombre + apellido (homofónica ligera) | 2.96 | 0.15 | 8.79 | 48.77 | 543.16 |

Lectura original: E = 0.00 / 0.01 / 0.52; fracción al azar con E ≥ original: 0.736 / 0.642 / 0.308

## fase 3 (40 lecturas) (40 lecturas)

| Métrica | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (simple) | 9.99 | salto 6 (mód 13) (`A0MKA0Nz[N0EM`) | 0.009 | 0.306 |
| nombre + inicial + apellido (simple) | 8.17 | salto 10 (mód 13) (`ANM0EA0KNM[0z`) | 0.009 | 0.285 |
| nombre + apellido (homofónica ligera) | 90.19 | salto 7 (mód 13), al revés (`0MKA0Nz[N0EMA`) | 0.005 | 0.197 |

## saltos con todos los puntos de partida (156 lecturas)

| Métrica | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (simple) | 95.07 | salto 6 desde 4 (`z[N0EMA0MKA0N`) | 0.001 | 0.065 |
| nombre + inicial + apellido (simple) | 75.86 | salto 2 desde 9 (`0NMEzKM[AAN00`) | 0.003 | 0.326 |
| nombre + apellido (homofónica ligera) | 95.97 | salto 6 desde 4 (`z[N0EMA0MKA0N`) | 0.005 | 0.566 |

## vallas de 3, 4 y 5 raíles (12 lecturas)

| Métrica | máximo observado | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (simple) | 4.50 | valla 3 (inversa), al revés (`z[M0NMA0EKN0A`) | 0.017 | 0.181 |
| nombre + inicial + apellido (simple) | 0.91 | valla 3 (inversa), al revés (`z[M0NMA0EKN0A`) | 0.083 | 0.642 |
| nombre + apellido (homofónica ligera) | 4.83 | valla 3 (inversa), al revés (`z[M0NMA0EKN0A`) | 0.079 | 0.617 |
