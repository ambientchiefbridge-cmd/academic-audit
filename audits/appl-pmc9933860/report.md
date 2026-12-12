# Audit Report: Negative impact of daily screen use on inhibitory control network in preadolescence: A two-year follow-up study.

- Work ID: `appl-pmc9933860`
- Track: `applied-econ`
- DOI: `10.1016/j.dcn.2023.101218`
- PMCID: `PMC9933860`
- Journal: Developmental cognitive neuroscience

## Target Work & Canonical Source Anchors

This article analyses resting-state fronto-striatal connectivity and daily screen exposure in children from the Adolescent Brain Cognitive Development (ABCD) study. The analytic sample is 8324 children at the baseline year and 3891 children at a two-year follow-up, as stated in the Methods. The main results are a baseline correlation, group comparisons of high and low screen-activity proportion (SAP) groups at baseline and year 2, and a bootstrapped mediation model with reward sensitivity (BAS score) as the predictor. The article has no printed tables in the main text; its supplement (Tables S1, S2 and S4 and Supplemental Sections B, D, E and G, as cited in the text) was not available to the audit.

The canonical source anchor is the JATS XML record `pmc_pmc9933860` (`jats_xml`), listed in the scaffold with SHA-256 `9c51d73c4bb8f8b6ad727303b2b85be4889b1dd14ba7340217d682ba501d1e5f`. Every verbatim locator used by a check was produced by `desk.py quote` against that record.

## Audited Claims & Verbatim Quotes

The audit covered the printed test statistics, group sizes and p-values in the Results, the mediation estimates in Section 5.3, and the baseline demographic percentages in Section 2.1. Each row is identified by location and label; the verbatim locator for each is stored in `proof.json`.

- Section 5.1, baseline high-SAP against low-SAP groups: independent t-test with t(1571) = 3.043, printed p = 0.002, Cohen's d = 0.153, group sizes 785 and 788.
- Section 5.2, year-2 high-SAP against low-SAP groups: t(709) = 5.675, printed p below 0.001, Cohen's d = 0.427, group sizes 329 and 382.
- Section 5.3, year-2 mediation: indirect effect B = -6.920e-5 with SE = 1.504e-5 and printed p below 0.001; total effect B = -2.538e-4 with SE = 8.746e-5 and printed p = 0.004; the Results state that 27.27 percent of the total effect is explained.
- Section 5.3, baseline mediation: indirect effect B = -4.319e-5 with SE = 1.229e-5 and printed p below 0.001; total effect B = 2.569e-5 with SE = 7.196e-5 and printed p = 0.721.
- Section 2.1, baseline demographics: race shares of 76.99 percent White, 18.69 percent African American and 4.32 percent Others, in the same paragraph as the stated sample of 8324.

## Deterministic Forensic Verification

Seven checks were run. Six are `nhst` checks that recompute a two-sided p from a printed statistic and degrees of freedom, or from a printed coefficient divided by its standard error (z). One is a `contingency` check on the baseline race shares. Values marked derived were computed from the printed numbers.

The six `nhst` checks reproduce:

1. chk-t-baseline-sap-extremes: t(1571) = 3.043 gives p = 0.00238 (derived), which rounds to the printed 0.002. The stated group sizes give df 1571 and total 1573 (derived), which match the printed df.
2. chk-t-year2-sap-extremes: t(709) = 5.675 gives p of about 2.0e-8 (derived), consistent with the printed p below 0.001. Group sizes give df 709 and total 711 (derived).
3. chk-z-mediation-indirect-year2: z = -4.6011 (derived from B and SE), two-sided p 0.000004 (derived), consistent with the printed p below 0.001.
4. chk-z-mediation-total-year2: z = -2.9019 (derived), two-sided p 0.00371 (derived), which rounds to the printed 0.004.
5. chk-z-mediation-indirect-baseline: z = -3.5142 (derived), two-sided p 0.00044 (derived), consistent with the printed p below 0.001.
6. chk-z-mediation-total-baseline: z = 0.3570 (derived), two-sided p 0.72110 (derived), which rounds to the printed 0.721.

The printed 27.27 percent explained share also reproduces: 6.920e-5 divided by 2.538e-4 is 27.27 percent (derived). Cohen's d values match the printed t statistics and group sizes through d = t times the square root of (1/n1 + 1/n2), giving 0.1535 and 0.4269 (derived), which round to the printed 0.153 and 0.427.

