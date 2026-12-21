# Audit Report: De novo NAD+ biosynthetic impairment in acute kidney injury in humans.

- Work ID: `clin-pmc6129212`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-018-0138-z`
- PMCID: `PMC6129212`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC6129212 (`pmc_pmc6129212`, SHA-256 `0c6ae7931d12f23cd0b633aaacd3335e4f9ec713e4cdc79bcf9ab9d040603ca9`) and the ClinicalTrials.gov record NCT02701127 (`ctgov_nct02701127`, SHA-256 `b3ba13fcd0df38bc4922aba8dd2b08737b374a76fe02cfd92420b097ee3d09d0`). The article combines mouse experiments, an intensive-care urinary metabolite cohort, and a Phase 1 placebo-controlled pilot of oral nicotinamide in adults undergoing cardiac surgery. The pilot randomised 27 participants: 13 to 1 g/day, 14 to 3 g/day, and 14 to placebo, so the combined Nam group is 27. Only the two tables of the pilot were audited here. Precheck found two tables, four figures and two supplements. No figure image was read, so no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The audited claims are the printed baseline counts in Table 1 and the printed adverse-event counts and percentages in Table 2. The printed column order of the source is placebo first in the header, but the data columns follow Nam 1 g/day, Nam 3 g/day, combined, placebo. This order is the only one under which the printed percentages reproduce, and it is the order used throughout. The Table 2 p-value footnote states that p-values compare the combined treatment group with placebo, using Mann-Whitney tests for continuous variables and chi-square tests for categorical variables. The Results state that the three arms were balanced across 37 baseline features. Claims about blood nicotinamide levels, acute kidney injury counts, and the intensive-care cohort are not printed in these tables and were not recomputed.

## Deterministic Forensic Verification

Rows run: 17. Rows sealed: 17. Rows released: 0. Rows failed: 0.

Seventeen contingency checks were sealed as REPRODUCED_CLEAN. Twelve come from Table 1 (female gender, African American, Cleveland Clinic score at least 5, ejection fraction below 35 percent, hypertension, heart failure, diabetes, tobacco use, CABG, CABG with valve, valve, previous heart surgery). Five come from Table 2 (nausea, poor appetite, delirium, heart failure, fever). For each row the check confirms that the Nam 1 g/day count plus the Nam 3 g/day count equals the printed combined count, and that each printed percentage reproduces against its printed group size (13, 14, 27 or 14) within the rounding of whole percentages. All 17 rows reproduce, and all 17 row sums reconcile.

Rows not sealed. Continuous rows, including age, body mass index, cross-clamp time, the laboratory means, and the day-by-day perioperative values, have no printed test statistic that can be recomputed without raw data, so they were not checked. The CKD row (1 of 13 at 8 percent, 3 of 14 at 21 percent, 4 of 27 at 15 percent, 2 of 14 at 14 percent) was recomputed by hand and reproduces, but it was not sealed in this pass because its label carries special characters.

Printed p-values not reproduced. Nausea prints p = 0.673. The stated chi-square test gives 0.824 uncorrected and 1.0 with Yates correction, and Fisher exact gives 1.0. Poor appetite prints p = 0.692. Fisher exact gives 0.6925, which sits at the rounding boundary, while the chi-square variants give 0.461 and 0.734. Delirium, heart failure and fever print p above 0.999; Fisher exact gives 1.0 for each, which is consistent with the printed bound. None of the mismatched values crosses the 0.05 threshold, so no significance decision changes. These p-values are reported and were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed rows, the sensitivity is set by whole-percent rounding. A percentage differs from its exact value by at most 0.5 point, and every sealed row falls inside that bound. For the nausea row, the chi-square and Fisher values are derived from the printed counts (5 of 27 and 3 of 14). The printed 0.673 would require a test not stated in the paper. The poor appetite p-value would reproduce only under Fisher exact at the rounding boundary, which the stated chi-square test does not match. These are derived bounds, not read-offs.

Group sizes are printed in the column headers (13, 14, 27 and 14). The combined arm equals the sum of the two Nam arms (13 plus 14 equals 27), which was confirmed by the arithmetic of each row.

## Falsification Checks & Alternative Explanations

Benign alternatives for the p-value mismatches were considered. A different test (for example a Mann-Whitney test on the ordinal count or a permutation test), a different denominator, or a continuity correction the paper does not describe would each change the p-value. The paper does not state which chi-square variant was used, so the mismatches could be explained by a Yates-corrected or unstated test. Under any of those readings the decision is unchanged, so the mismatches are reported only.

Alternative explanations for the counts were not tested. Small arm sizes (13 and 14) make percentages coarse: one participant changes a percentage by about 7 to 8 points. The sealed checks confirm arithmetic consistency of printed values only and do not establish that the pilot was adequately powered or that the placebo and drug arms were comparable beyond the printed features.

Column order was inferred from the arithmetic. If the header order were taken literally, every percentage in the Nam columns would fail, so the inferred order is the only consistent reading.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the 17 sealed contingency checks. It covers the internal arithmetic of the printed baseline counts and of the printed adverse-event counts in Tables 1 and 2. It does not assess blood nicotinamide levels, the kidney-injury outcome, the intensive-care urinary metabolite cohort, the mouse experiments, or the supplements (listed by precheck and not retrieved). Continuous summaries and Mann-Whitney p-values could not be recomputed without raw data. The trial's registry record was not compared with the publication in this pass. Every number in this report is either printed in the source or derived by the arithmetic stated above.
