# Metal Weight Calculator — SteelCal

Free theoretical weight calculator for steel and aluminium products, by
[SteelCal](https://steelcal.com/) (Ibnee Younus Building & Construction Materials Trading Co. LLC, Dubai, UAE).

## Products
Round pipe (MS/GI), square tube, rectangular tube, plate/sheet, flat bar, round bar,
square bar, hex bar, angle (equal and unequal).

## Materials
| Material | Density (kg/m³) |
|---|---|
| Carbon / mild steel | 7850 |
| GI steel (zinc not included) | 7850 |
| Stainless 304 | 7930 |
| Stainless 316 | 7980 |
| Aluminium | 2700 |

## Formulas (mm in, kg/m out)
| Shape | Cross-section area (mm²) |
|---|---|
| Round pipe | π × (OD − t) × t |
| Square / rectangular tube | H × W − (H − 2t)(W − 2t) |
| Plate / flat bar | W × t |
| Round bar | π/4 × d² |
| Square bar | a² |
| Hex bar | √3/2 × s² (s = across flats) |
| Angle | t × (A + B − t) |

Weight per metre = area × 10⁻⁶ × density. Tubes and angles use sharp corners, so actual
mill weights can differ by a few percent because of corner radius and rolling tolerance.

## Use
- **Web:** open `index.html` in any browser (no install needed).
- **Python:** `cd python && pytest -q` runs the 19 tests.

## Rule
Formulas are fixed, tested code. Any change needs a pull request, passing tests, and owner approval.
