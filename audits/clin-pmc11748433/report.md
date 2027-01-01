# Audit Report: Recruitment of Young Gay, Bisexual, and Other Men Who Have Sex With Men for a Web-Based HPV Vaccination Intervention

- Work ID: `clin-pmc11748433`
- Track: `clinical-psych`
- DOI: `10.2196/64668`
- PMCID: `PMC11748433`
- Journal: Journal of Medical Internet Research

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC11748433 (`pmc_pmc11748433`). The paper reports baseline characteristics, retention and engagement for 1227 young men randomized into a web-based HPV vaccination trial, grouped by recruitment source: social media (n=403), dating app (n=683), and other online sources (n=141). The printed statistics are in Table 1 (percentages, chi-square statistics and P values, and summary means), Table 2 (standardized regression coefficients), Figure 1 (retention, no printed values checked), and the Results text. The source lists no supplementary file. The trial registration (NCT04032106) is not compared here, because the paper does not present a registered primary outcome as its result.

## Audited Claims & Verbatim Quotes

Table 1 prints a count and a percentage for each cell. The percentage in the Gay row for social media reads, in the verified quote, "Gay 296 (73.5) 449 (65.7) 70 (49.7)". The same row's other-source percentage is 49.7, and the South region row for social media reads "South 136 (33.8) 245 (35.9) 48 (34)". The Non-Hispanic Black row for dating apps reads "Non-Hispanic Black 30 (7.4) 85 (12.5) 14 (9.9)". The Results text reads that participants recruited via social media were more likely than those recruited via dating apps to complete follow-up surveys, with odds ratios in the range 1.52-2.09 (abstract) and "OR 2.09, 95% CI 1.32-3.30", "OR 1.52, 95% CI 1.15-2.00", and "OR 1.66, 95% CI 1.26-2.19".

The Methods state: "Reported test statistics and P values are from Pearson chi-square test for categorical variables and 1-way ANOVA (analysis of variance) for continuous variables." The same footnote says "Totals may not equal N=1227 due to missing data."

## Deterministic Forensic Verification

Every printed percentage in Table 1 was recomputed as the printed count divided by the column header n (403, 683 or 141), rounded half-up to the printed decimals. Of 102 cells, 98 reproduce and 4 do not. The four failing cells are:

- Region, South, social media: 136/403 = 33.747, printed 33.8. Rounded to one decimal, the count gives 33.7.
- Sexual identity, gay, social media: 296/403 = 73.449, printed 73.5. Rounded, the count gives 73.4.
- Sexual identity, gay, other sources: 70/141 = 49.645, printed 49.7. Rounded, the count gives 49.6.
- Race or ethnicity, non-Hispanic Black, dating app: 85/683 = 12.445, printed 12.5. Rounded, the count gives 12.4.

Each failing cell misses the rounding rule by about one tenth of a point. Each block's counts sum exactly to the header n, so all four are tested against the printed denominators.

The chi-square statistics and P values were recomputed with Pearson's test on the printed counts (13 tables). Twelve of the 13 printed chi-square statistics reproduce at their printed precision, and all five printed P values reproduce. The exception is the Device type statistic: the printed 175.9 does not match the recomputed 175.07 from the printed counts (df 4). The paper prints P < .001, which holds under either value, so no decision changes. The kernel checks P values rather than chi-square statistics, so this mismatch is reported here but not sealed as a check.

The overall T2 retention figure does not reproduce. The text prints "90% for the T2 survey (n=1001), 70% for the T3 survey (n=858), and 69% for the T4 survey (n=842)". On N = 1227, which the Figure 1 caption gives for survey retention, 858 is 69.9% and 842 is 68.6%, and both round to the printed values. 1001 is 81.6%, not 90%. This is sealed as a finding.

The three odds ratios were tested with the log-midpoint rule on their printed intervals. The geometric midpoints are 2.087 for OR 2.09 (1.32-3.30), 1.517 for OR 1.52 (1.15-2.00), and 1.661 for OR 1.66 (1.26-2.19). Each rounds to the printed ratio.

Counts in the checks: 13 contingency checks pass (10 full Table 1 blocks, and 3 blocks restricted to their reproducing rows). Four contingency checks fail: one per failing Table 1 row (the gay row carries two failing cells) and one for the T2 retention sentence. Three odds-ratio checks pass. The total sealed is 20 checks, 4 of them failing. Counted after the final seal from the checks list that the verifier prints.

