↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md)

# Ideas: criptoanálisis clásico y estadística

*Respuesta a la §7 del prompt. Enfoque: críticas al plan, función de puntuación y modelo nulo concretos, cómo medir la «resolubilidad» e hipótesis comprobables. Lo que no he podido comprobar en una fuente lo marco con **[sin verificar]**. Las cifras con **[MC]** salen de una simulación Monte Carlo rápida que he hecho para este documento, con supuestos simplificados. Hay que repetirlas con los datos reales.*

Contexto: [Cifrados](../../03%20Cifrados.md) · [Cartas](../../02%20Cartas.md)

---

## 0. Resumen

1. **Antes de puntuar nombres, averiguar qué sistema generó el Z13.** El Z13 tiene 8 símbolos distintos en 13 posiciones. Eso es muy raro en el sistema homofónico del Z408 y el Z340, y normal en una sustitución simple. Si se confirma, **las claves del Z408 y el Z340 aportan poco o nada** y el eje del plan (§4.2-4.5) se cae. Es la prueba más barata y la más decisiva.
2. **Medir cuánto se hereda la clave** de un cifrado a otro (Z408 → Z340) antes de aplicarla al Z13. Con eso, el uso de las claves pasa a ser un parámetro estimado, no un supuesto.
3. **Calibrar el proceso entero con cifrados señuelo y controles positivos.** El modelo nulo tiene que barajar también cifrados, no solo nombres. Además, hay que medir la potencia: si el método no recupera un nombre cifrado a propósito con el mismo estilo, tampoco puede recuperar el del Zodiaco.
4. **Una verosimilitud explícita** (§3) con homófonos, ciclado, erratas y priors de población, y un informe en forma de factores de Bayes y masa posterior, no de «encaja / no encaja».
5. **Expresar la resolubilidad como número esperado de soluciones y entropía posterior.** Así la conclusión negativa queda cuantificada.

---

## 1. Críticas al plan

### 1.1 El supuesto central (que las claves del Z408 y el Z340 informan sobre el Z13) no está comprobado y probablemente es falso
- **Los datos estructurales van en contra.** En el Z408 el autor reparte cada letra frecuente entre muchos homófonos y los va **ciclando**: no repite un símbolo hasta haber usado los otros de esa letra. El artículo de Oranchak, Blake y Van Eycke habla de un ciclado «muy fuerte» en el Z408 y algo menor en el Z340 [1]. Un tramo de 13 símbolos cifrado así casi nunca tiene solo 8 símbolos distintos. **[MC]** Con 54 símbolos usados de forma uniforme, la probabilidad de ≤ 8 distintos en 13 es **≈ 0,25 %**, y con 63 símbolos, ≈ 0,12 %. El ciclado la baja todavía más. En una sustitución simple sobre texto inglés es **≈ 31 %**. Es una razón de verosimilitud del orden de 100:1 a favor de un sistema sin homófonos o con muy pocos. Pelling ya señaló que el Z13 tiene «demasiado pocos símbolos» para ser del mundo homofónico [2].
- **El «8» repetido tres veces lo agrava.** Si fuera la E (lo que hacen casi todas las soluciones), un autor que en el Z408 usaba unos 7 homófonos para la E **[sin verificar el número exacto; sacarlo de la alineación]** y los ciclaba habría tenido que elegir el mismo homófono tres veces en cinco posiciones. Bajo su comportamiento conocido eso es improbable. Así que, o el Z13 no sigue ese sistema, o el «8» no es una letra frecuente (podría ser una letra rara, un nulo o un separador).
- **Ni siquiera entre el Z408 y el Z340 se hereda bien la clave.** El FBI aplicó la clave del Z408 al Z340 y no salió ningún mensaje, y 20 de los símbolos del Z340 no estaban en el Z408 [1]. El plan da por hecho que un símbolo con la misma forma conserva su letra. Eso hay que medirlo (idea 2).

