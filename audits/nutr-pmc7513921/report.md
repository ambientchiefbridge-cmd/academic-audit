# Audit Report: The Disproportionate Burden of the COVID-19 Pandemic Among Pregnant Black Women.

- Work ID: `nutr-pmc7513921`
- Track: `nutrition-epi`
- DOI: `10.1016/j.psychres.2020.113475`
- PMCID: `PMC7513921`
- Journal: Psychiatry research

## Target Work & Canonical Source Anchors

- `pmc_pmc7513921` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7513921&retmode=xml` (SHA-256: `46be39d37ecdfdb3c67e52f427266ff996ec0cdf729a0b92be81d392ab99091e`)

The target is a 2020 online survey of pregnant women in the Philadelphia region during a two-week stay-at-home mandate. It reports COVID-19 risk exposure, general and pregnancy-specific worries, and anxiety and depression screening by race. The analysed sample is 787 women (216 Black, 571 White); the abstract reports 913 women including 126 in an Other group. Tables 1 and 2 describe the 787. The canonical source is the full-text JATS XML listed above; no other source was used.

## Audited Claims & Verbatim Quotes

The audit covers 55 printed tests. Fifteen are starred Wald statistics in Tables 3 and 4, where the footnotes define one star as "p ≤ .05," two as "p ≤ .01," and three as "p ≤ .001". The other 40 are the test statistics in Tables 1 and 2: 6 tests in Table 1 (t and chi-square), 14 chi-square and Wald tests in Table 2, and 20 t and F tests in Table 2. Each test is one row of the examination inventory. A verbatim example from the Table 1 maternal age row is "t (785)=10.07, p <.001". Each test is tied to its row window from the source, and each window contains the statistic, the degrees of freedom and the printed p value.

The percentages in Tables 1 and 2 are checked by arithmetic, not by the kernel. The Results and Discussion also contain a prevalence sentence about the full sample (anxiety 11.1 percent, depression 9.9 percent). It is compared with the Table 2 totals (11.8 and 10.2 percent) and left unsealed, as explained below.

## Deterministic Forensic Verification

- Tests sealed: 55 (Table 1: 6; Table 2 chi-square and Wald: 14; Table 2 t and F: 20; Tables 3 and 4 starred Wald: 15). 52 reproduce and 3 do not.
- `T3-DEP-AGE`: Table 3, depression model, maternal age. Wald 6.20 with one degree of freedom gives p = 0.0128. The printed two stars mean p ≤ .01. One star fits.
- `T4-DEP-AGE`: Table 4, depression model, maternal age. Wald 6.75 gives p = 0.0094. The printed three stars mean p ≤ .001. Two stars fit.
- `T4-ANX-PAR`: Table 4, anxiety model, parity. Wald 4.43 gives p = 0.0353. The printed two stars mean p ≤ .01. One star fits.
- Point matches in Tables 1 and 2: 33 of 40 recomputed p values equal the printed value at the printed decimals.
- Rounding-only matches: 7 (T2-TEST-CHI, T2-TEST-W, T2-TPOS-W, T2-ANX-CHI, T2-DEP-W, CUR-F, EXP-F). For these the recomputed p falls outside the printed decimals, but the printed p is reachable by rounding the statistic to two decimals.
- Significance decisions at alpha 0.05 agree with the recomputed p for every test with a printed equals sign. The three overstated stars also stay below 0.05.
- Percentage identities: for the 10 percentage rows, the printed Total column differs from the weighted average of the Black and White columns by at most 0.055 points; the rounding bound is 0.10.
- Race split: 216 of 787 is 27.4 percent and 571 of 787 is 72.6 percent, matching the printed values.
- Examination inventory: 61 items, of which 52 are passing checks, 3 are discrepancies and 6 are unsealed or explained rows.

Rows not sealed, with reasons:

- The abstract sample counts (913, 216, 571, 126) are consistent with each other; the abstract has no test statistic, so no check was run.
- The Results and Discussion sentence on the full sample (11.1 percent anxiety, 9.9 percent depression) does not conflict with Table 2, because the two describe different samples. The abstract gives the survey sample as 913 women, including 126 in an Other group, and Table 2 is headed Total Sample (N=787), which is the Black and White women only. 101 of 913 gives 11.06 percent and 90 of 913 gives 9.86 percent, which round to the text values; 93 of 787 gives 11.82 percent and 80 of 787 gives 10.17 percent, which round to Table 2.
- Table 3, depression model, married or living with partner: Wald 10.43 gives p = 0.00124, marked with three stars. This rounds to .001 at the three decimals the paper uses, so it is within rounding.
- The other Table 3 and 4 cells were checked by arithmetic. No unstarred Wald reaches p of .05, each odds ratio, confidence interval and Wald agree within rounding, and the starred B values are consistent with B divided by SE once rounding is allowed for.
- Supplemental Tables S.2 to S.4 were not retrieved and were not examined.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed statistic to the recomputed p value for all 55 tests. For the three overstated stars, the Wald value would have to be at least 6.63 for p ≤ .01 and 10.83 for p ≤ .001; the printed values are 6.20, 4.43 and 6.75. Reading the t tests one-tailed would halve each two-sided p value; 0 non-significant t tests would become significant at 0.05 under that reading.

A Bonferroni correction over the ten worry rows in each family (alpha 0.005 per test) removes significance for 3 t tests (SELF-T, UNK-T, CUR-T) and 5 covariate F tests (UNK-F, FIN-F, BIRTH-F, PREN-F, ACC-F). The remaining tests keep their printed significance.

The rounding band is the second sensitivity check: for each of the rounding-only rows, the printed p is reachable by a statistic within half a unit of its last printed digit.

## Falsification Checks & Alternative Explanations

- Methods text for the chi-square rows is the sentence "using chi-square tests to establish whether risk exposure differed by race". For the Wald and covariate F rows, the sentence is "logistic regression models and analysis of covariance to examine". For the t tests, the only description found in the source is the table header "t-test"; no separate Methods sentence was located.
- Degrees of freedom: the t statistics carry df 785, which equals 787 minus 2, consistent with a two-group comparison in the analysed sample. The covariate F tests carry df 780, which equals 787 minus 7, consistent with seven model parameters. These are consistency checks, not confirmations of the model.
- The Wald rows for anxiety and depression print no degrees of freedom. One degree of freedom is inferred for a single-parameter Wald test, the same as the chi-square rows in those tables.
- Degrees of freedom for the starred Wald tests: each row prints one odds ratio, so the test has one degree of freedom, and Table 2 prints one for its Wald tests. The printed odds ratios and confidence intervals give matching Wald values. More degrees of freedom would only raise p.
- Rounding of the Wald statistic was allowed for in all three discrepancies and does not bring p to the printed star level.
- Full-sample prevalence pair: the text values reproduce with the 913-woman survey sample named in the abstract, and the Table 2 values reproduce with its 787.

## Limitations & Scope of Verdict

The verdict covers the printed statistics and percentages in Tables 1 and 2 and the starred Wald tests in Tables 3 and 4. The three findings are overstated significance levels for covariates. They do not change which effects are significant at .05, and they do not touch the race comparisons. No raw data were available, and the percentages are printed without counts, so the chi-square statistics could not be rebuilt from the underlying cell counts. The supplement was not examined. The rounding band assumes statistics reported to two decimals. The verdict is about arithmetic consistency of the printed numbers; it does not judge the study design, the measures, or the conclusions.

