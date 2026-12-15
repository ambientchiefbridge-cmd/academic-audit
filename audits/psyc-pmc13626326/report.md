# Audit Report: Is there a correlation between levels of incapability and athletic identity?

- Work ID: `psyc-pmc13626326`
- DOI: `10.1371/journal.pone.0359550`
- PMCID: `PMC13626326`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

The target is a 2026 PLoS One article on athletic identity, capability (PROMIS Physical Function CAT), pain intensity, unhelpful thoughts and feelings of distress about sensations, among 135 adults seeing a sports-medicine specialist. The canonical source is the PMC JATS XML record `pmc_pmc13626326` (`jats_xml`, SHA-256 `c50116b7ebe4949b4fd5da2273fae762c9145d7c23d449a0cdc9852f6e93a5f0`). The paper has three printed tables and no figures. Table 1 gives demographics with counts and percentages, Table 2 gives bivariate correlations and group-level p values, and Table 3 gives four exploratory k-means clusters with group sizes and means.

The Methods state that the analyses used Excel and Stata 14.2, and that bivariate analysis used Student t-tests and one-way ANOVA. The Table 2 column headers label the continuous-variable statistics as Pearson correlations. The Methods do not name the correlation test separately. The precheck reported one supplement file and an editorial data-deposit DOI. Neither was opened, and no number in this report comes from them.

Only printed values were used. Every derived value below was computed from printed numbers with rounding bounds. No figure values were used.

## Audited Claims & Verbatim Quotes

Five printed statistics were selected for deterministic recomputation.

1. Table 2, age and capability: r = -0.11 with printed p = 0.20.
2. Results, distress and capability: "r = -0.59, P < 0.001".
3. Results, unhelpful thoughts and capability: "r = -0.42, P < 0.001".
4. Results, distress and pain intensity: "(r = 0.63, P < 0.001)".
5. Table 1, gender counts: "Women 48% (65) Men 50% (68) Another gender identity 1% (1) Prefer not to answer 1% (1)".

The Methods sentence "For bivariate analysis, we used a Student T-test for dichotomous variables and one-way analysis of variance (ANOVA) for other categorical variables" is cited as the analysis description for the correlation checks, with the table header as the source of the test name.

## Deterministic Forensic Verification

Five checks were counted toward the verdict (see `proof.json`). Recomputed p values use a two-tailed t test on r with df = n - 2 = 133, where n = 135.

- chk-1, age and capability. Printed r = -0.11 gives t = -1.276 and p = 0.204, which rounds to the printed 0.20. The rounding interval of r, from -0.115 to -0.105, gives p between 0.184 and 0.226, which also contains 0.20. The check reproduces.
- chk-2, distress and capability. Printed r = -0.59 gives t = -8.43 and p = 5.1 x 10^-14, which is below the printed bound of 0.001. The check reproduces.
- chk-3, unhelpful thoughts and capability. Printed r = -0.42 gives t = -5.34 and p = 4.0 x 10^-7, below 0.001. The check reproduces.
- chk-4, distress and pain intensity. Printed r = 0.63 gives t = 9.36 and p = 2.7 x 10^-16, below 0.001. The check reproduces.
- chk-5, gender counts in Table 1. The four printed categories sum to 65 + 68 + 1 + 1 = 135, which equals the stated sample. Recomputed percentages are 65/135 = 48.1 percent (printed 48), 68/135 = 50.4 percent (printed 50), and 1/135 = 0.7 percent (printed 1), so the printed percentages reproduce.

Checks that were computed and agree within rounding, not counted as separate checks:

- Identification and capability, r = 0.12 with printed p = 0.16. The recomputed p at the printed r is 0.166. The rounding interval of r gives p between 0.149 and 0.184, which contains 0.16.
- Age and pain intensity, r = -0.04 with printed p = 0.67. At the printed r the recomputed p is 0.645. The rounding interval of r gives p between 0.604 and 0.687, which contains 0.67.
- Identification and pain intensity, r = -0.04 with printed p = 0.67, is the same pattern as the row above.

