# Audit Report: Macro and micro sleep architecture and cognitive performance in older adults.

- Work ID: `psyc-pmc9881675`
- Track: `psych-behavior`
- DOI: `10.1038/s41562-020-00964-y`
- PMCID: `PMC9881675`
- Journal: Nature human behaviour

## Target Work & Canonical Source Anchors

- `pmc_pmc9881675` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9881675&retmode=xml` (SHA-256: `bd74236b7572ef865675acd6059578ee6f5a072a113118abb9f538eb716e4d3a`)

The paper analyses whole-night EEG sleep metrics against cognitive tests in two cohorts: the Multi-Ethnic Study of Atherosclerosis (MESA, analytic n = 1,595) and the Osteoporotic Fractures in Men Study (MrOS, analytic n = 2,224). The analytic total of 3,819 equals the sum of the two cohort sizes (1,595 + 2,224 = 3,819). Table 1 reports 13 metrics that passed the MESA discovery threshold (p < 0.05/(155 x 2), printed as 1.6 x 10^-4), 11 of which replicated in MrOS at p < 0.05/3. Table 2 reports 39 metrics that passed the MrOS discovery threshold (p < 0.05/(155 x 3), 1.1 x 10^-4), 20 of which replicated in MESA at p < 0.05/2. Both tables together name 23 unique metrics, which matches the count in the Results text. A correction notice dated 2020-12-16 is listed for this record in the prior-scrutiny field of the proof file; its text was not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that all statistics are regression coefficients (b) and p values from multiple linear regressions that always include baseline covariates. Four claims were checked against the printed numbers and are sealed in `proof.json`:

1. Table 1 (MESA discovery, DSCT) and Table 2 (MESA replication, DSCT) both print the SWR (N2 and N3) association as -0.11 (95% CI -0.16 to -0.072). The verbatim table text is quoted in the proof file under check C01.
2. Table 2 (MrOS discovery, Trails B*) and Table 1 (MrOS replication, Trails B*) both print the same association as -0.11 (95% CI -0.15 to -0.068). Check C02.
3. Results: "of whom 759 (48%) were male" in the MESA analytic sample of 1,595. Check C03.
4. Results: "Of the 32 significant metrics ... 30 (94%) were nominally significant in MrOS". Check C04.

The methods statement quoted in each check's falsification field is: "Unless otherwise explicitly noted, all statistics are regression coefficients ( b ) and corresponding significance values ( p ) from multiple linear regressions, always including". The covariate set named in the same sentence is age, sex (MESA only), race/ethnicity and collection site.

## Deterministic Forensic Verification

Substantive checks sealed: 4 (two `claim_consistency` matched checks, two `contingency` percentage checks). All four reproduce exactly, so the verdict is REPRODUCED_CLEAN. The sealed checks cover only what the printed numbers allow.

Computed results, not sealed as checks:

- Coefficient containment. Across Tables 1 and 2 there are 101 printed coefficient and interval cells (25 in Table 1, 76 in Table 2). In every cell the printed estimate lies inside its printed 95% CI with the printed sign: 101 of 101 pass. The 37 estimate-versus-CI leads from the lead scanner are of one kind: the scanner reads the estimate without its printed minus sign, so the estimate appears to lie outside a CI that it does lie inside (for example, the printed "-0.11 (-0.16,-0.072)" is read as 0.11 against a negative interval). None of them is a finding.
- Cross-table agreement. Sixteen metric and cohort pairs appear in both tables (eight MESA DSCT cells and eight MrOS Trails B* cells). All sixteen match exactly in estimate, both CI bounds and printed p. Two were sealed as C01 and C02; the other fourteen were computed and not sealed as separate checks.
- Threshold and replication logic. All 13 Table 1 discovery rows have p below 1.6 x 10^-4. All 11 Table 1 rows flagged as replicated have MrOS p below 0.0167 and the same sign as MESA. All 20 Table 2 rows flagged as replicated have MESA p below 0.025 and the same sign. All 39 Table 2 discovery rows have p below 1.08 x 10^-4. Of the 17 Table 2 metrics not flagged as replicated (after the two subjective measures absent from MESA are removed), 7 have a nominal MESA p below 0.05, which matches the Table 2 caption. The count of 23 unique metrics is reproduced as the union of the 11 Table 1 and 20 Table 2 replicated rows minus 8 overlaps (11 + 20 - 8 = 23).
- Percentages. 759/1,595 = 47.59%, which rounds to the printed 48%. 30/32 = 93.75%, which rounds to the printed 94%. Both are sealed.
- Sample total. 1,595 + 2,224 = 3,819, matching the Abstract. This is a count-only sum and was not sealed.
- Unit conversions. 1/1.24 s = 0.806 Hz (printed 0.81 Hz) and 1/1.28 s = 0.781 Hz (printed 0.78 Hz). These are computed conversions and were not sealed.
- Bonferroni thresholds. 0.05/310 = 1.61 x 10^-4 and 0.05/465 = 1.08 x 10^-4, consistent with the printed 1.6 x 10^-4 and 1.1 x 10^-4.

Checks run and not sealed:

- SO duration coefficient b = -0.68 (95% CI -1.0 to -0.35), p = 8 x 10^-5. The CI implies a standard error between about 0.15 and 0.18. Across rounding bounds the implied two-sided normal p lies between 6.4 x 10^-6 and 1.7 x 10^-4, so the printed p is inside the range. No failure.
- Pearson correlation r = 0.33 (95% CI 0.29 to 0.38) in MESA. The Fisher interval for n = 1,595 is 0.286 to 0.373, and no sample size between 945 and 1,595 reproduces both printed bounds. The paper does not state the interval method for these partial correlations, so this is not deterministic and is listed as unsealed.
- Pearson correlation r = 0.32 (95% CI 0.28 to 0.36) in MrOS. The Fisher interval for n = 2,224 is 0.282 to 0.357, which rounds to the printed bounds. This reproduces, but the sample size and method for the adjusted correlation are not printed, so it is not sealed.
- Pearson correlation r = 0.947 (95% CI 0.942 to 0.952) between SO duration and the slow/delta ratio. The Fisher interval reproduces at n between about 1,493 and 1,599. The n for this correlation is not printed, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two sealed coefficient comparisons, with the value printed in each table, and the two sealed percentage comparisons, with the printed count, denominator and percentage. The matched comparisons use a combined tolerance of 0.01, which is two half-units of the printed 2-decimal coefficients. Every pair matched exactly, so the tolerance was not needed. The percentage checks use a half-unit of the printed 0-decimal percentage. The exact value 759/1,595 = 47.59% lies inside [47.5, 48.5), so the printed 48% holds. The exact value 30/32 = 93.75% lies inside [93.5, 94.5), so the printed 94% holds. A printed 50% for the first count would fall outside the window (exact 47.59%), and the kernel reports that as a percentage mismatch, so the check has power to fail.

No value that would change a verdict was found. For the regression coefficients, the sensitivity question is whether an alternative standard error reproduces the printed p. That cannot be settled because no standard errors or test statistics are printed.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the two tables might report different models for the same cohort. Table 1 names the baseline covariate model, and Table 2 does not state its model. The Results sentence quoted above applies the baseline model to all statistics unless noted, and Table 2 notes no exception. The matched checks therefore use the same adjustment label on both sides. If Table 2 used a different model, the two matched comparisons would be comparing different quantities, and a match would not test the same estimate.

Alternative explanation 2: the percentages might use a different denominator. For the 759 male participants, the denominator is taken from the same sentence that prints 1,595, the MESA analytic sample. For the 30 metrics, the denominator is the 32 significant metrics named in the same sentence. A different denominator, such as the number of metrics passing the omnibus test, would produce different percentages. The printed values match the stated denominators, so no denominator change was needed to reproduce them.

Alternative explanation 3: the estimate-versus-CI leads could be real. They are not. All 101 printed cells contain the printed estimate inside its printed CI with the same sign, so the leads come from the scanner's sign handling.

Not sealed, with reasons:

- Regression p values and CIs in Tables 1 and 2 cannot be tested against each other. The kernel checks coefficient p values only from a printed test statistic or a printed standard error. The paper prints neither, so no deterministic test is available. Containment alone is not a substantive check.
- Correlation CIs (r = 0.33 in MESA, r = 0.947 in MESA) depend on a sample size and interval method the paper does not state. Listed as unsealed.
- Lasso sample sizes (MESA 945, MrOS 1,571) and the counts of metrics surviving the augmented covariate model (10 of 23 in MESA, 22 of 23 in MrOS) depend on listwise deletion and model choices that are not printed in the main text. Not testable from the cached source.
- Percentages in the Results text that refer to Supplementary Table 6 (80%, 52%, 76%, 41%, and the 5% and 20% type I error figures) refer to data not in the cached source. Not tested.
- Figures and the omnibus empirical p values (for example p = 0.0002 and p = 5 x 10^-5) depend on a permutation procedure whose output is not reproducible from the printed text. Not tested.

## Limitations & Scope of Verdict

The verdict covers four sealed checks: two cross-table matches of a single coefficient and two percentage reproductions. It does not cover the regression statistics as a whole. The paper prints coefficients, confidence intervals and p values but no standard errors or test statistics, so the p values cannot be recomputed from the printed values. The supplementary tables, supplementary methods and supplementary data were not in the cached source, and their content was not checked. The permutation-based omnibus tests and the Lasso selections depend on data that are not printed. The correction notice listed in the prior-scrutiny field was not retrieved. Sealed counts: 4 substantive checks run and sealed; 0 failing checks; 0 findings. Rows checked but not sealed: 101 coefficient cells for containment, 14 cross-table pairs, and 4 computed threshold groups. Nothing in this report asserts a finding.
