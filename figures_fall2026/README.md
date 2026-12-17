# Fall 2026 semester report figures (editable sources)

| Figure | Editable source | Image used in the report |
|---|---|---|
| Shap AAA flow diagram | `figs.py` (regenerate) or `fig_shapaaa.svg` (edit directly) | `fig_shapaaa.png` |
| SSL-HAN flow diagram | `figs.py` (regenerate) or `fig_sslhan.svg` (edit directly) | `fig_sslhan.png` |
| Fall 2026 Gantt timeline | `gantt_timeline_fall2026.xlsx` | Word table in the report |

## Editing
- **Script:** change the step text in the two `flow(...)` calls at the bottom of `figs.py`, then run `python figs.py` (needs matplotlib). It rewrites the PNG and SVG files.
- **SVG:** opens in Inkscape, draw.io or PowerPoint (Insert > Pictures, then Convert to Shape). The text stays editable.
- **Gantt:** edit the cells in Excel. Each mark has a letter (x, o) as well as a color, so it still reads in black and white.
