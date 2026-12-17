# Fase 6: escítala en el Z32

↑ [Informe](INFORME.md) · Generado por `src/fase6_z32_escitala.py`

Z32: `C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9` (32 símbolos, 29 distintos). Puntuación = media del log-prob de los trigramas sin huecos (más alta = más parecido a inglés). Nulo: claves al azar con la misma distribución de letras que la clave real y los mismos símbolos sin letra (10000 por clave, semilla 1970). «p(máx)» compara el máximo de la familia con el máximo de la misma familia con claves al azar.

Referencia: inglés de verdad (ventanas de 32 letras del Z408 en claro) puntúa en torno a -7.27.

## Clave del Z408 (25 de 29 símbolos con letra)

| Familia | lecturas | mejor puntuación | lectura | texto | p(máx) |
|---|---|---|---|---|---|
| original y al revés | 2 | -12.69 | al revés | `IEIDTE?TLXBNSEOAOGN?ADHW?INL?FI?` | 0.971 |
| rejillas completas (columnas) | 8 | -10.50 | columnas de 4 | `?LW?ANTDINHNOB?IFIDGEXEE??AOSLTI` | 0.449 |
| vallas | 12 | -8.82 | valla 3 (inversa) | `?WTHID?AF?EN?GTOLADONEISINEB?XIL` | 0.004 |
| saltos con todos los puntos de partida | 480 | -9.34 | salto 17 desde 2 | `IE?NNX?THEADNEO?OFSLBILW?DT?IGIA` | 0.200 |

## Clave del Z340 (27 de 29 símbolos con letra)

| Familia | lecturas | mejor puntuación | lectura | texto | p(máx) |
|---|---|---|---|---|---|
| original y al revés | 2 | -11.05 | al revés | `NWIAGRYITPONFDRTROA?PBOD?IATESNY` | 0.300 |
| rejillas completas (columnas) | 8 | -11.18 | columnas de 2 | `YSTIDB?OTDNPIRAWNEA?OPARRFOTYGIN` | 0.838 |
| vallas | 12 | -10.40 | valla 3 (inversa), al revés | `TNP?OWNIFIDARATTRGOEAR?SPYBNOIDY` | 0.307 |
| saltos con todos los puntos de partida | 480 | -10.92 | salto 13 desde 24 | `TTRWPIADN?YIFYAR?NNOGDOSRAOPETIB` | 0.972 |

## Robustez de la valla 3 inversa con la clave del Z408 (`src/fase6b_robustez_z32.py`)
- Es lo único que destaca: p(máx) = 0,004 dentro de las vallas, con 10 000 claves al azar. Corrigiendo por las 8 pruebas (2 claves × 4 familias), p ≈ 0,03.
- Con otras puntuaciones: bigramas p = 0,002, trigramas p = 0,003 y trigramas sin los textos del Zodiaco p = 0,0007, pero **cuatrigramas p = 0,32**.
- Control con 31 trozos de 32 símbolos del Z340 cifrado (sin valla), con la clave del Z408: ninguno llega a p ≤ 0,004 y 2 bajan de p ≤ 0,02.
- Rellenando de la mejor forma los 4 símbolos sin letra: `EWTHIDEAFTENAGTOLADONEISINEBOXIL`. Son trigramas frecuentes, pero ninguna palabra coherente.
- **Conclusión:** es una anomalía estadística débil, no una solución. No aguanta los cuatrigramas, el texto no se lee y la fase 1 dice que las claves no se reutilizan entre cifrados. Lo dejamos anotado como «a vigilar», no como hallazgo.

## Léxico de la bomba y la ubicación (`src/fase6c_z32_lexico_bomba.py`, 300 claves al azar)
Palabras de su diagrama de la bomba (20/04/1970), del mapa y de la pista de los radianes. Se cuentan las letras cubiertas por palabras de ese léxico.

| Familia | Z408: mejor | p(máx) | Z340: mejor | p(máx) |
|---|---|---|---|---|
| original y al revés | DAY THE (6) | 0,32 | ROAD (4) | 0,09 |
| rejillas | INCH (4) | 0,95 | NEAR (4) | 0,35 |
| vallas | WIRE OIL (7) | 0,74 | NEAR (4) | 0,40 |
| saltos | TWO TEN TEN (9) | 0,72 | OIL OIL (6) | 0,34 |

No sale nada por encima del azar. La valla 3 inversa de la fase 6 no contiene ninguna palabra del léxico.

## Claves de sus otros cifrados
- El número de homófonos por letra sigue la frecuencia del inglés en los dos cifrados (Z408: E 7, A 5, I/N/O/T 4…; Z340: E 6, T 6, I/R/N/A 5…).
- De 47 símbolos comunes, solo 5 tienen la misma letra (P, k = I; N = E; D = N; l = A), es decir, lo que daría el azar.
- En los dos cifrados, cuando repite una letra usa un símbolo distinto al de la vez anterior en el 74-75 % de los casos (va alternando homófonos).
- De los 29 símbolos del Z32, 25 están en los dos cifrados y 2 en ninguno (`[`, que comparte con el Z13, y `?`). Su inventario de símbolos no dice qué clave usó.
