# Fase 4: escítala + clave del Z340 (método 6)

↑ [Informe](INFORME.md) · [Métodos sin probar](../ideas/03%20Métodos%20sin%20probar.md) · Generado por `src/fase4_escitala_clave340.py`

Clave del Z340 en los símbolos comunes: `A`→D, `E`→R, `K`→A, `M`→O, `N`→E, `z`→A. Los símbolos `0` y `[` no están en el Z340: se prueban las 676 combinaciones. «Frases» = textos que se parten enteros en palabras de las 10 000 más comunes del inglés (de 1-2 letras solo las reales: A, I, AN, OF, TO…); los ejemplos van de menos a más palabras; «nombres» = nombre + apellido (o + inicial) de las listas. Percentil = fracción de 300 claves al azar con tantas frases o más (cuanto más bajo, más raro).

| Lectura | Símbolos | frases | nombres | percentil frases | ejemplos |
|---|---|---|---|---|---|
| original | `AENz0K0M0[NAM` | 4 | 0 | 0.05 | DREAMAMOMBEDO, DREAMAMOMHEDO, DREAMAMOMMEDO, DREAMAMOMWEDO |
| salto 2 (mód 13) | `AN000NMEzKM[A` | 0 | 0 | 1.00 |  |
| salto 3 (mód 13) | `Az0[MNK0AE0MN` | 3 | 0 | 0.05 | DADDOEADDRDOE, DADJOEADDRDOE, DADTOEADDRDOE |
| salto 4 (mód 13) | `A00MzMAN0NEK[` | 0 | 0 | 1.00 |  |
| salto 5 (mód 13) | `AKNNMM0[E0Az0` | 0 | 0 | 1.00 |  |
| salto 6 (mód 13) | `A0MKA0Nz[N0EM` | 6 | 0 | 0.05 | DUOADUEAMEURO, DUOADUEANEURO, DUOADUEASEURO, DUOADUEATEURO, DUOADUEAAEURO, DUOADUEAIEURO |
| salto 7 (mód 13) | `AME0N[zN0AKM0` | 0 | 0 | 1.00 |  |
| salto 8 (mód 13) | `A0zA0E[0MMNNK` | 0 | 0 | 1.00 |  |
| salto 9 (mód 13) | `A[KEN0NAMzM00` | 0 | 0 | 1.00 |  |
| salto 10 (mód 13) | `ANM0EA0KNM[0z` | 0 | 0 | 1.00 |  |
| salto 11 (mód 13) | `AA[MKzEMN000N` | 0 | 0 | 1.00 |  |
| salto 12 (mód 13) | `AMAN[0M0K0zNE` | 0 | 0 | 1.00 |  |
| columnas de 3 | `Az0[ME0MNNK0A` | 0 | 0 | 1.00 |  |
| columnas de 3 (inversa) | `AK[E0NNMAz0M0` | 0 | 0 | 1.00 |  |
| columnas de 4 | `A00MEK[N0NzMA` | 0 | 0 | 1.00 |  |
| columnas de 4 (inversa) | `A0MNEK0AN0[Mz` | 0 | 0 | 1.00 |  |
| columnas de 5 | `AKNE0ANMMz00[` | 0 | 0 | 1.00 |  |
| columnas de 5 (inversa) | `Az0[AE0MNMNK0` | 0 | 0 | 1.00 |  |
| columnas de 6 | `A0MEMN0z[0NKA` | 0 | 0 | 1.00 |  |
| columnas de 6 (inversa) | `AzKM[AE000NMN` | 0 | 0 | 1.00 |  |
| original, al revés | `MAN[0M0K0zNEA` | 0 | 0 | 1.00 |  |
| salto 2 (mód 13), al revés | `A[MKzEMN000NA` | 0 | 0 | 1.00 |  |
| salto 3 (mód 13), al revés | `NM0EA0KNM[0zA` | 0 | 0 | 1.00 |  |
| salto 4 (mód 13), al revés | `[KEN0NAMzM00A` | 0 | 0 | 1.00 |  |
| salto 5 (mód 13), al revés | `0zA0E[0MMNNKA` | 0 | 0 | 1.00 |  |
| salto 6 (mód 13), al revés | `ME0N[zN0AKM0A` | 0 | 0 | 1.00 |  |
| salto 7 (mód 13), al revés | `0MKA0Nz[N0EMA` | 1 | 0 | 0.05 | ROADREADERROD |
| salto 8 (mód 13), al revés | `KNNMM0[E0Az0A` | 0 | 0 | 1.00 |  |
| salto 9 (mód 13), al revés | `00MzMAN0NEK[A` | 0 | 0 | 1.00 |  |
| salto 10 (mód 13), al revés | `z0[MNK0AE0MNA` | 0 | 0 | 1.00 |  |
| salto 11 (mód 13), al revés | `N000NMEzKM[AA` | 0 | 0 | 1.00 |  |
| salto 12 (mód 13), al revés | `ENz0K0M0[NAMA` | 13 | 0 | 0.00 | READADODGEDOD, READADODBEDOD, READADODEEDOD, READADODHEDOD, READADODIEDOD, READADODMEDOD |
| columnas de 3, al revés | `A0KNNM0EM[0zA` | 0 | 0 | 1.00 |  |
| columnas de 3 (inversa), al revés | `0M0zAMNN0E[KA` | 0 | 0 | 1.00 |  |
| columnas de 4, al revés | `AMzN0N[KEM00A` | 0 | 0 | 1.00 |  |
| columnas de 4 (inversa), al revés | `zM[0NA0KENM0A` | 0 | 0 | 1.00 |  |
| columnas de 5, al revés | `[00zMMNA0ENKA` | 0 | 0 | 1.00 |  |
| columnas de 5 (inversa), al revés | `0KNMNM0EA[0zA` | 0 | 0 | 1.00 |  |
| columnas de 6, al revés | `AKN0[z0NMEM0A` | 0 | 0 | 1.00 |  |
| columnas de 6 (inversa), al revés | `NMN000EA[MKzA` | 0 | 0 | 1.00 |  |

Total: 27 frases y 0 nombres en 27,040 textos.
