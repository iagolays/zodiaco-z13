# Fase 9: ¿son normales 29 distintos de 32 en el Z32?

↑ [Informe](INFORME.md) · Generado por `src/fase9_z32_realidad.py`

Semilla 1970. Ventanas de 32 letras; cada ventana real se cifra con 8 claves/puntos de partida; 4000 frases generadas; 20000 muestras al azar por contraste.

Tasa real de cambio de símbolo al repetir letra: Z408 74.5 %, Z340 74.0 %.

Reparto de homófonos usado: Z408: E7 A5 I4 N4 O4 T4 L3 R3 S3 D2 F2 H2; Z340: E6 T6 A5 I5 N5 R5 O4 S4 D3 L3 U3 B2 P2 W2 Y2 (el resto, 1).

Tasa simulada sobre el texto en claro completo (50 cifrados): clave Z408 cíclico 78.7 %; clave Z408 mixto 73.0 %; clave Z408 aleatorio 57.6 %; clave Z340 cíclico 80.9 %; clave Z340 mixto 75.6 %; clave Z340 aleatorio 60.9 %. La cíclica se pasa un poco (79-81 % frente a 74-75 %), la aleatoria se queda corta (58-61 %) y la mixta queda casi encima (73-76 %); dentro de una ventana de 32 letras la tasa sale más alta porque las repeticiones cercanas son casi siempre de letras con varios homófonos.

## Inglés cifrado a su manera

| clave | alternancia | texto | muestras | media distintos | cambio al repetir | P(≤29) | P(≥29) |
|---|---|---|---|---|---|---|---|
| Z408 | cíclico | claro Z408 | 3016 | 28.53 | 88.0 % | 70.6 % | 45.09 % |
| Z408 | cíclico | claro Z340 | 2472 | 28.54 | 88.6 % | 62.8 % | 55.02 % |
| Z408 | cíclico | frases (10 000 palabras) | 4000 | 28.76 | 90.4 % | 64.5 % | 58.88 % |
| Z408 | mixto | claro Z408 | 3016 | 27.36 | 81.9 % | 87.9 % | 26.29 % |
| Z408 | mixto | claro Z340 | 2472 | 27.21 | 82.2 % | 87.7 % | 27.75 % |
| Z408 | mixto | frases (10 000 palabras) | 4000 | 27.53 | 83.7 % | 87.1 % | 30.75 % |
| Z408 | aleatorio | claro Z408 | 3016 | 24.12 | 65.3 % | 99.8 % | 0.73 % |
| Z408 | aleatorio | claro Z340 | 2472 | 23.84 | 65.3 % | 100.0 % | 0.40 % |
| Z408 | aleatorio | frases (10 000 palabras) | 4000 | 24.22 | 66.3 % | 99.8 % | 1.10 % |
| Z340 | cíclico | claro Z408 | 3016 | 28.90 | 88.1 % | 61.5 % | 61.27 % |
| Z340 | cíclico | claro Z340 | 2472 | 28.45 | 85.5 % | 69.9 % | 48.87 % |
| Z340 | cíclico | frases (10 000 palabras) | 4000 | 29.34 | 87.7 % | 50.5 % | 73.05 % |
| Z340 | mixto | claro Z408 | 3016 | 27.73 | 82.6 % | 86.6 % | 33.06 % |
| Z340 | mixto | claro Z340 | 2472 | 27.22 | 80.0 % | 87.6 % | 24.96 % |
| Z340 | mixto | frases (10 000 palabras) | 4000 | 28.03 | 82.2 % | 79.6 % | 42.02 % |
| Z340 | aleatorio | claro Z408 | 3016 | 24.66 | 68.2 % | 99.9 % | 1.03 % |
| Z340 | aleatorio | claro Z340 | 2472 | 24.05 | 65.8 % | 99.9 % | 0.97 % |
| Z340 | aleatorio | frases (10 000 palabras) | 4000 | 24.77 | 68.2 % | 99.5 % | 2.17 % |

## Contraste: símbolos al azar (relleno)

| fuente | media distintos | P(≤29) | P(≥29) |
|---|---|---|---|
| alfabeto Z408 (54 símbolos), uniforme | 24.31 | 99.8 % | 1.10 % |
| alfabeto Z408 (54 símbolos), frecuencia real | 23.66 | 100.0 % | 0.42 % |
| alfabeto Z340 (63 símbolos), uniforme | 25.23 | 99.2 % | 3.57 % |
| alfabeto Z340 (63 símbolos), frecuencia real | 23.66 | 99.9 % | 0.69 % |

## Distribuciones (casos de referencia)

- Z408 / cíclico / claro Z408: 24: 0.3 %, 25: 1.6 %, 26: 8.0 %, 27: 17.2 %, 28: 27.9 %, 29: 15.6 %, 30: 14.6 %, 31: 12.5 %, 32: 2.4 %
- Z340 / cíclico / claro Z340: 24: 3.2 %, 25: 4.9 %, 26: 5.5 %, 27: 17.2 %, 28: 20.4 %, 29: 18.8 %, 30: 12.9 %, 31: 12.6 %, 32: 4.5 %
- Z408 / cíclico / frases (10 000 palabras): 21: 0.0 %, 22: 0.1 %, 23: 0.2 %, 24: 0.7 %, 25: 2.4 %, 26: 5.8 %, 27: 12.5 %, 28: 19.4 %, 29: 23.4 %, 30: 20.9 %, 31: 11.7 %, 32: 2.9 %
- azar / Z408 / uniforme: 17: 0.0 %, 18: 0.1 %, 19: 0.5 %, 20: 1.7 %, 21: 4.7 %, 22: 9.8 %, 23: 16.2 %, 24: 20.3 %, 25: 20.0 %, 26: 14.3 %, 27: 8.2 %, 28: 3.1 %, 29: 0.9 %, 30: 0.2 %, 31: 0.0 %

## Conclusión

Con la alternancia cíclica (algo por encima del ~75 % real) y textos reales, el Z32 cae en el centro de la distribución: P(≥29) = 45-61 %, P(≤29) = 62-71 %. 29 distintos de 32 es lo típico para inglés cifrado a su manera; no hace falta suponer nada raro. Con la alternancia mixta, la que se acerca más al 74-75 %, P(≥29) = 25-33 %: más en la cola, pero lejos de ser raro. En cambio, 32 símbolos al azar de su alfabeto dan ≥29 solo en un 0.4-3.6 % (y la alternancia aleatoria, en un ~1-2 %). El recuento es, por tanto, compatible con un mensaje real y poco compatible con relleno tomado al azar; solo no descarta un relleno escrito a propósito sin repetir símbolos.
