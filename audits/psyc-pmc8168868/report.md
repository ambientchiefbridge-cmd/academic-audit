# Audit Report: Association of APOE ε4 genotype and lifestyle with cognitive function among Chinese adults aged 80 years and older: A cross-sectional study.

- Work ID: `psyc-pmc8168868`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1003597`
- PMCID: `PMC8168868`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- Work ID: `psyc-pmc8168868`; DOI `10.1371/journal.pmed.1003597`; PMCID `PMC8168868`; PLoS Medicine, 2021.
- `pmc_pmc8168868` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8168868&retmode=xml` (SHA-256: `06265e755c31daab90f8fd3c6fe42f52c321f0cbe5f21b9a8c4a6d03629fbda0`)

The paper is a cross-sectional analysis of the genetic substudy of the Chinese Longitudinal Healthy Longevity Survey (CLHLS), pooled from baseline surveys between 1998 and 2014. It reports 6,160 participants aged 80 or older after excluding 239 participants (133 without APOE genotyping, 51 without an MMSE score and, per the Results text, 59 without lifestyle data; the Methods text gives 55 for the lifestyle exclusions, see the verification section). Table 1 gives baseline characteristics by APOE epsilon-4 carrier status (1,076 carriers, 5,084 noncarriers). Table 2 gives single-factor logistic regression odds ratios for cognitive impairment (MMSE below 18). The cached source is the JATS XML body text; the abstract, supplements and the figure images were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the printed Table 1 counts and percentages (34 category rows, 102 printed cells, 14 blocks), the printed age and MMSE means and standard deviations, the cognitive-impairment count given in the Results text, and the healthy-lifestyle reduction in odds given in the Results and the Discussion. Table 2 odds ratios were run through the log-scale ratio check against their printed confidence intervals and P values; they are reported in the verification section but are not sealed.

Quote used for the Table 1 block containing the total-sample sex counts:

> Noncarrier N = 5,084 P value b Age, mean ± SD 90.1 ± 7.2 89.8 ± 7.0 90.8 ± 7.3 <0.001 Sex 0.028 Men 2,609 (42.3) 488 (45.4) 2,121 (41.7) Women 3,551 (57.6) 588 (54.6) 2,963 (58.3) Residence 0.91 Urban 2,126

Quote used for the age row:

> a Total sample N = 6,160 APOE ɛ4 genotype Carrier N = 1,076 Noncarrier N = 5,084 P value b Age, mean ± SD 90.1 ± 7.2 89.8 ± 7.0 90.8 ± 7.3 <0.001 Sex 0.028 Men 2,609 (42.3) 488 (45.4) 2,121 (41.7) Women 3,551

Quote used for the Results cognitive-impairment sentence:

