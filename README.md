# Reproducing data in "Proprioceptive deficits and postural instability in adolescent idiopathic scoliosis: a comparative study of balance control and key predictors" with a random number generator

**Summary**

- **All 990 non-constant values** of the supplementary workbook `Table1.xlsx` (60 rows, 19 numeric columns) are reproduced by one stream of NumPy's legacy generator, `np.random.seed(42)`. The other 150 numeric cells (control rows of five clinical columns) are the constant 0.
- The recipe is 33 consecutive `np.random.normal(mean, sd, 30)` calls, one per group and variable in the order of the paper's Tables 2 and 3. Each (mean, SD) is the "Mean ± SD" the paper prints for that group.
- The paper presents the study as measurements on "60 participants (30 with AIS, 30 controls)" and does not say any values were simulated.
- The printed means and SDs are the generator's parameters, not the workbook's own statistics: the workbook's mean equals the printed mean in 0 of 33 groups. Printed t, p and CI recompute from the printed summaries; the Table 4 correlations and Table 5 regression do not appear in the workbook.

## Paper

Koura G, Elshiwi AMF, Reddy RS, Alrawaili SM, Ali ZA, Alshahrani MAN, Alshahri AAM, Al-Ammari SSZ. "Proprioceptive deficits and postural instability in adolescent idiopathic scoliosis: a comparative study of balance control and key predictors." *Frontiers in Pediatrics* 2025; 13: 1595125.
[doi:10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12198138).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Table1.xlsx` (sheet "Sheet1", 60 rows) is the paper's supplementary file, transcribed in `PMC12198138-scoliosis-balance.csv` with its own column names: `Group` ("Control" in rows 2-31, "Scoliosis" in rows 32-61) and 19 numeric columns. What the paper says about the data:

- Abstract (Methods): "This cross-sectional study included 60 participants (30 with AIS, 30 controls)."
- Methods, Sample size calculation: "the final sample size was increased to 30 participants per group, resulting in a total of 60 participants."
- Methods, Statistical analyses: "As the data followed a normal distribution, parametric tests were applied."
- Table 2 caption: "Demographic and clinical characteristics." Cobb angle to duration of AIS are "N/A" for controls.
- Data availability statement: "The datasets presented in this study can be found in online repositories." The supplementary file is the only data file the article lists.

The article does not use the words "simulated", "synthetic" or "seed".

## Finding

The workbook is reproduced by this program (shown in Python; the paper names SPSS version 24 for its statistics and no generator):

```python
import numpy as np

