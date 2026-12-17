↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md)

# Ideas: pensamiento lateral e historia del caso

Respuesta a la §7 del prompt. Mi enfoque son **las pistas del contexto** (cartas, referencias culturales, el reto de la ACA) y **cómo convertir cada hipótesis en una prueba con datos**. La estadística de fondo (función de puntuación y modelo nulo) la cubre otro modelo, así que aquí solo la toco cuando hace falta para que una idea se pueda comprobar.

Leyenda de fiabilidad: **[verificado]** = lo he comprobado en una fuente web o con un cálculo propio en esta sesión. **[sin verificar]** = de memoria o de una fuente secundaria floja; hay que comprobarlo antes de usarlo.

---

## 0. Dos cálculos rápidos que condicionan todo lo demás

He escrito un comprobador mínimo del **patrón de repeticiones** del Z13 con la transcripción del dosier (`A E N ⊕ 8 K 8 M 8 ⊥ N A M`). Hay cuatro grupos de símbolos repetidos: posiciones {1,12}, {3,11}, {5,7,9} y {8,13}. Para un texto candidato de 13 letras, cuento las **violaciones**, es decir, el número mínimo de letras que habría que cambiar para que mismo símbolo implique misma letra. **[verificado, cálculo propio]**

| Texto | Violaciones | Dónde falla |
|---|---|---|
| ALFREDENEUMAN (Bauer) | 1 | posiciones 3 y 11: F ≠ M |
| DREATATORPEDO (Garlick) | 1 | posiciones 5, 7 y 9: T, T, R |
| SARAHTHEHORSE, CLARACATARACT, LAURACATAPULT, GARYLYLELARGE (soluciones «de broma» que circulan) | 0 | — |
| Casi cualquier frase temática (GENERALZAROFF, KOKOTHEMIKADO, CHARLESMANSON, THEREDPHANTOM…) | 4–5 | — |

Con letras independientes y frecuencias del inglés (simulación de 2 millones de cadenas, aproximación **muy** grosera porque los nombres no son letras independientes):

- P(0 violaciones) ≈ 2,5 · 10⁻⁶ (1 de cada ~400 000)
- P(≤ 1 violación) ≈ 1 · 10⁻⁴ (1 de cada ~10 000)
- Lo normal es tener 4 o 5 violaciones (95 %).

**Consecuencias:**
1. Las dos propuestas famosas **no cumplen el patrón**: cada una necesita suponer una errata. La de Bauer ya lo admite (lo cuenta Cipher Mysteries [verificado]). En la de Garlick, los tres «8 en un círculo» darían T, T, R. Si eso es así en su versión original, es un problema serio que nadie suele mencionar. **[sin verificar: no he visto su tabla original; puede que alinee o transcriba distinto]**.
2. El patrón es muy restrictivo. Por eso **la transcripción de 4 o 5 símbolos decide qué candidatos sobreviven**. Ver idea 2.
3. Encontrar una frase con 0 violaciones es fácil si se busca a propósito (Sarah the horse). Por eso el nulo tiene que medir **cuánto cuesta buscar**, no solo la probabilidad de una cadena al azar. Ver idea 8.

---

## Ideas, de más a menos prometedora