### 1.2 Las formas que parecen letras no significan esas letras
A, E, N, K y M parecen letras latinas, pero en los cifrados homofónicos del Zodiaco los símbolos con forma de letra casi nunca son esa letra. Hay que tomarlos como símbolos opacos. Cualquier puntuación que premie que una «A» sea A está metiendo un sesgo. Por otro lado, si el Z13 fuera una sustitución simple «a la ligera», el autor podría haber dejado letras en claro. Es una hipótesis a medir aparte, no un supuesto.

### 1.3 Comparaciones múltiples y «jardín de senderos que se bifurcan»
- Cada variante (nombre completo / inicial / solo apellido; erratas 0, 1, 2; al revés; transposiciones; clave del Z408 / Z340 / mezcla; 2-3 transcripciones de los símbolos dudosos) multiplica el número de hipótesis. Un p-valor por candidato sin contar todas las variantes no vale nada.
- **Las propuestas famosas no se pueden evaluar con los mismos datos que las generaron.** «Alfred E. Neuman» y «Dr. Eat a Torpedo» se eligieron *porque* encajaban. Su p-valor es de selección posterior. Lo honesto es medir **cuántos candidatos encajan igual o mejor** y decir que la propuesta es «uno de N».
- La lista de sospechosos tiene que fijarse con criterios externos (fuentes publicadas, antes de calcular nada) y guardarse con fecha (hash del fichero en `data/`).

### 1.4 Erratas: no confundir dos cosas
- **Errata de cifrado:** se escribe el símbolo equivocado. Se modela con una tasa ε por símbolo.
- **Errata de ortografía:** el texto en claro está mal escrito («ZODAIK» en el Z340 [1], «forrest», «paradice» en el Z408). En un nombre propio es menos probable, pero en un apodo o una frase no.
- ε debe **estimarse** en la alineación del Z408 y el Z340: errores observados / símbolos. No hay que elegirlo a ojo. Pelling reconoce que ALFREDENEUMAN necesita **una errata** (la N valdría a la vez F y M) [2]. Con ε ≈ 2 %, cada errata cuesta unos 5-6 bits, pero el número de candidatos con 1 errata es unas 13 veces mayor (por la posición). El efecto neto hay que calcularlo, no suponerlo.

### 1.5 La transcripción también es una hipótesis
He ampliado `../imagenes/1970-04-20_z13.jpg`. Es de muy baja resolución (645×75 px).
- Los tres «8» (posiciones 5, 7 y 9) parecen el mismo símbolo, un **círculo con un 8 dentro** («bola 8»). Pero el trazo interior varía, y el de la posición 9 parece más bien dos rayas horizontales. **Hay que confirmarlo con una imagen de alta resolución.** Si no son idénticos, cambian el patrón de repeticiones y todos los cálculos.
- La posición 4 es la cruz con trazos que **salen del círculo**, como la firma del Zodiaco, no un ⊕ cerrado. Puede ser un símbolo distinto del que haya en el Z408 o el Z340 **[sin verificar qué símbolo exacto aparece allí]**.
- La posición 10, transcrita «⊥», parece más una J invertida con un trazo. Es dudosa.
- La K es **hacia delante**. En el Z340 el autor corrigió una K hacia delante por una invertida, lo que indica que para él eran símbolos distintos [1].
- **Propuesta:** guardar 2-4 transcripciones alternativas en `data/` con su probabilidad subjetiva, y que cada resultado se dé **marginalizando** sobre ellas o, al menos, por separado.

### 1.6 Solapamiento de símbolos
El plan necesita saber cuántos de los 8 símbolos del Z13 están en el Z408 y en el Z340. Las notas del dosier ya dicen que varios no están en el Z408. Si solo coinciden 3-4 símbolos (probablemente las formas de letra), las restricciones de clave afectan a pocas posiciones y casi toda la información viene del **patrón de repeticiones**, que no depende de ninguna clave.

---

## 2. Ideas, de más a menos prometedoras

