# Prompt: ataque al Z13 («My name is…»)

↑ [Dosier](../README.md) · Contexto del cifrado: [Cifrados](../03%20Cifrados.md)

> **Si eres un modelo de IA y te han pasado este documento:** léelo entero. Explica qué queremos hacer, con qué datos y con qué reglas. Al final te pedimos **ideas nuevas**: no te limites a repetir el plan.

## 1. El problema
El 20 de abril de 1970, el asesino del Zodiaco mandó al *San Francisco Chronicle* una carta que decía «My name is ___» seguida de **13 símbolos**. Es el cifrado conocido como **Z13**:

```
AENz0K0M0[NAM        (codificación ASCII estándar de Oranchak/AZdecrypt; ver data/FUENTES.md)
```
- `z` es la mira del Zodiaco (⊕).
- `0` (posiciones 5, 7 y 9) es un círculo con una X o un «8» dentro. **No aparece ni en el Z408 ni en el Z340.**
- `[` (posición 10) es un ⊥ con la base curvada. Solo aparece en el Z32.
- Ojo: la notación de Wikipedia, `AEN⊕8K8M8⊥NAM`, usa «8» para el círculo con X. No es el `8` de la codificación estándar, que es un triángulo relleno.

Del mismo autor hay otros tres cifrados. Dos están resueltos y nos sirven de referencia:

| Cifrado | Longitud | Estado | Para qué nos sirve |
|---|---|---|---|
| Z408 (1969) | 408 | Resuelto en 1969: sustitución homofónica | Su clave dice qué letra era cada símbolo |
| Z340 (1969) | 340 | Resuelto en 2020: homofónica + transposición en diagonal | Otra clave, posterior y parecida |
| Z13 (1970) | 13 | Sin resolver | **El objetivo** |
| Z32 (1970) | 32 | Sin resolver | Fuera de alcance (posible extensión) |

## 2. Lo que ya sabemos (y por qué es difícil)
- **Distancia de unicidad.** Con 13 símbolos y una sustitución homofónica hay miles de soluciones con sentido. **Encontrar un nombre que encaje no demuestra nada.** Casi todas las «soluciones» publicadas caen en ese error.
- Propuestas conocidas: «Alfred E. Neuman» (Craig Bauer) y «Dr. Eat a Torpedo» (Ryan Garlick, con la clave del Z340). Ninguna está aceptada.
- El autor cometía erratas al escribir y al cifrar, y no siempre usaba la misma clave.

## 3. Objetivo realista
No buscamos «la solución». Buscamos **medir** si algún candidato (un nombre, sobre todo de los sospechosos, o una frase) encaja con el Z13 **mucho mejor de lo que encajaría por azar**, usando la información de las claves del Z408 y el Z340.

Resultado esperado: probablemente ningún candidato destaque. Eso también es un resultado válido, porque cuantifica que las propuestas famosas no son mejores que el azar. Si algún candidato destacara, se investigaría a fondo.

## 4. Plan
1. **Datos fiables.** Transcribir el Z408, el Z340 y el Z13 con **la misma codificación de símbolos** (la estándar ASCII de los investigadores, como la de la web de David Oranchak). Alinear cada cifrado con su texto descifrado. Revisar a mano los símbolos dudosos del Z13 comparando con la imagen original (`../imagenes/1970-04-20_z13.jpg`).
2. **Claves.** A partir de la alineación, sacar para cada símbolo la lista de letras que representó en el Z408 y en el Z340, con su frecuencia.
3. **Restricciones del Z13.** Para cada posición, las letras posibles según las claves. Los símbolos que no aparecen en ningún otro cifrado quedan libres. Patrón de repeticiones: misma posición de símbolo implica misma letra, salvo que se admitan erratas.
4. **Candidatos.**
   - Nombre + apellido a partir de listas reales: nombres de la Seguridad Social de EE. UU. de 1920 a 1950 y apellidos del censo.
   - Variantes: solo apellido, inicial + apellido, nombre + inicial + apellido.
   - Lista de **sospechosos** (Arthur Leigh Allen, Lawrence Kane, Earl Van Best, Gary Poste, Richard Gaikowski, Richard Marshall, Ross Sullivan, Paul Doerr…) y las propuestas famosas.
   - Frases cortas (hipótesis de que no sea un nombre).
5. **Puntuación.** Una función clara y fijada **antes** de ver los resultados de los sospechosos. Por ejemplo, la verosimilitud de que el candidato produzca esos símbolos según las claves, con una pequeña probabilidad de errata.
6. **Modelo nulo.** Puntuar decenas de miles de nombres aleatorios con la misma frecuencia que en la población. Para cada candidato interesante: percentil y p-valor, **corrigiendo por comparaciones múltiples**.
7. **Hipótesis alternativas** con el mismo sistema: lectura al revés, transposiciones sencillas, la clave del Z340 con su transposición, o el Z13 como frase.
8. **Informe** en `resultados/` con lo que se ha hecho, los números y las conclusiones, también si son negativas.

## 5. Reglas
- **Nada de sesgo de confirmación.** La puntuación y los umbrales se fijan antes de mirar los resultados de los sospechosos. Si después se cambia algo, se apunta y se repite todo.
- **Todo reproducible.** Código en `src/`, datos en `data/` con su fuente, y resultados generados por scripts.
- **Las fuentes de los datos, siempre citadas.** Si una transcripción tiene dudas, se marca.
- **Honestidad.** Si algo no se puede concluir, se dice. Un «no se puede» bien justificado vale más que una solución forzada.

## 6. Estructura de la carpeta
```
z13/
├── 00 Prompt - Ataque al Z13.md   ← este documento
├── data/          transcripciones, claves y listas de nombres (con fuentes)
├── src/           código en Python
├── ideas/         propuestas de otros modelos (un md por modelo)
└── resultados/    informes generados
```

## 7. Te pedimos ideas nuevas
Si eres un modelo al que se le ha pasado este documento, aporta lo que creas que falta:
- **Estrategias que no estén en el plan.** Otras fuentes de información sobre el autor, otros modelos de cifrado o pistas en las cartas (por ejemplo, la tarjeta de los «13 agujeros» o el marcador «⊕ = 13»).
- **Críticas al plan.** Qué sesgos o errores ves y cómo medir mejor.
- **Mejoras de la puntuación y del modelo nulo.**
- **Hipótesis sobre qué es realmente el Z13**: un nombre, una burla, un mensaje con otro sistema…

Formato de respuesta: un md en `ideas/` con, para cada idea, **qué es, por qué podría funcionar, cómo se comprobaría y cuánto cuesta**. Ordénalas de más a menos prometedora y sé crítico con tus propias ideas.
