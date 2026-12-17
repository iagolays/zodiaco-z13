# Fase 2b: personas reales y sensibilidad a la transcripción

↑ [Fase 2](fase2_patron.md) · Generado por `src/fase2b_sensibilidad.py`

Población de referencia: 38,259,246 varones nacidos en EE. UU. entre 1920 y 1950 (SSA). «Personas esperadas» = población × fracción con nombre de 13 letras en ese formato × fracción de esas que encajan. Supone nombre y apellido independientes y usa los apellidos de 2010 como aproximación.

| Lectura del Z13 | Formato | % con 13 letras | personas esperadas H-simple | personas esperadas H-débil |
|---|---|---|---|---|
| estándar  AENz0K0M0[NAM | NOMBRE+APELLIDO | 16.6 % | 0.00 | 0.52 |
| estándar  AENz0K0M0[NAM | NOMBRE+INICIAL+APELLIDO | 19.8 % | 0.01 | 0.07 |
| círculos distintos | NOMBRE+APELLIDO | 16.6 % | 12.61 | 550.78 |
| círculos distintos | NOMBRE+INICIAL+APELLIDO | 19.8 % | 15.47 | 597.48 |
| círculo de la pos. 9 distinto | NOMBRE+APELLIDO | 16.6 % | 0.07 | 8.75 |
| círculo de la pos. 9 distinto | NOMBRE+INICIAL+APELLIDO | 19.8 % | 0.48 | 14.77 |
