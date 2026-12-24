# Audit Report: Time to dementia diagnosis by race: A retrospective cohort study.

- Work ID: `nutr-pmc9669160`
- Track: `nutrition-epi`
- DOI: `10.1111/jgs.18078`
- PMCID: `PMC9669160`
- Journal: Journal of the American Geriatrics Society

## Target Work & Canonical Source Anchors

- `pmc_pmc9669160` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9669160&retmode=xml` (SHA-256: `382dc003dc73722414d9f383b1da35b4c661657a90548bdf11d1b63246d7e7f6`)

The audited work is a retrospective cohort study of older adults with a new onset of dementia, drawn from Health and Retirement Study respondents linked to Medicare fee-for-service claims. The paper reports a final sample of 3435 respondents, 2846 non-Hispanic White and 589 non-Hispanic Black. The outcome is a clinical ADRD diagnosis within 36 months of estimated onset, analysed with Cox proportional hazards models. The audit used only the JATS full text in the cache. The supplement (Table S1) is not in the cached text and was not audited. No figure image values were used.

## Audited Claims & Verbatim Quotes

The Table 1 and Table 2 rows below were extracted with `desk.py quote` and are the only quoted material used in the checks.

- Sample definition: "After restricting to White and Black individuals with complete data, our final sample consisted of 3435 HRS respondents."
- Income category, Table 1: "Poor/near poor (quartile 1) 566 (19.9) 269 (46.0)"
- Caregiving hours, Table 1: "Caregiving hours, No. (%) 0.06 None 1577 (55.4) 314 (55.3)"
- Table 2, unadjusted row: "Unadjusted 0.73 (0.61, 0.88)"
- Table 2, education row: "Level of education c 0.79 (0.66, 0.96)"

The paper's Table 1 footnote states that a t-test compared means and a chi-squared test compared proportions. That footnote is the methods quote for the Table 1 checks. The Table 2 checks use the Methods sentence that coefficients were exponentiated to express associations as hazards ratios.

## Deterministic Forensic Verification

Rows run: 20 kernel checks, and all 20 are sealed; verify reports ok true with verdict FINDING_CONFIRMED. Fourteen are `contingency` checks on Table 1 (one per categorical variable, with the two race groups as rows) and six are `table_ratio_and_subgroup` log-ratio midpoint checks on the six rows of Table 2. Rows sealed: 20 of 20.

Each Table 1 check reconciles the printed counts to the printed row totals (2846 and 589), recomputes every printed percentage against the exact value under half-up and half-even rounding, and compares the printed p value with recomputed chi-square values. Derived no-condition counts for the yes/no rows were obtained by subtraction from the printed totals; they are not printed and are labelled as derived.

Sibling-variable results. Every categorical variable in Table 1 was run. Counts sum to the printed totals in all of them. Percentage failures were found in three variables:

1. Age category, White 85 or older: printed 44.0; recomputed 1254/2846 = 44.0618, which rounds to 44.1 (miss of 0.0618 against a 0.05 tolerance). Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 3.
2. Income category, Black quartile 1: printed 46.0; recomputed 269/589 = 45.6706, which rounds to 45.7 (miss of 0.33 points). Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 2.
3. Caregiving hours, Black "None": printed 55.3; recomputed 314/589 = 53.3107, which rounds to 53.3 (miss of 2.0 points). White "High (14 or more hours)": printed 23.1; recomputed 656/2846 = 23.04989, which rounds to 23.0 (miss of 0.0501 against a 0.05 tolerance). The check carries both cells and is set at tier 2 on the strength of the Black cell.

Eleven contingency checks reproduce with no failing cell: sex, ADRD diagnosis, education, marital status, hypertension, mental health, diabetes, respiratory illness, cardiovascular diagnosis, stroke and cancer. All printed p values for these rows reproduce at their printed decimals.

Table 2 log-ratio checks. Each printed hazard ratio lies within its printed 95% interval, and the geometric midpoint of the printed bounds is within rounding of the printed ratio for five rows (0.7327 for 0.73, 0.7428 for 0.74, 0.7673 for 0.77, 0.8103 for 0.81 and 0.8144 for 0.81). The education row is 0.79 with interval 0.66 to 0.96, whose geometric midpoint from the printed bounds is 0.7960 (derived). Because each printed bound may lie up to 0.005 from its rounded value, the midpoint can range from 0.7909 to 0.8011, so 0.79 lies inside the rounding tolerance. That row is recorded as reproduced.

Mean age (Table 1, not sealed). A Welch t-test from the printed means, standard deviations and sizes gives t = 8.92 and p < 0.001, consistent with the printed value. This was computed by hand from printed summary statistics and was not sealed as a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four cells that miss are the only failing kernel values. For each, the printed percentage determines a count range given the printed denominator. White 85 or older: a count of 1251, 1252 or 1253 would print as 44.0, while the printed count 1254 prints as 44.1. Black quartile 1: the printed 46.0 corresponds only to a count of 271 (271/589 = 46.0102), while the printed count 269 is consistent with the printed row total of 589. Black "None" caregiving: the printed 55.3 corresponds only to a count of 326 (326/589 = 55.3478), while the printed count 314 is consistent with the printed row total and the other two counts. White "High" caregiving: a count of 657 or 658 would print as 23.1, while the printed count 656 prints as 23.0.

Against a one-decimal half-unit tolerance of 0.05, all four cells miss, although the White 85 or older cell (0.0618), the White High caregiving cell (0.0501) and the Black income cell (0.33) miss by different amounts. The Black caregiving miss of 2.0 points is not a rounding effect. Changing the second digit of the printed 55.3 to 3 gives 53.3, which closes the Black caregiving column: 53.3 + 19.2 + 27.5 = 100.0, whereas the printed values sum to 102.0. The Black income column with the printed 46.0 sums to 100.3; with 45.7 it sums to 100.0.

## Falsification Checks & Alternative Explanations

Benign alternative 1, largest-remainder rounding. A rounding scheme that forces each column to total exactly 100.0 reproduces the printed White 85 or older value (44.0) and the printed White "High" caregiving value (23.1). It does not reproduce the Black income value (46.0) or the Black caregiving value (55.3), which would need counts that the printed totals rule out. The paper does not state a rounding scheme. This alternative is recorded as an assumption; it does not clear the two cells, because the rule for clearing a check admits only differences inside the kernel's half-unit tolerance.

Benign alternative 2, a different denominator. Of the 54 printed percentages entered in the checks, the 50 that are not among the four misses reproduce with the 2846 and 589 totals, so no alternative denominator is needed to explain the rest; no alternative denominator was found that explains the four misses.

Benign alternative 3, derived complement counts. For the yes/no rows, the complement counts used in the checks are derived by subtraction. The yes-count percentages reproduce without the complement counts; the complement counts enter only the chi-square p comparisons, and no finding depends on them.

Test choice. The paper does not name the test used for Table 1 p values. The checks use the uncorrected Pearson chi-square (test_method chi2_uncorrected). For each two-by-two table, the Yates-corrected and Fisher p values also match the printed p at its printed decimals (for example, sex: 0.217 and 0.207 against printed 0.2; cardiovascular: 0.00084 against printed <0.01), so the test choice does not change any printed decision.

Missing data. The Methods state that the analysis was restricted to individuals with complete data, and no table footnote addresses missing values. Because the printed totals 2846 and 589 sum to the stated sample of 3435, the stated restriction is consistent with the Table 1 denominators.

Unavailable material. The Results text states that demographics, income and education together reduce the unadjusted ratio from 0.73 to 0.79 and cites Table S1 for it. The Results text also gives full-model hazard ratios for female sex (1.20) and for high school or less education (0.65), which are not printed in Table 2. Table S1 is not in the cached text, so none of these statements were checked.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on four printed percentage cells in Table 1 that do not reproduce from the printed counts. None of the four cells is a hazard ratio, and none is used in a Table 2 check. One of them, the 46.0% for Black participants in the lowest income quartile, is repeated in the Results text; the recomputed 45.7% leaves the contrast with the 19.9% for White participants in place. No printed value in Table 2 failed a kernel check.

The audit cannot recompute the Cox models. The individual-level data are not public, and the hazard ratios have no printed standard errors or p values, so only the interval-midpoint consistency could be tested. Table S1, the figures and the supplementary materials were not audited. The Welch t-test for mean age was computed by hand and not sealed. The verdict does not address the validity of the HRS-Medicare linkage, the onset estimation method, or the modelling choices, which are outside a deterministic recomputation.
