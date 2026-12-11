# Audit Report: Characteristics that modify the effect of small-quantity lipid-based nutrient supplementation on child anemia and micronutrient status: an individual participant data meta-analysis of randomized controlled trials.

- Work ID: `nutr-pmc8560313`
- Track: `nutrition-epi`
- DOI: `10.1093/ajcn/nqab276`
- PMCID: `PMC8560313`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

![Mechanism diagram](diagrams/mechanism.svg)

The target is a 2021 two-stage individual participant data (IPD) meta-analysis of 13 randomized controlled trials of small-quantity lipid-based nutrient supplements (SQ-LNS) given to children 6 to 24 months of age. The abstract states a total of 15,946 children with biochemical data. The primary pooled outcomes are presented in Table 2 for hemoglobin (Hb), ferritin, soluble transferrin receptor (sTfR), zinc protoporphyrin (ZPP), plasma zinc, retinol and retinol-binding protein (RBP), together with dichotomous anemia and deficiency outcomes. Table 1 lists the 13 trials with their endline, Hb and micronutrient subsample sizes.

The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and identified in `source_snapshot.json` by source id `pmc_pmc8560313` and SHA-256 `abe7518d5c9c7dcd5b6eba4dc3637397d3c0cc888b39d9873ccc9ce69e172d3b`. The cached XML contains four tables and seven figures. The figures were not used as numeric inputs. One supplementary file is referenced, and the Supplemental Tables 3 and 4 that describe the effect modifiers were not retrieved, so no supplementary value is audited here.

## Audited Claims & Verbatim Quotes

Five printed claims were audited.

1. Table 1 Hb subsample column. The row for the first trial reads "N 4568 603 600 15.8 22.2" (endline n, Hb subsample n, MN subsample n, anemia percent, iron-deficiency percent). The Hb subsample column across the 13 trials is the source of the Table 2 Hb participant count of 15,398 (14 comparisons).
2. Table 2 ferritin geometric mean ratio: "Ferritin, 3 , 6 µg/L 3078 (7) 1.56 (1.48, 1.64) 7 <0.001 0.53 (0.072) High".
3. Table 2 low vitamin A status by retinol: "Low vitamin A status (retinol <0.70 µmol/L) 663 (3) 1.02 (0.62, 1.69) 8 0.938 0.01 (0.581) Low".
4. Table 2 hemoglobin mean difference: "Hb, 3 g/L 15,398 (14) 2.77 (2.30, 3.25) 4 , 5 <0.001 0.72 (<0.001) High".
5. Table 2 anemia prevalence ratio: "Anemia (Hb <110 g/L) 3 15,398 (14) 0.84 (0.81, 0.87) 5 , 8 <0.001 0.65 (<0.001) High".

The Methods state that the trial-level estimates were pooled using fixed-effects models: "pooled the estimates using fixed-effects models." The Methods also state that "We then pooled the first-stage estimates to generate a pooled point estimate, 95% CI, and corresponding P value." The Table 1 footnote states that "Endline assessment ( n ) includes the number of children for whom any data were available for ≥1 outcome included in the IPD analyses." The abstract reports relative reductions: anemia fell "by 16% (relative reduction)", iron deficiency "by 56%", and iron deficiency anemia "by 64%".

## Deterministic Forensic Verification

Five checks were run and all five returned REPRODUCED_CLEAN. Each check is in `proof.json`.

- chk-t1-hb-subsample-sums-to-table2-hb-n (contingency): the 13 printed Hb subsample counts sum to 15,398, which equals the Table 2 Hb participant count.
- chk-t2-ferritin-gmr-log-midpoint (table_ratio_and_subgroup, log-ratio midpoint): the geometric midpoint of the printed interval is 1.5579, which rounds to the printed 1.56.
- chk-t2-low-vitamin-a-retinol-pr-ci-and-p (table_ratio_and_subgroup, log-ratio midpoint with the reported P value): the midpoint is 1.0236, which rounds to the printed 1.02. The derived Wald P value is 0.9383, which rounds to the printed 0.938. The interval includes 1 and the printed P value is well above 0.05, so the two agree.
- chk-t2-hb-mean-difference-ci-containment (regression_consistency): the printed mean difference 2.77 lies inside its printed interval 2.30 to 3.25. The derived t statistic is 11.43 and the derived P value is below 0.001, consistent with the printed P value.
- chk-t2-anemia-pr-ci-and-p (table_ratio_and_subgroup, log-ratio midpoint with the reported P value): the midpoint is 0.8395, which rounds to the printed 0.84. The derived Wald P value is below 0.001, consistent with the printed P value below 0.001.

