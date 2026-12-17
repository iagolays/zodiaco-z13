# Fuentes y verificación de los datos

↑ [Prompt del ataque al Z13](../00%20Prompt%20-%20Ataque%20al%20Z13.md) · [Dosier](../../README.md)

Fecha de descarga de todo: **17/12/2026**. Todos los ficheros usan la **codificación ASCII de David Oranchak / AZdecrypt** (la misma en los cuatro cifrados: un carácter = un glifo). Texto en ASCII puro, saltos de línea LF, una fila del original por línea.

## Ficheros

| Fichero | Contenido | Fuente principal |
|---|---|---|
| `z408.txt` | Z408 completo (3 partes unidas), 24 filas × 17 = 408 símbolos | AZdecrypt, `Ciphers/Zodiac ciphers/Zodiac 408.txt` |
| `z408_plain.txt` | Texto descifrado alineado 1:1 (con erratas y las 18 letras finales) | AZdecrypt, `Zodiac 408 solved.txt` |
| `z340.txt` | Z340, 20 × 17 = 340 símbolos | AZdecrypt, `Zodiac 340.txt` |
| `z340_plain.txt` | Solución de 2020 alineada **en las posiciones originales del cifrado** (sin deshacer la transposición) | AZdecrypt, `Zodiac 340 solved transposed.txt` |
| `z13.txt` | Z13, 13 símbolos | AZdecrypt, `Zodiac 13.txt`; también `combined-fonts/ciphers.html` de Oranchak |
| `z32.txt` | Z32, 17 + 15 = 32 símbolos | AZdecrypt, `Zodiac 32.txt` |

URLs:
- AZdecrypt (repositorio de Oranchak, commit `3f3e1f1819`): https://github.com/doranchak/azdecrypt/tree/master/AZdecrypt/Ciphers/Zodiac%20ciphers
- Herramientas de Oranchak (commit `64e8da01de`): https://github.com/doranchak/zodiac-killer-ciphers. Ficheros usados: `src/main/webapp/combined-fonts/ciphers.html` (Z13 y Z32), `z340-z408-keys.html` (claves), `z340-z408-combined-font-monospaced-webfont.ttf` (fuente que dibuja cada carácter ASCII como su glifo) y `webtoy/zodiac.js` (nombres de los glifos: `z`=«zodiac», `t`=«perp», `(`=«theta», `)`=«phi»…).
- Transposición del Z340: Nils Kopal, https://github.com/n1k0m0/Zodiac-340-Transposition-Reverser (commit `c06c5a3715`, `ZodiacTranspositionReverser.cs`).
- Contraste independiente: Sam Blake (coautor de la solución del Z340), https://github.com/stblake/colossus, `ciphers/zodiac/z408.txt` y `z340untransposed.txt`. También `umanovskis/lgp-decrypto`, `scottypate/equatorial` y `azdecrypt-lite`.

## Cómo se verificó

Scripts en `/tmp/claude-1000/s/191474601125/scratchpad/agent_data/` (`verify.py`, `z13table.py`, `render.py`). Están en el scratchpad, así que pueden borrarse.

1. **Recuentos.** Z408: 408 símbolos y **54 distintos**. Z340: 340 símbolos y **63 distintos**. Coinciden con las cifras habituales. Z13: 13 símbolos y 8 distintos. Z32: 32 símbolos y 29 distintos.
2. **Mismas transcripciones en todas partes.** El Z408 y el Z340 son idénticos carácter a carácter en AZdecrypt, azdecrypt-lite, Blake (colossus, solo Z408), umanovskis y scottypate. Solo hay una variante conocida: en una copia antigua de `webtoy/zodiac.js`, la fila 7 del Z408 trae `RNt!YElO…` en vez de `RNtIYElO…`. La estándar es `I` (= T, «DANGERTUE»).
3. **Coherencia de las claves** (clave homofónica construida a partir del par cifrado/texto alineado). **No sale ningún símbolo con más de una letra**, ni en el Z408 ni en el Z340. Las erratas del Zodiaco ya van «absorbidas» en el texto alineado (por ejemplo, el símbolo `8`, que es una A, aparece donde el autor quería una S, en «MOAT»).
4. **Contraste con una clave independiente** (la tabla de Oranchak `z340-z408-keys.html`):
   - Z340: 0 discrepancias.
   - Z408: 3 discrepancias, todas del **símbolo `7`** (filas 3, 16 y 21, col. 8, 10 y 13). AZdecrypt lo lee como **A** («IT IA MORE FUN», «IT IA THAE», «OR ATOP»). La tabla de Oranchak lo lee como **S**. El `7` solo aparece esas 3 veces y las tres veces el autor quería una S, así que el cifrado por sí solo no decide entre las dos lecturas. Hemos dejado la de AZdecrypt (A), que reproduce «ATOP». Para estadística, conviene tratar `7` como «A o S».
