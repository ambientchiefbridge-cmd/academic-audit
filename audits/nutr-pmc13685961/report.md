# Audit Report: Lipoprotein(a) in Disaggregated South Asian Groups: An Analysis of MASALA and the UK Biobank.

- Work ID: `nutr-pmc13685961`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jacadv.2026.103329`
- PMCID: `PMC13685961`
- Journal: JACC Advances

## Target Work & Canonical Source Anchors

The audited article reports lipoprotein(a) [Lp(a)] levels across disaggregated South Asian groups in two cohorts. The Meditators of Atherosclerosis in South Asians Living in America (MASALA) cohort supplies Table 1 with 2,073 participants in country-of-origin columns, and Table 2 with regression estimates for nongenetic factors. The UK Biobank (UKB) supplies Table 1 with 6,845 participants born in a South Asian country and 6,453 self-identified participants, and Cox models for incident myocardial infarction (MI), ischemic stroke, cardiovascular death, and a composite ASCVD outcome.

The canonical source is the PMC JATS XML listed below. The audit used the cached copy. Precheck found two tables, three figures, one supplement file, no registered trial identifiers, and no linked code repositories. The reference-integrity lookup returned an HTTP 429 response and was not used.

- `pmc_pmc13685961` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13685961&retmode=xml` (SHA-256: `4c3ab10411ef7cbf92e631c475f613d56bdb09a8927a92e55ccd71c969f792fe`)

Every value below is labelled as printed (in the paper), derived (computed here from printed values), or read from a figure. No value was read from a figure image. The Figure 1 hazard ratios were taken from the text.

## Audited Claims & Verbatim Quotes

Five claims were audited as counted checks. Each is tied to a verified source locator in `proof.json`, produced by `desk.py quote`.

1. MASALA sex distribution by country of origin (Table 1): printed chi-square P = 0.011 (check chk-1).
2. MASALA family history of myocardial infarction by Lp(a) above or below 50 mg/dL (Results text): printed P = 0.51 (check chk-2).
3. MASALA vegetarian diet coefficient (Table 2): printed beta 0.10, SE 0.05, 95% CI 0.002 to 0.20, P = 0.045 (check chk-3).
4. MASALA years in the United States coefficient (Table 2): printed beta -0.04, SE 0.02, 95% CI -0.07 to -0.006, P = 0.020 (check chk-4).
5. UKB myocardial infarction hazard ratio per standard deviation of Lp(a) (Results text): printed 1.14 (95% CI 0.99 to 1.31) (check chk-5).

A sixth row was examined and set aside: the UKB Table 1 row for Lp(a) of 125 nmol/L or more by country of birth, printed as 477 (9) for all participants, followed by 306 (9), 89 (7), 15 (7), 10 (8) and 57 (9) for India, Pakistan, Bangladesh, Nepal and Sri Lanka, with P = 0.329.

## Deterministic Forensic Verification

All five counted checks reproduced within rounding bounds, so the verdict is REPRODUCED_CLEAN.

Check chk-1 (contingency). Using the printed female counts by country (452 of 959, 280 of 524, 303 of 572, 5 of 18; stated subject N 2,073), the uncorrected chi-square is 11.18 on 3 degrees of freedom, with p = 0.0108. This rounds to the printed 0.011. The values are derived from printed counts.

Check chk-2 (contingency). The printed family-history counts (737 of 1,762 with Lp(a) below 50 mg/dL; 193 of 443 above) give chi-square 0.439 on 1 degree of freedom and p = 0.508, which rounds to the printed 0.51. Using 444 in place of 443 gives p = 0.531, so the printed value matches only the 443 figure. The methods do not name a test for this unadjusted comparison, so the chi-square choice is an inference from the baseline-comparison methods sentence.

Check chk-3 (regression consistency). Beta 0.10 with SE 0.05 gives a 95% interval of 0.002 to 0.198 and a two-sided P of 0.0455. Both match the printed interval and P after rounding.

Check chk-4 (regression consistency). Taking the rounded printed beta (-0.04) and SE (0.02) directly gives an interval of about -0.079 to -0.001, which does not match the printed interval. A grid search over unrounded values found pairs with beta between -0.0407 and -0.0353 and SE between 0.0150 and 0.0177 that reproduce the printed interval and round to the printed beta and SE. The row is therefore consistent within rounding bounds.