np.random.seed(42)
zeros = np.zeros(30)   # control rows of the five clinical columns (Table 2 prints N/A) are the number 0
# for each row of Table 2, then Table 3: control group first (where it has one), then scoliosis
age_c = np.random.normal(19.5, 2.3, 30);      age_s = np.random.normal(19.4, 2.5, 30)       # Age
ht_c  = np.random.normal(162.6, 5.4, 30);     ht_s  = np.random.normal(161.8, 5.6, 30)      # Height_cm
wt_c  = np.random.normal(60.5, 8.8, 30);      wt_s  = np.random.normal(58.7, 9.1, 30)       # Weight_kg
bmi_c = np.random.normal(22.0, 2.1, 30);      bmi_s = np.random.normal(21.8, 2.2, 30)       # BMI
cobb_s = np.random.normal(28.5, 5.8, 30)      # Cobb_Angle, scoliosis only
leg_s  = np.random.normal(1.2, 0.5, 30)       # Leg_Length_Discrepancy_cm, scoliosis only
tilt_s = np.random.normal(5.6, 1.2, 30)       # Pelvic_Tilt_deg, scoliosis only
rot_s  = np.random.normal(7.8, 1.5, 30)       # Spinal_Rotation_deg, scoliosis only
dur_s  = np.random.normal(4.2, 1.1, 30)       # Duration_AIS_years, scoliosis only
mets_c = np.random.normal(8.5, 1.2, 30);      mets_s = np.random.normal(7.8, 1.5, 30)       # Physical_Activity_METs
osi_c = np.random.normal(5.89, 1.36, 30);     osi_s = np.random.normal(6.39, 2.32, 30)      # Overall_Stability_Index
api_c = np.random.normal(4.59, 1.13, 30);     api_s = np.random.normal(5.1, 1.75, 30)       # A_P_Stability_Index
mli_c = np.random.normal(3.65, 1.32, 30);     mli_s = np.random.normal(4.26, 1.69, 30)      # M_L_Stability_Index
time_c = np.random.normal(197.2, 75.22, 30);  time_s = np.random.normal(176.1, 73.82, 30)   # Total_Time_sec
rt_c = np.random.normal(300.4, 45.3, 30);     rt_s = np.random.normal(320.2, 50.6, 30)      # Reaction_Time_ms
dc_c = np.random.normal(8.7, 4.82, 30);       dc_s = np.random.normal(9.43, 5.82, 30)       # Overall_Directional_Control_%
cop_c = np.random.normal(5.4, 1.1, 30);       cop_s = np.random.normal(6.2, 1.3, 30)        # Center_of_Pressure_Displacement_mm
flex_c = np.random.normal(2.5, 0.85, 30);     flex_s = np.random.normal(3.1, 1.1, 30)       # Lumbar_Proprioception_Error_Flexion_deg
ext_c = np.random.normal(3.2, 0.9, 30);       ext_s = np.random.normal(4.0, 1.15, 30)       # Lumbar_Proprioception_Error_Extension_deg

# the workbook's 19 numeric columns, 60 rows: 30 controls, then 30 scoliosis
table = {
    "Age": (age_c, age_s), "Height_cm": (ht_c, ht_s), "Weight_kg": (wt_c, wt_s), "BMI": (bmi_c, bmi_s),
    "Cobb_Angle": (zeros, cobb_s), "Leg_Length_Discrepancy_cm": (zeros, leg_s),
    "Pelvic_Tilt_deg": (zeros, tilt_s), "Spinal_Rotation_deg": (zeros, rot_s),
    "Duration_AIS_years": (zeros, dur_s), "Physical_Activity_METs": (mets_c, mets_s),
    "Overall_Stability_Index": (osi_c, osi_s), "A_P_Stability_Index": (api_c, api_s),
    "M_L_Stability_Index": (mli_c, mli_s), "Total_Time_sec": (time_c, time_s),
    "Reaction_Time_ms": (rt_c, rt_s), "Overall_Directional_Control_%": (dc_c, dc_s),
    "Center_of_Pressure_Displacement_mm": (cop_c, cop_s),
    "Lumbar_Proprioception_Error_Flexion_deg": (flex_c, flex_s),
    "Lumbar_Proprioception_Error_Extension_deg": (ext_c, ext_s),
}
for name, (control, scoliosis) in table.items():
    print(name, np.concatenate([control, scoliosis]))
