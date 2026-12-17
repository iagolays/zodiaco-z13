# Fase 2: prerregistro (fijado ANTES de puntuar ningún candidato)

↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md) · Viene de: [Fase 1](fase1_sistema.md)

Fecha: 2026-12-17. Este documento no se cambia después de ver los resultados. Si hace falta cambiar algo, se añade una sección «Cambios», con el motivo, y se repite todo.

## Qué cambia respecto al plan original
La [fase 1](fase1_sistema.md) muestra que el Z13 no se parece a las homofónicas del autor: 0 de 724 ventanas tienen 8 o menos símbolos distintos, frente al 30 % de una sustitución simple. También muestra que las claves no se conservan entre cifrados (11 %). Por eso **no se usan las claves del Z408 ni del Z340 para puntuar**. Sustituye al modelo de `src/modelo.py`, que se queda como referencia.

## Hipótesis principal (H-simple)
El Z13 es una **sustitución simple** de 13 letras sin espacios. Entonces el candidato tiene que tener exactamente el patrón del cifrado:

```
A E N z 0 K 0 M 0 [ N A M
1 2 3 4 5 6 5 7 5 8 3 1 7
```

- Posiciones iguales: 1 = 12, 3 = 11, 5 = 7 = 9 y 8 = 13.
- Las otras posiciones son letras distintas entre sí y distintas de las de esos grupos: **8 letras distintas en total**.

## Hipótesis secundaria (H-débil)
Una homofónica con pocos homófonos: símbolo igual implica letra igual, pero símbolos distintos pueden ser la misma letra. Es más permisiva y se informa aparte.

## Candidatos (fijados ahora)
1. **Población:** nombre de hombre de la SSA (nacidos entre 1920 y 1950) + apellido del censo de 2010, en tres formatos:
   - `NOMBRE+APELLIDO`
   - `INICIAL+APELLIDO`
   - `NOMBRE+INICIAL+APELLIDO`
   
   Solo se cuentan las combinaciones de exactamente 13 letras.
2. **Lista temática**, tal cual sale de `ideas/02` (sección «Cadenas candidatas»), más los sospechosos del dosier: Arthur Leigh Allen, Lawrence Kane, Earl Van Best Jr., Gary Francis Poste, Richard Gaikowski, Richard Marshall, Ross Sullivan, Paul Doerr y Giuseppe Bevilacqua, en los tres formatos.

## Medidas (fijadas ahora)
- **p_pob(H)**: probabilidad de que un nombre al azar de la población de 13 letras cumpla la hipótesis H, ponderando cada combinación por su frecuencia (nombre × apellido, suponiéndolos independientes).
- **Número esperado de personas compatibles**: p_pob × el tamaño de la población masculina de EE. UU. nacida entre 1920 y 1950 con nombre de 13 letras en ese formato.
- Para cada candidato de la lista: cumple / no cumple, y cuántas posiciones habría que cambiar para que cumpliera (distancia al patrón).
- **Interpretación:** que un candidato cumpla el patrón da un factor de Bayes de 1/p_pob a favor de «es ese nombre» frente a «es un nombre al azar», **sin más**. No se declara ninguna solución con este método. Solo se informa del tamaño del conjunto compatible y de qué candidatos famosos quedan descartados o compatibles.

## Controles
- «SARAHTHEHORSE» y similares deben salir compatibles: demuestran que encajar no significa nada.
- Un nombre al azar cifrado con sustitución simple debe salir siempre compatible: es una comprobación del código.
