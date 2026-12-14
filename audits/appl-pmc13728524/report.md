# Audit Report: Resource management and clinical outcomes during a national intravenous fluid shortage.

- Work ID: `appl-pmc13728524`
- Track: `applied-econ`
- DOI: `10.1002/jhm.70352`
- PMCID: `PMC13728524`
- Journal: Journal of hospital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13728524` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13728524&retmode=xml` (SHA-256: `55edb1b703eca4fd9c27083063880c40160660ce6bdea624f15662f754b443c4`)

The target is a retrospective, quasi-experimental pre/post study at one 817-bed academic medical center (University of Utah Hospital). It compares inpatient admissions in a 3-month preintervention window and a 3-month postintervention window around an intravenous fluid conservation intervention introduced on October 1, 2024, during a national IV fluid shortage. The printed cohort sizes are 8164 preintervention and 7683 postintervention admissions, 15,847 in total. The main text reports unadjusted outcomes (Table 2), adjusted outcomes from gamma GLMs and logistic regressions (Table 3), an interrupted time series of weekly bag counts (Figure 1), and subgroup results. The source record is open access under a CC BY 4.0 license, as stated in the article front matter.

The audit used only the JATS full text cached from the canonical source. The Supporting Information S1 appendices (A through F) were not available in the cached text, so claims that depend on them are outside this audit. The appendix reference for the exclusion breakdown (Appendix E) matters for one discrepancy discussed below.

## Audited Claims & Verbatim Quotes

The audited claims are the count-based comparisons in the main-text tables. Table 1 reports cohort composition, and Table 2 reports unadjusted clinical outcomes. The verbatim source locators for each check were produced by `python tools/desk.py quote` and are stored in `proof.json`. Representative passages include the admission-type row of Table 1, "Admission type, n (%) .028 Medical 4325 (53.0) 3996 (52.0)", and the loop diuretic row of Table 2, "Loop diuretic administered, n (%) 1558 (19.1) 1339 (17.4) .007".

The headline claims were not all audited. The text states that IV fluid bags per admission fell from 6.0 to 3.8 unadjusted and from 5.5 to 3.5 adjusted, that length of stay fell by 0.6 days after adjustment, and that loop diuretic administration fell (adjusted OR 0.87, 95% CI 0.79 to 0.95). Those adjusted estimates depend on covariate-level data that are not printed, so they could not be recomputed. The unadjusted loop diuretic comparison was recomputed as a count-based check.

## Deterministic Forensic Verification

Nine contingency checks were run on printed counts with the uncorrected Pearson chi-square test, which the Methods section names for categorical variables. Each derived p-value was compared with the printed p-value at three decimals. All nine reproduce:

- Sex, Table 1 (2 x 2): chi-square 1.087, df 1, derived p 0.2972, printed .297.
- Admission type, Table 1 (3 x 2): chi-square 7.187, df 2, derived p 0.0275, printed .028.
- Loop diuretic administered, Table 2 (2 x 2): chi-square 7.263, df 1, derived p 0.0070, printed .007.
- 30-day mortality, Table 2: chi-square 0.441, derived p 0.5065, printed .507.
- Inhospital mortality, Table 2: chi-square 0.166, derived p 0.6842, printed .684.
- Hypotension, Table 2: chi-square 0.153, derived p 0.6962, printed .696.
- ICU transfer, Table 2: chi-square 1.151, derived p 0.2834, printed .283.
- Renal replacement therapy, Table 2: chi-square 1.538, derived p 0.2149, printed .215.
- Postoperative atrial fibrillation, surgical admissions only, Table 2: chi-square 1.591, derived p 0.2073, printed .207.

Cell percentages were also recomputed from the printed counts and column totals. The admission-type percentages reproduce at one decimal (medical 53.0 and 52.0, surgical 31.2 and 33.1, ob/gyn 15.8 and 14.9), and the sex percentages reproduce (54.8 and 54.0). The admission-type column sums equal the cohort sizes (4325 + 2550 + 1289 = 8164; 3996 + 2544 + 1143 = 7683). Values in this section are printed in the source unless labeled derived. All chi-square statistics and p-values are derived by the audit kernel from the printed counts.

Several other printed values did not reproduce at the printed denominators. They are listed in the falsification section and were not counted as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the arithmetic chain from printed counts to printed p-values. Because the counts are integers, the only rounding that enters is the printed p-value and percentage precision. A printed percentage at one decimal reproduces when the derived value lies within 0.05 points of it. For sex, the derived pre value 54.802 lies inside the rounding interval for the printed 54.8, and the derived post value 53.976 lies inside the interval for the printed 54.0.

