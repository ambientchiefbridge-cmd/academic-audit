# Audit Report: Comparative risk assessment of cardiovascular and kidney outcomes in patients with type 2 diabetes using cystatin C and creatinine in DECLARE-TIMI 58.

- Work ID: `clin-pmc13696131`
- Track: `clinical-trials`
- DOI: `10.1016/j.ahjo.2026.100929`
- PMCID: `PMC13696131`
- Journal: American heart journal plus : cardiology research and practice

## Target Work & Canonical Source Anchors

The target is a nested prospective biomarker study within DECLARE-TIMI 58, a placebo-controlled trial of dapagliflozin in type 2 diabetes. The study classifies patients by quartiles of cystatin C and creatinine-based eGFR and by KDIGO risk categories, and it estimates hazard ratios for a cardiovascular composite (CVD/HHF), a major adverse cardiovascular event composite (MACE), and a kidney-specific composite. The analysed placebo group contains 1899 patients. The baseline table reports 3698 patients with cystatin C measurements in panel A and 3644 patients in panel B.

The canonical source is the PMC JATS XML for PMC13696131, retrieved from the NCBI efetch endpoint with SHA-256 `748acf1aeb68fdef9bd564057fdfa13730a799e1fc83ea3f554e55a0b73da256`, and the trial registry record was cached as a clinicaltrials.gov JSON with SHA-256 `9f7af09d3352f4c21592228bcb06aab9b92994b89cbea185c7359abb0cf601a1`. Both anchors are recorded in `source_snapshot.json`. The cached material lists one supplementary file, which was not available, so no supplementary value was checked.

## Audited Claims & Verbatim Quotes

The results text reports three hazard ratios for the placebo group. The CVD/HHF comparison is "Q4 v Q1: 1.33 (0.98-1.80), p-trend = 0.016". The MACE comparison is "MACE [1.34 (1.06-1.69), p-trend = 0.013]". The kidney-specific comparison is "kidney-specific composite outcome [1.95 (0.95-3.99), p-trend = 0.036]". The methods state that "Hazard ratios were estimated for a composite of cardiovascular death and hospitalization for heart failure", and the same paragraph defines the kidney-specific composite. The verbatim locators store these intervals with hyphens, as the quote tool returned them.

Panel A of the single printed table gives the albuminuria row as "Baseline Albuminuria (ACR ≥30), % (n/N) 34.1 (1242/3644) 28.2 (272/965) 25.3 (220/870) 34.9 (321/919) 48.2 (429/890)". The methods state that "Participants were categorized into quartiles of CysC/creatinine and eGFR", which is the sentence used as the methods quote for the table check.

Each quotation above was located in the cached JATS XML with `desk.py quote`, and each check in `proof.json` carries the verified locator for its quoted text.

## Deterministic Forensic Verification

Three checks used the log-scale confidence interval midpoint test on the hazard ratios. For the CVD/HHF comparison the ratio is 1.33 with bounds 0.98 and 1.80. The geometric midpoint of the interval is the square root of 0.98 times 1.80, which equals 1.3282 (derived), and this rounds to the printed 1.33 at two decimals. For the MACE comparison the bounds 1.06 and 1.69 give a geometric midpoint of 1.3384 (derived), which rounds to the printed 1.34. For the kidney-specific comparison the bounds 0.95 and 3.99 give 1.9469 (derived), which rounds to the printed 1.95. The check tested each midpoint against the printed ratio under the rounding bound of half a unit in the second decimal place, and each check reproduced.

The albuminuria row was checked by a contingency test. The two-row table uses the printed albuminuria counts in row one (272, 220, 321, and 429 across the four quartiles, which sum to 1242) and derives row two as each quartile denominator less its count (693, 650, 598, and 461, which sum to 2402). The column totals 965, 870, 919, and 890 are the printed quartile denominators, and the grand total of 3644 is the printed overall denominator. The five printed percentages were recomputed at one decimal place: 28.2 percent (272 of 965, exact 28.19), 25.3 percent (220 of 870, exact 25.29), 34.9 percent (321 of 919, exact 34.93), 48.2 percent (429 of 890, exact 48.20), and 34.1 percent (1242 of 3644, exact 34.08). All five reproduced.