### Idea 1 · Prueba de régimen: ¿qué sistema produjo el Z13? (decisiva y barata)
- **Qué es.** Antes de mirar nombres, comparar la verosimilitud del **propio patrón del Z13** con cinco regímenes: R1, clave del Z408 con su ciclado; R2, clave del Z340; R3, homofónica nueva con el mismo estilo (≈ 50-60 símbolos y ciclado); R4, sustitución simple nueva; R5, símbolos sin significado (al azar entre su repertorio).
- **Por qué podría funcionar.** No hacen falta candidatos: se usan estadísticos que solo dependen del cifrado. Número de símbolos distintos (8/13), multiplicidad máxima (3), número de pares repetidos y separación entre repeticiones. Con el ciclado del Z408, que el mismo símbolo salga en las posiciones 5, 7 y 9 es especialmente informativo.
- **Cómo se comprobaría.**
  1. Sacar **todas las ventanas de 13** del Z408 (396) y del Z340, en el orden de escritura y en el de lectura tras la transposición. Calcular la distribución empírica de los estadísticos. Es el R1/R2 empírico, sin supuestos.
  2. Simular R3 a R5: cifrar textos ingleses y nombres con las reglas de cada régimen.
  3. Calcular $P(T(c)\mid R_j)$ para el estadístico observado y los factores de Bayes $P(T\mid R_4)/P(T\mid R_1)$, etc.
  4. Fijar el umbral antes: si $BF(R_4:R_1) > 20$ en las dos claves, el informe dirá que «las claves conocidas no son aplicables» y la puntuación con claves pasa a ser secundaria.
- **Autocrítica.** El autor pudo cambiar de estilo justo porque el mensaje era corto. Eso ya es parte de la conclusión: el Z13 no es «otro Z408». También hay que considerar que el «8» sea un separador (idea 6), lo que cambia los estadísticos.
- **Coste.** Bajo: una tarde, cuando estén las transcripciones del §4.1.

### Idea 2 · Estimar empíricamente cuánto se hereda la clave (ρ)
- **Qué es.** Para cada símbolo $s$ común al Z408 y el Z340, ver cuánto predice la distribución de letras del Z408 $q^{408}_s(\ell)$ las letras reales del Z340. Ajustar por máxima verosimilitud
$$\hat\rho=\arg\max_\rho \sum_{i\in Z340,\ s_i\in S_{408}} \log\big[\rho\, q^{408}_{s_i}(x_i) + (1-\rho)\,u(x_i)\big],$$
  donde $u$ son las frecuencias de letras del inglés. Hacer lo mismo con el Z340 → Z408, y como **control de cordura**, entre las dos mitades del Z408 (debería dar $\hat\rho\approx1$).
- **Por qué podría funcionar.** Convierte «usar la clave» en un número con incertidumbre (bootstrap por símbolos). Si $\hat\rho\approx 0{,}1$, aplicar una clave al Z13 apenas aporta, y Garlick y compañía se quedan sin base. Si $\hat\rho$ es alto para los símbolos con forma de letra y bajo para el resto, el modelo se ajusta por tipo de símbolo ($\rho_{\text{letra}}$, $\rho_{\text{otro}}$).
- **Cómo se comprobaría.** Con la alineación del §4.2. También se puede estimar la **preferencia por homófonos** (qué homófono usa más para cada letra) y la **probabilidad de repetir símbolo** en dos apariciones de la misma letra, $p_{\text{rep}}(\ell)$, que mide el ciclado. Las tres cosas entran en la verosimilitud de la §3.
- **Autocrítica.** Solo hay dos claves conocidas: un único «salto» Z408 → Z340 en 3-4 meses. El salto hasta el Z13 (5 meses después y con otro estilo, ver idea 1) puede ser distinto. Hay que decirlo como limitación.
- **Coste.** Bajo, una vez hecha la alineación.

