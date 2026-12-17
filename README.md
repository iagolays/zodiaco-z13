# El asesino del Zodiaco

<img src="imagenes/simbolo-zodiaco.svg" width="80" align="right">

Dosier sobre el caso del asesino del Zodiaco (California, 1968-1974), centrado en sus **cartas y cifrados**.

Asesino en serie sin identificar que mató al menos a 5 personas en la bahía de San Francisco entre 1968 y 1969. Escribió más de veinte cartas a periódicos con detalles que solo conocía la policía, amenazas y **cuatro mensajes cifrados**. Dos se resolvieron: el Z408 en 1969 y el Z340 en 2020. Los otros dos siguen sin resolver. El caso sigue abierto.

Esto es una mini investigación hecha por curiosidad y por diversión: quería ver hasta dónde se puede llegar con un asistente de IA (Claude), Python y algo de estadística en un caso que lleva más de 50 años abierto. **No resuelve el Z13** ni pretende hacerlo. Lo interesante es el camino: plantear hipótesis, medirlas contra el azar y descartar lo que no se sostiene.

## 📄 Paper: ataque estadístico al Z13

**[Leer el PDF](z13/paper/ataque_z13.pdf)** (en gallego) · [fuente LaTeX](z13/paper/ataque_z13.tex) · [informe completo en castellano](z13/resultados/INFORME.md)

En resumen: para cada hipótesis sobre cómo se cifró el Z13, se calcula cuántas personas reales (hombres nacidos en EE. UU. entre 1920 y 1950) tendrían un nombre que encajara, y se compara con lo que daría el azar. Sin transposición no encaja casi nadie; con transposiciones tipo escítala aparecen nombres comunes, pero ninguna supera al azar. Conclusión: el Z13 no muestra señales de llevar una transposición, y cualquier propuesta de nombre que reordene los símbolos tiene que decir cuánta libertad se ha tomado, porque esa libertad fabrica candidatos.

## Documentos

| #   | Documento                                                              | Qué tiene                                                                                                                                                               |
| --- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | [El caso](01%20El%20caso.md)                                           | Víctimas, ataques, cronología y llamadas a la policía                                                                                                                   |
| 2   | [Cartas](02%20Cartas.md)                                               | Todas las cartas confirmadas, con imágenes, y las dudosas                                                                                                               |
| 3   | [Cifrados](03%20Cifrados.md)                                           | Z408, Z340, Z13 y Z32: cómo funcionan, soluciones y propuestas                                                                                                          |
| 4   | [Sospechosos e investigación](04%20Sospechosos%20e%20investigación.md) | Arthur Leigh Allen, otros sospechosos, ADN, víctimas posibles                                                                                                           |
| 5   | [Fuentes](05%20Fuentes.md)                                             | De dónde sale cada dato y créditos de las imágenes                                                                                                                      |
| 6   | [Cifrados clásicos](06%20Cifrados%20clásicos.md)                       | César, Vigenère, Playfair, escítala, ADFGVX… explicados con ejemplos                                                                                                    |
| —   | [Ataque al Z13](z13/resultados/INFORME.md)                             | Análisis estadístico del Z13 con Python: [planteamiento](z13/00%20Prompt%20-%20Ataque%20al%20Z13.md), datos, código y resultados |

## Imágenes
En `imagenes/`, con el nombre empezando por la fecha (`AAAA-MM-DD_que-es`). Casi todas son de dominio público (Wikimedia Commons). Las excepciones están en [Fuentes](05%20Fuentes.md).

## Datos rápidos

| | |
|---|---|
| Víctimas confirmadas | 7 atacadas, 5 muertas y 2 supervivientes |
| Víctimas que se atribuyó | 37 (carta de 1974) |
| Cartas confirmadas | 15 mensajes entre julio de 1969 y enero de 1974 |
| Cifrados | 4: Z408 ✔ (1969) · Z340 ✔ (2020) · Z13 ✘ · Z32 ✘ |
| Único sospechoso nombrado por la policía | Arthur Leigh Allen (murió en 1992, nunca fue acusado) |
| Estado | Abierto (FBI, Departamento de Justicia de California, Vallejo, Napa y Solano) |

*Creado el 17/12/2026.*
