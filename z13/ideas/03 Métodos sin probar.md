# Métodos sin probar con el Z13 (y el Z32)

↑ [Informe](../resultados/INFORME.md) · Ideas: [01 Estadística](01%20Ideas%20-%20criptoanálisis%20y%20estadística.md) · [02 Lateral](02%20Ideas%20-%20pensamiento%20lateral%20e%20historia.md) · [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md)

«Sin probar» significa que **no lo hemos hecho nosotros y no aparece en lo que hemos podido leer** (17/12/2026). Nos basamos sobre todo en el apéndice C del trabajo más completo, [winchxyz/zodiac-z13-z32](https://github.com/winchxyz/zodiac-z13-z32), que lista lo que dejaron sin hacer. No hemos revisado foros, Reddit ni YouTube. Etiquetas: **[W]** = aparece como no hecho en ese repositorio; **[I1]** / **[I2]** = idea de nuestros documentos 01 y 02.

> Aviso general: cada método nuevo es una comparación más. Cuantos más se prueben, más fácil es que alguno «encaje» por azar. Hay que declararlos antes de mirar el resultado y compararlos siempre con un modelo nulo.

## Ya hecho (para no repetirlo)
- **Sistema homofónico:** que el Z13 no está cifrado como sus homofónicas. Lo hicimos nosotros y antes Oranchak (2012) y winch.
- **Reutilización de claves:** que no reutiliza las claves del Z408 y el Z340. Lo hicimos nosotros, y winch con prueba de permutación.
- **Nombres por patrón:** búsqueda con la SSA y el censo. Nosotros, winch, Oranchak (2013), Quicktrader (2021) y Stampher (2026).
- **Sospechosos y propuestas famosas:** ninguno encaja. Nosotros y winch (36 sospechosos y 1153 propuestas de la wiki).
- **Frases en inglés con sustitución simple:** winch (25,8 millones de frases que encajan).
- **Variantes de transcripción:** al revés, círculos distintos, `[` como ⊥, la cruz como nula. Lo hizo winch; nosotros probamos los círculos.
- **Escítala y saltos de k en k:** nosotros (fase 3). El salto variable es un anagrama ([anexo del informe](../resultados/INFORME.md)).
- **MARVIN MERRILL:** con transposición de caja 2×7 y por columnas. Lo probó winch y no encaja.

## Transcripción y documentos
1. **Escaneo de alta resolución del original** y medir los tres círculos, la unión entre la cruz y la N y la forma de `[`. Winch usó una imagen de 640×829 binarizada. **[I2]**
2. ✔ **Hecho (17/12): sin condiciones técnicas.** **El reto del *Examiner* (22/10/1969)**: el presidente de la ACA le desafió a decir su nombre. Si puso condiciones (tipo de cifrado, longitud), el Z13 podría responder a ellas. Nadie que hayamos visto ha leído el texto íntegro. **[I2]**
3. **Comparación grafológica de los símbolos del Z13 con los de sus otras cartas**, para ver si los círculos son el mismo trazo o tres símbolos distintos. **[I2]**

## Modelos de cifrado
4. **Homofónica con el «ciclo» de homófonos del Zodiaco**: en el Z340 iba usando los símbolos de cada letra por turnos. Un modelo de nombres que respete ese ciclo eliminaría casi todos los encajes homofónicos. **[W]**
5. **Clave + transposición juntas**: aplicar una clave concreta, como la del Z340, después de cada transposición. Winch lo deja sin hacer para el Z32, y para el Z13 no lo ha hecho nadie. **[W]**
6. ✔ **Hecho (17/12): negativo, fase 4.** **Transposiciones del Z13 con la clave del Z340**: lo mismo que el punto 5, aplicado a nuestra fase 3. **[W] + nuestro**
7. **Modelo conjunto Z13 + Z32** con una clave común (Z13 de abril, Z32 de junio de 1970). Es poco probable que salga, porque el Z32 casi no repite símbolos. **[W] [I1]**
8. **Erratas de inserción o borrado**, es decir, una letra de más o de menos. Winch solo probó cambiar un símbolo. **[W]**
9. **La bola 8 (círculos) como separador o nula**: quedaría `AEN⊕ · K · M · ⊥NAM` = nombre de 4 letras, dos iniciales y apellido de 4. Winch probó la cruz como nula, pero no los círculos. **[I1]**
10. **El ⊕ como palabra entera** («ZODIAC», su firma) en lugar de una letra. **[I2]**
11. **Títulos y formatos de nombre**: MR, DR, SGT…, segundo nombre completo, apellido + nombre, apodos. Winch probó letras de relleno entre las partes del nombre, pero no estos formatos. **[W] [I2]**
12. **Listas de nombres extranjeros**: winch y nosotros solo usamos nombres de EE. UU. **[W]**

## Fuentes de texto
13. **Corpus cerrado de lo que él citaba**: pasar ventanas de 13 letras por *El Mikado*, *The Most Dangerous Game* y sus propias cartas, y comparar con textos de control como otras operetas o cuentos de los años 20. **[I2]**
14. **Lista de personajes de 1966-1970 sacada de Wikidata** (cómics, series, películas), en lugar de hecha a mano. **[I2]**
15. **Prueba conjunta con las 18 letras finales del Z408** (`EBEORIETEMETHHPITI`): buscar un candidato que encaje en el Z13 y que además sea casi un anagrama de esas letras. **[I2]**

## Estadística y forma
16. **Prueba de «dibujo»**: ¿es normal la simetría `AEN…NAM` / `0K0M0` en un texto cifrado o parece algo compuesto a ojo? **[I2]**
17. **Modelo de humano que inventa símbolos al azar**: si la gente que imita el azar repite poco, la estructura del Z13 iría en contra de la hipótesis de la burla. **[I1]**
18. **Nulo de «presupuesto de búsqueda»**: dar a un generador temas al azar con el mismo esfuerzo y comparar lo bueno que es su mejor encaje con «Alfred E. Neuman» o «Torpedo». **[I2]**
19. **Probabilidades previas explícitas por clase** (nombre real / personaje / burla / sin solución) y ver cuál gana por cuánto. **[I2]**
20. **Pistas numéricas**: la tarjeta de los 13 agujeros y el marcador «⊕ = 13». Lo más probable es que sea su recuento de víctimas. **[I2]**

## Por dónde empezaría
- **Lo que más puede cambiar el resultado:** el 1 (escaneo) y el 2 (el reto del *Examiner*). Son de documentos, no de cálculo.
- **Lo más barato con el código que ya tenemos:** el 9 (bola 8 como separador), el 11 (formatos), el 16 (prueba de dibujo) y el 13 (*El Mikado* y controles).
- **Lo que podría quitar más falsos encajes:** el 4 (ciclo de homófonos).

Lo esperable es que todos den resultados negativos. Ninguno resuelve el problema de fondo: 13 símbolos tienen poca información.
