# Audit Report: Factors associated with serious psychological distress during the COVID-19 pandemic in Japan: a nationwide cross-sectional internet-based study.

- Work ID: `appl-pmc8260284`
- Track: `applied-econ`
- DOI: `10.1136/bmjopen-2021-051115`
- PMCID: `PMC8260284`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text of PMC8260284, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8260284&retmode=xml` (SHA-256 `c2bfa6035535fd01e75fa2e6e0d8afaba574b29fa9cdda7fb4c6ad017a987c7b`, source id `pmc_pmc8260284`). The study is a cross-sectional analysis of the Japan COVID-19 and Society Internet Survey (JACSIS), fielded between 25 August and 30 September 2020. The Methods report 28000 respondents, 2518 excluded for inattentive responding, and 25482 analysed. The outcome is serious psychological distress, defined as a Kessler 6 score of 13 or more, and the paper reports a weighted prevalence of 10.0%. The article has four tables. Table 1 gives weighted counts and percentages by sex. Table 2 gives adjusted odds ratios for the general population. Table 3 gives the same models stratified by sex. Table 4 gives models for respondents aged 15 to 29 years. All odds ratios are inverse-probability-weighted, and the footnotes state that all confidence intervals and p-values use a robust variance estimator.

## Audited Claims & Verbatim Quotes

The main claims concern the adjusted odds ratios for women (1.59, 95% CI 1.17 to 2.16, p=0.003), caregiving (5.48, 95% CI 3.51 to 8.56), domestic violence (5.72), and fear of COVID-19 (1.96), together with the stratified results in Table 3. The footnote quote used for the model-inference statement is: "All CIs and p values were based on the robust variance estimator to account for the inverse probability weighting." The Table 3 row for the state of emergency in men prints "SOE in response to COVID-19 1.23 (1.01 to 1.78) 0.08" in the canonical table text. The Table 1 counts for experiencing domestic violence print "2831 (11.1) 1669 (13.2) 1162 (9.1)" and for the state of emergency "11 041 (43.3) 5387 (42.5) 5654 (44.1)". The Methods sentence on weighting is: "we used inverse sampling probability weighting for all analyses." Each quote was extracted with the desk quote tool and anchored to its XPath.

## Deterministic Forensic Verification

Three kernel checks are counted. Check chk-2 (`table_ratio_and_subgroup`, log-ratio midpoint mode, women, ratio 1.59, bounds 1.17 and 2.16, reported p 0.003) reproduced clean. Check chk-3 (caregiving, ratio 5.48, bounds 3.51 and 8.56, reported p below 0.001) reproduced clean. Check chk-4 (`contingency`, domestic violence and state-of-emergency rows against the printed overall totals) reproduced clean.

Values printed in the source are the odds ratios, bounds, p-values, and counts quoted above. Values derived by this audit are the geometric midpoints 1.5897 and 5.4814 for chk-2 and chk-3, the Wald p-value 0.00303 for chk-2 (rounds to the printed 0.003), a Wald p-value far below 0.001 for chk-3, and the row sums 2831 and 11041 for chk-4. No value was read from a figure, and the paper has no figures.

One Table 3 entry was examined and recorded as an uncounted discrepancy: the men's state-of-emergency row, printed as "1.23 (1.01 to 1.78) 0.08". The geometric midpoint of the printed bounds is 1.3408 and the implied log-scale standard error is 0.1446, so the printed point lies 0.597 standard errors below the midpoint; a Wald p-value would be 0.042 at the midpoint and 0.152 at the printed point. Table 2 (general population) prints the same variable as "1.23 (0.98 to 1.56) 0.08". For that row the derived midpoint is 1.2364 and the Wald p-value at the printed point is 0.081, which rounds to the printed 0.08. The men's row therefore repeats the point estimate and p-value of the general-population row exactly, which is consistent with a transcription reading in which part of one row was carried into the other. The printed values do not establish which cells are intended, so this entry is not counted as a defect.

Arithmetic reconciliations were also run by hand and matched: 28000 minus 2518 equals 25482; 25482 divided by 28000 is 91.0%; 2556 cases divided by 25482 is 10.03%, which matches the printed 10.0%; and 1669 plus 1162 equals 2831. Several other sums differ from the printed totals by 1 to 3 counts, which the Table 1 footnote attributes to weighting and rounding. Those differences are recorded in the limitations and were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two counted odds-ratio checks, the printed bounds reproduce the printed point and p-value within rounding. The women's odds ratio gives a midpoint of 1.5897 and a Wald p of 0.00303, matching the printed 0.003. The caregiving odds ratio gives a midpoint of 5.4814, consistent with 5.48, and a p-value well below 0.001. Rounding the ratio and each bound by the half step of 0.005 does not change either conclusion, because neither row lies near the null or near a p-value boundary.

For the uncounted Table 3 men's state-of-emergency entry, two sensitivity cases were computed. If the upper bound were 1.50 instead of 1.78, the geometric midpoint would be 1.2309, matching the printed 1.23, but the Wald p-value would be 0.040, not 0.08. If the full row were the general-population values (0.98 to 1.56), the midpoint would be 1.2364 and the Wald p-value at the point 0.081, matching both printed point and p-value. The second case shows that the printed point and p-value are internally consistent with the Table 2 interval, which supports a transcription reading for the Table 3 cell. Neither case is confirmed by the source.

Two further discrepancies were recorded and not counted. The women aged 15 to 29 years total is 2295 in the text but 2296 in Table 1, a difference of one count. The Table 4 heading describes respondents aged 15 to 29 years without a sex restriction, while the text describes women aged 15 to 29 years, and sex does not appear as a term in the Table 4 model. Neither difference changes a printed odds ratio.

## Falsification Checks & Alternative Explanations

Each counted check cites the footnote stating that all intervals and p-values use the robust variance estimator, which gives symmetric intervals on the log scale, so the midpoint test applies. An odds ratio near 1 with a p-value near 0.05 is sensitive to rounding, and the women's row is not in that region because its p-value is 0.003. The caregiving row is far from the null. The contingency check would fail if the printed overall totals were inconsistent with the stratified counts, and both rows sum exactly.

For the uncounted Table 3 entry, the alternatives considered were an asymmetric interval method (none is disclosed, and the footnote names the robust variance estimator), rounding (widening each printed value by 0.005 still leaves the point outside the midpoint range), and a transcription error. The match of the printed point and p-value to the Table 2 general-population row makes a transcription error a plausible benign explanation, so the entry does not meet the standard for a counted defect. The audit did not test the sensitivity of the models to the choice of covariates.

## Limitations & Scope of Verdict

This audit used only the JATS XML canonical text of PMC8260284 and its four tables. The supplementary Methods A1 to A4, Supplementary Tables A1 to A3, and the reviewer comments were not retrieved, so the exclusion procedure, the questionnaire items, the propensity-score model and the occupational analysis were not examined. The JACSIS microdata were not available, so no weighted estimate, standard error or design-based p-value was recomputed from raw data. The reference distribution used for the robust variance estimator is not stated, so the printed p-values could not be reproduced exactly from the printed intervals; the counted checks are judged within rounding of Wald reconstructions, and the audit did not assess the substantive conclusions. The verdict is REPRODUCED_CLEAN on three checks. The Table 3 men's state-of-emergency entry is recorded as an uncounted discrepancy with a possible transcription reading; a correction or the authors' tables could resolve it. No figure images were used for any value in this report.