Check chk-5 (ratio midpoint). The geometric midpoint of the printed interval for 1.14 (0.99 to 1.31) is 1.139, which rounds to 1.14. The implied log-scale standard error is 0.071 and the implied two-sided P is about 0.069. The paper does not print this P value, so it is derived only.

UKB Lp(a) row (not counted). Over the printed full group sizes (4,158, 1,492, 259, 165, 771 and 6,845), the printed counts give 7.4, 6.0, 5.8, 6.1, 7.4 and 7.0 percent against printed values of 9, 7, 7, 8, 9 and 9, and a chi-square of 4.27 on 4 degrees of freedom (p = 0.370) against the printed P = 0.329. However, if each group's denominator is about 80 percent of its printed size (as would occur if roughly one in five participants lacked an Lp(a) measurement), all six printed percentages reproduce exactly. The Methods state that participants with available measures were included, and the table does not state the Lp(a) denominators. Because a benign missing-data explanation reproduces the percentages, and the true denominators needed to recompute P are not printed, this row is recorded as an unresolved discrepancy and not as a finding.

Other discrepancies noted but not counted. The Results text states 2,208 included MASALA participants and 2,077 born in South Asia, while the Table 1 header shows 2,073; the printed country percentages (46.3, 25.3, 27.6, 0.9) match a denominator of 2,073, not 2,077. The Lp(a) of 50 mg/dL or more group is 444 in one paragraph and 443 in another. The India family-history percentage (44.7) corresponds to a denominator of 957 or 958 rather than 959, and the Bangladesh value (27.2) to 569 or 570 rather than 572. These differences are consistent with missing data but the paper does not say so.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the five counted checks and the set-aside UKB row. For the clean checks, the sensitivity to rounding is small. A P value printed as 0.011 corresponds to a derived 0.0108, and a P value printed as 0.51 corresponds to 0.508 with 443 or 0.531 with 444. The two Table 2 intervals and the hazard-ratio midpoint are each consistent with rounding of the printed inputs.

For the UKB row, the denominators compatible with each printed integer percentage are 3,222 to 3,600 for India, 1,187 to 1,369 for Pakistan, 200 to 230 for Bangladesh, 118 to 133 for Nepal, 600 to 670 for Sri Lanka, and 5,022 to 5,611 overall. Expressed as fractions of the printed group sizes, these ranges overlap at about 0.80 to 0.81. Using a uniform 80 percent of each group reproduces every printed percentage, and the derived chi-square P under that assumption is about 0.36. The printed 0.329 would require group-specific missingness that the paper does not report, so the P value cannot be tested from the cached text.

## Falsification Checks & Alternative Explanations

For the UKB Lp(a) row, three explanations were considered: percentages computed over participants with a measured Lp(a), a different analysis or data cut, and a transcription error. The first is supported by the arithmetic above and by the methods statement that participants with available measures were included. Because this benign explanation fits the percentages and the denominators are not printed, the row does not meet the standard for a deterministic finding.

The clean checks were tested against the methods statements. The chi-square statement, the linear regression statement, and the Cox proportional hazards statement appear in the Statistical analysis section. The chi-square check for family history by Lp(a) relies on an inference, as noted above.

## Limitations & Scope of Verdict

This audit recomputes only values printed in the article: Table 1 counts and percentages, Table 2 estimates and intervals, and one hazard ratio from the text. Individual-level data were not available, so adjusted models, the unadjusted MASALA Lp(a) distributions, and the Lp(a) medians with interquartile ranges could not be reproduced. The supplement file found by precheck (Supplemental Tables 1 to 3 and Supplemental Figure 1) was not examined, and it may define the denominators that the UKB Lp(a) row requires.

The Figure 1 forest plot and the Central Illustration were not used for any value. The verdict is REPRODUCED_CLEAN on five checks and is limited to the internal arithmetic of the printed tables and text. The clean checks establish only that the printed counts, intervals, and P values are arithmetically consistent within rounding, not that the underlying analyses are correct.
