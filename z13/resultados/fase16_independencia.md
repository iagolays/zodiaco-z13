# Fase 16: independencia nombre-apellido (estratificación por origen hispano)

↑ [Informe](INFORME.md) · [Fase 3c](fase3c_familia_completa.md) · Generado por `src/fase16_independencia.py`

Modelo estratificado: P(n, a) = P(n) · [h(n) · P(a | hispano) + (1 − h(n)) · P(a | no hispano)], con P(a | ·) del censo 2010 (pcthispanic) y h(n) = P(hispano | nombre) de Tzioumis (2018). «Binario» = h redondeado a 0/1 (segregación total, cota extrema). Los nombres de Tzioumis cubren el 96.3 % de los varones 1920-50; el resto toma h = 0.082. Proporción hispana implícita en los nombres 1920-50: 4.8 % (binario: 1.9 %); en los apellidos de 2010: 16.6 %. Sustitución simple; E = personas esperadas entre los varones de EE. UU. nacidos en 1920-50.

| Lectura | Formato | E independiente | E estratificado | E binario | estrat./indep. | binario/indep. |
|---|---|---|---|---|---|---|
| estándar (`AENz0K0M0[NAM`) | nombre + apellido | 0.00 | 0.00 | 0.00 | 1.11 | 1.18 |
| estándar (`AENz0K0M0[NAM`) | nombre + inicial + apellido | 0.01 | 0.02 | 0.02 | 1.16 | 1.23 |
| salto 6 desde 1 (`A0MKA0Nz[N0EM`) | nombre + apellido | 9.99 | 3.95 | 1.55 | 0.40 | 0.16 |
| salto 6 desde 1 (`A0MKA0Nz[N0EM`) | nombre + inicial + apellido | 2.86 | 1.49 | 0.95 | 0.52 | 0.33 |
| salto 6 desde 4 (`z[N0EMA0MKA0N`) | nombre + apellido | 95.06 | 46.58 | 10.27 | 0.49 | 0.11 |
| salto 6 desde 4 (`z[N0EMA0MKA0N`) | nombre + inicial + apellido | 0.59 | 0.50 | 0.38 | 0.85 | 0.64 |
| salto 2 desde 9 (`0NMEzKM[AAN00`) | nombre + apellido | 14.14 | 15.97 | 16.56 | 1.13 | 1.17 |
| salto 2 desde 9 (`0NMEzKM[AAN00`) | nombre + inicial + apellido | 75.86 | 85.71 | 88.63 | 1.13 | 1.17 |

## Nulo de la fase 3c con cada modelo (nombre + apellido; 2000 reordenaciones al azar, semilla 1970)

| Modelo | media al azar | p99 al azar | máximo de los 156 saltos | lectura | fracción al azar con E ≥ | p(máx) familia de 156 (remuestreo) | p(máx) cota 1 − (1 − q)^156 |
|---|---|---|---|---|---|---|---|
| independiente | 0.558 | 7.85 | 95.06 | salto 6 desde 4 (`z[N0EMA0MKA0N`) | 0.0005 | 0.071 | 0.144 |
| estratificado | 0.584 | 7.55 | 46.58 | salto 6 desde 4 (`z[N0EMA0MKA0N`) | 0.0025 | 0.337 | 0.374 |
| binario | 0.575 | 7.59 | 32.33 | salto 12 desde 3 (`NEAMAN[0M0K0z`) | 0.0025 | 0.322 | 0.374 |

## Encajes de más peso

### salto 6 desde 1 · nombre + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| GEORGE | CAICEDO | 0.047 | 91.3 | 6.06 | 2.18 | 0.63 |
| GEORGE | SAUSEDO | 0.047 | 87.5 | 1.71 | 0.67 | 0.26 |
| GEORGE | SALSEDO | 0.047 | 69.0 | 1.25 | 0.69 | 0.47 |
| GEORGE | CAYCEDO | 0.047 | 80.1 | 0.52 | 0.24 | 0.12 |
| GEORGE | CALCEDO | 0.047 | 91.1 | 0.43 | 0.16 | 0.05 |
| HERSHEL | MCLEAR | 0.082 | 3.8 | 0.01 | 0.01 | 0.01 |
| GEROGE | LAFLEUR | 0.082 | 2.1 | 0.01 | 0.01 | 0.01 |
| HERSHEL | MILEUR | 0.082 | 1.5 | 0.00 | 0.00 | 0.00 |

