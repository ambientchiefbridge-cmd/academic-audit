# Audit Report: Diet and physical activity in multiple sclerosis: associations with quality of life and disability by disease duration.

- Work ID: `psyc-pmc13683478`
- Track: `psych-behavior`
- DOI: `10.1007/s10072-026-09352-2`
- PMCID: `PMC13683478`
- Journal: Neurological sciences : official journal of the Italian Neurological Society and of the Italian Society of Clinical Neurophysiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13683478` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13683478&retmode=xml` (SHA-256: `17023b18ec1ca9fad873f8d920a1a8c28387a21891b8508440a1a98252edb3f4`)

The target is a 2026 cross-sectional study in Neurological Sciences by Nag, Yu, Roman, Vaglio-Garro, and Schmidt. It analyses self-reported baseline survey data from the REAL MS study, with 1,083 people with multiple sclerosis split by time since diagnosis: 285 with a diagnosis of five years or less, and 798 with more than five years. Lifestyle exposures are diet, supplements, wellness activities, and physical activity measured with the Godin-Shephard questionnaire. Outcomes are Neuro-QoL domain T-scores and ambulatory disability from the PDDS. The JATS full text is the canonical source. The editorial metadata in the JATS record gives received 2026-02-09, accepted 2026-08-18, and published 2026-10-20.

Table 2 and the running text are present in the JATS XML, so their printed values were read from the XML. Tables 4, 5, and 6 are not present as text in the XML; their cells exist only as table images in the PMC media set. Figure 1 is also an image. Those images were not retrieved for this audit, so no value from Tables 4 to 6 or Figure 1 is used in any check. The only Figure 1 value used is the interaction ratio in its caption, which is printed text.

## Audited Claims & Verbatim Quotes

The checks cover the sample-size reconciliations in Table 2 for physical activity and MS phenotype, in both duration groups. The text states the group sizes as 285 and 798 and reports that 26.3 percent and 73.7 percent of participants fall in each group, which matches 285 and 798 out of 1,083. The methods state that baseline characteristics were "summarised by MS duration group (≤ 5-years and > 5-years) using means (standard deviation) for continuous variables and numbers (percentages) for categorical variables."

The second audited claim is the interaction prevalence ratio for very active physical activity and moderate ambulatory disability. The Figure 1 caption, as printed text, gives "PR interaction = 3.06; 95% CI: 1.34-7.00; P interaction = 0.008." This is the only ratio with a printed confidence interval and p-value in the running text that could be checked without the table images.

The paper's stated primary objective is whether lifestyle associations with QoL differ by disease duration. The checks here do not test that objective. They test whether the baseline counts and one interaction ratio are arithmetically consistent with the printed values.

## Deterministic Forensic Verification

Rows run: 5. The verdict is REPRODUCED_CLEAN on five substantive checks, each of which was run through the kernel at seal time.

- chk-1, supplement_conservation (denominator_conservation), physical activity, five years or less. Subgroup counts 82, 46, and 157 sum to 285, the stated group size, with no declared missing data. The printed percentages 29, 16, and 55 reproduce from those counts (28.77, 16.14, and 55.09 before rounding). Verdict: REPRODUCED_CLEAN.
- chk-2, supplement_conservation, physical activity, more than five years. Subgroup counts 287, 184, and 327 sum to 798. The printed percentages 36, 23, and 41 reproduce (35.97, 23.06, and 40.98 before rounding). Verdict: REPRODUCED_CLEAN.
- chk-3, supplement_conservation, MS phenotype, five years or less. Counts 226 and 59 sum to 285. The printed 79 and 21 reproduce (79.30 and 20.70). Verdict: REPRODUCED_CLEAN.
- chk-4, supplement_conservation, MS phenotype, more than five years. Counts 504 and 294 sum to 798. The printed 63 and 37 reproduce (63.16 and 36.84). Verdict: REPRODUCED_CLEAN.
- chk-5, table_ratio_and_subgroup (log_ratio_ci_midpoint), PR 3.06 with CI 1.34 to 7.00 and reported p = 0.008. The log-scale midpoint is the square root of 1.34 times 7.00, which is 3.0627 and rounds to 3.06. The log-scale standard error is 0.42175, which gives z = 2.6518 and a two-sided p of 0.00801, which rounds to 0.008. Verdict: REPRODUCED_CLEAN.

Near threshold. The printed percentages closest to a rounding boundary are 79.30 and 20.70 in chk-3, each 0.20 from the nearest boundary (79.5 and 20.5). The chk-5 midpoint 3.0627 sits 0.0027 above the printed 3.06, well inside the rounding band of 3.055 to 3.065.

Discrepancies seen but not counted, and kept out of the checks list. In each case the printed percentages reproduce under a denominator other than the stated group size, which the paper does not disclose:

- Table 2, university degree (five years or less): 198 (70) and 87 (30) over 285 give 69.47 and 30.53, printed as 70 and 30. The miss is 0.03, below the 0.2-point threshold.
- Table 2, wellness rows (mind, mind-body, body, other activities): counts sum to 257 in the five-years-or-less group and 672 in the other group, not 285 and 798. About 28 and 126 participants are unaccounted for. These rows are in the complete-data inclusion list the paper gives.
- Table 2, symptoms before diagnosis: 260 (five years or less) and 735 (more than five years) against 285 and 798.
- Table 2, household income: 183 and 375 participants reproduce the printed percentages, not 285 and 798. About 102 and 423 participants are unaccounted for.
- Table 2, employment: 284 (five years or less) and 788 (more than five years) against 285 and 798.
- Table 2, disability (more than five years): 299, 326, and 172 sum to 797, not 798. The printed 38 reproduces with 797 (37.52) but not with 798 (37.47).
- Table 2, sex (more than five years): 178 and 617 sum to 795, not 798. The printed 78 reproduces with 795 (77.6) but not with 798 (77.3).
- Table 2, country of birth (more than five years): 705 and 92 sum to 797. The printed 89 and 12 both reproduce only with a denominator of 794 to 796.
- Table 2, BMI (more than five years): 350, 227, and 216 sum to 793, not 798.

The rows for anti-inflammatory diet, low-saturated-fat diet, low-carbohydrate diet, other diet, vitamin D, and omega-3 also sum to the stated group sizes in both groups and reproduce their printed percentages in hand recomputation. They were not entered as checks in this bundle. Sex, disability, BMI, and employment pass in one group and fail in the other, so the passing split was not counted for those rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the conservation checks the counterfactual is the stated group size. The physical-activity and phenotype counts in the five-years-or-less group reproduce their printed percentages at denominators from 283 to 287 for physical activity and 285 to 287 for phenotype. The printed percentages in the more-than-five-years group reproduce at denominators from 788 to 807 for physical activity and 794 to 805 for phenotype. A change of one to three participants in the denominator therefore cannot move any printed percentage across a rounding boundary for the four checked rows, and the conclusion does not depend on which exact denominator the authors used within those bands.

For the interaction ratio, the sensitivity is set by the printed limits. Across the rounding band of the printed ratio (3.055 to 3.065), the implied two-sided p runs from 0.00791 to 0.00810, which rounds to 0.008 in every case. Holding the ratio at 3.06 and moving the printed lower limit between 1.335 and 1.345, the implied p runs from 0.00786 to 0.00815, which also rounds to 0.008. Moving the printed upper limit between 6.995 and 7.005 gives p between 0.00798 and 0.00803. The conclusion that the printed p equals 0.008 at three decimals holds across these ranges.

No value in this section is read from a figure. The ratio check uses the text of the Figure 1 caption, which is printed text.

## Falsification Checks & Alternative Explanations

The methods describe the baseline table as counts and percentages, so the stated group sizes should equal the sum of their cells. The checks test that directly. An alternative explanation for the discrepancies is missing data, which would be consistent with item non-response. The paper states that participants were restricted to those with complete data for date of diagnosis, diet, wellness, physical activity, QoL, and ambulatory disability. It states no missing-data rule for sex, country of birth, income, employment, BMI, or symptoms before diagnosis. Undisclosed missingness in the wellness rows therefore contradicts a stated inclusion rule, while the demographic rows are not covered by any stated rule.

Under the brief's rules a mismatch that disappears under another plausible denominator the paper does not disclose is not counted as a finding. That is the status of every row in the discrepancy list. The rows that pass were counted only where both duration groups pass.

For the ratio, a different interval construction could in principle produce a different p. The log-scale symmetric construction reproduces the printed interval and the printed p to three decimals, so a different construction is not needed to explain the printed values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on five substantive checks: four count-sum reconciliations and one interaction ratio. It says nothing about the regression coefficients in Tables 4 to 6, which were not read because they are available only as table images. Table 3 means and standard deviations were not checked, because no test statistic is printed beside them, and the significance stars in Table 3 cannot be reproduced without the underlying statistics. Figure 1 values were not read from the image, and the disease-duration interaction tests in Tables 4 to 6 were not recomputed.

The verdict does not assess the causal reading, the exploratory framing, or the Bonferroni thresholds. The thresholds printed in the Table 4 to 6 footers (0.0125 for four physical outcomes, 0.007 for seven mental outcomes, and 0.025 for two social outcomes) match the outcome counts the text names, but they were not tested against any value.

The discrepancy list above is reported for the reviewer and is not counted. The supplementary material was not analysed. The verdict is limited to the JATS text and the figure caption as published.
