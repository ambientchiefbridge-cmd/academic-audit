# Audit Report: Rapid Itch Improvement and Skin Clearance with Upadacitinib Versus Placebo and Versus Dupilumab

- Work ID: `clin-pmc12256373`
- Track: `clinical-trials`
- Journal: Dermatology and Therapy (2025)

## Target Work & Canonical Source Anchors

The audited object is a results report that pools two placebo-controlled phase 3 trials (Measure Up 1 and Measure Up 2) and reports a head-to-head phase 3 trial (Heads Up) of upadacitinib against dupilumab in moderate-to-severe atopic dermatitis. The registered trial identifiers listed in the cached record are NCT03569293, NCT03607422, and NCT03738397. The cached canonical source is the JATS XML record for PMC12256373 (SHA-256 `54573c8b909a350b88e8dd2d7aa49afe9d7608539875d6e0724d4373cd155858`). Precheck counted two tables (a key-points box and Table 1), four figures, and one supplement file. This report covers only Table 1, the baseline demographics and clinical characteristics table. The efficacy endpoints are reported in figures and in running text and are not checked here.

## Audited Claims & Verbatim Quotes

The methods state which population is analyzed and that the baseline table summarizes the trials by arm. The verbatim methods sentence used as the denominator reference is: "Outcome analyses were conducted for the intent-to-treat population, which included all patients randomized at baseline." The Table 1 introduction in the methods reads "A summary of select baseline patient demographics and clinical characteristics by clinical trial and treatment group is presented in Table 1."

The results text gives arm totals that match the Table 1 headers: "There were 1683 patients in the integrated Measure Up 1 and Measure Up 2 clinical trials (upadacitinib 15 mg, n = 557; upadacitinib 30 mg, n = 567; placebo, n = 559) and 673 patients in the Heads Up clinical trial (upadacitinib 30 mg, n = 342; dupilumab 300 mg, n = 331)."

The text also states: "Slightly more men than women were included across all studies; most patients were aged < 40 years." Both statements are compared with the table below.

The verbatim Table 1 rows checked are "Sex, n (%) Male 312 (56.0) 317 (55.9) 298 (53.3) 183 (53.5) 192 (58.0) Female 245 (44.0) 250 (44.1) 261 (46.7) 159 (46.5) 139 (42.0)" and "Age group, years, n (%) < 40 383 (68.8) 392 (69.1) 382 (68.3) 228 (66.7) 223 (67.4) ≥ 40-65 146 (26.2) 141 (24.9) 155 (27.7) 98 (28.7) 94 (28.4) ≥ 65 28 (5.0) 34 (6.0) 22 (3.9) 16 (4.7) 14 (4.2)". The arm counts (557, 567, 559, 342, 331) are printed in the column headers.

## Deterministic Forensic Verification

Four checks use the `contingency` kernel, which recomputes row totals from the cell counts, tests each printed percentage against count over denominator under the rounding of the printed decimal, and reports any mismatch. All four runs returned no anomaly.

Check 1 covers the integrated sex split for three arms (three rows, two columns, six printed percentages). Check 2 covers the Heads Up sex split (two rows, four percentages). Check 3 covers the integrated age split (nine percentages). Check 4 covers the Heads Up age split (six percentages). Each check's row totals match the arm sizes printed in the table headers: 557 + 567 + 559 for the integrated arms and 342 + 331 for Heads Up. The integrated totals sum to 1683 and the Heads Up totals to 673, which match the text (derived).

Across the 25 percentage cells, the largest absolute difference between an exact count-over-denominator value and its printed value is 0.045 (derived), in the Heads Up upadacitinib 30 mg 40 to 65 cell, where 98 of 342 is 28.655 percent against a printed 28.7. The largest difference in the sex cells is 0.014 (derived). Every printed percentage lies within half a printed unit of its exact value, so the printed rounding is consistent with the printed counts.

The kernel also reports chi-square and Fisher statistics for two-way tables. Table 1 prints no p-value for these splits, so no printed p-value was compared. The uncorrected chi-square for the upadacitinib 15 mg versus placebo sex split is 0.364 (derived), which is reported for context only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a count-over-denominator recalculation. If the printed counts were correct and the arm sizes were the denominators, each percentage would reproduce within rounding. The check fails only when a printed percentage falls outside the half-unit window around its exact value. For the 25 cells checked, no cell fell outside that window.

The sensitivity to rounding is small. The window is 0.05 percentage points on each side of a printed one-decimal value. The widest exact deviation, 0.045, sits near the edge of that window. Changing the denominator by one would move that cell far outside the window, so the printed value identifies the denominator used.

No counterfactual value is needed for the four checks. Where a printed value differs from a crude or adjusted quantity, this report does not treat the difference as a finding, because Table 1 is a descriptive table and does not contain model estimates.

Every number in this section is either a printed value from Table 1 or a value derived from printed counts and arm sizes by the arithmetic above. No figure image was read for any number.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a printed percentage that differs from its exact value would be a denominator other than the arm size, for example one that excludes patients with missing data. The table itself shows that the sex and age splits use the full arm size, because each split sums exactly to the printed arm size. The BMI, body surface area, and weekly WP-NRS rows show smaller denominators (for example 556, 564, and 552 for BMI), which are printed separately and are not part of the four checks.

A second alternative explanation is a transcription error in a single cell. A single-cell error that large would break the sum to the arm size, and none of the four checks shows such a break.

The methods denominator sentence supports the use of arm sizes as the baseline population. The text totals (1683 and 673) match the table headers.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the Table 1 sex and age splits for the three integrated arms and the Heads Up arms, with four checks. It does not test the efficacy endpoints (EASI 90, EASI 100, WP-NRS 0 and 0/1, and the composite endpoints), which are reported as figures and as running text with nominal p-values. It does not re-run any analysis, and the trial data are not in the cached source.

The supplement file and the registry records were not examined beyond their presence. The text statements about efficacy were not checked against any printed denominator.

The REPRODUCED_CLEAN verdict therefore reflects the arithmetic of the baseline table only. It should not be read as confirming the trial results, the nominal p-values, or the conclusions of the report.