### Idea 3 · Calibración con señuelos, control positivo y pre-registro
- **Qué es.** (a) **Cifrados señuelo:** generar miles de «Z13 falsos». Se toma un nombre al azar de la población, se cifra con el régimen más plausible (ideas 1-2), con erratas a la tasa ε, y se pasa **el proceso entero** (todas las variantes, sospechosos y máximo sobre variantes). La pregunta es con qué frecuencia algún sospechoso puntúa igual o mejor que en el Z13 real. Ese es el p-valor que corrige automáticamente el «look-elsewhere». (b) **Control positivo:** cifrar el nombre de un sospechoso (o uno al azar) y ver en qué puesto queda el verdadero. Es la **potencia** del método.
- **Por qué podría funcionar.** El modelo nulo del plan (§4.6) solo baraja nombres con el cifrado fijo, así que no captura la flexibilidad del proceso (variantes, erratas, transcripciones). Los señuelos sí la capturan. Y el control positivo da el resultado más útil del informe: «aunque el nombre fuera X, el método lo pondría de media en el puesto ~N de M». Si N es enorme, **el Z13 no se puede resolver con este método**, y se demuestra en vez de opinarse.
- **Cómo se comprobaría.** `src/calibrate.py`. Antes de mirar los resultados, guardar en `resultados/preregistro.md` (con hash) la función de puntuación, ε, ρ, la lista de candidatos, las variantes y los umbrales. Esto concreta la regla del §5 del prompt.
- **Autocrítica.** Los señuelos heredan los supuestos del régimen. Si el régimen está mal, la calibración también. Por eso hay que hacerla para varios regímenes y presentar los resultados lado a lado.
- **Coste.** Medio: es sobre todo cómputo, y con decenas de miles de nombres se hace en minutos o pocas horas.

### Idea 4 · Función de verosimilitud explícita (propuesta para el §4.5)
Está desarrollada en la §3. En resumen: modelo generativo clave → elección de homófono → errata, con parámetros ρ, ε y $p_{\text{rep}}$ estimados (idea 2) y prior de población para los nombres. Se informa del **factor de Bayes frente a un nombre aleatorio** y de la **masa posterior** de cada candidato y de los sospechosos en conjunto.
- **Autocrítica.** Es la parte más cara de programar y su valor depende de la idea 1. Si el régimen es una sustitución simple nueva, la verosimilitud queda casi solo en «encaja el patrón o no» (más las erratas) y basta una versión simplificada.
- **Coste.** Medio: 1-2 días.

### Idea 5 · Cuantificar la resolubilidad
Está desarrollada en la §4. Número esperado de nombres que encajan, entropía posterior y distancia de unicidad, con y sin información de clave. Es lo que permite escribir en el informe «no se puede, y por qué» con números.
- **Coste.** Bajo, sale casi gratis de la idea 4.

### Idea 6 · El «8» (o el ⊕) como separador o nulo
- **Qué es.** Suponer que la «bola 8» no es una letra, sino un separador de palabras o un nulo. Queda `AEN⊕ · K · M · ⊥NAM`: una palabra de 4 letras, dos letras sueltas y otra palabra de 4 letras. Encaja de forma llamativa con **nombre (4) + dos iniciales + apellido (4)**. Con sustitución simple quedarían estas restricciones: 1.ª letra del nombre = 3.ª del apellido (A), 3.ª del nombre = 2.ª del apellido (N), 2.ª inicial = última del apellido (M), y todas las demás distintas. Variante: el ⊕ (la firma del Zodiaco) también es separador o sustituye a «Zodiac».
- **Por qué podría funcionar.** Explicaría a la vez que haya tan pocos símbolos distintos y la triple repetición sin homófonos (idea 1). Además se comprueba con listas de nombres.
- **Cómo se comprobaría.** Contar en las listas de SSA y del censo los nombres de 4 letras + 2 iniciales + apellido de 4 letras que cumplen las restricciones, con su masa de población, y compararlo con el número esperado por azar. Usar el mismo sistema de señuelos (idea 3), y contar esta hipótesis como **una hipótesis más** en la corrección por comparaciones múltiples.
- **Autocrítica.** La he formulado *después* de ver el cifrado: es exactamente el tipo de idea post hoc que el §5 prohíbe evaluar sin penalización. Probablemente haya decenas de soluciones de este tipo. Un comentarista del blog de Pelling ya planteó la bola 8 como espacio [2], así que no es original.
- **Coste.** Bajo.

