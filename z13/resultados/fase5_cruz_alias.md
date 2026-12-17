# Fase 5: el ⊕ como alias (12 símbolos)

↑ [Informe](INFORME.md) · Generado por `src/fase5_cruz_alias.py`

Z13 sin la mira: `AEN0K0M0[NAM`. Nulo: 2000 reordenaciones al azar de los 12 símbolos (semilla 1970).

## Sin transponer

E = 0.006 (nombre + apellido) / 0.059 (nombre + inicial + apellido) / 2.690 (homofónica ligera). Fracción al azar con E ≥: 0.605 / 0.494 / 0.110

## Nulo

| Métrica | media | mediana | p95 | p99 |
|---|---|---|---|---|
| nombre + apellido (simple) | 1.17 | 0.02 | 1.36 | 6.83 |
| nombre + inicial + apellido (simple) | 0.64 | 0.06 | 2.04 | 7.97 |
| nombre + apellido (homofónica ligera) | 2.84 | 0.17 | 7.87 | 34.73 |

## rejillas completas (columnas) (9 lecturas)

| Métrica | máximo | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (simple) | 0.42 | columnas de 2 (inversa), al revés (`M0AKN0[N0EMA`) | 0.118 | 0.682 |
| nombre + inicial + apellido (simple) | 1.58 | sin ⊕, al revés (`MAN[0M0K0NEA`) | 0.061 | 0.452 |
| nombre + apellido (homofónica ligera) | 1.48 | columnas de 3, al revés (`M[0NA0KENM0A`) | 0.168 | 0.807 |

## saltos con todos los puntos de partida (48 lecturas)

| Métrica | máximo | lectura | fracción al azar con E ≥ | p(máx) |
|---|---|---|---|---|
| nombre + apellido (simple) | 4.37 | salto 11 desde 3 (`NEAMAN[0M0K0`) | 0.015 | 0.501 |
| nombre + inicial + apellido (simple) | 4.80 | salto 7 desde 1 (`A0NNKMME[0A0`) | 0.022 | 0.676 |
| nombre + apellido (homofónica ligera) | 5.82 | salto 11 desde 3 (`NEAMAN[0M0K0`) | 0.066 | 0.964 |