### salto 6 desde 1 · nombre + inicial + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| GEORGE C | MACEDO | 0.047 | 72.8 | 1.35 | 0.70 | 0.44 |
| GEORGE C | PICENO | 0.047 | 95.5 | 0.31 | 0.10 | 0.02 |
| GEORGE N | PINEDO | 0.047 | 94.6 | 0.17 | 0.06 | 0.01 |
| GEORGE M | CAMEJO | 0.047 | 91.9 | 0.16 | 0.06 | 0.02 |
| GEORGE D | AUDELO | 0.047 | 94.9 | 0.12 | 0.04 | 0.01 |
| GEORGE M | CAMELO | 0.047 | 52.6 | 0.06 | 0.04 | 0.03 |
| GEORGE M | JIMENO | 0.047 | 57.4 | 0.05 | 0.03 | 0.03 |
| GEORGE N | CANEDO | 0.047 | 85.8 | 0.05 | 0.02 | 0.01 |

### salto 6 desde 4 · nombre + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| CHARLIE | RIVERA | 0.071 | 91.1 | 94.61 | 46.32 | 10.14 |
| CHARLIE | RIBERA | 0.071 | 81.1 | 0.43 | 0.24 | 0.10 |
| DEWAIN | HANSHAW | 0.082 | 1.7 | 0.00 | 0.01 | 0.01 |
| EDNA | MCLACHLAN | 0.120 | 3.1 | 0.00 | 0.00 | 0.00 |
| JARED | CLECKLER | 0.012 | 1.2 | 0.00 | 0.00 | 0.00 |
| HAYES | CLECKLEY | 0.082 | 2.1 | 0.00 | 0.00 | 0.00 |
| GAREY | CLECKLER | 0.082 | 1.2 | 0.00 | 0.00 | 0.00 |
| BUREN | CLECKLER | 0.082 | 1.2 | 0.00 | 0.00 | 0.00 |

### salto 6 desde 4 · nombre + inicial + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| FRANKLIN L | PINA | 0.090 | 82.3 | 0.30 | 0.19 | 0.06 |
| FRANKLIN L | MINA | 0.090 | 29.0 | 0.04 | 0.03 | 0.03 |
| DON A | MCLACHLAN | 0.008 | 3.1 | 0.03 | 0.03 | 0.03 |
| HENRY S | ORSBORN | 0.101 | 4.6 | 0.02 | 0.02 | 0.03 |
| FRANKLIN L | DINA | 0.090 | 20.6 | 0.01 | 0.01 | 0.01 |
| FRANKLIN L | BINA | 0.090 | 3.3 | 0.01 | 0.01 | 0.01 |
| FRANKLIN L | CINA | 0.090 | 8.9 | 0.01 | 0.01 | 0.01 |
| MIKE J | GREGOREK | 0.060 | 0.7 | 0.01 | 0.01 | 0.01 |

### salto 2 desde 9 · nombre + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| LEROY | TRAMMELL | 0.040 | 2.5 | 5.25 | 5.92 | 6.13 |
| LEROY | FRIZZELL | 0.040 | 2.5 | 2.44 | 2.75 | 2.85 |
| LEROY | TRUSSELL | 0.040 | 2.0 | 1.73 | 1.96 | 2.03 |
| LEROY | GRINNELL | 0.040 | 1.8 | 1.51 | 1.71 | 1.77 |
| LEROY | BRASSELL | 0.040 | 3.3 | 0.55 | 0.62 | 0.64 |
| LEROY | BRAZZELL | 0.040 | 0.7 | 0.45 | 0.52 | 0.54 |
| LEROY | GRIZZELL | 0.040 | 1.4 | 0.36 | 0.41 | 0.42 |
| LEROY | TRUNNELL | 0.040 | 3.0 | 0.30 | 0.34 | 0.35 |

### salto 2 desde 9 · nombre + inicial + apellido

| Nombre | apellido | h(nombre) | % hispano del apellido | E indep. | E estrat. | E binario |
|---|---|---|---|---|---|---|
| LEROY J | RUSSELL | 0.040 | 2.5 | 15.47 | 17.45 | 18.09 |
| LEROY D | RUSSELL | 0.040 | 2.5 | 7.14 | 8.05 | 8.35 |
| LEROY W | RUSSELL | 0.040 | 2.5 | 6.57 | 7.41 | 7.68 |
| LEROY C | RUSSELL | 0.040 | 2.5 | 5.76 | 6.49 | 6.73 |
| LEROY G | RUSSELL | 0.040 | 2.5 | 4.65 | 5.25 | 5.44 |
| LEROY A | RUSSELL | 0.040 | 2.5 | 4.17 | 4.70 | 4.88 |
| LEROY M | RUSSELL | 0.040 | 2.5 | 4.07 | 4.60 | 4.76 |
| LEROY H | RUSSELL | 0.040 | 2.5 | 3.76 | 4.24 | 4.39 |
