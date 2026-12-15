# Audit Report: Perceived safety and mental health among Asian American women: Exploring the moderating role of loneliness and resilience.

- Work ID: `psyc-pmc12637940`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0317322`
- PMCID: `PMC12637940`
- Journal: PloS one

## Target Work & Canonical Source Anchors

This audit covers a cross-sectional online survey of 345 self-identified Asian or Asian American women who were 18 or older and resided in the US. The article was published in PloS one in 2025. Recruitment ran from August 15, 2022 to June 22, 2023. The canonical source is the PubMed Central JATS XML record `pmc_pmc12637940` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12637940&retmode=xml`, SHA-256 `2bc3080ceff7d158a21cbbbf3a6cf7ef841e950b196480a995da5cec40ba8da7`). The four result tables, the abstract, and the methods and results paragraphs were read from that record.

The outcomes are depression (PHQ-9, dichotomized at a total score of 10) and anxiety (GAD-7, dichotomized at 10). The exposures are perceived unsafety in public space, public transportation, and neighborhood, and four safety-related behavior changes, each coded yes or no. The moderators are loneliness (UCLA 3-item scale, dichotomized at a total above 6) and low resilience (Brief Resilience Scale, dichotomized at a score below 3).

The printed sample size is 349 in the Table 1 header and 345 in the Methods and the Table 2 header. This audit does not resolve that difference, and it is recorded under the falsification section rather than counted. Figure 1 is a plot of the loneliness interaction for the staying-away behavior and anxiety. No value was read off that figure image.

## Audited Claims & Verbatim Quotes

The claims that can be tested from printed numbers are these.

1. Feeling unsafe in public space is associated with higher odds of depression and anxiety. The abstract prints "aOR=2.37, 95%CI: 1.40, 4.02" for depression and "aOR=2.61, 95%CI: 1.56, 4.37" for anxiety.
2. Avoiding leaving home is associated with higher odds of depression and anxiety. The abstract prints "aOR=2.26, 95%CI: 1.37, 3.74" for depression, and Table 2 prints an aOR of 2.04 for anxiety.
3. Loneliness moderates the association between staying away from public spaces and anxiety. The results paragraph prints "The Wald chi-square statistic for this interaction term was 4.81 ( p = .028), indicating a significant moderation effect."
4. The Table 1 subgroup counts sum to the printed sample size, and the printed percentages reproduce from those counts. The resilience row prints "Low resilience 155 (44.4)" and "Normal/high resilience 194 (55.6)".

The verbatim source locators for each check are stored in `proof.json` and were generated with `desk.py quote`.

## Deterministic Forensic Verification

Seven substantive checks were run and sealed with a REPRODUCED_CLEAN claim. Each is listed below with the values printed in the paper and the values derived in this audit.

- chk-1 (nhst): a chi-square statistic of 4.81 with one degree of freedom gives a derived p of 0.02830. The printed p is .028. The values are consistent.
- chk-2 (nhst): a chi-square statistic of 3.61 with one degree of freedom gives a derived p of 0.05743. The printed p in Table 4 is .057. The values are consistent.
- chk-3 (log-ratio midpoint): the printed aOR of 2.37 sits on the log-scale midpoint of its printed 95% CI. That midpoint is 2.372 (derived), and the asymmetry is 0.004 in standard-error units (derived). The values are consistent.
- chk-4 (log-ratio midpoint): the printed aOR of 2.26 with CI 1.37 to 3.74 has a derived log-scale midpoint of 2.264 and an asymmetry of 0.006 (derived). The values are consistent.
- chk-5 (denominator conservation): the Table 1 education rows sum to 25 + 324 = 349 (derived), which equals the printed header n. The derived percentages are 7.16 and 92.84, which reproduce the printed 7.2 and 92.8.
- chk-6 (denominator conservation): the depression rows sum to 111 + 238 = 349 (derived). The derived percentages are 31.81 and 68.19, which reproduce the printed 31.8 and 68.2.
- chk-7 (denominator conservation): the resilience rows sum to 194 + 155 = 349 (derived). The derived percentages are 55.59 and 44.41, which reproduce the printed 55.6 and 44.4.

Rounding bounds were computed for every printed p-value in Tables 3 and 4. Each Wald statistic was treated as lying within plus or minus 0.005 of its printed two-decimal value, and the p-range was recomputed for each. All 28 printed p-values fall inside their derived ranges after allowing for the three-decimal rounding of p. For Table 2, the same procedure was applied to each aOR and both CI bounds. Thirteen of the 18 printed p-values fall inside their derived ranges. The remaining five print as .001 where the CI-implied p is below 0.0005. Those rows are discrepancies that are not counted, because each is significant under either value.