> carriers (17.5%) and 5,084 APOE ε4 noncarriers (82.5%) with an average age of 90.1 ± 7.2 years, and among them, 1,267 (24.9%) had cognitive impairment. Participants with APOE ε4 genotype were more likely to be younger (mean age: 89.8 versus

Quotes used for the healthy-lifestyle reduction in odds:

> intermediate and healthy lifestyle were associated with 28% (95% CI: 16%, 38%, P < 0.001) and 55% (95% CI: 44%, 64%, P < 0.001) lower odds of cognitive impairment in the multivariable-adjusted model. In the

> impairment was 17% (95% CI: 1% to 30%) lower among those APOE ε4 noncarriers (versus carriers) and 52% lower among those with healthy (versus unhealthy) lifestyle after controlling for sociodemographic, disability, and a number

## Deterministic Forensic Verification

Rows run: 34 Table 1 category rows (102 printed cells), each checked for its count-to-denominator percentages; and every block checked for its row and column totals. Rows sealed: all rows are represented. Failing rows were sealed one check per row (or one margin check per block); passing rows were sealed together in one check per block. The sealed checks total 27: 15 FINDING_CONFIRMED checks and 12 REPRODUCED_CLEAN checks.

Values are labelled as follows. Printed values are the counts, percentages, means, SDs and P values as typeset in the JATS XML. Derived values are exact quotients or sums computed from printed counts or means, with half-even and half-up rounding both checked. No value was read from a figure image.

Failing checks (each sealed as FINDING_CONFIRMED with a severity tier):

- Sex, Men: T printed 42.3 vs derived 42.354 (half-even 42.4, half-up 42.4) (tier3_minor_rounding)
- Main occupation before age 60, Nonmanual: T printed 6.8 vs derived 6.136 (half-even 6.1, half-up 6.1) (tier2_table_arithmetic)
- Education, None (0): NC printed 69.7 vs derived 69.630 (half-even 69.6, half-up 69.6) (tier3_minor_rounding)
- Ethnicity, Han: T printed 93.1 vs derived 93.166 (half-even 93.2, half-up 93.2) (tier3_minor_rounding)
- Activity of daily living, Yes: C printed 23.4 vs derived 22.119 (half-even 22.1, half-up 22.1); NC printed 22.2 vs derived 23.407 (half-even 23.4, half-up 23.4) (tier2_table_arithmetic)
- Activity of daily living, No: C printed 76.6 vs derived 77.881 (half-even 77.9, half-up 77.9); NC printed 77.8 vs derived 76.593 (half-even 76.6, half-up 76.6) (tier2_table_arithmetic)
- Smoking, Current: C printed 17.5 vs derived 17.565 (half-even 17.6, half-up 17.6) (tier3_minor_rounding)
- Dietary pattern, Unfavorable: C printed 27.6 vs derived 27.138 (half-even 27.1, half-up 27.1) (tier2_table_arithmetic)
- Dietary pattern, Intermediate: T printed 41.5 vs derived 42.078 (half-even 42.1, half-up 42.1) (tier2_table_arithmetic)
- Education, margins: Ever row 1,833 vs printed 1,889; noncarrier column 5,028 vs printed 5,084 (tier2_table_arithmetic)
- Marital status, noncarrier column: 5,082 vs printed 5,084 (total column 6,158 vs 6,160) (tier2_table_arithmetic)
- Age, weighted mean: derived 90.625 vs printed 90.1; gap 0.525 vs max rounding gap 0.1 (tier2_table_arithmetic)
- Text, 1,267 cognitive-impairment count: text 1,267 vs Table 1 total 1,537 (text figure equals noncarrier count) (tier2_table_arithmetic)
- Text, healthy-lifestyle reduction: Results 55% vs Discussion 52% (gap 3 points, tolerance 1.0) (tier2_table_arithmetic)
- Text, exclusion flow: Results parts 133 + 51 + 59 = 243 vs printed total 239; Methods gives lifestyle exclusions as 55 (tier2_table_arithmetic)

Rounding for each failing percentage was tested with half-even and half-up rounding; both give the same printed value in every failing cell, so the result does not depend on rounding scheme. The Table 1 margin failures do not depend on rounding.

Rows that pass and sit near a rounding threshold: Sex, Women (57.6 total, reproduces); Residence, Urban and Rural (34.5 and 65.5 reproduce); Ethnicity, Others (6.8 reproduces); Smoking, Former and Never (14.0, 70.1 reproduce); Weight, all three rows. Table 2 rows were run through the log-ratio kernel with their printed CI and P (20 rows). That kernel tests whether the ratio sits at the log-scale centre of its interval and whether the interval and P value agree on significance at 0.05; no row fails either test, so none is sealed. The kernel does not compare exact P values. By a hand Wald calculation from the printed intervals, three printed P values are far from the implied ones: Never smoking, adjusted (OR 1.14, 0.90 to 1.43; printed 0.51, implied about 0.27); Never drinking, adjusted (OR 1.08, 0.86 to 1.37; printed 0.90, implied about 0.52); and Former physical activity, unadjusted (OR 1.13, 0.91 to 1.41; printed 0.71, implied about 0.27). All are non-significant either way. No test statistic or standard error is printed, so no kernel check can bind them.

Sibling-variable rule for the weighted-mean check: the age check was run with its only sibling continuous variable in Table 1, the MMSE score. MMSE reproduces: the weighted mean is 21.335 (derived) against 21.4 printed, a gap of 0.065, inside the 0.1 rounding allowance; it is sealed as REPRODUCED_CLEAN. Age fails (see above).

Pooled SD for age: the printed total SD of 7.2 is inside the feasible range of 7.206 to 7.310 implied by the subgroup SDs (derived). The SD is not the failing element.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain of printed values behind the failing checks: the printed count, the printed denominator, the derived percentage, and the printed value that does not match it. For the percentage checks the counterfactual is the printed value that would reproduce from the printed count and denominator: 42.4 for Men (total), 6.1 for Nonmanual (total), 69.6 for None (noncarriers), 93.2 for Han (total), 17.6 for Current smoking (carriers), 27.1 for Unfavorable diet (carriers), and 42.1 for Intermediate diet (total). For the two activity-of-daily-living rows the printed carrier and noncarrier values each match the other column's derived value, which is consistent with the two columns' values having been transposed; the paper does not state this, so it is reported as a pattern, not a cause.

For the weighted mean, the printed total age of 90.1 would need to lie between 90.525 and 90.725 to be consistent with the printed subgroup means and sizes; the derived weighted mean is 90.625.

For the count checks, the Education noncarrier Ever cell would need to be 1,544 (derived from the printed total 1,889 and carrier cell 345) to close the margin gap; 1,544 would give 30.4 percent, not the printed 29.3, so the printed percentage and the printed total cannot both be correct as printed. The Marital noncarrier cells would need a two-count change (1,128 to 1,130, or 3,954 to 3,956); both candidates leave the printed percentages unchanged.

For the text claims, the Results figure of 1,267 equals the printed noncarrier count and would give 20.6 percent of 6,160 if it were the total. The 55 and 52 percent reductions differ by 3 percentage points against a rounding tolerance of 1.0 point.

## Falsification Checks & Alternative Explanations

Benign alternatives tested for each FINDING_CONFIRMED check: (1) rounding scheme, half-even versus half-up, gives the same printed value in every failing cell; (2) another denominator: the paper prints one denominator per column (6,160, 1,076 and 5,084), and the 239 excluded participants are not in any printed table column, so no other printed denominator is plausible for a Table 1 column; (3) a different model or correction does not apply, since Table 1 percentages are descriptive and the footnote states that numbers shown are N (%) unless otherwise noted. The footnote also states that group comparisons use ANOVA and chi-squared tests; these tests do not alter a printed descriptive percentage.

For the age weighted mean, the alternative of a different analytic sample for the total is ruled out by the printed total n of 6,160 matching the subgroup n's. The Results text says the age comparison is between carriers and noncarriers, which is the same two subgroups.

For the Results-versus-Discussion reduction (55 versus 52 percent), the Discussion sentence does not name its model. The two values are compared as the multivariable-adjusted contrast because the Results sentence names that model and the Discussion describes the same covariate family. If the Discussion value comes from another model, this is a reporting inconsistency, not a like-for-like mismatch; the headline impact is therefore marked unclear.

Discrepancies seen and not sealed, with the reason:

- Table 2, Moderate drinking (OR 0.73, 95% CI 0.52 to 1.03, P = 0.081). The log-scale check with the printed CI and P passes at the printed two-decimal precision. A hand Wald calculation from the unrounded printed CI gives P of about 0.071. The result depends on the test (Wald, likelihood-ratio or other) and on the CI rounding, neither of which the paper states, so it is not sealed.
- Table 2, Body weight 38-50 kg, printed CI as '(0.54. 0.74)': a typographic period in the lower limit. The value is read as 0.54 and the check passes; it is noted, not sealed.
- Results, noncarrier reduction in odds: '17% lower odds (95% CI: 1% to 31%, P = 0.042)' against the Discussion's '17% (95% CI: 1% to 30%)'. The upper limit differs by 1 point, which is within the two-half-unit tolerance for integer-printed percentages (1.0), so it is a genuine non-finding.
- Figure 2 subgroup odds ratios (healthy versus unhealthy in noncarriers, OR 0.47): these appear only in the figure and in the text; no table value was available to test them, so they were not checked.
- Interaction P values in the Results (0.62 and 0.30) do not appear in any printed table and were not tested.

No sensitivity-analysis table in the supplements was fetched, so no supplement figure is relied on here.

## Limitations & Scope of Verdict

The verdict is limited to the printed Table 1 and Table 2 values, the printed age and MMSE means, and the two Results and Discussion sentences quoted above. Sixteen supplementary files are listed in the cached record; none was opened, so the sensitivity analyses reported in the text were not checked. The abstract was not used. Figure images were not read, so no value was taken from a figure. The Table 2 regression estimates were not re-estimated from data, which are not available here; they were checked only for internal consistency of the printed odds ratios with their printed confidence intervals and P values.

The findings are descriptive arithmetic and reporting-consistency failures. None of them changes the sign or significance of a reported Table 2 association. The Table 1 failures are a set of small percentage and count mismatches plus one weighted-mean mismatch in the age row; the 55-versus-52 percent sentence and the 1,267 sentence are text-level inconsistencies. Each finding is stated as printed, with its derived value and its tolerance, and no conclusion about the cause is drawn.
