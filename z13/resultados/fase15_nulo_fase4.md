# Fase 15: nulo de la fase 4 con 10 000 claves y corrección de Holm

↑ [Informe](INFORME.md) · [Fase 4](fase4_escitala_clave340.md) · Generado por `src/fase15_nulo_fase4.py`

Clave del Z340 en `A`→D, `E`→R, `K`→A, `M`→O, `N`→E, `z`→A; `0` y `[` libres (676 textos por lectura). Nulo: 10,000 claves al azar para esos 6 símbolos con frecuencias del inglés (semilla 1970); la misma clave para las 40 lecturas. p = (1 + claves con tantas frases o más) / (1 + claves). Holm corrige por las 40 lecturas. La fase 4 usaba solo 60 claves por lectura.

## Pruebas globales (misma clave para las 40 lecturas)

- Máximo de frases en una lectura: observado 13; p = 0.1254
- Total de frases en las 40 lecturas: observado 27; p = 0.1275
- Nulo: media del total 13.3, media del máximo 4.97

## Por lectura

| Lectura | Símbolos | frases | fracción de claves al azar con ≥1 frase | media al azar | p | p Holm |
|---|---|---|---|---|---|---|
| salto 12 (mód 13), al revés | `ENz0K0M0[NAMA` | 13 | 0.033 | 0.35 | 0.0103 | 0.4120 |
| original | `AENz0K0M0[NAM` | 4 | 0.037 | 0.35 | 0.0257 | 1.0000 |
| salto 6 (mód 13) | `A0MKA0Nz[N0EM` | 6 | 0.073 | 0.45 | 0.0258 | 1.0000 |
| salto 3 (mód 13) | `Az0[MNK0AE0MN` | 3 | 0.073 | 0.49 | 0.0476 | 1.0000 |
| salto 7 (mód 13), al revés | `0MKA0Nz[N0EMA` | 1 | 0.073 | 0.48 | 0.0730 | 1.0000 |
| salto 2 (mód 13) | `AN000NMEzKM[A` | 0 | 0.036 | 0.28 | 1.0000 | 1.0000 |
| salto 4 (mód 13) | `A00MzMAN0NEK[` | 0 | 0.040 | 0.22 | 1.0000 | 1.0000 |
| salto 5 (mód 13) | `AKNNMM0[E0Az0` | 0 | 0.026 | 0.20 | 1.0000 | 1.0000 |
| salto 7 (mód 13) | `AME0N[zN0AKM0` | 0 | 0.062 | 0.46 | 1.0000 | 1.0000 |
| salto 8 (mód 13) | `A0zA0E[0MMNNK` | 0 | 0.033 | 0.23 | 1.0000 | 1.0000 |
| salto 9 (mód 13) | `A[KEN0NAMzM00` | 0 | 0.053 | 0.27 | 1.0000 | 1.0000 |
| salto 10 (mód 13) | `ANM0EA0KNM[0z` | 0 | 0.068 | 0.49 | 1.0000 | 1.0000 |
| salto 11 (mód 13) | `AA[MKzEMN000N` | 0 | 0.021 | 0.17 | 1.0000 | 1.0000 |
| salto 12 (mód 13) | `AMAN[0M0K0zNE` | 0 | 0.033 | 0.31 | 1.0000 | 1.0000 |
| columnas de 3 | `Az0[ME0MNNK0A` | 0 | 0.054 | 0.32 | 1.0000 | 1.0000 |
| columnas de 3 (inversa) | `AK[E0NNMAz0M0` | 0 | 0.051 | 0.28 | 1.0000 | 1.0000 |
| columnas de 4 | `A00MEK[N0NzMA` | 0 | 0.044 | 0.31 | 1.0000 | 1.0000 |
| columnas de 4 (inversa) | `A0MNEK0AN0[Mz` | 0 | 0.070 | 0.42 | 1.0000 | 1.0000 |
| columnas de 5 | `AKNE0ANMMz00[` | 0 | 0.027 | 0.17 | 1.0000 | 1.0000 |
| columnas de 5 (inversa) | `Az0[AE0MNMNK0` | 0 | 0.061 | 0.43 | 1.0000 | 1.0000 |
| columnas de 6 | `A0MEMN0z[0NKA` | 0 | 0.052 | 0.33 | 1.0000 | 1.0000 |
| columnas de 6 (inversa) | `AzKM[AE000NMN` | 0 | 0.025 | 0.30 | 1.0000 | 1.0000 |
| original, al revés | `MAN[0M0K0zNEA` | 0 | 0.041 | 0.34 | 1.0000 | 1.0000 |
| salto 2 (mód 13), al revés | `A[MKzEMN000NA` | 0 | 0.047 | 0.33 | 1.0000 | 1.0000 |
| salto 3 (mód 13), al revés | `NM0EA0KNM[0zA` | 0 | 0.079 | 0.55 | 1.0000 | 1.0000 |
| salto 4 (mód 13), al revés | `[KEN0NAMzM00A` | 0 | 0.048 | 0.24 | 1.0000 | 1.0000 |
| salto 5 (mód 13), al revés | `0zA0E[0MMNNKA` | 0 | 0.031 | 0.22 | 1.0000 | 1.0000 |
| salto 6 (mód 13), al revés | `ME0N[zN0AKM0A` | 0 | 0.071 | 0.48 | 1.0000 | 1.0000 |
| salto 8 (mód 13), al revés | `KNNMM0[E0Az0A` | 0 | 0.034 | 0.29 | 1.0000 | 1.0000 |
| salto 9 (mód 13), al revés | `00MzMAN0NEK[A` | 0 | 0.044 | 0.22 | 1.0000 | 1.0000 |
| salto 10 (mód 13), al revés | `z0[MNK0AE0MNA` | 0 | 0.077 | 0.50 | 1.0000 | 1.0000 |
| salto 11 (mód 13), al revés | `N000NMEzKM[AA` | 0 | 0.025 | 0.23 | 1.0000 | 1.0000 |
| columnas de 3, al revés | `A0KNNM0EM[0zA` | 0 | 0.049 | 0.29 | 1.0000 | 1.0000 |
| columnas de 3 (inversa), al revés | `0M0zAMNN0E[KA` | 0 | 0.060 | 0.34 | 1.0000 | 1.0000 |
| columnas de 4, al revés | `AMzN0N[KEM00A` | 0 | 0.042 | 0.25 | 1.0000 | 1.0000 |
| columnas de 4 (inversa), al revés | `zM[0NA0KENM0A` | 0 | 0.076 | 0.41 | 1.0000 | 1.0000 |
| columnas de 5, al revés | `[00zMMNA0ENKA` | 0 | 0.033 | 0.19 | 1.0000 | 1.0000 |
| columnas de 5 (inversa), al revés | `0KNMNM0EA[0zA` | 0 | 0.068 | 0.48 | 1.0000 | 1.0000 |
| columnas de 6, al revés | `AKN0[z0NMEM0A` | 0 | 0.053 | 0.42 | 1.0000 | 1.0000 |
| columnas de 6 (inversa), al revés | `NMN000EA[MKzA` | 0 | 0.022 | 0.25 | 1.0000 | 1.0000 |
