# Fase 18: el precio de una errata en el Z13

↑ [Informe](INFORME.md) · Generado por `src/fase18_errata.py`

104 lecturas con un símbolo cambiado (13 posiciones × otro símbolo del Z13 o uno nuevo «#»).

- Suma de personas compatibles (cota superior): **5.0** en nombre + apellido y **28.5** en nombre + inicial + apellido (sin errata: 0,0003 y 0,014).

| Errata | lectura | nombre + apellido | nombre + inicial + apellido |
|---|---|---|---|
| posición 7: 0 → # | `AENz0K#M0[NAM` | 3.61 | 1.07 |
| posición 3: N → # | `AE#z0K0M0[NAM` | 0.06 | 3.78 |
| posición 11: N → # | `AENz0K0M0[#AM` | 0.06 | 3.78 |
| posición 12: A → E | `AENz0K0M0[NEM` | 0.01 | 2.85 |
| posición 1: A → # | `#ENz0K0M0[NAM` | 0.08 | 2.63 |
| posición 12: A → # | `AENz0K0M0[N#M` | 0.08 | 2.63 |
| posición 11: N → E | `AENz0K0M0[EAM` | 0.00 | 2.52 |
| posición 5: 0 → # | `AENz#K0M0[NAM` | 0.22 | 1.21 |
| posición 8: M → # | `AENz0K0#0[NAM` | 0.14 | 1.15 |
| posición 13: M → # | `AENz0K0M0[NA#` | 0.14 | 1.15 |