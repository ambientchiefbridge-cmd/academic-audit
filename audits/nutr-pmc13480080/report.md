# Audit Report: Exposure to bisphenols and phthalates and arterial stiffness in women of reproductive age: a New York City cohort analysis.

- Work ID: `nutr-pmc13480080`
- Track: `nutrition-epi`
- DOI: `10.1016/j.envint.2026.110420`
- PMCID: `PMC13480080`
- Journal: Environment International

## Target Work & Canonical Source Anchors

- `pmc_pmc13480080` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13480080&retmode=xml` (SHA-256: `cf7e54e1997a053e14183c4430a30e8587c1120193bcbb32064e49c21cdee4f6`)

The target is a cohort analysis from the New York University Children's Health and Environment Study (NYU CHES). It enrolled pregnant participants in New York City and reports 637 analyzed women. Each woman contributed averaged, log2-transformed, creatinine-standardized urinary concentrations of eight bisphenols and eleven retained phthalate metabolites grouped into four categories, taken from up to three prenatal spot urine samples. Outcomes were brachial artery distensibility (BrachD), carotid-femoral pulse wave velocity (cfPWV), and blood pressure at up to four postpartum visits. Associations were estimated with linear mixed-effects models. The article was published on 2026-07-14.

The canonical source is the PMC JATS XML anchor listed above. The cached source contains the main text and Tables 1 to 3. The supplementary material (Tables S1 to S7 and Figures S1 and S2) is not part of the cached source, so no supplementary value was checked. Figures 1 to 3 were not read numerically.

## Audited Claims & Verbatim Quotes

The audit covered the printed participant counts and percentages in Table 1, the sample split reported in the Methods, and the arithmetic of the printed 95% confidence intervals for the primary and secondary estimates. Representative verbatim passages used as source locators:

- Methods, sample split: "Of the 637 participants included in this analysis, 340 (53.38%) had urine samples at all three timepoints, 201 (31.55%) at two, and 96 (15.07%) at one."
- Table 1, race/ethnicity: "Maternal race/ethnicity Hispanic 370 (58.3%)"
- Table 1, missing-data footnote: "Maternal race/ ethnicity, 2 (0.3%)"
- Methods, missing data: "analyses were performed using complete cases."

Table 1 reports N = 637 in its title. Its footnote lists the declared missing counts used below: race/ethnicity 2, education 7, insurance type 2, delivery method 11, and breastfeeding duration 13. Child sex and parity have no declared missing counts.

## Deterministic Forensic Verification

Seven `supplement_conservation` checks (mode `denominator_conservation`) were run. Each compares the printed subgroup counts with the main-text N of 637 minus the declared missing or excluded count. Printed values are the counts, the N, and the missing counts. Derived values are the subgroup sums and the percentages recomputed from the counts.

- chk-1, race/ethnicity: 370 + 178 + 21 + 53 + 13 = 635 (derived). Declared missing 2 (printed). 637 - 2 = 635, which matches.
- chk-2, education: 242 + 73 + 36 + 126 + 153 = 630 (derived). Declared missing 7 (printed). 637 - 7 = 630, which matches.
- chk-3, insurance type: 372 + 263 = 635 (derived). Declared missing 2 (printed). Matches.
- chk-4, delivery method: 428 + 198 = 626 (derived). Declared missing 11 (printed). Matches.
- chk-5, breastfeeding duration: 25 + 208 + 391 = 624 (derived). Declared missing 13 (printed). Matches.
- chk-6, child sex: 339 + 298 = 637 (derived). No declared missing. Matches.
- chk-7, Methods sample split: 340 + 201 + 96 = 637 (derived). Matches the printed N.

Percentage reproduction was checked separately for all 33 printed percentage cells in Table 1. Each derived percentage was computed as count divided by the non-missing denominator (637 minus the declared missing count, or 637 where none is declared; for example, 370 / 635 = 58.268). Each derived value falls within the printed one-decimal rounding interval, which is the printed value plus or minus 0.05. The largest absolute difference between a derived and a printed percentage is 0.047 points (derived). All 33 cells reproduce.

Regression estimates are not counted as substantive checks. The cached text prints 95% confidence intervals but no standard errors, t statistics, or p values for the primary estimates. The printed point estimates lie at the midpoint of their printed intervals within rounding for the seven primary estimates (derived), but a symmetric Wald interval produces that pattern by construction and so carries little test value.

The overall verdict is REPRODUCED_CLEAN, with seven substantive verified checks. The verdict covers only the denominators and percentages listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed Table 1 percentages reproduce only when the declared missing counts are removed from the denominator. This is the mechanism the diagram shows. Taking the printed N of 637 as the denominator for the five rows with declared missing counts gives different values, and some of those values lie outside the printed rounding intervals.

For the race/ethnicity cell Hispanic (370), the derived value with a denominator of 637 is 58.085 (derived), which rounds to 58.1 and not to the printed 58.3. The distance from the printed value is 0.215 points (derived). The kernel flags a row when derived and printed values differ by more than 2 times the half-unit, which is 0.10 at one decimal. Under the 637 denominator this cell would flag. Under the declared denominator of 635 the derived value is 58.268 (derived), a distance of 0.032 points, which does not flag. Scanning integer denominators from 370 upward, 635 is the only denominator that gives 58.3 for this count.

Using the 637 denominator instead of the declared non-missing denominators, the following cells would flag (derived differences in points): education, cells 242, 73, 126, and 153 (differences of 0.409, 0.140, 0.220, and 0.281); insurance type, cells 372 and 263 (0.201 and 0.113); delivery method, cells 428 and 198 (1.210 and 0.517); breastfeeding duration, cells 208 and 391 (0.647 and 1.319). Under the declared denominators none of these cells flags. The sensitivity result is that the printed percentages are internally consistent with the declared missing counts, and not with the printed N alone.

The counterfactual for chk-7 is that the sample split reproduces only with the 637 denominator, which it does, so no alternative is needed there.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the percentages were computed on the full N of 637 and then rounded, with the subgroup sums left unreconciled. This is ruled out for the five rows with declared missing counts, because the 637 denominator produces the flags listed above.

Alternative explanation 2: the printed percentages came from a different denominator not disclosed in the paper. The only denominators that reproduce the printed values are the declared non-missing totals (635, 630, 635, 626, and 624). No undisclosed exclusion was needed.

Discrepancies seen but not counted, reported for the record:

- Secondary analysis, Results. The text reports a negative association between BPS and MAP, and between sum DEHP and MAP, at Visit 1. The printed point estimates are "0.55 mmHg" and "0.77 mmHg", both positive, while the printed 95% intervals are (-1.09, -0.02) and (-1.49, -0.06). Each printed point estimate lies outside its own interval (derived). The text's word "negative" and the interval signs agree with each other, so the positive printed sign is treated as a single-cell sign typo contradicted by the text. It is not counted.
- Table 3 visit counts. The Ns in Table 3 (554, 290, 96, and 22) sum to 962 (derived). Subtracting the printed missing counts gives 803 non-missing BrachD visits and 669 non-missing cfPWV visits (derived). The Results state 866 BrachD visits, 720 cfPWV visits, and "total visits, n = 1039". The definition of the Table 3 N values is not stated, so the difference is unresolved and not counted.
- Table 2. The mECPP row appears twice with identical printed values. This is whole-row duplication and is treated as a table copy-paste error. It is not counted.
- Visit windows. Methods give 11 to 23 months for the first follow-up visit. The Table 3 footnote gives 12 to 23 months. This is minor and not counted.
- Significance threshold. The Methods define a family-wise threshold of p < 0.01. The FWER-adjusted intervals include zero for the BPA and BrachD association (-0.01, 0.18), the BPS and MAP association (-1.13, 0.10), and the antiandrogenic grouping with DBP (-1.41, 0.16) and MAP (-1.50, 0.18). The Results and Abstract describe these associations as significant on the basis of the unadjusted 95% intervals. This is stated here only as a reporting fact. The significance decision is not a counted finding.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of Table 1 denominators and percentages, the Methods sample split, and the internal arithmetic of printed confidence intervals. It does not evaluate the statistical model, the choice of covariates, the effective-number-of-tests calculation, or the causal interpretation. The effective number of tests cannot be recomputed because the correlation matrix among exposures is not printed in the cached source.

Not checked: the supplementary tables and figures, the standard errors and p values behind the regression estimates, Table 2 values beyond their printing, and the Table 3 visit definitions. Figure values were not read from images. Table 1 medians with interquartile ranges are printed as a single number for cotinine and were not recomputed.

Any statement that a value was printed, derived, or read from a figure is given in the section where the value appears. The verdict is limited to the seven substantive checks and does not extend to the discrepancies listed under Falsification Checks.
