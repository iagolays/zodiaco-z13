# Fase 7: binario, hexadecimal y complementos

↑ [Informe](INFORME.md) · Generado por `src/fase7_binario.py`

360 pruebas (2 cifrados × 2 claves × 3 codificaciones × 3 complementos × 2 sentidos × 5 anchos), 500 claves al azar cada una. Con 360 pruebas, por azar se esperan unas 3.6 con p ≤ 0,01 y 18 con p ≤ 0,05.

Observadas: 2 con p ≤ 0,01 y 9 con p ≤ 0,05.

Las 10 mejores:

| p | legible | cifrado | clave | bits/letra | complemento | al revés | ancho | resultado |
|---|---|---|---|---|---|---|---|---|
| 0.004 | 0.32 | Z32 | Z408 | 7 | sin | sí | 6 | `·4·····??··5·924···31·??···5??··??1·?` |
| 0.010 | 1.00 | Z13 | Z340 | 5 | C2 | sí | 7 | `G5?????W6` |
| 0.012 | 0.75 | Z32 | Z340 | 8 | C1 | sí | 7 | `FE·Whvje6u·Pl6··Zu6Pk??u·C·??5·U·M1V` |
| 0.016 | 0.39 | Z32 | Z340 | 5 | C2 | sí | 6 | `···16·7· 1··6··??50·?5····` |
| 0.030 | 0.39 | Z32 | Z340 | 5 | C1 | sí | 6 | `···16·7· 1··6··??50·?5····` |
| 0.034 | 0.72 | Z32 | Z340 | 8 | C2 | sí | 7 | `·E·Whvje6u·Pl6··Zu6Pk??u·C·??5·U·M1V` |
| 0.036 | 0.59 | Z32 | Z340 | 8 | sin | no | 7 | `·SJ4·Q·I??·t·??A·TJE···N·T·DJe·G R·t` |
| 0.040 | 0.32 | Z32 | Z408 | 5 | sin | sí | 6 | `····4?·04·3·4··??···?·1???` |
| 0.050 | 0.76 | Z32 | Z408 | 5 | C1 | sí | 7 | `56wR?k···K·pG??oQ?l9?6` |
| 0.052 | 0.76 | Z32 | Z408 | 5 | C2 | sí | 7 | `u6wR?k···K·pG??oQ?l9?6` |

**Conclusión:** salen menos resultados «buenos» de los que daría el azar (2 frente a 3,6 esperados con p ≤ 0,01; 9 frente a 18 con p ≤ 0,05), y ninguno se lee. Lo que se aplica letra a letra (binario, hexadecimal, complementos) es otra sustitución simple y en el Z13 ya lo cubre la fase 2.
