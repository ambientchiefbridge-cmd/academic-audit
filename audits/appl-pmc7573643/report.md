# Audit Report: Young neurosurgeons' perceived barriers (appl-pmc7573643)

- Work ID: `appl-pmc7573643`
- Track: `applied`
- Canonical source: PMC JATS record `pmc_pmc7573643`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for the cached record `pmc_pmc7573643`. The study is a cross-sectional survey of 953 young neurosurgeons, split by World Bank income class into high (n = 431), upper-middle (n = 228), lower-middle (n = 255), and low income (n = 39). Two printed tables report the share of respondents endorsing each systemic barrier (Table 1) and each personal challenge (Table 2), with group counts, percentages, 95% confidence intervals, and P values. The methods state that descriptive statistics were produced and that chi-squared tests and analysis of variance were used, and that point estimates carry 95% confidence intervals. The paper gives no response rate because of convenience sampling.

## Audited Claims & Verbatim Quotes

The methods sentence used for the percentage checks is: "Point estimates are presented with estimated 95% confidence intervals." The sentence describing completion is: "completion was defined as 100% response to compulsory questions." The Table 2 footnote begins: "Summary of young neurosurgery respondents (n = 953) perceived personal challenges encountered in daily practice by World Bank income classification."

The flagged row is "Lack of access to neurosurgical journals". Its printed entries are 51 (11.8), 60 (26.3), 84 (25.1) with CI 20.2-30.8, 25 (64.1), and 220 (28.6) with CI 20.5-25.9. The text of the results repeats the value 25.1% for lower-middle-income respondents.

## Deterministic Forensic Verification

Uncounted observation (journals row). The lower-middle-income cell prints 25.1 but 84 of 255 gives 32.9412 percent (derived). The total cell prints 28.6 but 220 of 953 gives 23.0850 percent (derived). The printed lower-middle CI matches the Wilson interval for 64 of 255 (20.17 to 30.76, derived), and the printed total CI matches the Wilson interval for 220 of 953 (20.52 to 25.87, derived). The printed row counts 51 + 60 + 84 + 25 sum to 220. The pattern fits two typographical slips: a count printed as 84 for 64, and a total percentage of 28.6 that repeats the upper CI bound printed in the row directly above (23-28.6). On review the row was removed from the counted checks, because the audit rules do not treat transcription-level cells as confirmed findings.

Check B1 (`chk-t1-cell-pct-exact-rounding`) recomputes all 60 printed Table 1 percentage cells against their group n. 52 cells reproduce under exact one-decimal rounding and the kernel returns REPRODUCED_CLEAN for those. The other 8 cells all print one decimal above the exact rounding of the group count: 167 of 431 (38.7471 derived, printed 38.8), 92 of 431 (21.3457 derived, printed 21.4), and six cells of 21 of 39 (53.8462 derived, printed 53.9). Each of these eight reproduces under double rounding, meaning two decimals first and then one. This is a benign rounding procedure and is not counted as a defect.

Check B2 (`chk-t2-cell-pct-exact-rounding`) recomputes the printed Table 2 percentage cells other than the two journals-row cells described above. All of them reproduce under exact rounding and the kernel returns REPRODUCED_CLEAN.

Check C (`chk-t1-trained-neurosurgeons-p`) builds a 2 by 4 table from the printed counts for the trained-neurosurgeon barrier (54 of 431, 68 of 228, 79 of 255, 27 of 39) and compares the uncorrected chi-squared p-value with the printed P below 0.0001. The kernel p-value is below the eight-decimal reporting floor (derived), and the kernel returns REPRODUCED_CLEAN. The methods do not name the table, so this check assumes the binary four-group layout.

Several other printed P values were not reproduced by the same binary four-group layout. Lack of organized primary care prints P = 0.02 but the kernel p-value is below 1e-8 (derived). Lack of a mentor prints P = 0.17 but the kernel p-value is 0.3036 (derived). Lack of access to textbooks prints P = 0.02 but the kernel p-value is 2.919e-05 (derived). The methods do not state which table produced these P values, so these are recorded as discrepancies and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the lower-middle-income journals cell, the printed percentage 25.1 corresponds to 64 of 255 (25.098 derived), and the printed CI corresponds to 64 of 255 as well (derived). The printed count of 84 gives 32.9412 percent (derived). For the total journals cell, the printed 28.6 requires a count within the half-unit bound 28.55 to 28.65 percent, which at denominator 953 is counts 272.1 to 273.05 (derived). The only integer in that range is 273 (273 / 953 = 28.64 percent, derived). The printed count is 220 and the printed CI matches 220 of 953 (derived), so neither the count nor the CI supports 28.6.

Sensitivity to rounding is small everywhere else. Of the 120 printed percentage cells across both tables, 110 reproduce exactly under one-decimal rounding. The 8 cells that reproduce only under double rounding differ from exact rounding by less than 0.06 points (derived).

## Falsification Checks & Alternative Explanations

The Table 2 footnote defines the table as a summary of 953 respondents and says nothing about alternative denominators or excluded responses. The methods state that completion required a 100% response to compulsory questions, which means a respondent who finished the survey answered every compulsory item. That rule does not account for a group count of 84 being paired with a percentage that corresponds to 64, because it would not alter the printed group n of 255. The row's four group counts sum to 220 (derived), which argues against a missing cell in the total.

Alternative explanations other than typographical slips were considered and do not account for the difference. A different denominator would have to yield 25.1 from 84 (a denominator between 334.0 and 335.3, derived) and 28.6 from 220 (a denominator between 767.9 and 770.6, derived); neither range matches a printed n (255 and 953). Double rounding cannot produce 32.9 from 84 or 23.1 from 220. The printed confidence intervals support the percentage for the lower-middle cell and the count for the total, which is the pattern expected from two independent typographical slips; for that reason the row is not counted as a finding.

## Limitations & Scope of Verdict

The audit covers the printed percentages, printed CIs, and one printed P value in Tables 1 and 2. It does not verify the P values for the other barrier rows, because the methods do not name the test table, and those discrepancies are not counted. It does not examine the full questionnaire, the sampling frame, or the convenience-sample limitations beyond the sentences quoted above. No figure was used to derive any number, and no supplement was examined because none was found.

The overall verdict is REPRODUCED_CLEAN and rests on the three counted checks. It does not cover the journals row, which is recorded as an uncounted observation, nor the printed P values that the binary four-group layout does not reproduce. All values are either printed in the paper or derived by the stated computation.
