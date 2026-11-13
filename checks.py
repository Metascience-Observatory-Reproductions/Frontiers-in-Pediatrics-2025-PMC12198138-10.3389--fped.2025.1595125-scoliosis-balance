"""Consistency checks on the supplementary Table1.xlsx values; no random-number generator needed.

Printed figures are copied from the article (Tables 1 to 5 and the Methods and Results text).
Run replay.py first if compare.csv is needed (observation 1 reads it).
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
with open(HERE / "PMC12198138-scoliosis-balance.csv", newline="") as f:
    rows = list(csv.DictReader(f))
cols = [c for c in rows[0] if c != "Group"]
X = {c: np.array([float(r[c]) for r in rows]) for c in cols}
C = {c: X[c][:30] for c in cols}    # Control rows 2-31
S = {c: X[c][30:] for c in cols}    # Scoliosis rows 32-61
assert all(r["Group"] == "Control" for r in rows[:30]) and all(r["Group"] == "Scoliosis" for r in rows[30:])

# Printed (mean, SD) per group: Table 2 (first five and clinical columns) and Table 3
T = {
    "Age": ((19.5, 2.3), (19.4, 2.5)), "Height_cm": ((162.6, 5.4), (161.8, 5.6)),
    "Weight_kg": ((60.5, 8.8), (58.7, 9.1)), "BMI": ((22.0, 2.1), (21.8, 2.2)),
    "Cobb_Angle": (None, (28.5, 5.8)), "Leg_Length_Discrepancy_cm": (None, (1.2, 0.5)),
    "Pelvic_Tilt_deg": (None, (5.6, 1.2)), "Spinal_Rotation_deg": (None, (7.8, 1.5)),
    "Duration_AIS_years": (None, (4.2, 1.1)), "Physical_Activity_METs": ((8.5, 1.2), (7.8, 1.5)),
    "Overall_Stability_Index": ((5.89, 1.36), (6.39, 2.32)), "A_P_Stability_Index": ((4.59, 1.13), (5.1, 1.75)),
    "M_L_Stability_Index": ((3.65, 1.32), (4.26, 1.69)), "Total_Time_sec": ((197.2, 75.22), (176.1, 73.82)),
    "Reaction_Time_ms": ((300.4, 45.3), (320.2, 50.6)), "Overall_Directional_Control_%": ((8.7, 4.82), (9.43, 5.82)),
    "Center_of_Pressure_Displacement_mm": ((5.4, 1.1), (6.2, 1.3)),
    "Lumbar_Proprioception_Error_Flexion_deg": ((2.5, 0.85), (3.1, 1.1)),
    "Lumbar_Proprioception_Error_Extension_deg": ((3.2, 0.9), (4.0, 1.15)),
}
# Printed test results: column -> (t or None, p, CI lower, CI upper); Table 2 prints no t
TT = {
    "Age": (None, 0.872, -1.12, 1.32), "Height_cm": (None, 0.575, -1.98, 3.58),
    "Weight_kg": (None, 0.439, -2.73, 6.33), "BMI": (None, 0.720, -0.89, 1.29),
    "Physical_Activity_METs": (None, 0.051, 0.01, 1.39),
    "Overall_Stability_Index": (-1.02, 0.313, -1.46, 0.46), "A_P_Stability_Index": (-1.34, 0.185, -1.26, 0.24),
    "M_L_Stability_Index": (-1.56, 0.125, -1.38, 0.16), "Total_Time_sec": (1.10, 0.277, -16.61, 58.81),
    "Reaction_Time_ms": (-1.60, 0.116, -44.10, 4.50), "Overall_Directional_Control_%": (-0.53, 0.599, -3.43, 1.97),
    "Center_of_Pressure_Displacement_mm": (-2.57, 0.013, -1.41, -0.19),
    "Lumbar_Proprioception_Error_Flexion_deg": (-2.36, 0.021, -1.10, -0.10),
    "Lumbar_Proprioception_Error_Extension_deg": (-3.00, 0.004, -1.32, -0.28),
}

print("rows: 60 (30 Control, 30 Scoliosis); numeric columns:", len(cols))

print("\n1. Printed means and SDs against the generator's parameters and the workbook's own statistics")
rel = []
with open(HERE / "compare.csv", newline="") as f:
    for r in csv.DictReader(f):
        for c in cols:
            if r[f"{c}_generated"]:
                rel.append(abs(float(r[f"{c}_published"]) - float(r[f"{c}_generated"])) / max(abs(float(r[f"{c}_generated"])), 1.0))
print(f"   compare.csv: {len(rel)} drawn cells; largest relative difference {max(rel):.1e}; exactly equal in {sum(v == 0 for v in rel)}")
ng = nm = ns = 0
ex = []
for c in cols:
    for grp, arr, pr in (("Control", C[c], T[c][0]), ("Scoliosis", S[c], T[c][1])):
        if pr is None:
            continue
        ng += 1
        m, s = round(float(arr.mean()), 2), round(float(arr.std(ddof=1)), 2)
        nm += m == pr[0]
        ns += s == pr[1]
        if len(ex) < 3:
            ex.append(f"{c} {grp}: printed {pr[0]:.2f} +/- {pr[1]:.2f}, workbook {m:.2f} +/- {s:.2f}")
print(f"   {ng} group-by-column cells: workbook mean equals the printed mean in {nm}, workbook SD equals the printed SD in {ns}")
for e in ex:
    print("   e.g.", e)

print("\n2. Tables 2 and 3: t, p and 95% CI recomputed from the printed means and SDs (n = 30 per group)")
nt = npv = nci = nci_t = 0
nt_tot = 0
tcrit = stats.t.ppf(0.975, 58)
for c, (tp, pp, lo, hi) in TT.items():
    (m1, s1), (m2, s2) = T[c]
    res = stats.ttest_ind_from_stats(m1, s1, 30, m2, s2, 30)
    se = np.sqrt((s1 ** 2 + s2 ** 2) / 2) * np.sqrt(2 / 30)
    d = m1 - m2
    z_ci = (round(d - 1.96 * se, 2), round(d + 1.96 * se, 2))
    t_ci = (round(d - tcrit * se, 2), round(d + tcrit * se, 2))
    if tp is not None:
        nt_tot += 1
        nt += round(float(res.statistic), 2) == tp
    npv += round(float(res.pvalue), 3) == pp
    nci += z_ci == (lo, hi)
    nci_t += t_ci == (lo, hi)
print(f"   t equal to the printed t: {nt} of {nt_tot} (Table 3); p equal to the printed p (pooled t-test, 58 df): {npv} of {len(TT)}")
print(f"   CI equal to difference +/- 1.96 * SE: {nci} of {len(TT)}; to difference +/- t(58 df, 0.975) = {tcrit:.3f} * SE: {nci_t} of {len(TT)}")
sig_p = sum(1 for v in TT.values() if v[1] < 0.05)
nsh = 0
shp = {}
for c in TT:
    p = stats.ttest_ind(C[c], S[c]).pvalue
    shp[c] = p
    nsh += p < 0.05
print(f"   p < 0.05 in the printed tables: {sig_p} of {len(TT)}; in t-tests on the workbook's own values: {nsh} of {len(TT)}")
print("   workbook p-values: " + ", ".join(f"{c.split('_')[0]} {p:.3f}" for c, p in shp.items()))

print("\n3. Cells the paper calls 'N/A' (control group, five clinical columns)")
zc = ["Cobb_Angle", "Leg_Length_Discrepancy_cm", "Pelvic_Tilt_deg", "Spinal_Rotation_deg", "Duration_AIS_years"]
nz = sum(int((C[c] == 0).sum()) for c in zc)
print(f"   control cells equal to 0 in these columns: {nz} of 150; scoliosis cells equal to 0: {sum(int((S[c] == 0).sum()) for c in zc)} of 150")

print("\n4. Values against the paper's inclusion and exclusion criteria (Table 1 of the paper)")
for grp, D in (("Control", C), ("Scoliosis", S)):
    a = D["Age"]
    print(f"   {grp} age: criterion 14-21 years; range {a.min():.2f}-{a.max():.2f}; outside: {int(((a < 14) | (a > 21)).sum())} of 30")
cb, ll = S["Cobb_Angle"], S["Leg_Length_Discrepancy_cm"]
print(f"   Scoliosis Cobb angle: criterion 10-40 degrees; range {cb.min():.2f}-{cb.max():.2f}; outside: {int(((cb < 10) | (cb > 40)).sum())} of 30")
print(f"   Scoliosis leg length discrepancy: exclusion above 2 cm; range {ll.min():.2f}-{ll.max():.2f}; above 2 cm: {int((ll > 2).sum())} of 30")

print("\n5. Values against the variables' definitions")
for c, lab in (("Total_Time_sec", "total time (s)"), ("Overall_Directional_Control_%", "directional control (%)")):
    neg = int((X[c] < 0).sum())
    print(f"   {lab}: negative values {neg} of 60 (minimum {X[c].min():.2f})")
bmi_calc = X["Weight_kg"] / (X["Height_cm"] / 100) ** 2
dif = np.abs(bmi_calc - X["BMI"])
print(f"   BMI column against weight / height^2 from the same row: largest difference {dif.max():.2f}; rows within 0.1: {int((dif <= 0.1).sum())} of 60")
print(f"   BMI column range {X['BMI'].min():.2f}-{X['BMI'].max():.2f}; weight / height^2 range {bmi_calc.min():.2f}-{bmi_calc.max():.2f}")

print("\n6. Correlations among the nine Table 3 variables in the scoliosis group (Table 4, Figure 3)")
v9 = ["Overall_Stability_Index", "A_P_Stability_Index", "M_L_Stability_Index", "Total_Time_sec", "Reaction_Time_ms",
      "Overall_Directional_Control_%", "Center_of_Pressure_Displacement_mm", "Lumbar_Proprioception_Error_Flexion_deg",
      "Lumbar_Proprioception_Error_Extension_deg"]
M = np.corrcoef(np.array([S[c] for c in v9]))
iu = np.triu_indices(9, 1)
rc = float(np.sqrt(stats.t.ppf(0.975, 28) ** 2 / (stats.t.ppf(0.975, 28) ** 2 + 28)))
print(f"   36 pairs: largest |r| {np.abs(M[iu]).max():.3f}; pairs with |r| >= {rc:.3f} (p < 0.05 at n = 30): {int((np.abs(M[iu]) >= rc).sum())}; median |r| {np.median(np.abs(M[iu])):.3f}")
print("   lumbar flexion error vs overall / A-P / M-L stability index: " + ", ".join(f"{M[7, k]:.2f}" for k in range(3))
      + "; extension error: " + ", ".join(f"{M[8, k]:.2f}" for k in range(3)))
print("   Table 4 prints r = 0.38 to 0.63 in absolute value for nine variables, all with p < 0.05; "
      "the Results text calls the flexion and extension errors positively correlated with the three stability indices")
T4 = [(.52, .002), (.47, .007), (.55, .001), (-.48, .005), (-.38, .028), (.41, .015), (.46, .009), (.63, 0.0), (.59, 0.0)]
eq = sum(round(float(2 * stats.t.sf(abs(r * np.sqrt(28) / np.sqrt(1 - r * r)), 28)), 3) == p for r, p in T4)
print(f"   Table 4 p-values against the p implied by r at n = 30 (3 decimals): equal in {eq} of 9; printed p smaller in "
      f"{sum(p < round(float(2 * stats.t.sf(abs(r * np.sqrt(28) / np.sqrt(1 - r * r)), 28)), 3) for r, p in T4)}")

print("\n7. Table 5 regression refitted on the workbook (scoliosis group, n = 30, OLS)")
print("   Table 5 reports R-squared 0.65; the outcome is 'postural stability' and one predictor, 'Postural Sway (mm)', is not a workbook column")
pred = ["Lumbar_Proprioception_Error_Flexion_deg", "Lumbar_Proprioception_Error_Extension_deg", "Reaction_Time_ms",
        "Total_Time_sec", "Center_of_Pressure_Displacement_mm"]
Z = np.column_stack([np.ones(30)] + [S[p] for p in pred])
for y_name in v9[:3]:
    y = S[y_name]
    b, *_ = np.linalg.lstsq(Z, y, rcond=None)
    r2 = 1 - ((y - Z @ b) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    F = (r2 / 5) / ((1 - r2) / 24)
    print(f"   {y_name} on the five available predictors: R2 {r2:.3f}, F(5, 24) {F:.2f}, p {stats.f.sf(F, 5, 24):.3f}; "
          f"flexion coefficient {b[1]:.2f}, extension {b[2]:.2f} (Table 5: 0.37, 0.36)")