5. **Transposición del Z340.** Desciframos el cifrado con la clave independiente de Oranchak y le aplicamos la transposición publicada. La transposición es esta:
   - Bloque 1 (filas 1-9): se lee desde la esquina superior izquierda, bajando 1 fila y avanzando 2 columnas en cada paso (con vuelta al principio).
   - Bloque 2 (filas 10-18): igual, pero corrigiendo el error de desplazamiento del Zodiaco (el último símbolo de la 6.ª fila del bloque se mueve a la 3.ª posición de esa fila) y dejando sin transponer «LIFEIS» (fila 10, columnas 12-17), que se lee al final.
   - Bloque 3 (filas 19-20): se lee recto. El texto contiene palabras escritas al revés («EFIL WILL EB NA EASY ENO NI ECIDARAP DEATH»).

   Resultado (idéntico a `Zodiac 340 solved.txt` de AZdecrypt): `IHOPEYOUAREHAVINGLOTSOFFANINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOWWHICHBRINGOUPAPOINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAASEITWILLSENDMETOPARADLCEALLTHESOOHERBECAUSEENOWHAVEENOUGHSLAVESTOWORVFORMEWHEREEVERYONEELSEHASNOTHINGWHENTHEYREACHPARADICESOTHEYAREAFRAIDOFDEATHIAMNOTAFRAIDBECAUSEIVNOWTHATMYNEWLIFEISLIFEWILLBEANEASYONEINPARADICEDEATH`. Aplicar la misma transposición a `z340_plain.txt` también da ese texto. La reordenación de los bloques 1 y 2 coincide además símbolo a símbolo (306/306) con `z340untransposed.txt` de Blake. En el bloque 3, Blake ya invierte las palabras a nivel de símbolo.
6. **Mismo glifo para el mismo carácter.** Dibujamos con la fuente combinada de Oranchak las primeras filas del Z340 y el Z13 entero, y las comparamos a ojo con las imágenes originales (`../../imagenes/1969-11-08_z340.jpg` y `../../imagenes/1970-04-20_z13.jpg`). Coinciden: por ejemplo, la mira `z` del Z340 (fila 3, col. 15 y fila 5, col. 5) es el mismo glifo que la 4.ª posición del Z13. Las fuentes consultadas usan todas la misma codificación, así que no hizo falta ningún mapeo.

## El Z13

```
A E N z 0 K 0 M 0 [ N A M
```

| Pos. | ASCII | Glifo | Dudas |
|---|---|---|---|
| 1 | `A` | A | — |
| 2 | `E` | E | — |
| 3 | `N` | N | — |
| 4 | `z` | mira (círculo con cruz cuyos brazos sobresalen), el símbolo del Zodiaco | Sin dudas. Es el mismo glifo que la `z` del Z408 y del Z340 |
| 5, 7, 9 | `0` | círculo con una X (o un «8») dentro | En la imagen, de poca resolución, los tres círculos no son idénticos: el interior parece un «8» o una X irregular. Todas las transcripciones los toman como **un mismo símbolo**, que **no existe en el Z408 ni en el Z340**. **Ojo:** la notación «8» que usan Wikipedia y nuestro propio prompt (`AEN⊕8K8M8⊥NAM`) **no** es el `8` de Oranchak, que es el triángulo relleno (A en el Z408, P en el Z340) |
| 6 | `K` | K | — |
| 8 | `M` | M | — |
| 10 | `[` | «⊥» con la base curvada (como una J tumbada con pies) | Oranchak lo codifica como `[`, el mismo glifo que aparece en el Z32, y **no** como `t` (el ⊥ recto del Z408/Z340). Si alguien lo identificara con `t`, valdría R (Z408) o L (Z340). Es una identificación dudosa |
| 11 | `N` | N | — |
| 12 | `A` | A | — |
| 13 | `M` | M | — |

