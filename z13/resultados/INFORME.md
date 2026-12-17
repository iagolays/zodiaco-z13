# Informe: ataque al Z13 (primera ronda, 17/12/2026)

↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md) · Detalle: [Fase 1](fase1_sistema.md) · [Prerregistro](fase2_prerregistro.md) · [Fase 2](fase2_patron.md) · [Fase 2b](fase2b_sensibilidad.md) · Ideas: [01 Estadística](../ideas/01%20Ideas%20-%20criptoanálisis%20y%20estadística.md) · [02 Lateral](../ideas/02%20Ideas%20-%20pensamiento%20lateral%20e%20historia.md)

## Resumen en tres frases
1. El Z13 **no está cifrado como el Z408 ni el Z340**: tiene muy pocos símbolos distintos para ser una de sus homofónicas, y las claves antiguas no sirven.
2. Con la transcripción estándar (`AENz0K0M0[NAM`), **prácticamente ninguna persona real** encaja con el formato «nombre + apellido» o «nombre + inicial + apellido» cifrado por sustitución. Ningún sospechoso conocido tiene siquiera las 13 letras necesarias.
3. Todo depende de si los **tres círculos** (posiciones 5, 7 y 9) son de verdad el mismo símbolo. Si no lo son, encajan cientos de personas y el Z13 es irresoluble con este método.

## 1. Qué sistema usó (fase 1, sin mirar candidatos)
| Medida | Resultado |
|---|---|
| Ventanas de 13 símbolos del Z408 y el Z340 con ≤ 8 símbolos distintos, como el Z13 | **0 de 724** (el mínimo es 9) |
| Lo mismo en una sustitución simple de su propio inglés | **29-35 %** |
| Símbolos comunes al Z408 y el Z340 que significan la misma letra | **5 de 47 (11 %)**, casi como el azar |
| Control: mitades de un mismo cifrado | 100 % |

**Conclusión:** si el Z13 es un cifrado de verdad, es una **sustitución simple (o casi simple) con una clave nueva**. Las claves del Z408 y el Z340 no aportan información, así que el plan original de puntuar con ellas se descartó (ver el prerregistro).

## 2. Búsqueda por patrón (fase 2, prerregistrada)
En una sustitución simple, el nombre tiene que tener exactamente el patrón `1 2 3 4 5 6 5 7 5 8 3 1 7`: la letra 1 igual a la 12, la 3 igual a la 11, la 5, la 7 y la 9 iguales, la 8 igual a la 13 y 8 letras distintas en total.

| Formato (nombres de la SSA 1920-50 × apellidos del censo) | Combinaciones de 13 letras | Encajan (simple) | Encajan (homofónica ligera) |
|---|---|---|---|
| Nombre + apellido | 268 millones | **5** | 61 |
| Inicial + apellido | 40 170 | 0 | 0 |
| Nombre + inicial + apellido | 6975 millones | 169 | 1300 |

Las que encajan son nombres rarísimos, como «Imogene Revoir», «Learoy Odonald» o «Casmere Hensch».

**Candidatos de la lista temática** (sospechosos, *El Mikado*, *The Most Dangerous Game*, *Yellow Submarine*, burlas…): **ninguno encaja**. Casi todos tienen otra longitud.

| Candidato | Resultado |
|---|---|
| Sospechosos (Allen, Kane, Van Best, Poste, Gaikowski, Marshall, Sullivan, Doerr, Bevilacqua) | Ninguno suma 13 letras en ningún formato |
| ALFREDENEUMAN (Bauer) | Falla; hace falta 1 cambio |
| DREATATORPEDO (Garlick) | Falla; hacen falta 2 cambios |
| GENERALZAROFF / JACKTHERIPPER / THEBLUEMEANIE | Fallan; 4-6 cambios |
| Controles de broma (SARAHTHEHORSE, LAURACATAPULT…) | Solo encajan con la hipótesis permisiva: **encajar no significa nada** |

## 3. ¿Cuántas personas reales? Sensibilidad a la transcripción (fase 2b)
Personas esperadas entre los **38,3 millones** de varones nacidos en EE. UU. entre 1920 y 1950:

| Lectura del Z13 | Formato | Simple | Homofónica ligera |
|---|---|---|---|
| **Estándar**: los tres círculos son el mismo símbolo | Nombre + apellido | **0,00** | **0,5** |
| | Nombre + inicial + apellido | 0,01 | 0,07 |
| Solo el círculo de la posición 9 es distinto | Nombre + apellido | 0,07 | 8,8 |
| | Nombre + inicial + apellido | 0,5 | 14,8 |
| Los tres círculos son distintos | Nombre + apellido | 12,6 | 551 |
| | Nombre + inicial + apellido | 15,5 | 597 |

## 4. Interpretación
- **Con la lectura estándar**, la hipótesis «es el nombre real del autor, escrito como nombre + apellido o con inicial, cifrado por sustitución» queda **casi descartada**: el número esperado de personas compatibles en toda la población es menor que 1. Las alternativas que quedan son:
  1. Otro formato: nombre completo con segundo nombre, apodo, apellido solo, con «Mr.», etc. No probado.
  2. Una burla o un texto sin sentido: el patrón casi simétrico `AEN…NAM` / `0K0M0` parece más un dibujo que un texto.
  3. Un sistema distinto de la sustitución, como una transposición o un código.
  4. **Un error de transcripción.**
- **Con los círculos distintos**, encajan cientos de personas y no se puede distinguir a ninguna. Es el escenario «irresoluble» clásico.
- Por lo tanto, **la pregunta más importante no es criptográfica, sino de documentos**: ¿son idénticos los tres círculos en la carta original? La imagen que tenemos es redibujada y de 645 × 75 px. Hace falta un escaneo de alta resolución del original, que el FBI y Vallejo tienen en sus archivos y que circula en libros y webs especializadas.

## 4b. Escítala: transposición + sustitución (fase 3)
Idea propia: una **escítala**, es decir, una tira enrollada en un bastón. Es una transposición: no cambia qué símbolos se repiten, así que la fase 1 sigue valiendo, pero sí en qué posiciones caen. Se probaron **40 reordenaciones distintas**: saltos de k en k módulo 13, lectura por columnas de 2 a 6 y sus inversas, cada una también al revés ([detalle](fase3_escitala.md), [nombres](nombres_encontrados.md)).

- La lectura con más personas compatibles es **salto 6** (`A0MKA0Nz[N0EM`): unas **10 personas** esperadas en nombre + apellido. Los nombres son del tipo «George Caicedo» o «George Sausedo», todos «GEORGE» + un apellido de patrón `·A·CEDO`.
- Le sigue **salto 10** (`ANM0EA0KNM[0z`), con unas 8 personas en nombre + inicial + apellido: «Donald A. Conway», «Donald A. Bonham»…
- Las demás lecturas dan entre 0 y 1 persona.

**Interpretación:** con 40 lecturas probadas, es normal que alguna deje una ventana de ~10 personas compatibles, y 10 personas no identifican a nadie. **No es una señal**. Sí demuestra que una transposición podría hacer compatible el Z13 con un nombre común. El planteamiento de la escítala no se puede descartar, pero tampoco confirmar con el texto solo.

