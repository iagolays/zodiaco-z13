# 3 · Los cifrados

↑ [Índice](README.md) · Anterior: [Cartas](02%20Cartas.md) · Siguiente: [Sospechosos e investigación](04%20Sospechosos%20e%20investigación.md)

| Nombre | Fecha | Símbolos | Estado | Quién lo resolvió |
|---|---|---|---|---|
| **Z408** | 31/07/1969 | 408, repartidos en 3 partes | ✔ Resuelto en agosto de 1969 | Donald y Bettye Harden |
| **Z340** | 08/11/1969 | 340 | ✔ Resuelto el 05/12/2020 | David Oranchak, Sam Blake y Jarl Van Eycke |
| **Z13** | 20/04/1970 | 13 | ✘ Sin resolver | — |
| **Z32** | 26/06/1970 | 32 | ✘ Sin resolver | — |

## Cómo funcionan: sustitución homofónica
En una sustitución simple, cada letra se cambia siempre por el mismo símbolo (la A siempre es △, por ejemplo). Se rompe fácilmente con un **análisis de frecuencias**: el símbolo que más se repite casi seguro que es la E.

El Zodiaco usó una **sustitución homofónica**: las letras frecuentes tienen **varios símbolos** posibles y se van alternando. Así, todos los símbolos salen con una frecuencia parecida y el análisis de frecuencias deja de funcionar. Los símbolos salen de letras normales, letras al revés o tumbadas, signos del zodiaco, símbolos meteorológicos y formas geométricas.

En los cuatro cifrados aparecen además **faltas de ortografía y errores al cifrar**, sean a propósito o no, que complican todavía más descifrarlos.

---

## Z408: «Me gusta matar gente porque es muy divertido»

Lo mandó en tres partes de 136 símbolos, una a cada periódico, asegurando que contenía su identidad. Lo intentaron el FBI y la CIA, pero lo resolvió en pocos días un **matrimonio de Salinas sin formación en criptografía**, Donald y Bettye Harden, que trabajaban a lápiz.

**Cómo lo resolvieron:** con un **«crib»**, que consiste en suponer una palabra que tiene que aparecer en el texto. Bettye Harden pensó que alguien así hablaría de **«kill»** (matar), y que seguramente empezaría por «I». Buscaron patrones de símbolos que encajaran con «kill» (la doble L), y a partir de ahí fueron deduciendo el resto de letras.

<p>
<img src="imagenes/1969-08_z408-hoja-harden-1.png" width="250">
<img src="imagenes/1969-08_z408-hoja-harden-2.png" width="250">
<img src="imagenes/1969-08_z408-hoja-harden-3.png" width="250">
</p>

*Las tres partes del Z408, cada una con debajo la hoja de trabajo de los Harden.*

**Texto descifrado** (tal cual, con sus faltas):

> I like killing people because it is so much fun it is more fun than killing wild game in the forrest because man is the most dangeroue anamal of all to kill something gives me the most thrilling experence it is even better than getting your rocks off with a girl the best part of it is thae when I die I will be reborn in paradice and all the I have killed will become my slaves I will not give you my name because you will try to sloi down or atop my collectiog of slaves for my afterlife **ebeorietemethhpiti**

**Traducción:**

> Me gusta matar gente porque es muy divertido. Es más divertido que cazar animales en el bosque, porque el hombre es el animal más peligroso de todos. Matar algo me da la experiencia más emocionante, es incluso mejor que acostarse con una chica. Lo mejor es que, cuando muera, renaceré en el paraíso, y todos los que he matado serán mis esclavos. No os diré mi nombre porque intentaríais frenar o detener mi colección de esclavos para el más allá.