Patrón de repeticiones: `0` ×3 (pos. 5, 7, 9), `A` (1, 12), `N` (3, 11), `M` (8, 13).

### Símbolo del Z13 → ¿aparece en el Z408 y en el Z340? ¿qué letra era?

Datos sacados de los textos alineados de esta carpeta. Las cifras indican cuántas veces aparece el símbolo con esa letra.

| Símbolo Z13 | ¿En el Z408? | Letra en el Z408 | ¿En el Z340? | Letra en el Z340 |
|---|---|---|---|---|
| `A` | sí | W ×8 | sí | D ×2 |
| `E` | sí | E ×9 | sí | R ×3 |
| `N` | sí | E ×6 | sí | E ×5 |
| `z` (mira) | sí | D ×4 | sí | A ×9 |
| `0` (círculo con X) | **no** | — | **no** | — |
| `K` | sí | S ×5 | sí | A ×7 |
| `M` | sí | H ×8 | sí | O ×7 |
| `[` (⊥ curvado) | **no** | — | **no** | — (solo está en el Z32) |

Como referencia, los glifos con los que podrían confundirse los símbolos dudosos: `t` (⊥ recto) = R (Z408) / L (Z340); `(` (círculo con raya vertical) = N / T; `)` (círculo con raya horizontal) = H / W; `6` (círculo con punto) = E / D; `8` (triángulo relleno) = A / P.

Con la clave del Z408, el Z13 queda `W E E D ? S ? H ? ? E W H`. Con la del Z340, `D R E A ? A ? O ? ? E D O`. Las dos claves **solo coinciden en `N` = E**.

## El Z32

```
C9J|#Ok[AMf8?ORTG
X6FDVj%HCELzPW9
```

Lo transcribimos igual que AZdecrypt y Oranchak, sin comprobarlo nosotros contra la imagen. De sus 29 símbolos distintos, `C` y `|` solo están en el Z340, y `[` y `?` (Ω) no están en ninguno de los dos cifrados resueltos.

## Dudas conocidas (resumen)
- Z408, símbolo `7`: puede leerse A o S (ver punto 4).
- Z13: no está claro que los tres `0` sean exactamente el mismo símbolo, ni que el `[` sea distinto del `t`. La imagen que tenemos es una copia redibujada y de poca resolución, no un escaneo del original.
- Z340: la solución depende de la corrección del desplazamiento en el bloque 2 y de leer las palabras invertidas del bloque 3. Las dos cosas están publicadas por sus autores y reproducidas aquí, no son decisiones nuestras.

## Datos de origen étnico de nombres y apellidos (fase 16)

Descargados el 17/12/2026 para `src/fase16_independencia.py`.

| Fichero | Contenido | Fuente |
|---|---|---|
| `censo2010_etnia/Names_2010Census.csv` (y `.xlsx`; **no está en el repositorio** por tamaño, 20 MB: descárgalo de la URL de la derecha) | Apellidos del censo de EE. UU. de 2010 con `count` y el porcentaje por raza/etnia (`pctwhite`, `pctblack`, `pctapi`, `pctaian`, `pct2prace`, `pcthispanic`); los valores pequeños vienen suprimidos como `(S)` | U.S. Census Bureau, https://www2.census.gov/topics/genealogy/2010surnames/names.zip (es el mismo origen que `nombres/apellidos_censo_2010.csv`) |
| `tzioumis_nombres/first_names_race_predictrace.csv` | 4 250 nombres de pila con la probabilidad de cada raza/etnia (`probability_hispanic`…) más la fila «all other first names» | Tzioumis, K. (2018), *Demographic aspects of first names*, Scientific Data 5:180025 (datos de solicitudes de hipoteca 2007-10). En Harvard Dataverse (doi:10.7910/DVN/TYJKEZ) solo se pudo descargar el libro de códigos; los datos salen de la copia del paquete de R `predictrace` 2.0.1 (CRAN, `data/first_names_race.rda`), convertida a CSV con el paquete de Python `rdata` |

Limitaciones: las probabilidades de los nombres son de adultos de 2007-10 (incluye inmigrantes), no de varones nacidos en EE. UU. en 1920-50.
