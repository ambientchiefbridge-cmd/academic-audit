# Audit Report: Modifiable predictors of atrioventricular block warranting a pacemaker: A cohort study.

- Work ID: `nutr-pmc13557407`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0356491`
- PMCID: `PMC13557407`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13557407` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13557407&retmode=xml` (SHA-256: `2efe56effac07cb6bf23fd74a3321ca2b6ad2a410fca2e100303626d5d866a6f`)

The target is a 2026 cohort study in PloS one. It uses California Health Care Access and Information (HCAI) administrative records for adults with an emergency, hospital or outpatient-surgery encounter from 2005 to 2020. The printed analytic population is 28,640,453 patients: 86,499 who received a pacemaker for atrioventricular (AV) block and 28,553,954 who did not (Table 1 and the Results paragraph). The primary analysis is a multivariable Cox proportional hazards model. The audit used the JATS full text only. Precheck located three supplement files (S1 to S3, DOCX); they were not retrieved, and no value in this audit comes from them. Precheck recorded one table, two figures, no retracted references, no Crossref updates, and no linked code repositories.

## Audited Claims & Verbatim Quotes

Four printed claims were tested against the arithmetic in Table 1 and the Results text. First, the total population: the Results state that the study included 28,640,453 patients, and the two Table 1 column totals sum to that figure. Second, the overall mean age of 44.2 ± 19.3 years, against the group rows. The Table 1 mean-age row reads "Mean age, y 70.6 ± 12.3 44.2 ± 19.3". Third, the race and ethnicity counts in both columns. The Table 1 row reads "Race and ethnicity White 45,870 (53.0) 12,196,755 (42.7)". The Methods state that the six race rows are mutually exclusive: "Therefore, individuals with Hispanic ethnicity were treated as a distinct group that superseded the coded race." Fourth, the income-quartile counts and percentages in both columns.

## Deterministic Forensic Verification

Three checks were sealed, and all three pass. Check chk-1 is a subgroup weighted-mean and pooled-SD conservation test on the mean age row. Check chk-2 is a denominator conservation test on the six race rows of the pacemaker column. Check chk-3 is the same test on the non-pacemaker column. All 56 printed percentage cells in Table 1 (28 rows in two columns) were recomputed by hand in Python. 55 reproduce at printed precision; the one that does not is the income quartile 4 cell in the non-pacemaker column, discussed below.

| Check | Derived | Printed (rounding window) | Result |
| --- | --- | --- | --- |
| chk-1 weighted mean | 44.2797 (window 44.2297 to 44.3297) | 44.2 (44.15 to 44.25) | Passes; the windows overlap on 44.2297 to 44.25 |
| chk-1 pooled SD | 19.337 | 19.3 (19.25 to 19.35) | Passes |
| chk-2 race, pacemaker | Row sum 86,499 | Column total 86,499 | Gap 0 |
| chk-3 race, non-pacemaker | Row sum 28,553,954 | Column total 28,553,954 | Gap 0 |

Sibling conservation failures were checked before counting the race checks, as the protocol requires. Income quartile is the only other partition-type block in Table 1. In the pacemaker column the quartile counts sum to 86,495 against a column total of 86,499, a gap of 4. In the non-pacemaker column they sum to 28,552,796 against 28,553,954, a gap of 1,158. Under a sum-of-quartile denominator both gaps vanish, and the printed quartile percentages still reproduce. Under the protocol, a mismatch that disappears under another plausible denominator is not counted, so the income rows are reported here and left out of the checks. The Methods list the exclusions as missing age, sex, race and ethnicity, residence, and prior devices. Missing income is not among them.

A single-cell discrepancy was also found. The non-pacemaker income quartile 4 cell prints 25.5%, but its count of 6,991,757 over 28,553,954 gives 24.49%, which prints as 24.5. Changing 25.5 to 24.5 makes the four printed quartile percentages sum to 100.0 (26.6, 24.4, 24.5, 24.5). As printed, they sum to 101.0. This is recorded as a single-cell discrepancy and is not counted.

Rows run: 3 sealed checks and 56 printed percentage cells. Rows sealed: 3. Rows that were not sealed: 2 income-quartile rows (the sibling rule) and 1 percentage cell (the single-cell rule). Rows near a threshold: the non-pacemaker mean-age window is narrow, and chk-1 passes with a margin of 0.0797 against a tolerance of 0.10. The MI pacemaker cell (24.546%) sits 0.004 below the 24.55 boundary, and the income Q2 pacemaker cell (23.445%) sits 0.005 below 23.45. Both print at their nearest half unit as they should. Printed, derived and figure values are kept separate. Every value above is printed in Table 1 or the Results, or derived from those. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arithmetic path: printed column totals, race row sums, recomputed percentages and the three sealed checks. The income path is marked as not counted.

For the non-pacemaker income Q4 cell, the printed 25.5% over the 28,553,954 denominator requires a count between 7,266,981 and 7,295,535 (the 25.45% to 25.55% window). The printed count of 6,991,757 is 275,224 below the lower bound. The printed 24.5% requires a count between 6,981,442 and 7,009,996, and the printed count sits inside that window. The count and the other three quartile percentages therefore point to 24.5%, not 25.5%. For the income count gaps, a complete quartile set would need 4 more patients in the pacemaker column and 1,158 more in the non-pacemaker column. These are derived figures, not printed values. A single-digit change of +4 in one pacemaker quartile count would close the pacemaker gap. The printed percentages cannot distinguish that change from the printed value, so no cell is named. No single-digit or adjacent-digit change closes the 1,158 gap, because 1,158 is not a multiple of 9 and is not a single-digit multiple of a power of ten.

## Falsification Checks & Alternative Explanations

The most likely explanation for the income gaps is undisclosed missing income, which would not be surprising given that income is derived from a zip-code median. The paper does not say so. The percentages reproduce under the sum-of-quartile denominator, so the gap is consistent with an undisclosed exclusion. This is an alternative reading, not a finding. The race checks pass under the printed column totals, and that outcome does not depend on the income explanation. The Methods state the Hispanic-ethnicity rule that makes the race rows mutually exclusive, so the race sums are a valid conservation test.

The mean-age check could in principle fail if the total mean came from a different population. It does not fail: the two group rows and the printed total agree within rounding. Four printed confidence intervals were also compared with their geometric midpoints. The unadjusted AF hazard ratio of 11.64 (95% CI 11.48 to 11.81) has a geometric midpoint of 11.6438. The adjusted AF hazard ratio of 0.75 (CI 0.734 to 0.762) has a midpoint of 0.7479. The time-dependent hazard ratio of 1.25 (CI 1.240 to 1.269) has a midpoint of 1.2544. All three midpoints are consistent with their printed point estimates at two decimals. These comparisons are not counted: the adjusted and time-dependent intervals are narrow, and under the protocol their midpoint checks are containment-only. The unadjusted interval is not narrow, but it was left uncounted to keep the basis uniform across the hazard ratios.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on three sealed checks, all of which test Table 1 arithmetic: the race partition in each column and the overall mean and pooled SD. The audit does not evaluate the Cox model estimates, the p-values, the AF reversal, the cumulative lifestyle-exposure model, the sensitivity analyses reported in S2 and S3, the flow diagram in Figure 1, or the forest plot in Figure 2. The supplements were not retrieved. Because the protocol excludes the income discrepancies, a reader who applies the strict column totals would classify them as a finding; they are set out in full above so that reader can make that call. The verdict concerns arithmetic consistency only. Design, outcome coding, exposure ascertainment and residual confounding are outside the scope of a deterministic audit.
