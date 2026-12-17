# Fuentes de las listas de nombres

↑ [Prompt](../00%20Prompt%20-%20Ataque%20al%20Z13.md)

| Fichero | Qué es | Fuente |
|---|---|---|
| `nombres_hombre_1920_1950.csv` | Nombres de pila de hombre de nacidos en EE. UU. entre 1920 y 1950, con el número total de nacimientos (`n`) | Seguridad Social de EE. UU. (SSA), a través del paquete de R `babynames` (hadley/babynames en GitHub, `data/babynames.rda`, datos de 1880 a 2017). La web de la SSA bloquea las descargas automáticas |
| `apellidos_censo_2010.csv` | Apellidos del censo de EE. UU. de 2010 con su frecuencia (`n`); solo apellidos con letras A-Z | US Census Bureau, `www2.census.gov/topics/genealogy/2010surnames/names.zip` |

Descargado el 2026-12-17. Hay dos limitaciones: los apellidos son de 2010 y no de 1969 (se usan como aproximación de la frecuencia), y la SSA no incluye nombres con menos de 5 nacimientos al año.
