"""Regenerate the supplementary Table1.xlsx values of Koura et al. (Front. Pediatr. 2025) with NumPy.

One legacy NumPy generator, np.random.seed(42), is drawn from once per group and column, in the
order of the paper's Tables 2 and 3: for each variable the control group first (30 values), then
the scoliosis group (30 values); the five clinical variables (Cobb angle to duration of AIS) have
a scoliosis group only. The (mean, SD) pairs are the figures printed in Tables 2 and 3.

Every drawn cell is compared with the transcription in PMC12198138-scoliosis-balance.csv and
compare.csv (published, generated, diff) is written. The workbook stores values to 16 significant
digits, so a cell counts as reproduced when it equals the draw to within a relative 1e-14.
The 150 control cells of the five clinical columns are the constant 0 in the workbook (Table 2
prints N/A); they take no draw and are only checked to be 0. Exit status is non-zero unless
every drawn cell is reproduced and every constant cell is 0.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 30
REL_TOL = 1e-14

# (column, control (mean, SD) or None, scoliosis (mean, SD)): Table 2 and Table 3, in table order
SPEC = [
    ("Age", (19.5, 2.3), (19.4, 2.5)),
    ("Height_cm", (162.6, 5.4), (161.8, 5.6)),
    ("Weight_kg", (60.5, 8.8), (58.7, 9.1)),
    ("BMI", (22.0, 2.1), (21.8, 2.2)),
    ("Cobb_Angle", None, (28.5, 5.8)),
    ("Leg_Length_Discrepancy_cm", None, (1.2, 0.5)),
    ("Pelvic_Tilt_deg", None, (5.6, 1.2)),
    ("Spinal_Rotation_deg", None, (7.8, 1.5)),
    ("Duration_AIS_years", None, (4.2, 1.1)),
    ("Physical_Activity_METs", (8.5, 1.2), (7.8, 1.5)),
    ("Overall_Stability_Index", (5.89, 1.36), (6.39, 2.32)),
    ("A_P_Stability_Index", (4.59, 1.13), (5.1, 1.75)),
    ("M_L_Stability_Index", (3.65, 1.32), (4.26, 1.69)),
    ("Total_Time_sec", (197.2, 75.22), (176.1, 73.82)),
    ("Reaction_Time_ms", (300.4, 45.3), (320.2, 50.6)),
    ("Overall_Directional_Control_%", (8.7, 4.82), (9.43, 5.82)),
    ("Center_of_Pressure_Displacement_mm", (5.4, 1.1), (6.2, 1.3)),
    ("Lumbar_Proprioception_Error_Flexion_deg", (2.5, 0.85), (3.1, 1.1)),
    ("Lumbar_Proprioception_Error_Extension_deg", (3.2, 0.9), (4.0, 1.15)),
]

np.random.seed(42)
GEN = {}   # column -> (control draws or None, scoliosis draws)
for col, ctrl, scol in SPEC:
    c = np.random.normal(ctrl[0], ctrl[1], N) if ctrl else None
    s = np.random.normal(scol[0], scol[1], N)
    GEN[col] = (c, s)

with open(HERE / "PMC12198138-scoliosis-balance.csv", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 2 * N
cols = [c for c in rows[0] if c != "Group"]
assert cols == [c for c, _, _ in SPEC], cols
assert [r["Group"] for r in rows] == ["Control"] * N + ["Scoliosis"] * N

out_cols = ["sheet_row", "Group"]
for c in cols:
    out_cols += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
out = []
ok = {c: 0 for c in cols}
drawn = {c: 0 for c in cols}
zero_ok = zero_n = 0
for i, row in enumerate(rows):
    rec = {"sheet_row": i + 2, "Group": row["Group"]}
    for c in cols:
        p = float(row[c])
        g = (None if GEN[c][0] is None else GEN[c][0][i]) if i < N else GEN[c][1][i - N]
        if g is None:                      # control cell of a clinical column: no draw
            rec[f"{c}_published"] = repr(p)
            rec[f"{c}_generated"] = ""
            rec[f"{c}_diff"] = ""
            zero_n += 1
            zero_ok += p == 0.0
            continue
        g = float(g)
        d = p - g
        drawn[c] += 1
        ok[c] += abs(d) <= REL_TOL * max(abs(g), 1.0)
        rec[f"{c}_published"] = repr(p)
        rec[f"{c}_generated"] = repr(g)
        rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=out_cols)
    w.writeheader()
    w.writerows(out)

for c in cols:
    print(f"{c}: {ok[c]} of {drawn[c]} reproduced")
print(f"control cells of the clinical columns that are 0 (no draw): {zero_ok} of {zero_n}")
tot, n = sum(ok.values()), sum(drawn.values())
print(f"{tot} of {n} drawn cells reproduced.")
sys.exit(0 if (tot == n and zero_ok == zero_n) else 1)