Of the seven checks, the two nhst checks and the two log-ratio checks use printed test statistics or printed confidence bounds, so they are not CI-containment-only checks. The three conservation checks use printed counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed tables to the recomputed statistics and then to the verdict. The verdict depends on arithmetic consistency at the printed denominator of 349.

The only interaction the text describes as significant is the anxiety interaction for staying away from public spaces by loneliness (chi-square 4.81). Its derived p is 0.0283. The critical chi-square value for one degree of freedom at alpha 0.05 is 3.8415 (derived), so the statistic would need to fall about 0.97 units lower for the printed decision to reverse. Under the rounding bound of plus or minus 0.005, the statistic stays above the critical value in every case, so the significance decision does not depend on rounding.

The row totals in Table 1 are not all 349. Sexual orientation sums to 344, language to 348, loneliness to 348, stay away from public spaces to 342, avoid leaving home to 340, accompany to 340, and avoid transportation to 324. Each printed percentage reproduces from its own row total (derived). Under a common denominator of 349, the same counts give different percentages. For example, 144 of 349 is 41.3 percent (derived), not the printed 42.4, and 213 of 349 is 61.0 percent (derived), not the printed 65.7. The printed percentages therefore fit the row totals and not the single header n.

## Falsification Checks & Alternative Explanations

The following discrepancies were seen but not counted as findings. Each either reproduces under another plausible denominator, is a single-cell disagreement contradicted by the table, or does not change a significance decision.

1. Sample size. The Table 1 header gives n = 349. The Methods and the Table 2 header give 345. Table 2 counts reproduce with 349 and not with 345: 100 of 349 is 28.7 percent (derived), and 100 of 345 is 29.0 percent (derived). The paper does not describe the four-participant difference.
2. Undisclosed row totals. The sexual-orientation counts sum to 344 and reproduce the printed 76.5 percent under that total (263 of 344, derived). The language counts sum to 348 and reproduce 70.4 percent (245 of 348, derived). The employment figure of 87.4 percent reproduces with 348 (304 of 348, derived) and not with 349 (304 of 349, derived 87.1). The Methods do not describe missing data or exclusions. An item-level missingness explanation is consistent with these totals.
3. Text versus table. The results paragraph prints 31.2 percent for moderate to severe depression. Table 1 prints 111 (31.8), and 111 of 349 is 31.8 percent (derived). The table value is used.
4. Text denominator. The results paragraph gives n = 342 for the behavior block and states that 42.4 percent refrained from leaving home. In 144 of 342 the percentage is 42.1 (derived). The printed 42.4 reproduces with the Table 1 row total of 340 (derived 42.35).
5. Unlabeled row. Table 1 contains "Anxiety 29 (43.3)" with no category label. The value 43.3 does not correspond to 29 of 349, which is 8.3 percent (derived). The row is not used in any check.
6. Table 3 footnote. The footnote describes the interaction as being between resilience and the listed variable, although Table 3 tests loneliness. The Table 4 footnote describes resilience correctly.
7. Rounded p-values in Table 2. Five rows print p as .001 where the CI-implied p is below 0.0005. The significance decision is unchanged in each.
8. Conditional odds ratios. The text and the Figure 1 note give conditional aORs of 4.77 for women without loneliness and 0.93 for women with loneliness. The cell counts for those strata are not printed, so the values cannot be recomputed.
9. Whole-row duplication. Tables 1 through 4 were inspected row by row. No two rows share an identical value tuple, and the Table 3 and Table 4 rows differ from one another.

Alternative explanations for the sealed claims are limited. The seven checks show that the printed statistics are arithmetically consistent with each other. They do not show how the models were specified beyond the printed covariates, and they do not establish the direction of any association.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the seven checks listed above. It rests on numbers printed in the four tables, the abstract, and the results and methods text of the PMC JATS record. No individual-level data, analysis code, or supplementary files were examined. The precheck reported two supplement entries, and neither was read. Figure 1 was not digitized.

Recomputed p-values for the Wald tests use the chi-square distribution with one degree of freedom, because each row tests a single interaction term. The aOR confidence intervals were checked on the log scale using the printed bounds and a normal approximation. Rounding bounds use half a unit in the last printed digit of each printed value.

The verdict does not address the adequacy of the models, the choice of cut-offs for the outcomes and moderators, the handling of missing data, or any causal reading of the associations. It tests internal arithmetic consistency at the printed denominators only.

Provenance of values: printed values come from the XML tables and text. Derived values, including log-scale midpoints, recomputed p-values, row totals, percentages under alternative denominators, critical values, and rounding ranges, were computed in this audit. No value was read off a figure image.