Values are labelled as follows. Printed values are copied from the source text or Tables 1 and 2. Derived values were computed here from printed values: the geometric midpoints, the Wald standard errors, z statistics and P values, the sum of the Hb subsample counts, and the percentage reductions in the abstract (100 times one minus the printed ratio). No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram above shows the path from printed Table 1 and Table 2 values to the checks. The participant-count check and the ratio checks are independent: one uses counts and the others use printed intervals and P values.

For the ferritin ratio, the printed point of 1.56 would be consistent with any interval whose geometric midpoint falls in the printed rounding range. Under the printed rounding of each bound (plus or minus 0.005), the derived midpoint can range from 1.553 to 1.563, which contains 1.56.

For the low vitamin A ratio, the printed P value of 0.938 matches the derived value of 0.9383, computed from the printed bounds as exact values, at three decimals.

For the hemoglobin mean difference, the midpoint of the printed interval is 2.775. The printed point 2.77 has a rounding range of 2.765 to 2.775, so the midpoint sits at its upper edge; the agreement is consistent but at the boundary.

For the anemia ratio, the abstract's 16 percent relative reduction equals 100 times one minus 0.84, which is 16 percent. The iron-deficiency reduction of 56 percent equals one minus 0.44, and the iron-deficiency anemia reduction of 64 percent equals one minus 0.36. The abstract's 7 percent increase in RBP equals the printed RBP ratio of 1.07 minus one. The vitamin A deficiency reduction of 56 percent matches the printed low-RBP ratio of 0.44 in the same way. These restatements of Table 2 are consistent with the printed ratios.

## Falsification Checks & Alternative Explanations

The sum check on Table 1 is consistent with Table 2, but the abstract's total of 15,946 children is not reproduced by the same column. The Table 1 footnote states that 263 children in the micronutrient subsample lacked Hb data. Adding 263 to the Hb sum gives 15,661, which is 285 short of 15,946. The Hb sum alone is 548 short. The difference could arise from children with biochemical data but without Hb or micronutrient data entering the total, or from a different inclusion rule for the abstract total. The abstract definition is not fully stated, so this gap is reported and not counted as a defect.

The P value for retinol (1.04, 1.00 to 1.08, printed P = 0.057) gives a derived P value of 0.0458 when the printed bounds are used as exact values. The lower bound 1.00 is printed at the edge of its rounding range (0.995 to 1.005), where the P value is sensitive, so the printed P value is not contradicted and this was not counted.

Several printed midpoints sit at the edge of their rounding ranges: the sTfR ratio 0.83 (derived midpoint 0.825), the elevated ZPP ratio 0.70 (derived midpoint 0.694), and the low RBP ratio 0.44 (derived midpoint 0.435). Each is consistent with its rounding range, and none was counted as a defect.

The fixed-effects pooling named in the Methods was not recomputed from the trial-level estimates, which are not printed. The random-effects meta-regression described in the abstract was not checked.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of five printed quantities: the Hb subsample sum, three pooled ratios with their intervals or P values, and one pooled mean difference with its interval. It also covers the arithmetic restatement of several abstract percentages from the printed ratios. It does not cover the IPD model, the trial-level estimates, the fixed-effects or random-effects pooling, the effect-modifier analyses, the risk-of-bias assessment, the GRADE ratings, the funding statement, or the supplementary tables and figures.

The abstract total of 15,946 children was not reproduced and is reported as an unresolved count difference. The checks on the ratios cannot detect errors that preserve the printed intervals. A REPRODUCED_CLEAN verdict describes only the printed arithmetic checked here and is not a judgment of the meta-analytic method or its conclusions.
