# Audit Report: E-cigarettes use among university students in Jordan: Perception and related knowledge

- Work ID: `educ-pmc8719738`
- Track: see `proof.json` (`work_meta`)
- PMCID: `PMC8719738`

## Target Work & Canonical Source Anchors

- `pmc_pmc8719738` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8719738&retmode=xml` (cached JATS XML used as the only source)

The article is a cross-sectional online questionnaire study of 1,259 university students in Jordan, conducted from October 2020 to January 2021. It reports demographic characteristics (Table 1), smoking habits including e-cigarette use (Table 2), perception items cross-tabulated by e-cigarette smoking status with chi-square p-values (Table 3), and binary logistic regression odds ratios for knowledge (Table 4). The Methods state that univariate analysis used the chi-square test. Supplementary files were not downloaded and were not audited.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages, group totals and p-values in Tables 1 to 4, and the figures in the Abstract and Results. The sources used for the checks include the gender and university rows ("Female 880 (70.2) Male 373 (29.8)" and "Government 1041 (83.2) Private 210 (16.8)"), the educational program and college rows, and the perception items. For example, the "less common" item reads "Agree 700 (64.9) 101 (57.4) Disagree/neutral 379 (35.1) 75 (42.6)" with a printed p of 0.055. The Methods sentence "Univariate analysis was performed using Chi square test" is the methods quote used in every check.

The Abstract states that "A total of 1259 university students were included", that "54.9%" were aged 18 to 20, that "two thirds were females (70%)", and that "83.2%" studied in public universities. The Results also state "Approximately, 11% of participants reported e-cigarettes use." The first four figures agree with Table 1 when recomputed. The 11% figure is discussed in the falsification section.

## Deterministic Forensic Verification

Nine kernel checks were sealed as REPRODUCED_CLEAN. All nine reproduce, and none fails. Four are one-column reconciliations of Table 1 two-group blocks (gender, university, educational program, college). Five are the 2 by 2 perception items in Table 3, each with four column percentages, two column totals and a chi-square p-value.

Table 1 blocks. Gender: 880 / 1,253 = 70.23 (printed 70.2), 373 / 1,253 = 29.77 (printed 29.8). University: 1,041 / 1,251 = 83.21 (83.2), 210 / 1,251 = 16.79 (16.8). Program: 1,140 / 1,237 = 92.16 (92.2), 97 / 1,237 = 7.84 (7.8). College: 794 / 1,246 = 63.72 (63.7), 452 / 1,246 = 36.28 (36.3). The denominators are the sums of the printed group counts. They are block totals, not the sample of 1,259, so each block's non-response is implied by the printed counts and is not stated in the paper.

Table 3 items. The column totals differ by item, and the paper prints no n for each item. The "No" column totals are 1,083 (less dangerous), 1,079 (less addictive), 1,080 (aerosol), 1,079 (less common) and 1,081 (cessation). The "Yes/ex-smoker" column totals are 175 for two items (less dangerous and aerosol) and 176 for three items. The printed percentages reproduce on these block totals in every cell. For example, 88 / 175 = 50.29 (printed 50.3) and 87 / 175 = 49.71 (printed 49.7). On the group total of 176 the same cells would give 50.0 and 49.4, which do not match the printed values. The 175 totals therefore reflect one unstated non-response in those two items, and the percentages are consistent with that block total. This is not a discrepancy.

Chi-square p-values. Recomputed uncorrected Pearson chi-square p-values, from the printed counts, are below 0.001 for the first three items and for the cessation item, and 0.0552 for the "less common" item. The printed value 0.055 matches only the uncorrected statistic. The Yates-corrected value is 0.0669 and the Fisher exact value is 0.0626, so the printed p-value is consistent with the uncorrected chi-square test named in the Methods.

Table 4 odds ratios were not sealed as substantive checks. Each odds ratio has a printed 95% interval and no standard error, so the kernel tests containment only. By hand, the geometric midpoint of each interval reproduces the printed odds ratio within rounding (male 1.238 against 1.238; medical 1.710 against 1.7095; conventional smoker 1.496 against 1.4955; ex-smoker 0.883 against 0.8830). Wald-type p-values recomputed from the log-scale interval width give 0.132 (male), below 0.001 (medical, z = 4.14), 0.040 (conventional smoker, z = 2.05) and 0.653 (ex-smoker). Each matches the printed value. These are approximations and are not sealed.

Rows not sealed. Eight blocks have three answer groups: Table 1 age, residency and study year; Table 2 conventional cigarette status, e-cigarette status, years of use, frequency and session length. The binder accepts exactly two operands, so a three-group denominator cannot be bound. Each printed percentage was recomputed by hand on the block sum (for example 688 / 1,254 = 54.86, printed 54.9; 1,083 / 1,259 = 86.02, printed 86; 79 / 132 = 59.85, printed 59.8). All reproduce.

Counts reproduced in these tables: 1,259 respondents (Table 2 e-cigarette groups, 1,083 + 132 + 44, and the caption). The Table 1 age block sums to 1,254, and the gender block to 1,253. These differences are not explained in the paper and are not treated as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No discrepancy was found, so there is no counterfactual. The sensitivity of the verdict to the denominators was checked. For each two-group block and each Table 3 item, the printed percentage reproduces on the block sum and not on a larger total. The Table 3 "Yes/ex-smoker" column reproduces on 175 for two items and on 176 for three items, so the verdict depends on each item's own block total rather than on one common denominator. Rounding bounds: for a printed one-decimal percentage, the implied count range is about ±0.05 percentage points of the block total, so each reproduced value lies within rounding of its own block. No printed percentage lies outside that range.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for an apparent mismatch in these tables is an unstated non-response that changes the denominator. This was tested row by row, and it explains the 175 and 176 totals in Table 3 and the 1,251 to 1,254 totals in Table 1. It cannot be tested for the three-group blocks in this pass, because those denominators cannot be bound, but each printed percentage reproduces on its own block sum, which is the only denominator consistent with all three printed values.

The Abstract's "approximately 11%" is not checked as a kernel comparison, because the claim is not matched to one table cell. Table 2 prints 132 current e-cigarette users (10.5%) and 44 former users (3.5%). The Abstract figure of 11% matches the current-user percentage only after rounding up to the nearest whole number, and it does not match the combined 14.0%. The paper does not state which population the 11% describes, so the statement is recorded as inconclusive rather than as a discrepancy.

The chi-square test is the test named in the Methods. The uncorrected statistic reproduces the printed 0.055, and the Yates and Fisher variants do not. The reproduction depends on the uncorrected test, which the Methods imply by naming the chi-square test without a correction.

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages, group totals and chi-square p-values that the gates could bind, and the figures in the Abstract and Results that are compared with Table 1. It does not evaluate the questionnaire design, the sampling of students, the knowledge score, the logistic model specification, or the interpretation in the Discussion. It does not test the Table 4 odds ratios as substantive checks, and it does not test the eight three-group blocks as kernel checks.

Supplementary files were not downloaded and were not audited. The source text was taken from the cached JATS XML. The table layout in the XML was read as printed. Where Table 3 prints a percentage as an integer (for example 16 and 84 for the cessation item), it was bound as printed and reproduces at zero decimals.