### 1. Corpus cerrado de fuentes que él citaba, frente a corpus de control
- **Qué es.** En vez de listas de candidatos hechas a mano, se pasa una ventana de 13 letras (y de longitud variable si se permiten nulos u omisiones) por **textos que el Zodiaco citó o parodió**, y se puntúa cada ventana con la función ya fijada. Los textos serían:
  - el libreto de *El Mikado* (parodia «I've got a little list» en julio de 1970; versos de otra canción en 1974);
  - *The Most Dangerous Game* de Connell (1924, eco directo en el Z408);
  - sus propias cartas (repetía frases: «paradice», «slaves», «having fun»);
  - las frases hechas de *Mad* (Alfred E. Neuman, «What, me worry?»);
  - *Yellow Submarine* (la carta del Z13 habla de «that blue meannie» **[verificado, zodiacciphers.com]**).
  
  Para cada uno se usa un **corpus de control** del mismo tipo: otras operetas de Gilbert y Sullivan (*Pinafore*, *Pirates of Penzance*), otros cuentos de aventuras de los años 20, cartas de otros autores anónimos, etc.
- **Por qué podría funcionar.** La hipótesis «sacó el nombre o la burla de una obra que conocía» es la única con base documental: sabemos que reciclaba textos. Comparar con un control da el nulo hecho: si el Mikado no produce mejores ventanas que *Pinafore*, la hipótesis de la fuente no aporta nada. Y como el corpus se fija antes, no hay elección de candidatos a posteriori.
- **Cómo se comprobaría.** Se descarga cada texto (Gutenberg, todos de dominio público en EE. UU.; *Yellow Submarine* y *Mad* no lo son, así que de esos solo listas de nombres y frases). Se normaliza a mayúsculas sin espacios y se puntúan todas las ventanas. Se compara la distribución del máximo y de la cola entre fuente y control (test de permutación sobre las etiquetas de corpus).
- **Coste.** Bajo: unos miles de ventanas por texto y el mismo código de puntuación.
- **Autocrítica.** Lo más probable es que salga nulo. Además, la longitud fija de 13 es frágil: si hay un símbolo nulo o una errata, la ventana correcta no encaja. Hay que permitir una errata, y eso infla las coincidencias, aunque el corpus de control lo compensa.

### 2. Volver a las fuentes primarias antes de puntuar nada
- **Qué es.** Tres comprobaciones documentales de las que depende todo:
  1. **Escaneo en alta resolución del Z13** (la imagen del dosier es de 645×75 px). Hay que ver si los tres «8 en círculo» (posiciones 5, 7 y 9) son de verdad el mismo símbolo. En la imagen ampliada el tercero parece algo distinto, pero con esta resolución no se puede asegurar **[sin verificar]**. También si el trazo horizontal del ⊕ toca la N (en la imagen parece unido) y qué es exactamente el símbolo de la posición 10 (⊥, «ancla», λ, ω… cada transcripción lo pone distinto, lo comprobé en los comentarios de Cipher Mysteries **[verificado]**).
  2. **El artículo del *Examiner* del 22/10/1969**, «Cipher Expert Dares Zodiac To 'Tell' Name», con el reto del presidente de la ACA, Marsh **[verificado: titular y fecha según Cipher Mysteries; el texto íntegro no lo he visto]**. Si el reto ponía condiciones, como un tipo de cifrado o una longitud, el Z13 podría ser la respuesta a esas condiciones.
  3. **El texto completo de la carta del 20/04/1970.** Empieza «This is the Zodiac speaking. By the way have you cracked the last cipher I sent you? My name is —» **[verificado]**. Habla de la bomba de la comisaría del Golden Gate Park (el «blue meannie»), de que hay más gloria en matar a un poli y trae el marcador «⊕ = 10, SFPD = 0». La frase «I am mildly cerous as to how much money you have on my head now» se atribuye a esta carta o a la tarjeta del 28/04 según la fuente **[sin verificar cuál]**.
- **Por qué podría funcionar.** El cálculo de la §0 muestra que **un solo símbolo** decide si Neuman o Torpedo encajan. Si el tercer «8» fuera otro símbolo, DREATATORPEDO tendría 0 violaciones; si las dos N fueran símbolos distintos, ALFREDENEUMAN tendría 0. El resultado puede cambiar por completo con la transcripción, así que hay que fijarla **antes** y con criterio documentado.
- **Cómo se comprobaría.** Pedir los escaneos al FBI Vault (la sección Zodiac tiene copias de las cartas) o usar los de zodiackillerciphers.com. Hacer una tabla de transcripciones alternativas por posición y repetir **todo** el análisis con cada una (análisis de sensibilidad), declarando de antemano cuál es la principal. El *Examiner* está en archivos de hemeroteca (newspapers.com, la biblioteca pública de San Francisco).
- **Coste.** Bajo en tiempo de cómputo; medio en acceso (la hemeroteca puede ser de pago).
- **Autocrítica.** No descifra nada por sí sola, pero sin esto cualquier resultado del resto del plan es frágil.

### 3. ¿Qué clave usó? Una prueba que no depende del texto en claro
- **Qué es.** Comparar el **inventario de símbolos** del Z13 con los del Z408, el Z340 y el Z32: qué símbolos comparte con cada uno y cuáles no aparecen en ninguno. La carta pregunta justo antes «¿habéis descifrado el último cifrado que os mandé?», es decir, el Z340, que entonces nadie había resuelto. Es razonable pensar que tenía a mano la clave del Z340, que es el argumento de Garlick.
- **Por qué podría funcionar.** Es una pregunta sobre la **familia de claves**, no sobre el nombre, y se puede contestar sin mirar ningún candidato. Si el Z13 comparte bastantes más símbolos con el Z340 que con el Z408, de lo que cabría esperar por el tamaño de cada alfabeto, se justifica **fijar de antemano** la clave del Z340 como hipótesis principal. Eso reduce los grados de libertad que tienen todas las «soluciones».
- **Cómo se comprobaría.** Contar cuántos de los 8 símbolos distintos del Z13 están en cada alfabeto y compararlo con un nulo: sacar al azar 8 símbolos del repertorio total de los cuatro cifrados. Además, para los símbolos compartidos, ver si su papel encaja: un símbolo que en el Z340 solo valió vocales no debería caer donde el candidato pone consonantes.
- **Coste.** Muy bajo, en cuanto estén las transcripciones de la §4.1 del plan.
- **Autocrítica.** Con 8 símbolos la potencia es baja, y muchos son letras normales (A, E, N, K, M) que están en todos los alfabetos. Puede no discriminar nada. Aun así es barato y fija una decisión que, si no, se tomaría a ojo.

### 4. Prueba de «forma»: ¿parece un texto cifrado de verdad o un dibujo?
- **Qué es.** El Z13 tiene **8 símbolos distintos en 13 posiciones** (5 repeticiones) y una estructura casi simétrica: `A E N … N A M`, con `8 K 8 M 8` en el centro. Se trata de medir si eso es normal en un trozo de 13 símbolos de sus cifrados homofónicos.
- **Por qué podría funcionar.** La gracia de la sustitución homofónica es justo evitar repeticiones. Si en las ventanas de 13 símbolos del Z408 y del Z340 lo normal fueran 1 o 2 repeticiones y el Z13 tiene 5, caben tres explicaciones, cada una con consecuencias que se pueden comprobar:
  - (a) el texto en claro tiene muchas letras repetidas (favorece nombres o frases con letras repetidas, que es lo que premia el patrón);
  - (b) usó una clave pobre, casi monoalfabética, para un texto corto;
  - (c) es una **composición visual o burla**, no un cifrado de verdad (hipótesis «insoluble a propósito»).
  
  Es la única forma que veo de **poner a prueba** la hipótesis «no tiene solución» en lugar de discutirla.
- **Cómo se comprobaría.** Sacar la distribución del número de repeticiones y del número de pares simétricos (posición i igual a posición 14−i, o similares) en todas las ventanas de 13 del Z408 y del Z340 (las dos versiones, transpuesta y sin transponer). Ver en qué percentil cae el Z13. Para separar (a) de (b), hacer lo mismo con textos en inglés cifrados por simulación con el modelo homofónico del propio Zodiaco (sus mismas tasas de alternancia de símbolos).
- **Coste.** Muy bajo.
- **Autocrítica.** El Z13 lo escribió en una línea suelta, no en una cuadrícula, y quizá con otro cuidado; comparar con ventanas de cifrados largos no es comparar lo mismo. Un resultado extremo sugiere, pero no demuestra, la hipótesis (c).

### 5. Prueba conjunta con las 18 letras finales del Z408
- **Qué es.** En la carta del Z408 dijo «en este cifrado está mi identidad», y el texto acaba en `EBEORIETEMETHHPITI`. Si el Z13 es su nombre **y** las 18 letras lo esconden (como anagrama o como cifrado con erratas), un candidato tiene que explicar las dos cosas a la vez.
- **Por qué podría funcionar.** Cada restricción por separado es débil; juntas multiplican la información. Un candidato que encaje en el Z13 con ≤ 1 errata **y** sea casi un anagrama de las 18 letras (con pocas letras de sobra o de falta) sería mucho más raro que uno que cumpla solo una.
- **Cómo se comprobaría.** Para cada nombre de las listas del plan: violaciones en el Z13 y distancia de anagrama a las 18 letras (cuántas letras sobran o faltan). Se compara la distribución conjunta de los sospechosos con la de nombres al azar. También al revés: buscar en las 18 letras subcadenas que, cifradas con la clave del Z408, den símbolos del Z13 (comprobación rápida de si comparten algún trozo de símbolos).
- **Coste.** Bajo.
- **Autocrítica.** La explicación más aceptada de las 18 letras es que son **relleno** para completar la cuadrícula de 8 × 17 (en el dosier, sin comprobar en la fuente). Y el propio Z408 dice «no os diré mi nombre». La probabilidad de que las dos cosas codifiquen el mismo nombre es baja. Lo pongo porque es barato y porque, si sale nulo, refuerza que el «my identity» era un farol.

### 6. Modelo de «promesa incumplida»: hipótesis con probabilidades previas explícitas
- **Qué es.** En vez de suponer que el Z13 es un nombre, separar el resultado por clases de hipótesis con una probabilidad previa razonada a partir de **su comportamiento**:
  - H1: nombre real.
  - H2: seudónimo o personaje (Neuman, Ko-Ko, Zaroff…).
  - H3: burla o frase («no lo sabréis», «Dr. Eat a Torpedo»).
  - H4: no tiene solución, ruido o dibujo.
  
  Historial: en el Z408 prometió su identidad y el texto dice «no os diré mi nombre». El Z340 tampoco la da. Luego presume de ser «crack proof» (1971). Burlarse era su costumbre, y cumplir lo que prometía, no.
- **Por qué podría funcionar.** No resuelve nada, pero evita el error de base de la mayoría de soluciones: dar por hecho H1. El informe final puede decir, por ejemplo: «con estos datos, ninguna hipótesis gana a H4 por más de un factor X».
- **Cómo se comprobaría.** Cada clase tiene su conjunto de candidatos (listas del plan para H1, idea 7 para H2, frases para H3, nulo para H4). La verosimilitud máxima de cada clase se corrige por su tamaño (penalización por buscar en un espacio grande, tipo BIC, o con el mismo nulo de permutación). Se publican las probabilidades previas **antes** de puntuar y se enseña cómo cambia la conclusión con previas distintas.
- **Coste.** Bajo; es sobre todo diseño del informe.
- **Autocrítica.** Las probabilidades previas son subjetivas. Por eso hay que mostrar el resultado con varias y ver si la conclusión aguanta.

### 7. Lista sistemática de personajes y figuras de 1969–1970, sacada de datos y no a mano
- **Qué es.** Para H2 y H3, construir la lista de candidatos **a partir de fuentes estructuradas** en lugar de ocurrencias: reparto completo de *El Mikado*; personajes de *The Most Dangerous Game*; personajes y frases de *Mad*; personajes de *Yellow Submarine*; villanos y héroes de series y cómics de 1966–1970 (por ejemplo, categorías de Wikipedia o Wikidata con fecha); figuras de la criptografía conocidas en la prensa de 1969 (los Harden, Marsh, la ACA); y gente nombrada en las propias cartas (Belli, Avery, Toschi, «Sam» el de la tele, Kathleen Johns…).
- **Por qué podría funcionar.** Si hay un personaje concreto detrás, estará en alguna de esas listas. Al sacarlas por consulta y no a mano, se evita el sesgo de añadir solo los que «encajan».
- **Cómo se comprobaría.** Consultas fijadas y guardadas en `data/` con su fecha y su fuente. Cada nombre se prueba con variantes (solo nombre, con título, con «THE» delante) y se puntúa con el mismo nulo que los nombres reales. Se informa del percentil del mejor de la lista **corregido por el tamaño de la lista**.
- **Coste.** Medio, sobre todo por montar las consultas y normalizar las variantes.
- **Autocrítica.** Ya he probado a mano unos cuantos y casi todos tienen 4 o 5 violaciones (§0). Es muy probable que el resultado sea negativo. Vale la pena igualmente, porque cierra de forma ordenada la puerta de «era un personaje».

### 8. Nulo de «presupuesto de búsqueda»: cuánto encaja lo que encuentra alguien que busca
- **Qué es.** El problema de verdad no es que «Alfred E. Neuman» sea poco probable al azar (≤ 1 violación pasa en ~1 de cada 10 000 cadenas), sino que **alguien buscó** hasta encontrarlo. El nulo correcto es: con un tema elegido al azar y un tiempo fijo de búsqueda, ¿cómo de buena es la mejor frase que se encuentra?
- **Por qué podría funcionar.** Reproduce el proceso real que generó las «soluciones» famosas. Que ya existan Sarah the horse, Clara Cataract o Laura Catapult (con 0 violaciones, mejores que Neuman o Torpedo en el patrón) es una prueba informal de esto **[verificado que aparecen en Cipher Mysteries; las violaciones son cálculo propio]**.
- **Cómo se comprobaría.** Se sortean N temas ajenos al caso (animales, ríos, platos de cocina, personajes de Disney…). Para cada uno, un generador automático (un modelo de lenguaje o un buscador por diccionario) tiene el mismo presupuesto (por ejemplo, 10 000 candidatos) para encontrar la mejor frase según la puntuación fijada. Se compara la puntuación de Neuman, Torpedo o cualquier sospechoso con esa distribución de «mejores halladas».
- **Coste.** Medio: hace falta un generador y una lista de temas, pero el cómputo es poco.
- **Autocrítica.** Depende de cómo se defina el presupuesto. Conviene probar varios tamaños y enseñar la curva, no un solo número.

### 9. Formatos de nombre y de símbolo que el plan no contempla
- **Qué es.** Ampliar las variantes:
  - **títulos** (MR, DR, SGT, REV, CAPT; Garlick ya usa «DR»);
  - **iniciales** y apodos;
  - el **⊕ como palabra entera** («ZODIAC» o su firma) o como separador, en vez de una letra: el Z13 tendría entonces 12 letras más su símbolo;
  - los «8» como **cifras**;
  - un nulo al final o al principio.
- **Por qué podría funcionar.** El ⊕ es literalmente su firma, y en la imagen parece unido a la N; no sería raro que lo usara como token propio. Cada formato es una hipótesis diferente con su propio tamaño de espacio de búsqueda.
- **Cómo se comprobaría.** Cada formato se trata como una hipótesis más del punto 7 del plan, con su penalización por tamaño y su nulo.
- **Coste.** Bajo en código, pero multiplica las comparaciones; hay que contarlas.
- **Autocrítica.** Cuantas más variantes, más fácil es que algo encaje por azar. Solo vale si se declaran todas de antemano y se corrige por todas.

### 10. Pistas numéricas: «⊕ = 13», la tarjeta de los 13 agujeros
- **Qué es.** Explorar si el «13» de julio y octubre de 1970 tiene que ver con el Z13: por ejemplo, que los agujeros sirvan de rejilla, o que el número sea una pista de orden o de clave.
- **Por qué podría funcionar (poco).** El «13» aparece tres veces en seis meses (Z13, marcador de julio, tarjeta de octubre con «just one big thirteen» y 13 agujeros).
- **Cómo se comprobaría.** Contar y medir los agujeros en un escaneo bueno: si están en una sola columna y a la misma distancia (como parece en la imagen del dosier), no codifican ninguna permutación y la idea muere. Comprobar si el marcador sigue la evolución de víctimas que él reclamaba («he matado a diez» en abril → 10; 13 en julio), lo que lo explicaría sin relación con el Z13.
- **Coste.** Muy bajo.
- **Autocrítica.** Lo más probable es que el 13 sea su recuento de víctimas: el marcador de abril, el de la carta del Z13, es 10 y no 13. Además, el marcador de 13 y la tarjeta son **posteriores** al Z13, así que no pueden ser una pista que él pensara al escribirlo, salvo que lo retomara después. La pongo la última por completitud.

---

## Contra el sesgo de confirmación (protocolo concreto)

1. **Compromiso con hash.** Antes de puntuar, guardar en `data/` la transcripción elegida, la función de puntuación, la lista de candidatos y los umbrales, y apuntar su SHA-256 en el informe. Cualquier cambio posterior se registra con fecha y motivo.
2. **Puntuación a ciegas.** Sustituir los nombres por identificadores aleatorios hasta tener todos los percentiles calculados; desvelarlos al final.
3. **Controles positivos y negativos.** Incluir siempre Sarah the horse, Clara Cataract, Laura Catapult y Gary Lyle Large como «soluciones de broma» de referencia. Si un sospechoso no supera a estas, no hay nada que contar.
4. **Registro de todo lo probado**, incluido lo que salió mal, para poder corregir por el número real de comparaciones (el «jardín de los senderos que se bifurcan»).
5. **Análisis de sensibilidad a la transcripción** (idea 2): un resultado que solo aparece con una lectura concreta de un símbolo dudoso no cuenta como resultado.
6. **Un abogado del diablo.** Por cada candidato que destaque, encargar a otro modelo que busque en el mismo tiempo la mejor alternativa absurda. Si la encuentra igual de buena, se descarta.

---

## Cadenas candidatas para puntuar

Mayúsculas, sin espacios. Las de 13 letras también se pueden comprobar con el patrón estricto; el resto, con los formatos de longitud variable (idea 9). En la mayoría espero un resultado negativo: sirven para cerrar hipótesis, no porque crea que sean la solución.

- `ALFREDENEUMAN`: propuesta de Bauer (mascota de *Mad*); control de referencia.
- `DREATATORPEDO`: propuesta de Garlick con la clave del Z340; control de referencia.
- `WHATMEWORRY`: lema de Alfred E. Neuman; burla en el mismo registro.
- `KOKO`: Ko-Ko, el verdugo de *El Mikado*, cuya canción parodió en julio de 1970.
- `LORDHIGHEXECUTIONER`: título de Ko-Ko; encaja con un asesino que hace «listas».
- `THEMIKADO`: la obra misma como firma.
- `POOHBAH`, `NANKIPOO`, `KATISHA`, `YUMYUM`, `PISHTUSH`: resto del reparto del Mikado (lista cerrada, para la idea 7).
- `GENERALZAROFF`: el cazador de hombres de *The Most Dangerous Game* (13 letras; 5 violaciones con la transcripción actual).
- `ZAROFF`, `RAINSFORD`, `SANGERRAINSFORD`, `IVAN`: resto de personajes del cuento de Connell.
- `RICHARDCONNELL`: el autor del cuento.
- `BLUEMEANIE`, `THEBLUEMEANIE`, `CHIEFBLUEMEANIE`: *Yellow Submarine*, citado en la misma carta del Z13 («that blue meannie»).
- `NOWHEREMAN`, `JEREMYHILLARYBOOB`: personaje «nadie» de *Yellow Submarine*; encaja con la burla de «mi nombre es nadie».
- `NOBODY`, `NOONE`, `NONEOFYOURBUSINESS`: burla de no dar el nombre (H3).
- `ZODIAC`, `THEZODIAC`, `IAMTHEZODIAC`: el seudónimo que ya usaba; la hipótesis de «nombre» más simple.
- `CRACKPROOF`, `IMCRACKPROOF`: palabra suya de 1970–71 («I'm crackproof»).
- `DCBMARSH`, `MARSH`, `DRMARSH`: presidente de la ACA que le retó a dar su nombre en clave (idea 2).
- `ACA`, `AMERICANCRYPTOGRAMASSOCIATION`: destinatario posible de la burla.
- `HARDEN`, `DONALDHARDEN`, `BETTYEHARDEN`: los que resolvieron el Z408; posible blanco de burla.
- `SAM`: el falso Zodiaco de la tele, que menciona en el Z340.
- `MELVINBELLI`, `PAULAVERY`, `DAVETOSCHI`: gente nombrada en o por sus cartas.
- `ROBERTEMMETTHEHIPPIE`: el anagrama más citado de las 18 letras del Z408; para la prueba conjunta (idea 5).
- `EBEORIETEMETHHPITI`: las 18 letras tal cual, por si comparten algún trozo con el Z13.
- `JACKTHERIPPER`: el seudónimo de asesino más famoso; 13 letras, control temático.
- `THEREDPHANTOM`: firma de una carta dudosa de 1974; 13 letras, control.
- `SARAHTHEHORSE`, `CLARACATARACT`, `LAURACATAPULT`, `GARYLYLELARGE`: controles de «solución absurda» con 0 violaciones.

---

## Fuentes consultadas en esta sesión
- Cipher Mysteries, «Zodiac Killer's Z13 cipher meets Z340 cipher» (2017): https://ciphermysteries.com/2017/12/16/zodiac-killers-z13-cipher-meets-z340-cipher (artículo del *Examiner* del 22/10/1969, Neuman con una errata en F/M, soluciones de broma).
- Zodiac Ciphers, categoría «my name is letter»: https://zodiacciphers.com/zodiac-news/category/my%20name%20is%20letter (fragmentos de la carta del 20/04/1970, «blue meannie»).
- zodiacresearch.blogspot.com, «Canonical cipher 3: Z13 vol. 1» (2025): https://zodiacresearch.blogspot.com/2025/07/canonical-cipher-3-z13-vol1-entropy.html (fuente secundaria sobre la versión de Garlick; según ella, Garlick pone P en la posición 10. Fiabilidad baja.)
- Cálculos propios: comprobador de patrón y simulación de 2 millones de cadenas con frecuencias del inglés.
