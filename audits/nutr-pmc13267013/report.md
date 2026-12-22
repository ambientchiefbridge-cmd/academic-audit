# Audit Report: Prescription opioid use and 12-month depression trajectories.

- Work ID: `nutr-pmc13267013`
- Track: `nutrition-epi`
- DOI: `10.1016/j.psychres.2026.117096`
- PMCID: `PMC13267013`
- Journal: Psychiatry research

## Target Work & Canonical Source Anchors

- `pmc_pmc13267013` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13267013&retmode=xml` (SHA-256: `dca1c4d1cd6ff48a333d30ab7190429985484f6a0340927a2af6bb79ff0eb4e1`)

The paper is a prospective cohort study of people starting a new period of prescription opioid use, recruited from two health care systems. Participants completed monthly PHQ-9 depression surveys over one year, and a growth mixture model (GMM) assigned each participant to one of three depression trajectories: moderate-stable (n = 189), severe-increase (n = 69) and low-decrease (n = 502). The analytic sample is 760 participants after removing those with missing baseline variables. The audited tables are Table 1 (baseline covariates, n = 760), Table 2 (class sizes and GMM estimates), Table 3 (baseline covariates by trajectory class), Table 4 (baseline covariates by daily opioid use, n = 247 without and n = 513 with daily use) and Table 5 (multinomial logistic regression odds ratios). The supplementary Appendix e-table 2 cited in the Results was not retrieved.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 4, sex and race by daily opioid use): "Table 4 Distribution of baseline covariates, by daily opioid use ( n = 760). Covariates No Daily Opioid ( n = 247) Daily Opioid ( n = 513) p-value ... Sex .009 Male 62 (25.1) 177 (34.5) Female 185 (74.9) 336 (65.5) Race .016 Non-White 87 (35.2) 137 (26.7) White 160 (64.8) 376 (73.3)".

Claim 2 (Table 3, sex and race by trajectory class): "Table 3 Distribution of covariates by within each PHQ-9 depression trajectory ( n = 760). Baseline variable Class 1 ( n = 189) ... Class 2 ( n = 69) ... Class 3 ( n = 502) ... Sex .082 Male 48 (25.4) 20 (29.0) 171 (34.1) Female 141 (74.6) 49 (71.0) 331 (65.9) Race .141 Non-White 45 (23.8) 21 (30.4) 158 (31.5) White 144 (76.2) 48 (69.6) 344 (68.5)".

Claim 3 (Table 1 totals used as row totals): "Table 1 Distribution of baseline covariates ( n = 760). ... Overall ( n = 760) ... Sex Male 239 (31.5) Female 521 (68.5) Race Non-White 224 (29.5) White 536 (70.5)".

Claim 4 (Methods, test used for the bivariate comparisons): "Bivariate analyses comparing distributions of baseline variables by depression trajectories and by daily opioid use used chi-square tests, t -tests, ANOVA, and negative binomial regression (for pain site count)."

## Deterministic Forensic Verification

I ran 4 checks and sealed 4. Each is a `contingency` check on one sex or race block. The four blocks are the sex and race rows of Table 3 (by trajectory class) and Table 4 (by daily opioid use). Each check tests the printed cell counts against the printed row totals (from Table 1), the printed column totals (the group sizes in the table headers), the printed percentages, and the printed p-value.

Chk-1 (Table 4, sex): the 2 x 2 table is Male 62 and 177, Female 185 and 336. Row sums are 239 and 521, matching Table 1. Column sums are 247 and 513, matching the headers. Four printed percentages reproduce at one decimal. The uncorrected Pearson chi-square p-value is 0.00893, printed as .009. The Yates-corrected (0.01137) and Fisher exact (0.00968) variants do not round to .009, so the printed value matches only the uncorrected test.

Chk-2 (Table 4, race): Non-White 87 and 137, White 160 and 376. Row sums 224 and 536 match Table 1. Column sums match the headers. Four percentages reproduce. Uncorrected chi-square p = 0.01586, printed as .016. The corrected (0.01996) and Fisher (0.01747) variants do not match.

Chk-3 (Table 3, sex): Male 48, 20 and 171; Female 141, 49 and 331. Row sums 239 and 521 match Table 1. Column sums 189, 69 and 502 match the class headers. Six percentages reproduce. Uncorrected chi-square p = 0.08219 (df = 2), printed as .082.

Chk-4 (Table 3, race): Non-White 45, 21 and 158; White 144, 48 and 344. Row sums 224 and 536 match Table 1, and column sums match the class headers. Six percentages reproduce. Uncorrected chi-square p = 0.14127 (df = 2), printed as .141.

Rows run: 4. Rows sealed: 4. Rows that missed: none among the sealed checks.

Derived versus printed values: all counts, denominators, p-values and percentages are printed. The row totals 239, 521, 224 and 536 are printed in Table 1 and were used as the row totals for Tables 3 and 4. The chi-square statistics and exact p-value variants were computed by me and are not printed in the paper. The paper does not name the specific chi-square variant; the printed p-values match only the uncorrected Pearson form, so that form was used and stated in the check parameters.

Sibling variables: the rule on conservation checks requires that each sibling split of the same table be run too. In Tables 3 and 4 the two binary blocks are sex and race, and both were run in each table. I also recomputed every row-sum reconciliation between Tables 3 and 4 and the Table 1 totals (26 rows in Table 3, each with three class cells, and 25 rows in Table 4, each with two cells). Each count reconciles exactly with the Table 1 count for that variable. These row sums are not sealed as separate checks.

Items computed but not counted (ten cells in total; none is a finding, and each misses its rounding range by less than 0.03 point):

- Table 1, Male: 239/760 = 31.447, printed 31.5, outside the 31.45 to 31.55 range by 0.003.
- Table 1, Female: 521/760 = 68.553, printed 68.5, outside the 68.45 to 68.55 range by 0.003.
- Table 1, Gabapentin: 315/760 = 41.447, printed 41.5, outside by 0.003.
- Table 1, GAD4 positive: 163/760 = 21.447, printed 21.5, outside by 0.003.
- Table 3, Fibromyalgia (class 2): 5/69 = 7.246, printed 7.3, outside the 7.25 bound by 0.004.
- Table 3, Benzodiazepines (class 1): 67/189 = 35.450 (35.4497), printed 35.5, outside the 35.45 bound by 0.0003.
- Table 3, NSAID (class 3): 285/502 = 56.773, printed 56.7, outside the 56.75 bound by 0.023.
- Table 3, PODS5 positive (class 3): 68/502 = 13.546, printed 13.6, outside the 13.55 bound by 0.004.
- Table 4, PODS5 positive (daily): 109/513 = 21.248, printed 21.3, outside the 21.25 bound by 0.002.
- Table 2, class 3 share: 502/760 = 66.053, printed 66.0, outside the 66.05 bound by 0.003. The printed class shares 24.9 and 9.1 reproduce.

All other printed percentages in Table 1 (26 cells), Table 3 (26 rows of three class cells) and Table 4 (25 rows of two cells) reproduce within rounding. Other discrepancies seen but not counted are formatting issues only: a missing closing parenthesis in Table 3 (Musculoskeletal pain, class 3, "66.1" without the close bracket) and a missing closing parenthesis in Table 3 (Headache, class 3, "14.3"). Table 5 prints "1.11 –1.74" with a stray space before the dash.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sample structure that the four sealed checks test. The 760 analytic participants split into 247 without daily opioid use and 513 with daily use (Table 4), and into 189, 69 and 502 by trajectory class (Table 3). The sex and race breakdowns are tested against both splits.

Sensitivity to rounding: the kernel accepts a printed percentage when it lies within half a printed unit of the recomputed value. For one-decimal values the tolerance is 0.05 point. Each misses listed above lies outside that tolerance by less than 0.03 point, so under the kernel's rule each would be a candidate discrepancy only if the derived value differed from the printed value by more than two half-units (0.1 point). None comes close to that bound, so none is counted as a finding. No counterfactual value was needed to make a sealed check reproduce. A p-value check would change only if the chi-square variant changed, and the uncorrected variant is the only one that matches the printed values.

No figure was read for values in this audit. All numbers come from JATS table text or the article text.

## Falsification Checks & Alternative Explanations

The most plausible benign explanation for the counts reproducing is that the tables were built from one analytic sample of 760 with consistent subgroup membership, which is what the paper describes after its complete-case step. A second explanation for the small percentage misses is that the authors truncated or rounded from unrounded counts in a different way. The misses are all within 0.03 point of the rounding bound and sit on different rows and columns, so no single systematic rule explains them, and none changes any p-value decision.

The paper states in its methods that bivariate comparisons used chi-square tests, t-tests, ANOVA and negative binomial regression, and it does not state which chi-square variant was used. The checks in this audit assume the uncorrected Pearson form, which is the only variant whose rounded value matches each printed p-value. Yates-corrected and Fisher variants do not reproduce the printed values for the same tables, so the choice matters for the verdict only as a consistency check.

An alternative is that the p-values were computed on a different unit of analysis (for example, cluster or repeated-measures) that the paper does not describe. The printed p-values reproduce from simple counts, so this alternative is not needed to explain them.

The GMM classes, the multinomial odds ratios and the Table 1 percentages were not used in any sealed check. Their absence from the verdict is a scope decision, not an assertion that they are wrong.

## Limitations & Scope of Verdict

This verdict covers four deterministic checks on printed counts, row and column totals, percentages and p-values in the sex and race blocks of Tables 3 and 4, plus the row-sum reconciliation of those blocks with Table 1. It does not validate the GMM trajectory model, the choice of number of classes, the multinomial regression, the Table 2 estimates, the abstract, or the causal interpretation of the association between opioid use and depression. None of these was recomputed from patient-level data, which was not available.

The supplementary table cited in the Results (Appendix e-table 2) was not retrieved, so the response-bias comparison it reports was not checked. The verdict is limited to the internal arithmetic consistency of the printed values and says nothing about the paper's other claims.
