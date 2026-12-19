# Audit Report: Health beliefs and lung cancer screening uptake among eligible Asian Americans in Philadelphia, Pennsylvania, United States.

- Work ID: `psyc-pmc13254566`
- Track: `psych-behavior`
- DOI: `10.1016/j.pmedr.2026.103521`
- PMCID: `PMC13254566`
- Journal: Preventive Medicine Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13254566` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13254566&retmode=xml` (SHA-256 recorded in source_snapshot.json)

The target is a pilot cluster-randomized study of 36 Asian American adults (20 intervention, 16 control) who were eligible for lung cancer screening (LCS). The study reports baseline sociodemographic characteristics (Table 1), LCS completion (Table 2), and LCS health-belief scale responses by completion status (Table 3). The audit scope covers the printed completion counts and the printed sociodemographic counts that can be recomputed from the JATS text.

## Audited Claims & Verbatim Quotes

The completion result is quoted from Table 2: "Lung Cancer Screening Status 0.40 Lung cancer screening completion 9 (45.0) 5 (31.3) Lung cancer screening non-completion 11 (55.0) 11 (68.8)". The table footnote states: "P-values obtained from Pearson's Chi-Squared Tests, and Independent T-Tests." The Results text states the same comparison as "(45% vs. 31.3%, p = 0.50)".

Table 1 gender counts are quoted as "Gender 0.15 Female 1 (5.0) 4 (25.0) Male 19 (95.0) 12 (75.0)". Table 1 insurance counts are quoted as "Insurance Status 0.26 Insured 14 (70.0) 14 (87.5) Uninsured 6 (30.0) 2 (12.5)". The group sizes are quoted from the Table 1 header as "Intervention Group N = 20 Control Group N = 16" and the total as "A total of 36 individuals were enrolled in the study".

## Deterministic Forensic Verification

Three contingency rows were run and all three were sealed as REPRODUCED_CLEAN. Each row reconciles printed counts against printed group sizes and printed percentages. Row totals and the total of 36 are printed values. Percentages were checked against counts and denominators with half-up rounding.

For the completion table, the 2x2 counts 9, 11, 5 and 11 reproduce 45.0, 55.0, 31.3 and 68.8 percent. The uncorrected Pearson chi-square gives p = 0.4004, which rounds to the printed 0.40 at two decimals. This row is the only row that tests a printed p value, and it uses the test named in the table footnote.

The gender row (1 and 19 of 20; 4 and 12 of 16) and the insurance row (14 and 6 of 20; 14 and 2 of 16) reproduce every printed percentage: 5.0, 95.0, 25.0, 75.0, 70.0, 30.0, 87.5 and 12.5. The printed block sums equal 20 and 16 for gender, insurance, employment, marital status and income. Each printed percentage in Table 1 was checked against its count and group size, and all of them reproduced.

Rows run: 3. Rows sealed: 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram summarizes which printed values were used. For the completion row, a change of one completer in either group would alter the printed percentage by about 5 points, so the printed percentages constrain the counts exactly. The chi-square p value is sensitive to the counts: moving one participant between cells changes p by a few hundredths, which is why the row uses the printed p value as its test.

## Falsification Checks & Alternative Explanations

The text's p = 0.50 for the same completion comparison matches Fisher exact (p = 0.5007), not the Pearson test named in the Table 2 footnote. Because the text does not name its test, this is treated as an alternative explanation and is not counted as a discrepancy against the table. Fisher's test is the usual choice when expected counts fall below five, and the expected count for the control-completed cell is 6.2, so the alternative is plausible.

The Table 1 gender p = 0.15 matches Fisher exact (0.149), not the footnoted Pearson test (0.085). Both values lie above 0.05, so the significance decision is unchanged. This is reported and not counted.

The Table 1 age p = 0.03 is consistent with a pooled Student t-test on the printed means, SDs and group sizes, which gives p = 0.035. Under rounding bounds of the printed means and SDs, the p value spans 0.031 to 0.040. The t statistic here is derived, not printed, so this row is not counted.

The intervention perceived-benefits mean of 18.2 in Table 2 is not reproduced exactly by the n-weighted mean of the Table 3 subgroups, which gives 18.12. The miss of 0.08 is below the 0.2-point threshold and is reported only.

The Table 3 subgroup means and SDs were not recomputed in this pass.

## Limitations & Scope of Verdict

The verdict covers three contingency rows on Table 1 and Table 2 and nothing else. The supplementary Table 1 was not read. Table 3 subgroup means were not recomputed. The p values for the baseline scale comparisons (perceived risk, benefits, barriers, self-efficacy) and for smoking intensity were not counted, because their test statistics are derived from printed summary values rather than printed. Several p values differ from their recomputed values but do not change a significance decision; these are listed here and not counted. Figures were not read. The verdict is limited to the printed arithmetic and makes no claim about the intervention effect, the study design, or the causal interpretation.
