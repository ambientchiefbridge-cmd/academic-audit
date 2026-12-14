# Audit Report: Prefrontal parvalbumin interneurons require juvenile social experience to establish adult social behavior.

- Work ID: `psyc-pmc7035248`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-020-14740-z`
- PMCID: `PMC7035248`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7035248, retrieved from the NCBI efetch endpoint (`pmc_pmc7035248`, jats_xml, SHA-256 `bad99ecd39fcb1a2c7be3f5a2f7e8d12686ddb066d901e825907e2dfe07162d0`). The editorial metadata in the cached XML give a received date of 2019-07-02, an accepted date of 2020-01-22, and a published date of 2020-02-21. The article reports fiber photometry, optogenetic and chemogenetic behavior experiments in male mice, whole-cell physiology, and juvenile social isolation experiments. The XML contains zero tables and seven figures. The statistics therefore appear only in the body text and in figure legends.

The desk precheck counted 14 NHST candidates in the text. Its leads file labeled three of them MINOR_NHST_DRIFT. This audit recomputed all 11 printed F and paired t statistics listed in the checks block, and it reports the remaining precheck candidates in the discrepancy table below. The four supplements counted by precheck were not available as audited text, so statistics that appear only in supplementary figures were not checked.

## Audited Claims & Verbatim Quotes

Each check takes one printed test statistic with its degrees of freedom and its printed p-value, and it compares the printed p with the p recomputed from the statistic. The verbatim source spans were extracted with `desk.py quote` and are stored in the checks block of `proof.json`. The statements checked are these:

- chk-1: photometry housing effect, `F(1,15) = 1.42, p = 0.25`.
- chk-2: chemogenetic suppression, drug effect on time in the social chamber, `F(1,8) = 4.39, p = 0.07`.
- chk-3: chemogenetic suppression, drug effect on interaction time per social chamber entry, `F(1,8) = 14.28, p = 0.005`.
- chk-4: chemogenetic suppression, drug effect on time in the open-field center, `F(1,7) = 0.21, p = 0.66`.
- chk-5: elevated-plus maze housing effect, `F(1,19) = 0.68, p = 0.42`.
- chk-6: reciprocal interaction test, nose-to-nose duration, `t = 3.14, df = 8`, printed p = 0.01.
- chk-7: reciprocal interaction test, approach duration, `t = 2.25, df = 8`, printed p = 0.05.
- chk-8: three-chamber test, social chamber entries, `t = 2.54, df = 10`, printed p = 0.03.
- chk-9: juvenile social isolation, social interaction after CNO, `t = 2.75, df = 11`, printed p = 0.02.
- chk-10: light-dark box, time in light, `t = 1.089, df = 8`, printed p = 0.31.
- chk-11: light-dark box, time in dark, `t = 1.16, df = 8`, printed p = 0.28.

All eleven statistics are printed in the main text or in figure legends. None is read from a figure image.

## Deterministic Forensic Verification

Recomputation used scipy 1.18.1. For an F statistic, the p-value is the upper tail of the F distribution at the printed df1 and df2. For a t statistic, the p-value is twice the upper tail of the t distribution at the printed df. Each printed statistic has a rounding half-width of half a unit in its last printed decimal. The recomputed p was evaluated at the statistic plus and minus that half-width. A check is consistent when the resulting p-range overlaps the rounding interval of the printed p. Every value in the table below is derived by this computation, except the printed statistic, df, and p.

| Check | Printed statistic | Recomputed p (point) | p-range from statistic rounding | Printed p interval | Consistent |
|---|---|---|---|---|---|
| chk-1 | F(1,15) = 1.42 | 0.2519 | 0.2511 to 0.2527 | [0.245, 0.255) | yes |
| chk-2 | F(1,8) = 4.39 | 0.0695 | 0.0693 to 0.0696 | [0.065, 0.075) | yes |
| chk-3 | F(1,8) = 14.28 | 0.0054 | 0.00539 to 0.00540 | [0.0045, 0.0055) | yes |
| chk-4 | F(1,7) = 0.21 | 0.6607 | 0.6570 to 0.6644 | [0.655, 0.665) | yes |
| chk-5 | F(1,19) = 0.68 | 0.4198 | 0.4181 to 0.4215 | [0.415, 0.425) | yes |
| chk-6 | t(8) = 3.14 | 0.0138 | 0.0137 to 0.0139 | [0.005, 0.015) | yes |
| chk-7 | t(8) = 2.25 | 0.0546 | 0.0541 to 0.0550 | [0.045, 0.055) | yes |
| chk-8 | t(10) = 2.54 | 0.0294 | 0.0291 to 0.0296 | [0.025, 0.035) | yes |
| chk-9 | t(11) = 2.75 | 0.0189 | 0.0187 to 0.0191 | [0.015, 0.025) | yes |
| chk-10 | t(8) = 1.089 | 0.3079 | 0.3077 to 0.3081 | [0.305, 0.315) | yes |
| chk-11 | t(8) = 1.16 | 0.2795 | 0.2776 to 0.2814 | [0.275, 0.285) | yes |

All eleven checks are consistent. Each is a substantive test statistic with printed degrees of freedom. The verdict is REPRODUCED_CLEAN with eleven substantive verified checks, against the minimum of two.

The following discrepancies were observed and are not counted as findings. Each either falls inside the rounding interval of the statistic or leaves the significance decision unchanged at alpha 0.05.

- F(2,15) = 9.57, p = 0.03 (housing by behavior interaction, photometry). The recomputed p is 0.0021. Both values are below 0.05, so the decision is unchanged.
- F(2,8) = 4.67, p = 0.02 (one-way repeated measures ANOVA, active bout). The recomputed p with the printed df2 of 8 is 0.0453, which rounds to 0.05. A three-level repeated-measures design with nine mice would give an error df of 16, and the recomputed p at df2 = 16 is 0.0253. The printed 0.02 matches neither df. The decision at alpha 0.05 is unchanged under both.
- F(1,40) = 9.36, p = 0.0035 (two-way mixed ANOVA, age factor). The recomputed p is 0.0040, which is 0.0005 above the printed value. The decision is unchanged.
- F(1,81) = 3.20, p = 0.07 (age by housing interaction). The recomputed p is 0.0774. The decision is unchanged, since both values are above 0.05.
- F(20,37) = 0.73, p = 0.7977 (age by current step, jSI cells). The recomputed p with the printed df is 0.7709, and with df2 = 40 it is 0.7725. The decision is unchanged.
- F(1,16) = 1,26, p = 0.28 (elevated-plus maze interaction). The printed value uses a decimal comma. F(1,16) = 1.26 recomputes to p = 0.2782, which matches the printed p. This is a single-cell typesetting issue.
- The two F(1,16) = 0.12 statements print p = 0.73 (housing) and p = 0.74 (drug). Both printed p values fall inside the p-range of 0.7283 to 0.7389 that rounding of the statistic allows, so they are consistent.
- The precheck label MINOR_NHST_DRIFT applied to F(1,16) = 0.04, p = 0.85, and F(1,16) = 0.12, p = 0.74. Both are consistent once the rounding of the statistic is included.

No cloned tuples were evaluated, because the paper has no tables. No whole-row duplication was found in the statistics reviewed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the check pipeline: printed statistic, recomputed p, rounding comparison, and verdict. No counterfactual defect is asserted. The sensitivity values below are derived from the printed statistics and their df.

For each printed test, the value of the statistic that would give a two-tailed p of exactly 0.05 was computed. For the approach test (chk-7), the two-tailed critical t at df = 8 is 2.306. The printed t of 2.25 lies 0.056 below it, and it gives p = 0.0546. For the nose-to-nose test (chk-6), the printed t of 3.14 lies above the critical value of 2.306 at the same df. For the social chamber test (chk-8), the critical t at df = 10 is 2.228, and the printed t of 2.54 lies above it. For the juvenile isolation test (chk-9), the critical t at df = 11 is 2.201, and the printed t of 2.75 lies above it.

For the F tests, the two-tailed critical value at alpha 0.05 is 5.318 for F(1,8), 4.543 for F(1,15), 5.591 for F(1,7), and 4.381 for F(1,19). The printed F of 4.39 for chk-2 lies 0.93 below its critical value, which is consistent with its printed p of 0.07. The printed F of 14.28 for chk-3 lies above its critical value. The light-dark box statistics, chk-10 and chk-11, lie well below the critical value for df = 8.

## Falsification Checks & Alternative Explanations

The methods statement used for the required falsification field is `All statistical tests were two-tailed.` The source text for this sentence was verified with `desk.py quote`. The statement is applied to every check. For F statistics the p-value is the upper tail, and the tails parameter was set to 2 to match the precheck configuration.

Several printed p-values do not match the printed df, as the discrepancy list shows. The alternative explanations that the paper leaves open are these. The first is a different denominator df. The methods state that some models were linear mixed models and that post hoc tests used difflsmeans, which estimates denominator df rather than setting them from the design. Estimated df would explain the F(2,8) and F(20,37) values without any defect in the printed statistic. The second is a multiple-comparison adjustment. The methods report Bonferroni-corrected post hoc tests, and a corrected p would be larger than the uncorrected p. The paper does not state which p values were corrected. The third is rounding of the statistic at the printed precision, which the rounding analysis above shows is enough to reconcile the two F(1,16) = 0.12 statements.

None of these alternatives is needed to explain the eleven verified checks, which match their printed p values without any adjustment.

## Limitations & Scope of Verdict

The verdict covers the eleven printed F and t statistics listed in the checks block, using the main text and figure legends present in the JATS XML. It does not cover the supplementary files, which the precheck counted as four supplements. Statistics printed only in supplementary figures were not checked.

Several reported values cannot be recomputed from the printed text. These include the Wilcoxon signed-rank p-values, which have no printed statistic, and p-values reported only as inequalities such as p < 0.0001. Mixed-model denominator df cannot be reproduced from the printed information. The claim that a decision is unchanged refers only to alpha 0.05 and to the significance labels the paper prints. No figure image was read for values, and no raw data were available.

The verdict is REPRODUCED_CLEAN for the scope above. It makes no statement about the biological interpretation, the experimental design, or whether the study conclusions follow from the data.