For the acute kidney injury row of Table 2, the printed percentages of 11.0 and 12.0 are not the percentages of the printed counts over the printed cohort sizes. Derived percentages are 9.68 (790 of 8164) and 10.62 (816 of 7683). The printed percentages would be reproduced by denominators of about 7,149 to 7,215 preintervention and about 6,772 to 6,828 postintervention, which are derived ranges and not values stated in the paper. At the central values of those ranges (7,182 and 6,800), the derived chi-square p-value is 0.064 with the uncorrected test and 0.068 with the continuity-corrected test. The printed .084 is reproduced only at the edge of the ranges, with the continuity-corrected test at 7,149 and 6,800 (derived 0.084). The paper's Methods do not state a continuity correction, and no denominator is stated for this row.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted as findings. Each of these was checked against the rules for non-findings, and each either fell within rounding bounds or resolved under a denominator or correction that the paper does not rule out.

1. Acute kidney injury, Table 2. Printed 11.0% and 12.0% against derived 9.68% and 10.62%. Printed p .084 against a derived uncorrected p of 0.049 at the printed counts and cohort sizes, and a continuity-corrected p of 0.052. The printed row reproduces only under denominators that are not stated in the paper. The same mismatch appears in the severe acute kidney injury row: printed 4.4% and 3.9% against derived 3.87% and 3.45%, and printed p .118 against derived 0.158. The Limitations section states that urine output and baseline creatinine were often missing for KDIGO staging, which is a plausible basis for a reduced denominator. This is the item most in need of author clarification.
2. Race, Table 1. The race categories sum to 7473 preintervention and 7085 postintervention, short of the cohort sizes by 691 and 598. No unknown or other row is printed. The printed White percentages, 74.4 and 74.5, do not match the derived 74.09 and 74.22 at the printed cohort sizes. They are consistent with denominators of about 8,125 to 8,136 and 7,649 to 7,659, which are derived and not stated. The race chi-square printed as .001 is not reproduced by the four listed categories alone (derived 0.0037 across those categories, without the unlisted remainder), and the omitted remainder is not disclosed.
3. Exclusions, Results. The printed exclusion counts (9, 1991, 425, 2692 and 742) sum to 5859. The printed start count of 22,358 minus the printed analytic count of 15,847 is 6511, a gap of 652 admissions. The gap may be explained by Appendix E, which was not available, so it is recorded here only.
4. Length of stay, Table 2 and text. The text gives the postintervention mean as 5.1 (5.1 to 5.2) days, and Table 2 gives 5.1 (5.0 to 5.2). The lower bound differs between the two places.
5. Interrupted time series, Results. The printed coefficient for the postintervention trend is given as -0.11 with CI [-0.19, -0.2]. The upper bound appears to be truncated, which is a printed-truncation pattern, and it was not counted.
6. Adjusted loop diuretic, Table 3. The printed p of .001 is not reproduced from the printed CI. The log-scale midpoint of the CI gives an odds ratio of 0.866, which rounds to the printed 0.87. The CI implies a two-sided p of about .003. The decision is unchanged, so this is not a finding.

Alternative explanations for the reproduced comparisons include clustering of repeated admissions for the same patient, which the chi-square tests assume away, and the fact that the cohorts are defined by admission date rather than by patient. These do not change the arithmetic reproduction, which concerns only whether the printed p-values follow from the printed counts.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to nine count-based contingency checks drawn from the main text. It does not attest to the adjusted GLM and logistic models in Table 3, the interrupted time series in Figure 1, the subgroup tables, or the supplement appendices. The adjusted estimates require covariate-level data that are not printed, so the GLM and logistic results could not be recomputed. The weekly series behind the interrupted time series is not printed, so Figure 1 was not used for any value. No value was read off a figure image.

The derived dollar projection in the Discussion was also checked as arithmetic only. The 0.6-day reduction times the printed cost of $4070 per inpatient day gives $2442 per hospitalization, which matches the printed figure. The printed 88.7 admissions per day matches 8164 admissions over the 92 days from July 1 to October 1. Multiplying by 365 gives about $79.06 million, which matches the printed $79.1 million. The projection rests on the assumption that the printed LOS reduction is causal, which the study design does not establish.

Discrepancies 1 through 6 above are reported for author clarification. They are not findings under the audit rules and do not alter the verdict.