Discrepancies seen and not counted:

- Table 1 percentages in three rows. The printed counts sum to 135 in every row, but three two-category rows have printed percentages that differ from the counts at N = 135. Language is printed as 111 (81%) and 24 (19%), but the counts give 82.2% and 17.8%. Anatomical location is printed as 47 (34%), 84 (63%), and 4 (3%), but the counts give 34.8%, 62.2%, and 3.0%. Athlete status is printed as 72 (54%) and 63 (46%), but the counts give 53.3% and 46.7%. In each row, shifting one respondent between the two categories reproduces every printed percentage: 110 and 25, 46 and 85, and 73 and 62 respectively. This pattern is what a single-respondent transcription difference would produce. It is an inference from the printed numbers, not a confirmed cause. The rows are listed here as single-cell discrepancies and were not counted. The caller should review them.
- Distress mean in Table 1. The Table 1 overall mean for feelings of distress is 7.5. Weighting the Table 3 group means (7.5, 6.3, 7.5, 8.6) by group sizes (36, 22, 36, 41) gives 7.64, with a rounding range of about 7.59 to 7.69. The printed 7.5 has a rounding bound up to 7.55, so the miss is about 0.04 points. This is below the 0.2-point threshold and was not counted.
- Table 2 group p values for gender, clinic, and similar rows were not recomputed. Several group means in those rows are printed to whole numbers, so the rounding bounds on the group t and F statistics are wide.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed p of 0.20 would fall outside its rounding interval only if the recomputed p were below 0.195 or at least 0.205. The recomputed p of 0.204 lies inside. For the three p-below-0.001 checks, the printed bound is met for any absolute r above about 0.28 at n = 135 (the threshold from the two-tailed critical t of 3.37 at df 133). All printed r values exceed that threshold, so these checks are not sensitive to rounding of r.

For chk-5, a printed gender count would need to differ from the recomputed value by one or more respondents to change the printed percentage at the rounding level. The printed counts reconcile exactly to 135, so no counterfactual count is needed.

For the three Table 1 percentage rows, the printed percentages reproduce at a count of 110 (for 81 percent), 46 and 85 (for 34 and 63 percent), or 73 and 62 (for 54 and 46 percent). These are the one-respondent shifts described above. They are a description of which counts would match, not a claim about which count is correct.

## Falsification Checks & Alternative Explanations

Correlation test. The Methods do not name the test used for continuous-variable correlations. The Table 2 header says Pearson correlation, and the recomputation assumes that. A Spearman coefficient on the 11-point ordinal pain scale would give different p values, which were not tested.

Ordinal outcome. Pain intensity is measured on an 11-point ordinal scale. The paper treats it as continuous in the bivariate analysis. The checks inherit that assumption and do not test it.

Sample size. The counted checks use n = 135, the stated sample. The Methods report an a priori power calculation based on 130 patients and a recruitment of 10 extra patients. The paper does not state how many cases entered each bivariate analysis. If pairwise deletion reduced n for some correlations, the p values would change. The counted correlations were tested only at n = 135.

Missing income data. A reviewer comment in the file notes 30 percent missing income. The paper states that "Prefer not to answer" was analyzed as a category. The counted checks do not use income.

The one-respondent pattern in Table 1 has at least two alternative explanations besides a transcription slip: the percentages could have been computed on a different subset that was later changed, or a category could have been recoded after the percentages were computed. The printed numbers alone do not distinguish these.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers five checks: four correlation significance tests from printed r and p values, and one Table 1 count-sum check for gender. These are substantive because each can fail on the printed numbers. The verdict does not cover the Table 2 group p values, the Table 3 ANOVA p values and cluster z-scores, the k-means procedure, the supplement file, the data deposit, or the raw data. The three Table 1 percentage rows and the Table 1 distress mean are listed as discrepancies. They were not counted, and the caller may decide differently. The verdict describes agreement between printed numbers under the stated analysis. It does not test whether the underlying data are correct.
