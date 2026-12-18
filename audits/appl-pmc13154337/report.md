# Audit Report: The effectiveness and cost-effectiveness of cash plus interventions to prevent acute malnutrition in Somalia: evidence from an adaptive cluster randomised control trial.

- Work ID: `appl-pmc13154337`
- Track: `applied-econ`
- DOI: `10.7189/jogh.16.04111`
- PMCID: `PMC13154337`
- Journal: Journal of global health

## Target Work & Canonical Source Anchors

- `pmc_pmc13154337` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13154337&retmode=xml` (SHA-256: `b5c6c4a46135c370ce631722cdffa2ec05f02535ea740c53ca55577021c6dcf9`)
- `ctgov_nct06642012` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06642012` (SHA-256: `4517bdfdfa3c4e1ba95c28f0743bdb53a53d27d7e76d193b11d912b29d3e039b`)

The target is a three-arm adaptive cluster randomised trial in Bay and Hiran regions of Somalia. Arm 1 received cash only (header n = 672), arm 2 received cash plus social and behaviour change communication (n = 653), and arm 3 received cash plus a cash top-up (n = 569). The audit scope is Table 1, the baseline characteristics table in the JATS full text. Tables 2 and 3 and the supplementary documents were read but not recomputed in this bundle.

## Audited Claims & Verbatim Quotes

The Table 1 region block reads: "Bay 252 (37.5) 250 (38.3) 295 (51.8) <0.001 Hiran 420 (62.5) 403 (61.7) 274 (48.2)". The header gives the arm sizes as "(n = 672)", "(n = 653)" and "(n = 569)".

The child sex block reads: "Male 357 (53.1) 318 (48.7) 288 (50.6) 0.271 Female 315 (46.9) 335 (51.3) 281 (49.4)".

The wasting block (WHZ) reads: "WHZ≥-2 SD 567 (85.3) 554 (85.0) 480 (84.5) 0.933 WHZ<-2 SD 98 (14.7) 98 (15.0) 88 (15.5)".

The underweight block (WAZ) reads: "WAZ≥-2 SD 554 (82.7) 556 (85.1) 455 (80.0) 0.058 WAZ<-2 SD 116 (17.3) 97 (14.9) 114 (20.0)".

The household head block reads: "Mother is a head of household No 360 (70.5) 354 (70.0) 339 (71.8) 0.804 Yes 151 (29.5) 152 (30.0) 133 (28.2)".

The displacement block reads: "Displacement status Host 416 (61.9) 403 (61.7) 271 (47.7) <0.001 IDP 256 (38.1) 250 (38.3) 297 (52.3)".

The methods statement on missing anthropometric data reads: "We coded values outside the WHO plausible ranges as missing: WHZ<-5 or WHZ>5, weight-for-age Z-score (WAZ)<-6 or WAZ>5, and height-for-age Z-score (HAZ)<-6".

Each quote was extracted with `python tools/desk.py quote`. The table footnote states that percentages are presented as n (%) unless specified otherwise. The text does not name the test used for the Table 1 p-values.

## Deterministic Forensic Verification

Six `contingency` checks were run on Table 1 blocks, and all six were sealed. Each check takes the printed block counts, the printed column denominators, the printed percentages and the printed p-value. The kernel recomputes the Pearson chi-square test from the counts. The printed percentages are checked against each count divided by its column denominator, rounded to one decimal.

Check chk-1 (region, arms x region) used column totals 672, 653 and 569. All six printed percentages reproduce. The recomputed chi-square statistic is 31.9 on 2 df, with p below 0.001, matching the printed "<0.001".

Check chk-2 (child sex) used column totals 672, 653 and 569. The recomputed chi-square statistic is 2.61 on 2 df, with p = 0.2707. The printed p is 0.271.

Check chk-3 (WHZ wasting, baseline) used column totals 665, 652 and 568. These totals are the block sums and are below the header arm sizes by 7, 1 and 1. The printed percentages reproduce on the block sums. The recomputed p is 0.9334, matching the printed 0.933. The gap to the header sizes is consistent with the stated coding of out-of-range WHZ values as missing.

Check chk-4 (WAZ underweight, baseline) used column totals 670, 653 and 569. The printed percentages reproduce. The recomputed chi-square statistic is 5.71 on 2 df, with p = 0.0576. The printed p is 0.058, a match to the printed precision.

