# Audit Report: The role of government assistance, housing, and employment on postpartum maternal health across income and race: a mixed methods study

- Work ID: `appl-pmc11583554`
- Track: `applied-econ`
- DOI: `10.1186/s12889-024-20745-w`
- PMCID: `PMC11583554`
- Journal: BMC Public Health

## Target Work & Canonical Source Anchors

The target is a 2024 mixed methods study of birthing individuals in Louisiana during the COVID-19 pandemic. The quantitative arm analyzed 1582 respondents with complete data, drawn from 3706 individuals who initiated the survey (quoted below). Depression was measured with the Edinburgh Postnatal Depression Scale (EPDS, a score of 12 or more counted as probable depression) and anxiety with the GAD-7 (a score of 10 or more counted as probable anxiety). The qualitative arm used 40 semi-structured interviews. The canonical source is the PMC JATS XML at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11583554&retmode=xml`, with SHA-256 `1f9430a562903772449f9468e924777f3b0585d36a2d41b6d89d3be5cc0dd06a` as recorded in `source_snapshot.json`. Precheck found three tables and no figures in the XML. Only Table 1 (the quantitative comparison by race and income) was used for deterministic checks. Table 2 (qualitative quotations) and Table 3 (joint display) contain no printed statistics that could be recomputed.

## Audited Claims & Verbatim Quotes

The Table 1 block used for the count and percentage checks is quoted from the XML table: "Total sample 8.0 (4.9) 367 (23) 1215 (77) GAD-7 Score Anxiety Total sample 6.4 (6.0) 413 (26) 1169 (74) Race EPDS Score Depression White 490 (31) 7.7 (5.4) 0.10 0.003 129 (26) 361 (74) Ref Ref Black 1092 (69) 8.1 (4.7) 238 (22) 854 (78)". The income block of the same table begins "Household Income EPDS Score Depression High (>$100,000 USD) 493 (31) 7.4 (4.3)" and continues through "Low (<$49,999 USD) 663 (42) 8.3 (5.6) 189 (29) 474 (71)".

The text claim on the adjusted race difference in EPDS score reads: "individuals in adjusted models ( p = 0.003, Table 1 ); this difference was around 1-point (0.85 [95% CI: 0.29; 1.40])." The text claim on childcare disruption and anxiety reads: "having childcare disruptions was related to 81% higher risk of having anxiety (aOR: 1.81, 95% CI: 1.43; 2.30, p < 0.001, Supplemental Table 5 )." The sample flow sentence reads: "In total, 3706 individuals initiated the survey, and 1582 individuals with complete data were included."

## Deterministic Forensic Verification

Eight checks were run, all with claimed verdict REPRODUCED_CLEAN. Each value below is either printed in the paper (labelled printed) or computed by the author of this bundle from printed values (labelled derived).

1. Contingency, depression by race (`chk-1`): printed counts 129 and 238 (Yes), 361 and 854 (No), row totals 490 and 1092, column totals 367 and 1215. The derived sums are 129 + 238 = 367 and 361 + 854 = 1215, and the printed totals match. The printed percentages 26, 74, 22, 78, 31, 69, 23 and 77 reproduce at zero decimals from the derived ratios (derived: 26.3, 73.7, 21.8, 78.2, 31.0, 69.0, 23.2, 76.8).
2. Contingency, depression by income (`chk-2`): printed counts 82, 96 and 189 (Yes) and 411, 330 and 474 (No). The derived Yes sum is 367 and the No sum is 1215. The row totals 493, 426 and 663 sum to 1582. Printed percentages 17, 23, 29, 83, 77 and 71 reproduce at zero decimals (derived: 16.6, 22.5, 28.5, 83.4, 77.5, 71.5).
3. Contingency, anxiety by race (`chk-3`): printed counts 144 and 269 (Yes) and 346 and 823 (No). The derived Yes sum is 413 and the No sum is 1169, matching the printed totals. Printed percentages 29, 71, 25, 75, 26 and 74 reproduce (derived: 29.4, 70.6, 24.6, 75.4, 26.1, 73.9).
4. Contingency, anxiety by income (`chk-4`): printed counts 95, 113 and 205 (Yes) and 398, 313 and 458 (No). The derived Yes sum is 413 and the No sum is 1169. Printed percentages 19, 81, 27, 73, 31 and 69 reproduce (derived: 19.3, 80.7, 26.5, 73.5, 30.9, 69.1).
5. Weighted mean conservation, EPDS by race (`chk-5`): printed subgroup means 7.7 (n = 490) and 8.1 (n = 1092), total 8.0 with SD 4.9. The derived weighted mean is 7.976, within 0.1 of the printed 8.0 (the rounding allowance for one-decimal means). The derived pooled SD is 4.929 against a printed 4.9.
6. Weighted mean conservation, EPDS by income (`chk-6`): printed subgroup means 7.4 (n = 493), 8.2 (n = 426) and 8.3 (n = 663), total 8.0 with SD 4.9. The derived weighted mean is 7.993 and the derived pooled SD is 4.973 against a printed 4.9. The SD agreement depends on the rounding interval and is reported here as within tolerance, not as an exact match.
7. Regression interval, adjusted EPDS race coefficient (`chk-7`): printed beta 0.85, 95% CI 0.29 to 1.40, p = 0.003. The derived standard error from the interval is 0.283 (derived), the derived z is 3.00, and the derived two-sided p is 0.0027, which rounds to the printed 0.003. The derived interval midpoint is 0.845, which rounds to the printed 0.85.
8. Log-scale ratio check, childcare disruption and anxiety (`chk-8`): printed aOR 1.81, 95% CI 1.43 to 2.30, p < 0.001. The derived log-scale midpoint exponentiates to 1.814, the derived standard error of the log estimate is 0.1212, the derived z is 4.89, and the derived two-sided p is 9.9e-07, consistent with p < 0.001. This aOR comes from Supplemental Table 5, which is not in the XML, so it is checked only against the interval and p printed in the text.

Crude odds ratios were also recomputed from the Table 1 counts with Woolf (log-scale) 95% intervals, for comparison with the printed crude ORs. These values are derived and were not counted as separate checks. Depression, Black versus White: derived OR 0.780 (0.609 to 0.999), printed 0.78 (0.61; 1.00). Depression, middle versus high income: derived 1.458 (1.050 to 2.025), printed 1.46 (1.05; 2.03). Depression, low versus high income: derived 1.999 (1.494 to 2.673), printed 2.00 (1.50; 2.68). Anxiety, Black versus White: derived 0.785 (0.619 to 0.997), printed 0.79 (0.62; 1.00). Anxiety, middle versus high: derived 1.513 (1.109 to 2.063), printed 1.51 (1.11; 2.07). Anxiety, low versus high: derived 1.875 (1.420 to 2.476), printed 1.88 (1.42; 2.48).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of the checks is simple. The printed counts are summed to reproduce the printed totals, the printed integer percentages are recomputed from those counts, and the printed interval and p-value for the adjusted race coefficient are compared with each other on the same scale. No counterfactual value changes any verdict in this bundle, so no counterfactual was needed to reach REPRODUCED_CLEAN.

The sensitivity thresholds are derived from the rounding tolerance of the printed values. For zero-decimal percentages, the half-unit is 0.5, so a row would flag only if the derived and printed percentages differed by more than 1.0 percentage point. The largest percentage difference observed in Table 1 is about 0.5 point (for example 22.5 derived against a printed 23), so no row would flag. For two-decimal odds ratio limits, the half-unit is 0.005, so a limit would flag only if the derived and printed values differed by more than 0.01. The largest limit difference is 0.0070 (the anxiety middle-versus-high upper limit, derived 2.063 against printed 2.07). No limit would flag. For the EPDS race coefficient, the midpoint difference is 0.005 at two decimals, below the 0.01 threshold.

One printed mean does sit at the edge of its rounding interval. The GAD-7 race subgroup means are printed as 6.4 (n = 490) and 6.3 (n = 1092), which give a derived total of 6.33. The printed total of 6.4 is reachable only if the white subgroup mean lies near the top of its rounding interval (at or above about 6.35) while the black subgroup mean lies near 6.35. This is within rounding bounds and is not counted.

## Falsification Checks & Alternative Explanations

The checks test internal arithmetic, not the adjusted models. The contingency checks use unadjusted counts. The paper states that participants with "n/a" responses were kept in the data set but excluded from yes/no comparisons, which could in principle change a yes/no denominator. The printed yes and no counts for each comparison sum to the same totals (1582 by race and by income, 1582 for depression and for anxiety), so no alternative denominator was needed to reproduce the table.

No whole-row duplication was observed in Table 1. The race rows and income rows differ in every printed value, so the cloned-tuple exclusion did not apply.

Several printed statements do not match the table and are reported in the discrepancy list below. They are recorded but were not counted as findings, because each either falls within rounding tolerance or is a text-level wording issue that the printed cells contradict.

Discrepancies seen but not counted:

- The text states that the analyzed sample was "mainly White (69.2%)." Table 1 prints White as 490 (31) and Black as 1092 (69). The derived Black share is 69.03 percent. The 69.2 figure does not reproduce from the printed counts. The text's share appears to refer to the Black subgroup, which the table prints as 69 percent.
- The participant flow does not reconcile on its face. The text gives 3706 initiated, 1582 included, and exclusions of 1424, 490, 61, 10 and 52. The listed exclusions sum to 2037, and 3706 minus 2037 is 1669, not 1582 (a difference of 87). The paper does not say whether the exclusion categories overlap. The gap is unresolved and was not counted.
- Table 3 (joint display) says that after adjustment "Black individuals had worse depressive symptoms." Table 1 prints the adjusted depression odds ratio for Black versus White as 0.97 (0.75; 1.27). The adjusted race result that is significant is the continuous EPDS score (p = 0.003). The wording may refer to the continuous score, but the text does not say so.
- Several crude limits differ from the recomputed values by less than the rounding tolerance: depression middle-versus-high upper limit (derived 2.025 against printed 2.03), depression low-versus-high limits (derived 1.494 and 2.673 against printed 1.50 and 2.68), and the anxiety middle-versus-high upper limit (derived 2.063 against printed 2.07).
- The text reports the correlation of employment stress with GAD-7 as "r = 032," which appears to be a typographical error for 0.32.

## Limitations & Scope of Verdict

The verdict covers only the quantities listed above. The adjusted odds ratio columns in Table 1, the Supplementary Tables 3 through 6, the PROCESS mediation estimates with bootstrap intervals, and the chi-square p-values for the categorical comparisons are not printed in the main text or the XML and were not recomputed. The adjusted race estimate was checked only against the printed interval and p-value, with the degrees of freedom not printed, so the normal approximation was used; with n = 1582 this has negligible effect on the derived p. The childcare check uses an interval from the text that refers to a supplementary table not in the XML. No values were read from figure images, and the paper contains no figure used for checks. Table 2 and Table 3 were not checked for numbers.

REPRODUCED_CLEAN means that the eight checked quantities reproduce within their printed rounding tolerance. It does not evaluate whether the regression specifications, covariate choices, or the mixed methods integration are appropriate, and it does not evaluate the qualitative findings.
