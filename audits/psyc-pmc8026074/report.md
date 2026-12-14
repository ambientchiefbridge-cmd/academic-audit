# Audit Report: Experiences, impacts and mental health functioning during a COVID-19 outbreak and lockdown: Data from a diverse New York City sample of college students.

- Work ID: `psyc-pmc8026074`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0249768`
- PMCID: `PMC8026074`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8026074` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8026074&retmode=xml` (SHA-256: `09ac85d2b5cbb1929f7599a9a488c01b7830fbe8b4a18799102e78b10628adb0`)

The target is a 2021 PLoS ONE cross-sectional survey of college students in New York City, fielded online in May 2020 during the COVID-19 lockdown. The paper reports COVID-19 impacts by domain, by sex and by racial and ethnic group, together with mental health scores. The canonical source is the PMC JATS full text listed above. The analytical sample is stated as 909 students, both in the text and in the table captions. The methods state that the survey used a forced-response format and that there were no missing data.

The audit used four printed tables. Table 1 gives socio-demographic counts and percentages. Table 2 gives impact counts and percentages by sex and by racial and ethnic group, with mean and standard deviation rows. Table 3 gives the most commonly endorsed impacts for the total sample, women and men. Table 4 gives mental health mean scores and cut-off counts. The stated denominators are the printed values: N = 909 overall, 629 women and 280 men (from Table 1 and the Table 2 headers), and 124, 128, 249 and 344 for the White, Black, Asian and Hispanic/Latinx columns of Table 2.

## Audited Claims & Verbatim Quotes

The methods statement that governs the denominators is this: "Given the forced response format of the online survey, there were no missing data." The Table 1 caption states the sample as N = 909, and the Table 3 caption gives the same N and the split by sex. The audit tests whether the printed counts and percentages, and the printed sex-split percentages, agree with those stated denominators.

The claims tested were arithmetic claims. For Table 1, each block of mutually exclusive categories is expected to sum to 909, and each printed percentage is expected to equal its count over 909 when rounded to one decimal place. For Table 3, each sample percentage is expected to equal the weighted average of the women and men percentages, weighted by 629 and 280.

## Deterministic Forensic Verification

Five Table 1 blocks were checked with the contingency kernel: sex (2 categories), college enrollment (3), relationship status (3), living situation before COVID-19 (3) and employment status before COVID-19 (5). Each block was entered as a one-row table with a row total of 909 and each printed percentage as a reported percentage. All five returned REPRODUCED_CLEAN. The race and ethnicity block of Table 1 was not checked, because its footnote states that multiple answers were allowed, so its categories do not partition the sample.

Twenty-six Table 3 rows were checked with the subgroup weighted-mean kernel, using the women and men percentages as subgroup means weighted by 629 and 280, a total N of 909, and a total mean equal to the printed sample percentage. All twenty-six returned REPRODUCED_CLEAN. The largest absolute residual between the printed sample percentage and the weighted average was 0.080 points, which is inside the two-half-unit bound of 0.10 points that the kernel uses for one-decimal means.

Printed values used: all Table 1 counts and percentages, all Table 3 percentages, and the stated Ns (909, 629 and 280). Derived values: block totals, exact count-over-909 values, and weighted averages. No value was read off a figure image. Table 4 was not checked against a partition, because its entries are separate scales and cut-off counts rather than mutually exclusive categories.

Rounding bounds, derived: the largest absolute gap between a Table 1 printed percentage and its exact count-over-909 value was 0.044 points, inside the half-unit of 0.05 points.

Discrepancies seen but not counted.

1. Table 2 denominators. In Table 2, the printed percentages in the Total, Women, Men and Hispanic/Latinx columns reproduce on denominators that differ from the printed Ns. Of the 63 percentage cells in the nine count rows and seven columns, 35 do not reproduce on the printed Ns (909, 629, 280 and 344 for the Total, Women, Men and Hispanic/Latinx columns; the White, Black and Asian columns reproduce in every row). Under the alternative set 911, 630, 281 and 346, 0 of the 63 cells fail, so every one of the 35 failures on the printed Ns is resolved. The alternative Total and sex denominators sum consistently (630 plus 281 is 911). For example, 720 of 909 is printed as 79.0, while 720 of 911 is 79.03. The paper states 909 and states that there were no missing data, and it does not disclose the alternative denominators. Under the rule for mismatches that disappear under another denominator, this is not counted as a finding. It is the most consequential item in the audit and is flagged for the orchestrator.
2. Table 2 race columns. The Table 2 footnote states that the race and ethnicity categories were made mutually exclusive, and that the percentages may differ from Table 1. The White, Black and Asian columns are consistent with their own Ns, so this footnote does not explain the Hispanic/Latinx column, whose N in Table 2 (344) equals its Table 1 count.
3. Test statistics in the text. The precheck sampled ten reported t statistics with their p values. In four of them the recomputed two-sided p differs from the printed value by at most 0.0017, and none changes the significance decision at alpha 0.05. The one with the largest gap is t(301) = 0.58, printed as p = .564, where the recomputed value is 0.5623. This is a p mismatch that does not change the decision, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counted checks are arithmetic. A Table 1 block reproduces when the stated N of 909 is the denominator of every printed percentage and the counts sum to 909. A Table 3 row reproduces when the weighted average of the women and men percentages, using 629 and 280, is within the rounding tolerance of the printed sample value.

For the Table 2 discrepancy, the counterfactual is explicit. If the Total column were computed on 911 rather than 909, the printed 79.0 for work and employment would follow (720 over 911 is 79.03). If the Hispanic/Latinx column were computed on 346 rather than 344, the printed 82.7 would follow (286 over 346 is 82.66), whereas 286 over 344 is 83.14. The printed values therefore correspond to the alternative denominators. The paper does not state which set of denominators was used.

Sensitivity threshold, derived from the kernel tolerance. A row is flagged when the derived and printed values differ by more than 2 times the half-unit, which is 0.10 points for one-decimal values. The Table 3 residuals and the Table 1 gaps are both below that threshold. On the printed Ns, 35 of the 63 Table 2 cells fall outside their rounding interval, and 31 of those also differ from the exact value by more than the 0.10-point threshold. The alternative denominators reproduce every such cell, which is why the discrepancy is recorded here and not counted as a finding.

## Falsification Checks & Alternative Explanations

The verdict REPRODUCED_CLEAN requires a methods quote for each check, and the quote given above is used for all thirty-one checks. The checks were run on the printed values with no adjustment.

Alternative explanations for the Table 2 pattern were considered. A benign explanation would be a denominator that differs from the analytic sample, such as respondents who answered a particular item. The paper rules this out for the sample as a whole by stating that the forced-response format produced no missing data. The alternative set (911 and 630 and 281 and 346) is not described anywhere in the paper. A rounding explanation does not fit, because 35 cells fall outside the half-unit rounding interval of the printed denominators. A single-cell transcription error does not fit either: the failures are spread across the rows of the four columns (Total 8 of 9 rows, Women 9 of 9, Men 9 of 9, Hispanic/Latinx 9 of 9). Duplicated rows were checked: no two rows in Table 2 or Table 3 are identical, so no cloned-tuple concern was raised.

The text's ten sampled t tests are consistent with their p values to within rounding in six cases, and the four rounding-edge cases do not change any decision. No falsification check beyond the methods quote was required for REPRODUCED_CLEAN, and no finding was reached.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of Table 1 blocks and the sex-split conservation of Table 3. It does not test the mean and standard deviation rows of Table 2, the mean scores in Table 4, the regression or correlation results, or the race and ethnicity block of Table 1, which allows multiple answers. The mental health cut-off counts in Table 4 were not partitioned and were not checked.

The underlying survey responses, the survey instrument, and any supplementary files were not available in this audit, so the audit cannot determine whether the Table 2 denominators reflect an undisclosed analytic choice or a reporting error. The verdict is limited to the counted checks, and the Table 2 discrepancy is recorded for review and is not counted as a finding.