Check chk-5 (mother is head of household) used column totals 511, 506 and 472. These are mother-level counts and do not match the child-level header sizes. The printed percentages reproduce on these totals. The recomputed p is 0.8042, matching the printed 0.804.

Check chk-6 (displacement status) was first set up against the header arm sizes of 672, 653 and 569. The arm 3 cells sum to 568 (271 + 297), not 569. The printed arm 3 percentages (47.7 and 52.3) reproduce only on 568 (271/568 = 47.70; 297/568 = 52.29). The check was therefore run on the block sums of 672, 653 and 568. Under that denominator all printed percentages reproduce, and the recomputed p is below 0.001. The check passes under this alternative denominator. The assumption is that one arm 3 household or child lacks a displacement status, which the paper does not disclose.

Rows run: 6. Rows sealed: 6. Rows with a p-value that sits at or near a printed threshold: chk-4 (0.0576 against a printed 0.058) and chk-6 (the region and displacement blocks sit at the printed "<0.001" boundary).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from printed counts to the recomputed chi-square p-value for each block. Under the chi-square reading, the printed percentages and p-values are reproducible from the block counts. The only change in any check is the column denominator. Chk-6 would fail with the header arm 3 size of 569, because the cells sum to 568. The printed arm 3 percentages then reproduce only on 568. Under the header denominator the percentages would differ by 0.1 point, which is a rounding gap of 47.6 against a printed 47.7. The recomputed chi-square p is unchanged by the one-person shift. Every value in this section is either printed in the table, derived by summing printed cells, or recomputed by the kernel.

Printed values: all counts, percentages, column headers and p-values in the six blocks. Derived values: block column sums, chi-square statistics and recomputed p-values. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the anthropometric blocks (chk-3, chk-4) is that counts are lower than the arm sizes because of missing data. The methods state that out-of-range WHZ, WAZ and HAZ values are coded as missing, which covers these blocks. The HAZ block is not sealed in this bundle. Its column sums are 668, 651 and 567, and the same reasoning applies.

The displacement block (chk-6) is the one row where the header arm 3 size is not reproduced by the block sum. The alternative denominator of 568 is the only one under which the printed percentages reproduce. The row is sealed as passing under that assumption and is not sealed as a finding. The paper does not state a missing-data count for displacement status.

The chi-square test is not named in the paper. The reproduction of printed p-values under Pearson chi-square, with and without continuity correction (identical for these 2 x 3 tables), is the assumption on which all six checks rest. A different test would change the recomputed p-values, though the printed values reproduce under this one.

Discrepancies seen but not counted in `checks`: (a) in Table 2, the unadjusted WHZ "Endline - midline" entry for arm 1 is 0.074, whereas the difference of the printed endline-baseline (0.111) and midline-baseline (0.165) entries is -0.054. Each pairwise contrast may use a different analysis sample, which the text does not state, so this was not sealed. (b) Table 3 gives arm 1 endline "Crowded household" as 100 with no interval. (c) Table 3 gives arm 1 endline exclusive breastfeeding correct knowledge as 70.2 with interval (6.2, 74.7); the lower bound is implausible against the other arms and is probably a typo. (d) Table 1 contains formatting irregularities, including "50.9%" in a row of bare counts and "83.12" in a decimal-place column. None of these were recomputed.

The registration record for NCT06642012 shows study first submission (2024-10-09) after the study start date (2023-05-17), flagged by precheck as retrospective registration by 511 days. This is a registry timing observation and was not analysed as a registry_diff check.

## Limitations & Scope of Verdict

The verdict covers six Table 1 blocks and nothing else. Table 2, the cost-effectiveness analysis, and the supplementary tables were not recomputed. The Table 2 difference-in-differences and mixed-model estimates cannot be reproduced from printed summaries alone, because they require the individual-level data, which are not deposited. The verdict makes no claim about the trial's conclusions, the adequacy of the adaptive design, or the quality of the intervention.

The 568 denominator for displacement status is an assumption, and the paper does not disclose it. If the authors report a different arm 3 denominator, chk-6 would need to be re-run. The anthropometric blocks depend on the stated missing-data coding, which the methods describe but do not quantify per block.

The bundle reports REPRODUCED_CLEAN on the basis of six substantive contingency checks. Each check re-expresses a distinct printed statistic in a distinct block, so they are counted separately. No check relies on a confidence-interval containment test alone.
