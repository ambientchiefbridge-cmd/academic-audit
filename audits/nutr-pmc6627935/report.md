# Audit Report: Dietary Inflammatory Index and Sleep Quality in Southern Italian Adults

- Work ID: `nutr-pmc6627935`
- Track: `nutrition-epi` (subfield: Epidemiology)
- DOI: `10.3390/nu11061324`
- PMCID: `PMC6627935`
- Journal: Nutrients (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6627935` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6627935&retmode=xml` (SHA-256: `fa6c13e3c790e801bd846ca23a96a31dfd91cca263e7a3caaecb2b9353dcecf2`)

The target is a cross-sectional analysis of baseline data from the MEAL cohort in Catania, Italy. The Methods state that a random sample of 2,044 adults was recruited and that, after excluding 107 participants with unreliable dietary intakes, 1,936 individuals were analyzed. Participants are grouped by quartile of the Dietary Inflammatory Index (DII). The audit used the cached JATS full text as the only source. No registry, supplement, or code repository is attached to this paper, so no external source check was run.

## Audited Claims & Verbatim Quotes

Table 2 reports adequate sleep quality as "Adequate sleep quality, n (%) 357 (72.6) 339 (66.5) 340 (68.4) 278 (63.6) 0.03", and sleep duration as ">7 h 296 (60.2) 316 (62.0) 292 (58.8) 260 (59.5)" with a p-value of 0.71. Table 1 reports "Men, n (%) 174 (35.4) 235 (46.1) 214 (43.1) 181 (41.4) 0.006" and age groups with "<30 95 (19.4) 85 (16.7) 81 (16.1) 89 (20.5)" and a p-value below 0.001.

Table 4 reports the highest-quartile odds ratio for adequate sleep quality in the fully adjusted model as "0.49 (0.31, 0.78)", and the 1-SD increment as "0.73 (0.61, 0.88)". The Results text reports the same two values, and the Abstract reports the 0.49 value. The Methods state that "differences between groups were tested using a Chi-squared test or a Student's t-test, respectively".

## Deterministic Forensic Verification

Six checks were run. All six reproduce.

1. Sleep duration (chk-1). The four duration categories sum to the quartile totals 492, 510, 497 and 437, which sum to 1,936. All sixteen printed percentages reproduce to one decimal. The chi-square statistic is 6.31 with p = 0.708, which rounds to the printed 0.71.
2. Adequate sleep quality (chk-2). The not-adequate row is derived as quartile total minus adequate count, giving 135, 171, 157 and 159. The chi-square statistic is 9.12 with p = 0.0278, which rounds to the printed 0.03. All four printed percentages reproduce.
3. Sex (chk-3). The men row reproduces its four percentages on the quartile totals, and the female complement is derived. The chi-square statistic is 12.52 with p = 0.0058, which rounds to the printed 0.006.
4. Age groups (chk-4). Using the age-row column sums 489, 510, 502 and 435, all sixteen printed percentages reproduce, and the chi-square statistic is 32.64 with p = 0.00015, consistent with the printed p below 0.001. The column sums differ from the quartile totals used in checks 1 to 3, which is reported below as a discrepancy.
5. Odds ratio, highest quartile, adequate sleep, Model 3 (chk-5). The geometric midpoint of the printed interval is sqrt(0.31 x 0.78) = 0.4917, which rounds to the printed 0.49.
6. Odds ratio, 1-SD increment, adequate sleep, Model 3 (chk-6). The geometric midpoint is sqrt(0.61 x 0.88) = 0.7327, which rounds to the printed 0.73.

Values in this section are of three kinds. Counts, printed percentages, printed p-value cells, and the odds ratios with intervals are printed in the paper. Column totals, complement rows, chi-square statistics, recomputed p-values, and geometric midpoints are derived. Where a complement row was derived, it is marked above. No value in this audit was read off a figure image. As a broader sweep, the log-scale midpoint test was also run on all 96 odds ratio and interval cells of Table 4 (four quartile columns plus one increment column across three models for six outcomes), and none was flagged. Those 96 results are derived and are not counted as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the verdict. For each contingency check the printed counts and quartile denominators are used to recompute row totals and percentages, and then the chi-square p-value. For each odds ratio check the printed estimate and interval are used to recompute the geometric midpoint. In every check the recomputed value falls within the rounding interval of the printed value.

Sensitivity to the denominator was tested for the age row. Dividing the under-30 count of 95 by the quartile total of 492 gives 19.3 percent against a printed 19.4, while dividing by the age-row total of 489 gives 19.4 percent. The printed age percentages therefore reproduce on 489 and not on the 492 or 497 totals used by the other rows, which is the basis of the discrepancy below.

## Falsification Checks & Alternative Explanations

- Test variant. The Methods name chi-square tests for categorical variables. The printed p-values for checks 1 to 4 reproduce under that test, so an alternative test is not needed to explain them.
- Rounding. All printed percentages and odds ratios reproduce inside their rounding intervals. The tolerance for a one-decimal percentage is half a unit in the first decimal.
- Denominators. Checks 1, 2, 3 and 4 use column totals derived from printed counts, and the derived complement rows are stated above.
- Symmetry test. The odds ratio checks test only log-scale symmetry of the printed interval. They do not verify the regression estimate, and a symmetric interval is compatible with more than one estimate.

Discrepancies recorded but not counted:

- Quartile totals differ across Table 1 rows. The sex, smoking, alcohol and education rows and the sleep rows of Table 2 use quartile totals 492, 510, 497 and 437. The age-group row uses 489, 510, 502 and 435, which sum to the same 1,936 but distribute participants differently. The age row sums to the full study total of 1,936, so it covers the same participants, and the third quartile would need 502 participants for the age row and 497 for the other rows, which cannot both hold for a single quartile. No missing-data footnote explains it, and the Methods do not describe variable-specific samples. This may reflect a data-processing difference, but it cannot be resolved from the printed text.
- Undisclosed missing responses in Table 1. Weight status totals are 457, 470, 457 and 414, occupational level totals are 417, 437, 428 and 376, and physical activity totals are 436, 440, 450 and 402. The missing counts implied against the 492, 510, 497 and 437 quartile totals are 138 for weight status, 278 for occupational level and 208 for physical activity. The printed p-values reproduce on these per-row totals (for example occupational level p = 0.00075 against a printed 0.001, weight status p = 0.013 against a printed 0.01, physical activity p = 0.150 against a printed 0.15), but no footnote states that data are missing.
- Exclusion arithmetic. The Methods describe a random sample of 2,044 participants, of whom 107 were excluded, which gives 1,937, while the Methods and all tables state 1,936. The one-participant difference is not explained.

## Limitations & Scope of Verdict

This audit covers the printed counts in Tables 1 and 2, the printed odds ratios in Table 4, and the chi-square recomputation for four comparisons. The individual-level data, the SPSS analysis output, the Pittsburgh Sleep Quality Index scoring, and the DII calculation were not available in the cached source. The Table 3 mean DII values and their Student's t-test p-values were not counted as a check, because the total DII mean and the group sizes are not printed. A derived Student's t from the adequate and inadequate counts gives t = 3.72 and p = 0.0002, which is consistent with the printed p below 0.001, but the group sizes are derived and the value is reported only for context.

The verdict REPRODUCED_CLEAN is scoped to the arithmetic that could be checked from printed values. The discrepancies above are not findings. Each could result from a data-processing difference, an undisclosed missing-data pattern, or a typographical issue, and the printed text does not resolve them. They are recorded so that a reader can check them against the full article and the authors' data.
