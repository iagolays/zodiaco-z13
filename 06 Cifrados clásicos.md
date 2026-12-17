# Cifrados clásicos

↑ [Índice](README.md) · Relacionado: [Cifrados del Zodiaco](03%20Cifrados.md) · [Ataque al Z13](z13/resultados/INFORME.md)

Explicación corta de los cifrados clásicos más conocidos. Hay dos grandes familias: **sustitución**, que cambia las letras, y **transposición**, que cambia su orden. En todos los ejemplos el mensaje es `HOLA` y las letras se numeran A = 0, B = 1… Z = 25, con el alfabeto inglés de 26 letras, sin Ñ.

## Sustitución
Cada letra, o cada grupo de letras, se cambia por otra. Las frecuencias de las letras se conservan (en una sustitución simple), y eso es lo que permite romperlas: el **análisis de frecuencias** (en español, la E y la A son las letras más comunes).

| Cifrado | Cómo funciona | `HOLA` → |
|---|---|---|
| **César** | Desplaza cada letra un número fijo de posiciones; César usaba 3. Solo hay 25 claves posibles, así que se prueban todas | `KROD` |
| **ROT13** | Un César con desplazamiento 13. Aplicarlo dos veces devuelve el original, por eso se usaba en foros para ocultar spoilers | `UBYN` |
| **Atbash** | Da la vuelta al alfabeto: A ↔ Z, B ↔ Y… Viene del hebreo antiguo. No tiene clave | `SLOZ` |
| **Afín** | Letra → (a·x + b) mód 26. La *a* tiene que ser coprima con 26 para poder descifrar. César es el caso a = 1. Ejemplo con a = 5, b = 8 | `RALI` |
| **Vigenère** | **Polialfabético**: cada letra se desplaza según la letra correspondiente de una palabra clave que se repite. Así, una misma letra se cifra distinto según su posición. Ejemplo con clave `LUZ` (desplazamientos 11, 20, 25, 11). Se consideró «indescifrable» durante siglos, hasta que Kasiski (1863) encontró cómo deducir la longitud de la clave | `SIKL` |
| **Beaufort** | Como Vigenère, pero restando: cifrada = clave − letra. Cifrar y descifrar es la misma operación. Clave `LUZ` | `EGOL` |
| **Autokey** | Como Vigenère, pero la clave es una palabra corta seguida del propio mensaje, así que no se repite. Clave `K` (la clave queda `KHOL`) | `RVZL` |
| **Playfair** | Cifra **pares** de letras con una cuadrícula de 5 × 5 (la I y la J comparten casilla). Si las dos letras están en la misma fila, se toma la de su derecha; si están en la misma columna, la de debajo; si no, las otras dos esquinas del rectángulo que forman. Ejemplo con la cuadrícula sin palabra clave `ABCDE/FGHIK/LMNOP/QRSTU/VWXYZ`: `HO` → `IN`, `LA` → `QF` | `INQF` |

La **sustitución homofónica**, la del Zodiaco, no sale en la lista: cada letra tiene **varios símbolos posibles**, más para las letras frecuentes, y así se aplanan las frecuencias. El Z408 y el Z340 son de este tipo ([detalle](03%20Cifrados.md)).

## Transposición
Las letras son las mismas, solo cambia el orden. Las frecuencias quedan **intactas**: un texto cifrado con las frecuencias del idioma normal, pero ilegible, delata una transposición. Con un mensaje más largo, `HOLAMUNDO`:

| Cifrado | Cómo funciona | `HOLAMUNDO` → |
|---|---|---|
| **Rail Fence** (valla) | Se escribe en zigzag en *n* filas y se leen las filas una tras otra. Con 2 filas: arriba `H L M N O`, abajo `O A U D` | `HLMNOOAUD` |
| **Columnar** | Se escribe en filas de *k* letras y se leen las columnas en el orden que marca una palabra clave, ordenada alfabéticamente. Con 3 columnas `HOL/AMU/NDO` y clave `CAB`, el orden de lectura es columna 2, columna 3, columna 1 | `OMDLUOHAN` |
| **Escítala** | El cifrado espartano. Se enrolla una tira de cuero en un bastón, se escribe a lo largo y se desenrolla. Equivale a una columnar sin clave: el número de columnas es el número de vueltas, que depende del grosor del bastón. Con 3 columnas | `HANOMDLUO` |

El Z340 tiene una transposición: hay que leerlo en diagonal, una fila abajo y dos columnas a la derecha. En el Z13 probamos las escítalas en la [fase 3](z13/resultados/fase3_escitala.md).

## Combinadas
**ADFGVX**, alemán, de 1918. Primero se hace una sustitución: cada letra o cifra se busca en una cuadrícula de 6 × 6 y se cambia por sus coordenadas, escritas con las letras A, D, F, G, V y X, elegidas porque en Morse se distinguen bien. Después, una transposición columnar con palabra clave. Mezclar las dos cosas lo hace mucho más resistente. Aun así, el francés Georges Painvin lo rompió en junio de 1918, a mano.

## ¿Se rompen todos rápido?
Con ordenador, sí, **si hay texto suficiente**. Con pocas letras, un mensaje admite muchas soluciones y no se puede saber cuál es la buena. Es la **distancia de unicidad**: para una sustitución simple hacen falta unas 28 letras como mínimo. Por eso el Z13, con 13 símbolos, sigue sin resolver aunque usara uno de los cifrados de esta lista.