## 4c. ¿Lo había hecho alguien antes? (búsqueda del 17/12/2026)
El trabajo más parecido es [winchxyz/zodiac-z13-z32](https://github.com/winchxyz/zodiac-z13-z32) (octubre de 2026). Lo hizo otro equipo de agentes de Claude, y tiene revisores y una auditoría de 43 propuestas publicadas.
- **Ya estaba hecho:**
  - Que el Z13 no es una homofónica como las suyas (Oranchak 2012; ellos: 0 de 20 000 frente a un 24 % en sustitución simple).
  - Que las claves no se arrastran de un cifrado a otro.
  - Que ningún sospechoso encaja (36 sospechosos, 386 formas de escribir su nombre).
  - Que encajan demasiados nombres para identificar a nadie. **EDDIE RESENDES** también sale el primero en su lista.
  - La lectura al revés y la variante de los círculos distintos.
  - Listas de nombres: Oranchak 2013 (213 encajes), Quicktrader 2021 (~30 000) y Stampher 2026 (~31 000).
- **Transposiciones en el Z13:**
  - Antes solo se habían probado **al servicio de un nombre concreto**: MARVIN MERRILL (Baber 2025), con cajas de 2×7 y por columnas, y no encaja en ninguna.
  - Ese informe pone de forma explícita entre lo **no probado**: «Transpositions other than reversal for Z13».
  - **Nuestra fase 3** (40 reordenaciones tipo escítala, cada una con el número esperado de personas compatibles) **no aparece en lo que hemos podido leer.** Puede que alguien la haya hecho en foros, Reddit o YouTube, que no hemos revisado.
- **Lo que no es nuevo:** la conclusión (no hay nombre identificable). Y los nombres concretos de la escítala (George Caicedo, Donald A. Conway…) son coincidencias de patrón, no hallazgos.

## 4d. Nulo de la escítala y familia completa (fases 3b y 3c, 17/12/2026)
Tras la revisión de cinco subagentes, que coincidieron en que «es normal por azar» no estaba medido: nulo de 2000 reordenaciones al azar de las 13 posiciones ([3b](fase3b_nulo_escitala.md), [3c](fase3c_familia_completa.md)).
- **Ninguna familia supera al azar** si se corrige por cuántas lecturas tiene: p(máx) = 0,31 para las 40 escítalas, 0,07 para los 156 saltos con todos los puntos de partida y 0,18 para las 12 vallas de 3, 4 y 5 raíles.
- Mejores lecturas nuevas: salto 6 desde el 4.º símbolo, con ~95 personas, casi todas **CHARLIE RIVERA**, y salto 2 desde el 9.º, con ~76, casi todas LEROY X. RUSSELL. Son pseudo-soluciones fabricadas por la libertad de orden.
- La lectura original no es especial: el 74 % de las reordenaciones al azar tienen E igual o mayor.
- Curva libertad → personas compatibles: 0,0003 → 5 → 11 → 259 → 459 000. Es la figura central del paper v2.

## 4e. Documentos y el ⊕ como alias (17/12/2026)
- **Foto del original del Z13** (`imagenes/1970-04-20_z13-foto-original.jpg`, 699×186, de zodiacrevisited.com). Los tres círculos son un círculo con una X dentro y tienen la misma forma; solo cambia lo cargada que está la tinta (el del medio está más relleno). Refuerza la lectura estándar, aunque con ~20 px por símbolo no es una prueba definitiva.
- **Recorte completo del *Examiner*** del 22/10/1969, de Will Stevens, pág. 9 (`imagenes/1969-10-22_examiner-reto-marsh.gif`). Marsh pide «a cipher code — however complicated — which will truly and honestly *include* his name — for study by myself and my colleagues in the association». Pide que contenga el nombre, no que sea solo el nombre, y no pone condiciones técnicas. Cita a Poe: «any cipher devised by man can be solved by man».
- **El ⊕ como alias o firma** ([fase 5](fase5_cruz_alias.md)). Quitando la mira quedan 12 símbolos, que caben en rejillas completas (una escítala «de verdad»). Sin transponer: E = 0,006. Con 9 lecturas por columnas: máximo 1,6, p(máx) entre 0,45 y 0,81. Con 48 saltos: máximo 4,8, p(máx) entre 0,50 y 0,96. **No hay señal.** Además, en sus cifrados resueltos el ⊕ era una letra normal (D ×4 en el Z408 y A ×9 en el Z340).
- El círculo con X no aparece en el Z408, el Z340 ni el Z32. Idea nuestra, sin comprobar: podría ser su firma ⊕ girada 45°.

## 4f. Escítala en el Z32 (fase 6, 17/12/2026)
El Z32 es homofónico (29 símbolos distintos de 32) y no es un nombre, así que E no vale. Las claves del Z408 y del Z340 dan letra a 25 y 27 de sus 29 símbolos: para cada transposición (original, rejillas completas 2/4/8/16, vallas de 3 a 5 raíles y 480 saltos) aplicamos cada clave y puntuamos con trigramas de inglés, frente a 10 000 claves al azar. Solo destaca la **valla 3 inversa con la clave del Z408** (p(máx) = 0,004; ≈0,03 corrigiendo por 8 pruebas). No aguanta los cuatrigramas (p = 0,32) y el texto no se lee (`EWTHIDEAFTENAGTOLADONEISINEBOXIL`). Es una anomalía débil, no un hallazgo ([detalle](fase6_z32_escitala.md)).

## 4g. Ronda final de pruebas (fases 9-16, 17/12/2026)
- **Fase 9, ¿es el Z32 un mensaje real?** Al cifrar inglés como él (homófonos según la frecuencia, alternancia ~74 %), salen ≥29 símbolos distintos de 32 en un 25-60 % de los casos. Con símbolos al azar, solo en un 0,4-3,8 %. **El Z32 es típico de un mensaje real** y encaja mal con un relleno al azar. No descarta una burla escrita a propósito sin repetir símbolos.
- **Fase 10, clave compartida Z13-Z32** (comparten A, E, M, ⊕ y ⊥ curvado): mínimo p corregido 0,08 (ETTAA BASANTES) en 6 pruebas. Sin señal, pero la potencia es baja: solo se fijan 5 símbolos de 32.
- **Fase 11, letras latinas literales** (`AEN?·K·M·?NAM`): 0 personas en todas las variantes.
- **Fase 12, ⊕ = 13 = M:** E aún más baja que en la lectura estándar.
- **Fase 13, ¿es un dibujo?** Letras latinas en los extremos y símbolos en el centro, en espejo (6/6): p ≈ 0,01 frente a permutaciones. Pero la medida es a posteriori y, con 5 medidas, p ≈ 0,06. Apunta a un diseño visual; no es concluyente.
- **Fase 14, MR/DR, segundo nombre y apellido + nombre con escítala** (nulo de 1000; se está rehaciendo con 2000): las mejores lecturas son MR/DR BYRON BURTON (~22-24 personas) y RIVERA CHARLIE (95). Ninguna sale significativa tras corregir. Los p = 0,000 en los 156 saltos son un artefacto: el máximo del nulo de 1000 (94,8) queda justo por debajo de lo observado (95,1). Con 2000, la fase 3c daba p = 0,065.
- **Fase 15, nulo de la fase 4 con 10 000 claves y Holm:** máximo de 13 frases en una lectura, p = 0,13; total de 27, p = 0,13. Nada.
- **Fase 16, sin suponer independencia nombre-apellido** (censo 2010 por origen y nombres de Tzioumis 2018): CHARLIE RIVERA baja de 95 a 47 (10 en el caso extremo), GEORGE + ·A·CEDO de 10 a 4 (1,5), LEROY RUSSELL no cambia (76-89). La lectura estándar sigue en ~0. El salto 6 desde 4 pasa de p(máx) = 0,071 a 0,34: **el único resultado casi significativo de la escítala era un artefacto de suponer nombre y apellido independientes.**
- Nota: `src/fase14_formatos_escitala.py` usa ahora 2000 reordenaciones por defecto, pero el .md guardado es el de 1000 (la pasada de 2000 se paró a mitad).

- **Fase 17, el Z13 como clave de columnas del Z32** (4 reglas para ordenar sus símbolos × 4 lecturas): con la clave del Z408, p = 0,96; con la del Z340, p = 0,069 (0,14 corregido), y 0,22 frente a órdenes de columnas al azar. El Z13 no funciona como clave mejor que una cualquiera ([detalle](fase17_z13_clave_z32.md)).

- **Fase 18, el precio de una errata** (13 posiciones × otro símbolo o uno nuevo): las personas compatibles pasan de 0,0003 y 0,014 a 5 (nombre + apellido) y 28,5 (nombre + inicial + apellido) en total. El mejor caso es el círculo de la posición 7 mal escrito (3,6 personas). Un punto más de la curva libertad → personas ([detalle](fase18_errata.md)).
- **Fase 19, la teoría del radián de Penn:** desde el monte Diablo, BRS y Stine forman 60,5°, no 57,3°. Con 4 puntos al azar en la zona sale algo igual de cerca de un radián en un 24 % (vértice en Diablo) o un 67 % (cualquier vértice) de los casos. Sin apoyo estadístico ([detalle](fase19_radian.md)).

## 5. Limitaciones
- Los apellidos son de 2010, no de 1969. Se suponen nombre y apellido independientes y solo se han probado nombres de varón nacidos en EE. UU. entre 1920 y 1950.
- Solo se han probado tres formatos de nombre. Las frases y los formatos largos no se han explorado sistemáticamente.
- La hipótesis «homofónica ligera» es una aproximación: no modela cuántos homófonos usaría el autor.
- La prueba de la fase 1 mide «símbolos distintos». Un autor que quisiera hacer un cifrado corto pudo cambiar de método, y eso es precisamente lo que concluimos.

## 6. Siguientes pasos propuestos
Lista completa: [Métodos sin probar](../ideas/03%20Métodos%20sin%20probar.md).

1. **Conseguir una imagen de alta resolución** del original y fijar si los tres círculos son iguales. Es el paso que más cambia el resultado.
2. Más formatos de nombre: segundo nombre completo, apodos y apellido + nombre.
3. Las ideas pendientes de los documentos de `ideas/`: barrido de ventanas de 13 letras en *El Mikado* y en las propias cartas frente a textos de control, la «prueba de forma» (¿parece un texto o un dibujo?), y calibrar el método con Z13 falsos.
4. Aplicar la misma prueba de la fase 1 al Z32.

## Anexo: escítala con salto variable (17/12/2026)
- **Salto que alterna entre dos valores (a, b, a, b…) en un círculo de 13:** nunca recorre los 13 símbolos, salvo cuando a = b. Por ejemplo, con a = 1 y b = 2 las posiciones son 0, 1, 3, 4, 6… hasta repetir. No da ninguna lectura nueva.
- **Salto completamente libre:** equivale a permitir **cualquier orden**, es decir, un **anagrama**. Entonces solo hace falta que el nombre tenga el perfil de letras del Z13: una letra 3 veces, tres letras 2 veces y cuatro letras una vez (3-2-2-2-1-1-1-1). Con una muestra de 300 000 personas, encajan **unos 459 000 varones nacidos en EE. UU. entre 1920 y 1950** solo en el formato «nombre + apellido», como AARON GONZALEZ o ADAM HERNANDEZ. Con tanta libertad, encajar no significa nada. Hodel usa precisamente ese perfil 3-2-2-2 para defender GEORGEHODELMD, y por eso ese argumento no tiene fuerza.

## Anexo: métodos 2 y 6 de la lista (17/12/2026)
### Método 2: el reto del *Examiner* (22/10/1969)
Lo leímos en la transcripción parcial de [zodiacciphers.com](https://www.zodiacciphers.com/zodiac-news/cipher-expert-dares-zodiac) (Richard Grinell, 2018). No hemos visto el recorte original: hay un GIF enlazado en zodiacrevisited.com, pero esa web no cargó. El artículo, firmado por Will Stevens según esa página, cita a D. C. B. Marsh, presidente de la ACA:
- «I invite Zodiac to send The American Cryptogram Association a cipher code - however complicated - which will truly and honestly include his name».
- Su argumento es que el Zodiaco no se atreve, porque decir la verdad sobre su nombre en clave «would lead to his capture», y cita a Poe: cualquier cifrado hecho por el hombre lo puede resolver el hombre.
- **No pone ninguna condición técnica**: ni tipo de cifrado, ni longitud, ni clave, ni plazo. Solo pide que sea «honesto» y que incluya su nombre.

**Conclusión:** el reto no restringe la búsqueda. No hay nada que el Z13 tenga que cumplir. Lo único que aporta es el motivo del Z13, que encaja como respuesta tardía (llegó 6 meses después; Cole y Grinell lo relacionan así). Y apunta a que podría ser una burla («honestly» es justo lo que Marsh dudaba que hiciera).

### Método 6: escítala + clave del Z340 ([fase 4](fase4_escitala_clave340.md))
En las 40 lecturas de la fase 3 aplicamos la clave del Z340 a los 6 símbolos que comparte con el Z13 (`A`→D, `E`→R, `N`→E, `z`→A, `K`→A, `M`→O) y probamos las 676 combinaciones para `0` y `[`, que el Z340 no tiene. En total, 27 040 textos.
- **Nombres reales:** **0**.
- **Frases en palabras comunes del inglés:** solo en 5 lecturas, y todas sin sentido: READ A DODGE DOD, DREAM A MOM WE DO, ROAD READER ROD, DUO A DUE AMEURO…
- La «mejor» lectura (salto 12 al revés) es simplemente el original desplazado una posición, y su DREAD A DODGE DO ya lo publicó winch. DREAM A MOM WE DO también estaba publicado.
- Ninguna lectura queda por encima de las 300 claves al azar después de corregir por haber probado 40. Con la mejor, ninguna de 60 claves al azar llegó a tantas frases (p < 1/60), pero multiplicado por 40 lecturas, p > 0,6.

**Conclusión:** la combinación «escítala + clave del Z340» **no da nada**. Cerramos el método 6 con resultado negativo.