Two further sums were computed by hand. The panel B risk-category counts 2112, 958, 407, and 167 sum to 3644, which matches the panel B overall denominator (derived). The missing albuminuria denominators per quartile, obtained as the panel A quartile sizes less the table denominators, are 12, 12, 18, and 12, which sum to 54 and match 3698 less 3644 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three audited hazard ratio checks and the albuminuria contingency check. For a log-symmetric interval, the printed ratio should sit at the geometric midpoint of its bounds. The margin between each midpoint and its printed rounding boundary is small. The MACE midpoint of 1.3384 sits 0.0034 above the 1.335 boundary, the CVD/HHF midpoint of 1.3282 sits 0.0032 above the 1.325 boundary, and the kidney-specific midpoint of 1.9469 sits 0.0019 above the 1.945 boundary (derived). A printed ratio of 1.35 in place of 1.34 for the MACE comparison, or a lower bound of 1.10 in place of 1.06, would move the midpoint outside its printed rounding interval, so the check is sensitive to changes of this size.

The asymmetry of each interval on the log scale is the difference between the log distances from the ratio to the two bounds. For the three intervals those differences are 0.0028, 0.0023, and 0.0031 log units (derived). Each is smaller than the log-scale effect of rounding the lower bound by half a unit in the second decimal place, which is about 0.0051, 0.0047, and 0.0053 respectively (derived). The asymmetry is therefore within the rounding of the printed bounds.

The albuminuria percentages are sensitive to the denominator. With the printed denominator of 965 for Q1, the count of 272 gives 28.2 percent, while a denominator of 960 would give 28.3 percent and a denominator of 970 would give 28.0 percent (derived).

## Falsification Checks & Alternative Explanations

The first alternative explanation for the hazard ratios is that the intervals were computed on the ratio scale, which would produce an arithmetic rather than a geometric midpoint. The arithmetic midpoints are 1.39 for the CVD/HHF interval, 1.375 for MACE, and 2.47 for the kidney-specific interval (derived). The printed ratios of 1.33, 1.34, and 1.95 match the geometric midpoints and do not match the arithmetic midpoints, so the printed intervals are consistent with intervals computed on the log scale, which is the usual convention for hazard ratios.

The second alternative explanation is that the intervals include 1 and so do not support the printed p-trend values. The CVD/HHF and kidney-specific intervals include 1, while the p-trend values are reported separately and are computed from a different test. The checks run here test only the midpoint arithmetic, so this audit does not treat the difference between an interval containing 1 and a p-trend below .05 as a discrepancy.

The third alternative explanation for the albuminuria row is that the quartile sizes of 977, 882, 937, and 902 in panel A include patients without albuminuria data. The 54 missing denominators reconcile the panel A and table denominators exactly (derived), so the explanation is consistent with the printed numbers.

No value was read from a figure image. The two figures in the cache, including the adjusted hazard ratio plot, were not used as a source for any checked number.

## Limitations & Scope of Verdict

The verdict covers three printed hazard ratios with their confidence intervals, the albuminuria row of panel A, and the arithmetic of the panel B totals. It does not verify the Cox model, the adjustment set, the p-trend values, the p-interaction values, or the eGFR and KDIGO categorical comparisons, because the cached material does not contain the individual-level data and the model outputs for those quantities are not printed. The supplementary file was not available for checking.

The verdict is REPRODUCED_CLEAN, meaning that all four checks reproduced the printed values within the stated rounding bounds. The contingency table for albuminuria uses derived no-albuminuria counts, which were computed by subtraction from the printed denominators and are not themselves printed. The verdict does not assess the trial design, the choice of comparators, or the interpretation of the gradients in risk across quartiles.