One further check was run and is not counted. The baseline race shares are 76.99, 18.69 and 4.32 percent, which the text presents as the distribution of the sample of 8324 children. At denominator 8324 each share has exactly one admissible integer count, namely 6409, 1556 and 360 (derived). Those three counts sum to 8325, one more than the stated sample. On review this check was removed from the counted set, because it depends on the unverified premises that the three categories partition the sample and that the shares use the 8324 denominator; a one-person difference of this kind is readily explained by a different analytic sample.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The observation is a joint conflict among three printed shares and one printed sample size. Each rounded share has a narrow admissible range at N = 8324: White counts fall between 6408.23 and 6409.06, African American counts between 1555.34 and 1556.17, and Others counts between 359.18 and 360.01 (all derived from the rounding half-units). Each range contains exactly one integer, so the counts are forced to 6409, 1556 and 360, and the sum of 8325 is forced as well (derived). The rounding bounds therefore cannot absorb the one-person gap.

The same shares are reproduced by a partition of a different total. At N = 8326 the counts 6410, 1556 and 360 reproduce the shares and sum to 8326 (derived). At N = 8327 the counts 6411, 1556 and 360 reproduce them and sum to 8327 (derived). At N = 8325 no count reproduces the White share (derived). The printed shares are consistent with a sample of 8326 or 8327 children, and not with 8324.

For the test statistics, the rounding bounds are small relative to the printed p-values. The baseline t statistic lies within 3.0425 to 3.0435 at its printed precision (derived), giving p from 0.002377 to 0.002385 (derived), inside the printed 0.002 interval of 0.0015 to 0.0025 (derived). The four z statistics move by less than 0.005 under the rounding of their printed B and SE values (derived), and their p-values stay inside the printed rounding intervals (derived).

## Falsification Checks & Alternative Explanations

The race-share observation has three alternative explanations, none of which can be excluded, which is why it is not counted. First, the shares may come from a different analytic sample, for example one before a case was removed, or after one more case was added; the 8326 and 8327 partitions suggest this. The text does not state which. Second, the categories may not be exhaustive, for example if a category outside White, African American and Others was dropped from the sentence. The text lists the three categories as the full distribution, so this explanation would require an undisclosed category. Third, the percentages may use a denominator other than 8324. The sentence sits in the same paragraph as the 8324 sample size, which supports the 8324 denominator, but the supplement Table S1 was not available to confirm it.

The six `nhst` checks were tested against alternative procedures. The Methods state that permutation, robust and bootstrap procedures were used unless otherwise noted. The printed p-values, however, reproduce from the parametric t distribution and from the normal-theory z reference, and the Methods do not state which procedure produced each printed p. This does not change the reproduction result, but it is noted as a methods ambiguity.

Sex shares were also checked for internal feasibility. A female share of 49.65 percent has exactly one admissible count at N = 8324, namely 4133 (derived), so it creates no conflict with the sample size.

## Limitations & Scope of Verdict

The verdict is limited to the printed main text. The supplement (Tables S1, S2 and S4 and Supplemental Sections B, D, E and G) was not available. Participant-level ABCD data require data-access approval and were not used, so the correlations, Bayes factors and bootstrap intervals were not recomputed from data. The overall verdict is REPRODUCED_CLEAN on the six counted test-statistic checks. The race-share observation is not counted: it rests on a single sentence and on the assumption that the three categories partition the 8324-child sample.

The following discrepancies were observed but not counted as defects, because they are not expressible as a deterministic check in the kernel set used here:

- Section 2.1 states that 2075 samples (25 percent) were removed for missing activity data. Derived from the printed figures, 2075 is 24.93 percent of 8324 and 19.95 percent of 10399 (8324 plus 2075). The base for the 25 percent figure is not stated.
- The baseline correlation has a printed bootstrap 95 percent interval of [-0.0605, -0.0186]. A Fisher-z interval for r = -0.040 with n = 8324 gives [-0.0614, -0.0185] (derived). Bootstrap intervals need not match Fisher-z intervals, so this is not counted. For year 2, the printed interval is [-0.1231, -0.0635] and a Fisher-z interval with n = 3891 gives [-0.1244, -0.0621] (derived). The sample size used for the year-2 correlation is not printed, so 3891 is an assumption.
- The Bayes factors (13.10, 5.487, 428995.74, 439537.31, 0.349) cannot be recomputed from the printed values.
- The baseline group means (0.021 and 0.027) are rounded to three decimals. With the printed d of 0.153, the implied pooled standard deviation lies between 0.036 and 0.042 (derived).
- The Figure 1 legend gives the threshold as p < 0.055, which appears to be a typographical error for 0.05.