```

- The 33 blocks of 30 follow each other with no gap: 990 consecutive draws, positions 0-989.
- Every column is a plain normal draw with the printed (mean, SD). The values are stored unrounded (16 digits), not at the 2 decimals of the tables; they equal the draws to within a relative 5.3e-16 (610 of 990 exactly). Nothing is clipped or derived; BMI is not weight / height² (observation 5).
- Control cells of Cobb angle, leg length discrepancy, pelvic tilt, spinal rotation and duration are the number 0 (Table 2 prints "N/A").
- The paper does not say the values were simulated.

Run `python replay.py`; it prints a line per column and ends with:

`990 of 990 drawn cells reproduced.`

## Published vs generated values

Both rounded to 4 decimals; "–" is a cell with no draw. All 19 columns, all rows, the exact draws and the differences are in `compare.csv`. Rows 2, 3 and 31 (control) and 32, 33 and 61 (scoliosis), ten of 19 columns:

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2"></th><th colspan="2">Leptin, ng/mL</th><th colspan="2">Adiponectin, µg/mL</th><th colspan="2">Ketone body, mmol/l</th><th colspan="2">Body mass, kg</th><th colspan="2">SBP, mm/Hg</th></tr>
<tr><th>Before</th><th>After</th><th>Before</th><th>After</th><th>Before</th><th>After</th><th>Before</th><th>After</th><th>Before</th><th>After</th></tr>
<tr><td>2</td><td>published</td><td>4.6</td><td>0.1</td><td>54.0</td><td>58.3</td><td>0.5</td><td>5.6</td><td>80.3</td><td>89.5</td><td>127.9</td><td>129.0</td></tr>
<tr><td></td><td>generated</td><td>4.6</td><td>0.1</td><td>54.0</td><td>58.3</td><td>0.5</td><td>5.6</td><td>80.3</td><td>89.5</td><td>127.9</td><td>129.0</td></tr>
<tr><td>3</td><td>published</td><td>1.5</td><td>0.9</td><td>28.5</td><td>32.5</td><td>1.1</td><td>5.0</td><td>108.1</td><td>84.7</td><td>130.0</td><td>130.5</td></tr>
<tr><td></td><td>generated</td><td>1.5</td><td>0.9</td><td>28.5</td><td>32.5</td><td>1.1</td><td>5.0</td><td>108.1</td><td>84.7</td><td>130.0</td><td>130.5</td></tr>
<tr><td>4</td><td>published</td><td>6.1</td><td>2.2</td><td>28.3</td><td>30.2</td><td>1.1</td><td>5.6</td><td>77.0</td><td>89.3</td><td>112.4</td><td>111.9</td></tr>
<tr><td></td><td>generated</td><td>6.1</td><td>2.2</td><td>28.3</td><td>30.2</td><td>1.1</td><td>5.6</td><td>77.0</td><td>89.3</td><td>112.4</td><td>111.9</td></tr>
<tr><td>42</td><td>published</td><td>6.3</td><td>2.9</td><td>45.4</td><td>49.6</td><td>0.8</td><td>6.4</td><td>81.5</td><td>77.2</td><td>136.3</td><td>135.9</td></tr>
<tr><td></td><td>generated</td><td>6.3</td><td>2.9</td><td>45.4</td><td>49.6</td><td>0.8</td><td>6.4</td><td>81.5</td><td>77.2</td><td>136.3</td><td>135.9</td></tr>
<tr><td>43</td><td>published</td><td>3.1</td><td>1.8</td><td>36.0</td><td>38.2</td><td>0.8</td><td>5.3</td><td>87.5</td><td>93.9</td><td>118.4</td><td>118.5</td></tr>
<tr><td></td><td>generated</td><td>3.1</td><td>1.8</td><td>36.0</td><td>38.2</td><td>0.8</td><td>5.3</td><td>87.5</td><td>93.9</td><td>118.4</td><td>118.5</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. **Printed means and SDs are the generator's parameters.** Of 33 group-by-column pairs, the workbook's own mean equals the printed mean (2 decimals) in 0 and its SD in 2. Example: Age, controls, printed 19.50 ± 2.30, workbook 19.07 ± 2.07.
2. **Tables 2 and 3 recompute from the printed summaries.** From the printed means and SDs with n = 30 per group, the pooled t-test gives the printed p in 14 of 14 rows and the printed t in 9 of 9; every CI equals difference ± 1.96 × SE (14 of 14; the t quantile 2.002 gives 0 of 14). On the workbook's own values 6 of 14 comparisons have p < 0.05 (A/P and M/L stability index, COP, both lumbar errors, METs); the tables print 3.
3. **Control cells of the "N/A" columns.** 150 of 150 are 0; none of the 150 scoliosis cells is 0.
4. **Inclusion criteria (Table 1).** Age 14-21: 4 of 30 controls (range 15.10-23.13) and 7 of 30 scoliosis rows (14.50-24.03) fall outside. Cobb 10°-40°: 2 of 30 outside (9.70-40.81). Leg length discrepancy above 2 cm is an exclusion: 1 row has 2.27.
5. **Definitions.** Total time is negative in 2 of 60 rows (minimum −19.59 s); directional control is negative in 1 (−0.24 %). BMI differs from weight / height² of the same row by up to 9.94 (4 of 60 rows within 0.1).
6. **Correlations (Table 4, Figure 3: scoliosis group).** The 36 pairs among the nine Table 3 variables have largest |r| 0.389 and median 0.098; one pair reaches p < 0.05 at n = 30. Flexion error against the overall, A/P and M/L indices: 0.07, −0.04, 0.06; extension error: −0.19, −0.06, −0.20. Table 4 prints |r| 0.38-0.63 for all nine, each p < 0.05, and the text calls both errors positively correlated with the indices. Table 4 does not name the pairs; at n = 30 its printed r implies a larger p than printed in 8 of 9 rows.
7. **Table 5 regression.** On the five available predictors (no "Postural Sway" column), the scoliosis rows give R² 0.219 for the overall index, 0.093 for A/P and 0.133 for M/L; the paper reports 0.65. The flexion coefficient is 0.19, −0.04 and 0.16; the paper's is 0.37.

## Not explained

- Nothing in the workbook reproduces Table 4's correlations or Table 5's regression (observations 6 and 7); the pairs and the outcome variable are not stated in the paper.
- Why the workbook holds 16-digit unrounded measurements and zeros for "N/A" cells, and why Tables 2-3 coincide with the generator's parameters rather than the workbook's own statistics, is not established here. The paper does not discuss either.
- The screen's own kit lists 989 claimed values and set cell E60 aside. `replay.py` reproduces E60 (the 29th draw of the scoliosis BMI block); why the screen set it aside was not examined.

## Open checks

- Whether the authors hold different raw data, or whether an earlier version of this work (thesis, preprint, conference paper) exists, was not searched.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- `np.random.normal(mean, sd, 30)` uses the legacy polar method, which produces normals in pairs and caches the second of each pair. With 30 values per call (even) nothing is cached across calls, so the 33 calls equal 990 consecutive standard normals, `mean + sd * z`. In the screen's coordinates the blocks are `numpy_legacy:normal:even` at positions 0-989.
- The screen's kit listed the BMI scoliosis block as 31 values from E31 and the METs control block as K2:K32. In the replay the blocks are E32:E61 (positions 210-239), K2:K31 (390-419) and K32:K61 (420-449).

## Related reproductions

Same family name and given-name initial, and matching affiliations (King Khalid University for Koura, Reddy and Alshahrani; Saudi German Hospital for Elshiwi and Jouf and Cairo Universities for Ali, as in the Frontiers in Medicine paper). In each paper the screen flagged a supplementary workbook as a NumPy legacy normal stream, with the seed shown.

- Repo prepared locally: Alkhamis BA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared authors Koura, Reddy.
- No repo yet: ALMohiza MA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6); shared authors Reddy.
- Repo prepared locally: Alqahtani TA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x); shared authors Reddy.
- No repo yet: Alkhamis BA et al. 2024, *PLOS ONE*, [10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared authors Koura, Reddy.
- No repo yet: Anand S et al. 2025, *PLOS One*, [10.1371/journal.pone.0323457](https://doi.org/10.1371/journal.pone.0323457); shared authors Koura, Reddy.
- No repo yet: Kardm SM et al. 2025, *Frontiers in Aging Neuroscience*, [10.3389/fnagi.2025.1615399](https://doi.org/10.3389/fnagi.2025.1615399); shared authors Reddy.
- No repo yet: Reddy RS et al. 2025, *Frontiers in Neurology*, [10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778); shared authors Reddy.
- No repo yet: Koura G et al. 2025, *Frontiers in Pediatrics*, [10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125); shared authors Ali, Elshiwi, Koura, Reddy.
- No repo yet: Alkhamis BA et al. 2025, *Frontiers in Psychiatry*, [10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared authors Koura, Reddy.
- No repo yet: Reddy RS et al. 2024, *Frontiers in Public Health*, [10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared authors Koura, Reddy.
- No repo yet: Alshahrani A et al. 2025, *Frontiers in Public Health*, [10.3389/fpubh.2025.1497079](https://doi.org/10.3389/fpubh.2025.1497079); shared authors Reddy.
- No repo yet: Reddy RS et al. 2024, *PeerJ*, [10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630); shared authors Koura, Reddy.
- No repo yet: Reddy RS et al. 2025, *PeerJ*, [10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372); shared authors Koura, Reddy.


## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(19.5, 2.3, 30)` | — | 0–29 | 30 of 30 |
| F1B2 | Table1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(19.4, 2.5, 60)` | — | 30–59 | 30 of 30 |
| F1B3 | Table1.xlsx [Sheet1], column 'Height_cm' | `np.random.seed(42)`, then `np.random.normal(162.6, 5.4, 90)` | — | 60–89 | 30 of 30 |
| F1B4 | Table1.xlsx [Sheet1], column 'Height_cm' | `np.random.seed(42)`, then `np.random.normal(161.8, 5.6, 120)` | — | 90–119 | 30 of 30 |
| F1B5 | Table1.xlsx [Sheet1], column 'Weight_kg' | `np.random.seed(42)`, then `np.random.normal(60.5, 8.8, 150)` | — | 120–149 | 30 of 30 |
| F1B6 | Table1.xlsx [Sheet1], column 'Weight_kg' | `np.random.seed(42)`, then `np.random.normal(58.7, 9.1, 180)` | — | 150–179 | 30 of 30 |
| F1B7 | Table1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(22, 2.1, 210)` | — | 180–209 | 30 of 30 |
| F1B8 | Table1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(21.8, 2.2, 240)` | — | 209–239 | 29 of 29 |
| F1B9 | Table1.xlsx [Sheet1], column 'Cobb_Angle' | `np.random.seed(42)`, then `np.random.normal(28.5, 5.8, 270)` | — | 240–269 | 30 of 30 |
| F1B10 | Table1.xlsx [Sheet1], column 'Leg_Length_Discrepancy_cm' | `np.random.seed(42)`, then `np.random.normal(1.2, 0.5, 300)` | — | 270–299 | 30 of 30 |
| F1B11 | Table1.xlsx [Sheet1], column 'Pelvic_Tilt_deg' | `np.random.seed(42)`, then `np.random.normal(5.6, 1.2, 330)` | — | 300–329 | 30 of 30 |
| F1B12 | Table1.xlsx [Sheet1], column 'Spinal_Rotation_deg' | `np.random.seed(42)`, then `np.random.normal(7.8, 1.5, 360)` | — | 330–359 | 30 of 30 |
| F1B13 | Table1.xlsx [Sheet1], column 'Duration_AIS_years' | `np.random.seed(42)`, then `np.random.normal(4.2, 1.1, 390)` | — | 360–389 | 30 of 30 |
| F1B14 | Table1.xlsx [Sheet1], column 'Physical_Activity_METs' | `np.random.seed(42)`, then `np.random.normal(8.5, 1.2, 421)` | — | 390–420 | 30 of 30 |
| F1B15 | Table1.xlsx [Sheet1], column 'Physical_Activity_METs' | `np.random.seed(42)`, then `np.random.normal(7.8, 1.5, 450)` | — | 420–449 | 30 of 30 |
| F1B16 | Table1.xlsx [Sheet1], column 'Overall_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(5.89, 1.36, 480)` | — | 450–479 | 30 of 30 |
| F1B17 | Table1.xlsx [Sheet1], column 'Overall_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(6.39, 2.32, 510)` | — | 480–509 | 30 of 30 |
| F1B18 | Table1.xlsx [Sheet1], column 'A_P_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(4.59, 1.13, 540)` | — | 510–539 | 30 of 30 |
| F1B19 | Table1.xlsx [Sheet1], column 'A_P_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(5.1, 1.75, 570)` | — | 540–569 | 30 of 30 |
| F1B20 | Table1.xlsx [Sheet1], column 'M_L_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(3.65, 1.32, 600)` | — | 570–599 | 30 of 30 |
| F1B21 | Table1.xlsx [Sheet1], column 'M_L_Stability_Index' | `np.random.seed(42)`, then `np.random.normal(4.26, 1.69, 630)` | — | 600–629 | 30 of 30 |
| F1B22 | Table1.xlsx [Sheet1], column 'Total_Time_sec' | `np.random.seed(42)`, then `np.random.normal(197.2, 75.22, 660)` | — | 630–659 | 30 of 30 |
| F1B23 | Table1.xlsx [Sheet1], column 'Total_Time_sec' | `np.random.seed(42)`, then `np.random.normal(176.1, 73.82, 690)` | — | 660–689 | 30 of 30 |
| F1B24 | Table1.xlsx [Sheet1], column 'Reaction_Time_ms' | `np.random.seed(42)`, then `np.random.normal(300.4, 45.3, 720)` | — | 690–719 | 30 of 30 |
| F1B25 | Table1.xlsx [Sheet1], column 'Reaction_Time_ms' | `np.random.seed(42)`, then `np.random.normal(320.2, 50.6, 750)` | — | 720–749 | 30 of 30 |
| F1B26 | Table1.xlsx [Sheet1], column 'Overall_Directional_Control_%' | `np.random.seed(42)`, then `np.random.normal(8.7, 4.82, 780)` | — | 750–779 | 30 of 30 |
| F1B27 | Table1.xlsx [Sheet1], column 'Overall_Directional_Control_%' | `np.random.seed(42)`, then `np.random.normal(9.43, 5.82, 810)` | — | 780–809 | 30 of 30 |
| F1B28 | Table1.xlsx [Sheet1], column 'Center_of_Pressure_Displacement_mm' | `np.random.seed(42)`, then `np.random.normal(5.4, 1.1, 840)` | — | 810–839 | 30 of 30 |
| F1B29 | Table1.xlsx [Sheet1], column 'Center_of_Pressure_Displacement_mm' | `np.random.seed(42)`, then `np.random.normal(6.2, 1.3, 870)` | — | 840–869 | 30 of 30 |
| F1B30 | Table1.xlsx [Sheet1], column 'Lumbar_Proprioception_Error_Flexion_deg' | `np.random.seed(42)`, then `np.random.normal(2.5, 0.85, 900)` | — | 870–899 | 30 of 30 |
| F1B31 | Table1.xlsx [Sheet1], column 'Lumbar_Proprioception_Error_Flexion_deg' | `np.random.seed(42)`, then `np.random.normal(3.1, 1.1, 930)` | — | 900–929 | 30 of 30 |
| F1B32 | Table1.xlsx [Sheet1], column 'Lumbar_Proprioception_Error_Extension_deg' | `np.random.seed(42)`, then `np.random.normal(3.2, 0.9, 960)` | — | 930–959 | 30 of 30 |
| F1B33 | Table1.xlsx [Sheet1], column 'Lumbar_Proprioception_Error_Extension_deg' | `np.random.seed(42)`, then `np.random.normal(4, 1.15, 990)` | — | 960–989 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC12198138-scoliosis-balance.csv` | the supplementary workbook `Table1.xlsx`, transcribed (60 rows, 20 columns) |
| `replay.py` | regenerates 990 cells with NumPy only, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated (exact) and difference for each cell |
| `checks.py` | consistency checks that need no generator (observations 1 to 7) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the downloaded workbook; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declare that financial support was received for the research and/or publication of this article. The authors extend their appreciation to the Deanship of Research and Graduate Studies at King Khalid University for funding this work through large group research under grant number RGP. 2/22/46."