**Detalles:**
- No reveló su identidad, aunque él había dicho que sí.
- La idea de «el hombre es el animal más peligroso» viene del cuento ***The Most Dangerous Game*** (1924) de Richard Connell, en el que un cazador caza personas.
- Las **18 últimas letras** («ebeorietemethhpiti») no tienen sentido claro. Hay tres explicaciones:
  - **Relleno** (la más aceptada): cada tercio del cifrado es una cuadrícula de 8 filas × 17 símbolos = 136. El mensaje se acabaría antes del final y el resto se rellenaría con símbolos al azar para completar la cuadrícula.
  - **Anagrama de su nombre**: se han propuesto muchos («Robert Emmet the hippie» es el más citado), pero siempre hay que cambiar o añadir letras para que encajen.
  - **Errores de cifrado**: el texto descifrado tiene erratas («sloi», «atop», «collectiog»), así que esas letras podrían ser palabras mal cifradas. Nadie ha encontrado una lectura convincente.

  *(Lo de la cuadrícula de 8 × 17 y las propuestas de anagrama son de memoria, sin comprobar en la fuente.)*
- Un psiquiatra de la policía concluyó que se sentía omnipotente, que era alguien «solitario y que rumia las cosas», y que preferir matar al sexo podía ser una «expresión de inadecuación».

---

## Z340: resuelto 51 años después

Llegó en una tarjeta el 8 de noviembre de 1969 y estuvo **51 años sin resolverse**. Era el cifrado sin resolver más famoso del mundo, junto al Kryptos de la CIA.

<img src="imagenes/1969-11-08_z340.jpg" width="330">

**Por qué costó tanto:** además de la sustitución homofónica, el texto estaba **transpuesto**, es decir, desordenado. No se leía de izquierda a derecha, sino **en diagonal**, avanzando cada vez una fila hacia abajo y dos columnas hacia la derecha. El cifrado estaba partido en tres bloques: los dos primeros, de 9 filas, transpuestos así, y las 2 últimas filas en orden normal. Además, el propio Zodiaco cometió **errores al cifrarlo**.

**Cómo se resolvió (diciembre de 2020):**
1. David Oranchak (programador, EE. UU.), Sam Blake (matemático, Australia) y Jarl Van Eycke (programador, Bélgica) probaron en total unas **650 000 formas de reordenar** el texto.
2. Cada reordenación la pasaban por **AZdecrypt**, el programa de Van Eycke, que busca la clave de sustitución que produce un texto más parecido al inglés.
3. Con la lectura en diagonal aparecieron frases con sentido: «I hope you are having lots of fun», «trying to catch me», «gas chamber».
4. Mandaron la solución al FBI, que la **confirmó** y concluyó que no daba ninguna pista sobre su identidad.

**Texto descifrado** (con sus faltas y erratas):

> I hope you are having lots of fan in trying to catch me that wasn't me on the TV show which bringo up a point about me I am not afraid of the gas chamber becaase it will send me to paradlce all the sooher because e now have enough slaves to worv for me where every one else has nothing when they reach paradice so they are afraid of death I am not afraid because i vnow that my new life is life will be an easy one in paradice death

**Traducción:**

> Espero que os estéis divirtiendo mucho intentando atraparme. El de la televisión no era yo, lo cual me lleva a decir algo sobre mí: no tengo miedo a la cámara de gas, porque me mandará al paraíso antes, porque ya tengo suficientes esclavos que trabajen para mí, mientras que todos los demás no tienen nada cuando llegan al paraíso, y por eso tienen miedo a la muerte. Yo no tengo miedo porque sé que mi nueva vida será fácil en el paraíso.

**Detalles:**
- «El de la televisión» es **«Sam»**, el hombre que llamó al programa *A.M. San Francisco* el 22/10/1969 diciendo ser el Zodiaco. Era un paciente psiquiátrico.
- Repite la idea de los **esclavos en el paraíso** del Z408.
- Análisis posteriores con la **distancia de unicidad** (cuánto texto hace falta para que la solución sea única) confirman que la solución es correcta y no casualidad.

---

## Z13: «My name is…»

<img src="imagenes/1970-04-20_z13.jpg" width="420">

`A E N ⊕ 8 K 8 M 8 ⊥ N A M`

Iba después de «My name is» en la carta del 20 de abril de 1970, así que en teoría es su **nombre**. El problema es que con 13 símbolos hay **miles de nombres posibles** que encajan: un texto tan corto no tiene una solución única. Algunas propuestas:

| Propuesta | Quién | Idea |
|---|---|---|
| **«Alfred E. Neuman»** | Craig P. Bauer (criptólogo) | La mascota de la revista *Mad*, como burla |
| **«Dr. Eat a Torpedo»** | Ryan Garlick (Universidad del Norte de Texas) | Aplicando la clave del Z340. Sería un insulto al presidente de la Asociación Americana de Criptogramas, que le había retado a dar su nombre en un cifrado |
| Nombres de sospechosos | Aficionados | Se ha intentado meter «Kane», «Allen» y otros. Siempre se puede forzar alguno, así que no prueba nada |

### Métodos probados con el Z13
*Solo están comprobados en la fuente las propuestas de Bauer y Garlick. El resto son los enfoques generales que se conocen, contados de memoria.*

1. **Aplicar las claves de los cifrados resueltos.** Con la del Z408 no sale nada con sentido, y varios símbolos del Z13 no aparecen en el Z408. Con la del Z340 sale «Dr. Eat a Torpedo» (Garlick), pero eligiendo a mano qué letra es cada símbolo, porque en un cifrado homofónico una letra tiene varios símbolos.
2. **Patrón de repeticiones.** El símbolo «8» sale tres veces (posiciones 5, 7 y 9) y se repiten la A (1 y 12), la N (3 y 11) y la M (8 y 13). Se buscan nombres de 13 letras con ese patrón, suponiendo que símbolo igual significa letra igual. Se descartan muchos nombres, pero encajan muchísimos.
3. **Probar nombres de sospechosos.** Lo más habitual entre aficionados. Como una letra puede tener varios símbolos, casi cualquier nombre se puede forzar, así que no prueba nada.
4. **Nombres «simbólicos».** «Alfred E. Neuman» (Bauer) encaja con el patrón y con el tono burlón de las cartas.
5. **Anagramas y lectura del revés.** Por ejemplo, el final «NAM» al revés es «MAN».
6. **Programas automáticos** (AZdecrypt, zkdecrypto). Los mismos que resolvieron el Z340 devuelven aquí miles de soluciones con la misma puntuación.

**Por qué ningún método puede funcionar: la distancia de unicidad.** Es la cantidad mínima de texto cifrado que hace falta para que la solución sea única. En una sustitución homofónica con tantos símbolos, esa cantidad es muy superior a 13. El consenso es que el Z13 **no se puede resolver solo con el texto**: haría falta algo externo, como un nombre candidato que se pudiera comprobar por otra vía. También hay quien piensa que es una burla sin solución.

---

## Z32: el código de la bomba

<img src="imagenes/1970-06-26_z32.png" width="520">

Venía con el **mapa del monte Diablo** de la carta del 26 de junio de 1970 ([2](02%20Cartas.md)). Según él, el mapa y el cifrado decían dónde había enterrado una bomba. Nunca se encontró ninguna.

**Pistas que dio:**
- En el mapa: su símbolo sobre el monte Diablo como rosa de los vientos, con **0, 3, 6 y 9** en el sentido de las agujas del reloj y el 0 «en el norte magnético».
- En la carta de julio de 1970: «el código del monte Diablo va de **radianes + # pulgadas a lo largo de los radianes**».

**La teoría de Gareth Penn (1981):** dividiendo el mapa según esa pista, tres de sus ataques quedan alineados sobre un radián (unos 57,3°) centrado en el monte Diablo. En un brazo quedan Blue Rock Springs y Lake Herman Road, y en el otro, el lugar del asesinato de Stine. Es llamativo, pero no resuelve el cifrado.

**Por qué no se resuelve:** igual que el Z13, es demasiado corto. Según Oranchak, «es prácticamente imposible saber si alguna de las soluciones es correcta». Hay cientos de propuestas.

---

## Para practicar
- Se puede intentar resolver el Z408 a mano con la técnica de los Harden: buscar dónde encajaría «KILL», con dos símbolos iguales seguidos o dos símbolos distintos que hagan de L.
- **AZdecrypt** (el programa de Van Eycke) y **zkdecrypto** son gratis y permiten atacar sustituciones homofónicas.
- La web de David Oranchak (*zodiackillerciphers.com*) tiene los cifrados transcritos y explica el Z340 paso a paso, con vídeos.