The text percentages were also recomputed against their counts. Each of the following reproduces: 52.8% (648 of 1227), 64.4% (790), 69% (847), 66.4% (815), 79.4% (974), 54.3% (666), 32.8% (403), 55.7% (683), 11.5% (141), 70% (858) and 69% (842) for the T3 and T4 surveys, and the device percentages for 660, 318, 85, 81, 17 and 55.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The denominators were tested in the order the audit requires: the header n first, then the sum of the block, then the overall N. In these blocks the sum of each block equals its header n, so the header n is the denominator that applies. Where a smaller denominator d could reproduce a printed value, d was tested against the other cells in the same column.

- South region, social media: only d = 402 reproduces the printed 33.8 (136/402 = 33.83). Under d = 402 the Northeast social-media cell (90) gives 22.4, not the printed 22.3, so d = 402 is excluded.
- Non-Hispanic Black, dating app: denominators 678 to 682 reproduce 12.5. Each one is excluded by at least one other cell in the same column.
- Gay, social media and other sources: no denominator up to the header n reproduces 73.5 or 49.7. The nearest values are 73.4 (296/403) and 49.6 (70/141).

For the Device type chi-square, changing the social-media smartphone count from 318 to 311 would reproduce the printed 175.9 (recomputed 175.87). That change would make the printed 78.9% wrong, since 311/403 = 77.2%. The printed counts and percentages are therefore consistent with each other, and the chi-square statistic is the only value in that block that does not reproduce from them.

For T2 retention, a 90% share of 1227 needs a count from 1099 to 1110 (derived). The printed T2 group rates (94% for social media and 87% for dating apps) also imply an overall rate near 90%, so the count of 1001 is the value that stands out. The odds ratio for T2 is printed separately and is not computed from this count.

The four Table 1 percentage misses are each about one tenth of a point. None changes a reported group comparison, and the P values are unchanged because each was reproduced from its own block of counts.

## Falsification Checks & Alternative Explanations

The footnote "Totals may not equal N=1227 due to missing data" could in principle allow a smaller denominator. It does not for the failing cells. Each block that contains a failing cell sums exactly to its printed column n, so no missing responses are hidden in those blocks. The denominator tests are in the previous section. All four printed values would also follow from rounding twice, first to two decimals and then to one (33.747 to 33.75 to 33.8). The paper states no such rule, and single rounding fits the other 98 cells.

For T2 retention, the alternative is a base smaller than 1227. A base between 1107 and 1118 would give 90%. The paper prints no such number, the "missing data" footnote belongs to Table 1, and the Methods say participants "were categorized as having either completed the survey or not completed the survey", which leaves no missing category. The T3 and T4 figures use 1227.

Several text statements could not be sealed as checks, and are listed here with their printed numbers.

- Concealment of sexual orientation: the printed F is 0.4 with P = .53. The printed means (2.5, 2.7, 2.5), SDs (1.2, 1.2, 1.1) and group sizes give a one-way F of about 4.3 (df 2 and 1224). Allowing each printed mean and SD to move by half a unit gives a range of 0.99 to 10.5, which excludes 0.4. A one-degree-of-freedom test would give P = .53, so the printed P matches a different test from the one the Methods describe. No kernel check takes summary statistics, so this is reported without a sealed check.
- The P values of three ANOVA rows do not match a three-group test. With 2 and 1224 df (derived), F = 3.9 gives P = .020 (printed .048), F = 0.4 gives .67 (printed .53) and F = 2.8 gives .061 (printed .10). All three printed values match a numerator df of 1. The paper prints no df, so the kernel input cannot be bound to a printed number and the rows are unsealed. For disclosure the decision at .05 is the same either way.
- Connectedness, disclosure and eHealth literacy F statistics are consistent with their summary statistics at the rounding bounds, and are not sealed for the same reason.
- Table 2 coefficients have no standard errors, so they support only containment checks. The overall mean of 2.83 minutes and the overall log-in mean of 4.94 lie inside the range of the group means, but the group sizes within the 815 intervention participants are not printed, so no weighted-mean check is possible.

Trial registration was not compared, as noted above.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the cached JATS source: Table 1, the odds-ratio sentences, the Methods statement of the tests, and the text percentages listed above. Figure 1 was not read for values, and Table 2 was checked only for containment. The four failing Table 1 percentages are minor rounding findings, and the T2 retention percentage is a larger arithmetic one. None changes a reported group comparison or a P value decision. The unsealed discrepancies, the Device chi-square value, the Concealment F statistic and the three ANOVA P values, are reported above with their computed values and the reason they are not sealed.

The verdict does not speak to the trial's conduct, the validity of the recruitment approach, or any claim outside the printed numbers.
