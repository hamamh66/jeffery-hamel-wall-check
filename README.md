# Jeffery–Hamel wall traction calculator

H. Hamam · v1.0.0 · [Zenodo](https://doi.org/10.5281/zenodo.25667271)

[Download the calculator](https://github.com/hamamh66/jeffery-hamel-wall-check/raw/refs/heads/main/index.html) and open index.html in a browser. No installation, external scripts or network access is needed. If your browser shows source text, save the file first. The archived ZIP includes the same file.

## One-minute check

1. Leave the Table 2 RK4 preset unchanged. The interval is approximately [0.380920, 0.407041]. The specified 0.5 is outside.
2. Change the target to 0.39433. The necessary test now allows this value. An interval cannot prove existence.
3. Switch to AG-QPSO and then to the exact constant profile. The constant profile is an analytic control for the momentum and traction equations.
4. Expand the symmetric replay and run both angles. This independent check holds out nine interior points, using the center and right endpoint as inputs. Its data are fixed even when the main form is edited.

## Reproduction

Run `python3 check.py` with Python 3.9+ from this folder. No packages required. Compare with results.txt allowing floating-point variation. The first list gives slope limits, the second traction limits, followed by required mean slope and the lower bound on the continuous maximum absolute residual. The script also integrates the first integral on 100, 400 and 1600 steps by classical RK4. It tests a matched and a perturbed constant control.

The interval assumes a C³ profile bounded by B over the entire domain, equal radial traction on both walls and the normalized derivative in Eq. (18). No assumption of symmetry is needed for that bound. The separate numerical reconstruction assumes symmetry. The default of −2 degrees is motivated by the grid replay. The −2 radian preset is a sensitivity check. See the calculator for the integration-by-parts proof. Calculations use ordinary double precision, not certified interval arithmetic.

## Attribution

The numerical observations in profile.csv and the presets are transcribed and reformatted from Table 2 of A. Jamal et al., Scientific African 35, e03849, [article](https://doi.org/10.1016/j.sciaf.2026.e03849), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Equations (10), (18), (27) and (29) identify the model and penalty. MIT covers the original software. This is an independent calculation of published relations. It does not reproduce training or establish which conventions were used in the source implementation.