### Idea 7 · Modelo conjunto Z13 + Z32 (si comparten clave)
- **Qué es.** El Z13 (abril de 1970) y el Z32 (junio de 1970) son de la misma época. Si comparten símbolos y clave, analizarlos juntos da 45 símbolos y más restricciones. Además, la carta del Z32 da una pista de contenido (Monte Diablo, «radians + # inches») que acota el texto en claro.
- **Por qué podría funcionar.** La resolubilidad no es aditiva: un mismo símbolo que aparece en los dos cifrados une las restricciones.
- **Cómo se comprobaría.** Primero, el solapamiento de símbolos entre el Z13 y el Z32. Luego, una prueba de régimen como la de la idea 1 en el Z32. Ojo: Oranchak et al. dicen que 29 de los 32 símbolos del Z32 son únicos [1], que es lo contrario del Z13. **Eso sugiere sistemas distintos**, y lo esperable es que esta idea dé negativo.
- **Coste.** Bajo para la prueba de solapamiento, alto si sigue adelante.

### Idea 8 · Transposiciones, pero solo un conjunto pequeño y pre-registrado
- **Qué es.** Lectura al revés, en espejo por mitades, y las transposiciones «tipo Z340» que tengan sentido para 13 caracteres. Hay que tener en cuenta que el periodo 19 del Z340 no cabe en 13 símbolos.
- **Por qué podría funcionar.** El autor ya usó transposición en el Z340.
- **Cómo se comprobaría.** Cada transposición es una hipótesis más. Con 13! ≈ 6·10⁹ órdenes posibles, permitir transposiciones arbitrarias hace que **cualquier** nombre encaje. Hay que limitarse a ≤ 10 transformaciones definidas de antemano y meterlas en los señuelos.
- **Autocrítica.** Con 13 caracteres, una transposición elimina la poca información posicional que hay. Lo esperable es que no aporte nada salvo falsos positivos.
- **Coste.** Bajo.

### Idea 9 · Hipótesis «burla» o «sin solución» (R5) y frase
- **Qué es.** Comparar en serio la hipótesis de que el Z13 no tiene texto en claro (símbolos elegidos para dar apariencia de cifrado) con las de nombre y frase.
- **Por qué podría funcionar.** Bajo R5, ¿con qué frecuencia alguien que «escribe símbolos al azar» repite tanto y con una estructura casi simétrica (A…A en 1/12, N…N en 3/11)? Si los humanos que imitan el azar repiten poco (sesgo conocido de la generación humana de secuencias aleatorias), la estructura del Z13 sería evidencia **en contra** de la burla pura. Para frases: usar un modelo de lenguaje de n-gramas con el mismo esquema bayesiano, sabiendo que el espacio de frases es mucho mayor que el de nombres, así que el número esperado de soluciones se dispara.
- **Autocrítica.** No hay un buen modelo de «humano que inventa símbolos». El resultado será cualitativo.
- **Coste.** Bajo-medio.

### Idea 10 · Lista de apofenias que hay que declarar (y no perseguir)
Ejemplos: «NAM» al final es «MAN» al revés; «AEN…NAM» parece casi un palíndromo; «⊕ = 13» y los 13 agujeros de la tarjeta. Propongo anotarlas en el pre-registro como **coincidencias observadas antes del análisis** y **no** evaluarlas, salvo que se contabilicen como hipótesis adicionales. El «13» de «⊕ = 13» es el recuento de víctimas que reclamaba, no una pista sobre el cifrado, y la tarjeta de los 13 agujeros es posterior (octubre de 1970). Encajar esas pistas sería sesgo de confirmación de manual.
- **Coste.** Ninguno, y evita un error grave.

---

## 3. Función de puntuación propuesta

### 3.1 Notación
- Cifrado $c=(c_1,\dots,c_n)$ con $n=13$. Conjunto de símbolos $S_{13}$ con $|S_{13}|=8$. Posiciones del símbolo $s$: $I_s=\{i: c_i=s\}$.
- Candidato $x=(x_1,\dots,x_n)$: letras sin espacios (y sin puntos ni iniciales con punto).
- Clave $k: S\to\{A..Z\}$ (cada símbolo representa una letra; una letra puede tener varios símbolos).
- Errata: $e_i\in\{0,1\}$, con $P(e_i=1)=\varepsilon$. Si $e_i=1$, el símbolo $c_i$ no informa sobre $x_i$.

### 3.2 Modelo generativo
1. **Clave.** Para cada símbolo $s$ conocido de una clave previa $K$: con probabilidad $\rho$ (o $\rho_{\text{tipo}(s)}$) conserva la distribución de letras $q^K_s(\ell)=\frac{n_K(s,\ell)+\alpha}{n_K(s)+26\alpha}$. Si no, su letra sale de $u(\ell)$. Para los símbolos que no están en ninguna clave, directamente $u(\ell)$.
$$w_s(\ell)=\rho\,q^K_s(\ell)+(1-\rho)\,u(\ell).$$
   Con las dos claves: $w_s(\ell)=\rho_{408}q^{408}_s+\rho_{340}q^{340}_s+(1-\rho_{408}-\rho_{340})u$.
2. **Elección del homófono.** Si la letra $\ell$ tiene $h_\ell$ símbolos en la clave, la primera aparición elige uno con probabilidad $\approx 1/h_\ell$ (o con la preferencia empírica). Las repeticiones de la misma letra eligen el mismo símbolo con probabilidad $p_{\text{rep}}(\ell)$, estimada en el Z408 y el Z340 (ciclado → valor pequeño).
3. **Errata** con tasa ε. Se estima en las alineaciones y se hace análisis de sensibilidad con ε ∈ {0,5 %, 2 %, 5 %}.

### 3.3 Verosimilitud
Para un patrón de erratas $e$ dado, sea $J=\{i:e_i=0\}$. El candidato es **consistente** si, para todo $s$, las letras $\{x_i : i\in I_s\cap J\}$ son todas iguales (llamamos $\ell_s$ a esa letra). Entonces:
$$
L(x\mid e)=\prod_{s:\,I_s\cap J\neq\emptyset} w_s(\ell_s)\cdot \prod_{s}\Big[\tfrac{1}{h_{\ell_s}}\,p_{\text{rep}}(\ell_s)^{\,|I_s\cap J|-1}\Big]\cdot \prod_{\ell}\Pr(\text{otros símbolos de }\ell\text{ en el cifrado}),
$$
$$
P(c\mid x)=\sum_{e\in\{0,1\}^n} \varepsilon^{|e|}(1-\varepsilon)^{n-|e|}\,L(x\mid e)\cdot\prod_{i:e_i=1}\tfrac{1}{|S|}.
$$
- El tercer factor tiene en cuenta que la misma letra aparezca con **símbolos distintos**: probabilidad $(1-p_{\text{rep}}(\ell))$ por cada cambio. Es lo que hace que «tres E con el mismo símbolo» se penalice si la E tenía muchos homófonos y se ciclaba.
- La suma sobre $e$ se limita a $|e|\le 2$: con 13 posiciones son 92 términos, trivial.
- **Bajo sustitución simple (R4)** el modelo se reduce a: $h_\ell=1$, $p_{\text{rep}}=1$, y además **símbolos distintos ⇒ letras distintas** (salvo errata). Con 8 símbolos distintos, esto impone 28 desigualdades además de las 5 igualdades.

### 3.4 Prior de los nombres
$$\pi(x)=\sum_{\text{formatos } f}\pi(f)\;\pi_f(x).$$
- **Formatos** $f$: nombre+apellido, nombre+inicial+apellido, inicial+inicial+apellido, solo apellido, apodo. $\pi(f)$ se fija de antemano (p. ej. a partir de cómo firmaban cartas los hombres de la época, o uniforme y con sensibilidad).
- **Nombre:** frecuencia en la Seguridad Social (SSA) de **varones nacidos entre 1920 y 1950**, ponderada por la edad que daban los testigos (el retrato robot habla de un hombre de unos 35-45 años en 1969 **[sin verificar en las notas del dosier]**). Si se quiere afinar: datos de SSA por estado (California), que existen desde 1910 **[sin verificar la fecha exacta]**, y ponderar por supervivencia hasta 1970.
- **Apellido:** frecuencias del censo de EE. UU. (2000/2010, anacrónicas pero fáciles de conseguir) o, mejor, el **censo de 1940 completo** (IPUMS), más cercano a la cohorte.
- **Independencia nombre-apellido:** es falsa (etnicidad), pero es un sesgo pequeño frente a lo demás. Se puede declarar y, si hay tiempo, corregir con datos del censo de 1940.
- **Sospechosos:** **no** se les da prior especial dentro del modelo. Se informa de su **factor de Bayes**; el prior de que un sospechoso sea el Zodiaco está fuera del alcance del cifrado.

### 3.5 Estadísticos que hay que publicar
- **Factor de Bayes frente a un nombre aleatorio de la población:**
$$BF(x)=\frac{P(c\mid x)}{\sum_{x'}\pi(x')P(c\mid x')}.$$
- **Posterior:** $P(x\mid c)=\pi(x)P(c\mid x)/\sum_{x'}\pi(x')P(c\mid x')$, la masa posterior de los sospechosos en conjunto, y el top-20 con su masa.
- **Percentil** de cada sospechoso en la distribución de $\log P(c\mid x)$ de la población, y **p-valor ajustado** con los señuelos de la idea 3 (máximo sobre las variantes y sobre la lista de sospechosos).
- **Umbral fijado de antemano** para decir que un candidato «destaca»: p. ej. $BF>100$ **y** p ajustado $<0{,}01$ en los señuelos **y** que se mantenga con las transcripciones alternativas.

### 3.6 Modelo nulo (mejoras al §4.6)
1. **Nulo de nombres** (como en el plan): $x'\sim\pi$, con la longitud de 13 **no** impuesta en el muestreo. La longitud es parte de la evidencia y debe filtrarse dentro de la verosimilitud.
2. **Nulo de cifrados** (señuelos, idea 3): es el que corrige la flexibilidad del análisis.
3. **Nulo de régimen** (idea 1): ¿son aplicables las claves?

---

## 4. Cómo cuantificar la resolubilidad

### 4.1 Número esperado de soluciones igual de buenas
Con una lista de nombres $\mathcal N$ y el modelo de la §3:
$$\mathbb E[N_{\text{sol}}]=\sum_{x\in\mathcal N}\mathbf 1\big[\log P(c\mid x)\ge \log P(c\mid x^\star)-\delta\big]$$
para el mejor candidato $x^\star$ (o para un sospechoso concreto), con un margen δ, p. ej. 1 bit. También la versión ponderada por prior: $M_{\text{eff}}=2^{H(P(\cdot\mid c))}$, el **número efectivo de soluciones**, que es la exponencial de la entropía posterior. Si $M_{\text{eff}}\gg 1$, el cifrado no tiene solución identificable, y esa frase con un número ya es un resultado publicable.

### 4.2 Estimación aproximada, a sustituir por el cálculo real
- Con sustitución simple, el Z13 impone 5 igualdades (1=12, 3=11, 8=13, 5=7=9). Con letras independientes y frecuencias del inglés, $\sum_\ell p_\ell^2\approx 0{,}065$ **[MC]**, así que $P(\text{igualdades})\approx 0{,}065^5\approx 1{,}2\cdot10^{-6}$, unos 20 bits. Las desigualdades quitan otro poco. En nombres las letras no son independientes (la E abunda), así que el número real puede ser bastante mayor. **Hay que contarlo con las listas.**
- La entropía de «nombre+apellido de varón de la cohorte» ronda los ~20-25 bits **[orden de magnitud, sin verificar; calcularlo con SSA y el censo]**. Con unos 20 bits de restricción frente a unos 22 de incertidumbre, más el filtro de longitud y la libertad de formato y erratas, lo esperable es **del orden de decenas a miles de nombres reales compatibles**. Eso es coherente con los «miles de soluciones» que recopila Oranchak [1].

### 4.3 Distancia de unicidad (para la discusión teórica)
$U\approx H(K)/D$, donde $D$ es la redundancia por carácter.
- Sustitución simple: $H(K)=\log_2 26!\approx 88{,}4$ bits. Con $D\approx 3{,}2$ bits/carácter para el inglés, $U\approx 28$ caracteres. Para nombres propios la redundancia es menor, así que $U$ es mayor. 13 < 28 en cualquier caso.
- Homofónica con ~54 símbolos: $H(K)\le 54\log_2 26\approx 254$ bits, así que $U\approx 80$ caracteres. Para el Z340, von zur Gathen da un rango de ~80 a 152 [3][4].
- **Con clave conocida en parte**, $H(K)$ baja a $\sum_s H(w_s)$, y por eso importa la idea 2. Si $\hat\rho$ es pequeño, la clave no rebaja $H(K)$ y el Z13 se queda muy por debajo de la unicidad. Así la conclusión negativa queda **demostrada**, no supuesta.
- Aviso: la distancia de unicidad es una media asintótica. Para listas cerradas de nombres es más honesto el recuento de la §4.1.

---

## 5. Propuesta de orden de trabajo
1. Transcripciones con alternativas (§1.5) y alineaciones del Z408 y el Z340.
2. **Idea 1** (régimen) e **idea 2** (ρ, ε, $p_{\text{rep}}$). Si R4 gana con claridad, simplificar la §3.
3. Pre-registro (idea 3) con hash.
4. Puntuación (§3) de la población, los sospechosos y las propuestas famosas.
5. Señuelos y control positivo (idea 3), y resolubilidad (§4).
6. Ideas 6-9 como hipótesis adicionales contabilizadas.
7. Informe: lo esperable es «ningún candidato destaca; $M_{\text{eff}}\approx$ N; potencia del método ≈ P; las claves conocidas no son aplicables (BF = …)».

---

## Fuentes
1. D. Oranchak, S. Blake, J. Van Eycke, *The Solution of the Zodiac Killer's 340-Character Cipher*, arXiv:2403.17350 (2024). Ciclado de homófonos en el Z408 y el Z340, 20 símbolos del Z340 ausentes del Z408, la clave del Z408 no descifra el Z340, «ZODAIK», corrección de la K, §8.2.1 sobre el Z13 y el Z32 (29 de 32 símbolos únicos en el Z32; miles de soluciones del Z13 recopiladas). https://arxiv.org/abs/2403.17350
2. N. Pelling, «Zodiac Killer's Z13 cipher meets Z340 cipher», *Cipher Mysteries* (16/12/2017). ALFREDENEUMAN necesita una errata (N = F y M); el Z13 tiene «demasiado pocos símbolos»; en los comentarios, la bola 8 como espacio. https://ciphermysteries.com/2017/12/16/zodiac-killers-z13-cipher-meets-z340-cipher
3. J. von zur Gathen, *Unicity distance of the Zodiac-340 cipher*, IACR ePrint 2021/1620. https://eprint.iacr.org/2021/1620
4. HistoCrypt 2021, *Unicity Distance of the Zodiac-340 Cipher*. https://ecp.ep.liu.se/index.php/histocrypt/article/view/395

*No he encontrado en la web la tabla símbolo a símbolo de qué símbolos del Z13 aparecen en el Z408 y el Z340. Hay que sacarla de las transcripciones del §4.1, no de memoria.*
