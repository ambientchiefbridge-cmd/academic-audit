# Audit Report: Long-term use of immunosuppressive medicines and in-hospital COVID-19 outcomes: a retrospective cohort study using data from the National COVID Cohort Collaborative.

- Work ID: `nutr-pmc8592562`
- Track: `nutrition-epi`
- DOI: `10.1016/s2665-9913(21)00325-8`
- PMCID: `PMC8592562`
- Journal: The Lancet Rheumatology (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc8592562` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8592562&retmode=xml` (SHA-256 as recorded in the source snapshot of this bundle)

The target is a retrospective cohort study of 222,575 adults hospitalised with confirmed or suspected COVID-19 in the National COVID Cohort Collaborative (N3C) repository. Of these, 16,494 had long-term immunosuppression at admission and 206,081 did not. The primary outcome is invasive mechanical ventilation; the secondary outcome is in-hospital death. The analysis uses propensity-score matching (12,841 immunosuppressed and 29,386 non-immunosuppressed in the matched cohort) with doubly robust adjustment, Fine and Gray models for ventilation, and Cox models for death.

The canonical source is the JATS XML of the article. Table 1 gives baseline characteristics as counts and percentages, with group totals in the column headers. Table 2 gives counts and percentages of the two outcomes for the entire and matched cohorts, hazard ratios with 95% confidence intervals, and E-values. The appendix, the figures and the supplementary material were not retrieved, so no claim that depends on them is checked here.

## Audited Claims & Verbatim Quotes

The Findings state that among 222,575 adults, "16 494 (7%) patients had long-term immunosuppression". The Results give 14,740 (7%) people receiving invasive mechanical ventilation in the entire cohort and 21,801 (10%) deaths. In the matched cohort, immunosuppression is reported with "8% vs 9%; 0·89, 0·83–0·96" for ventilation and "14% vs 12%; 0·97, 0·91–1·02" for death. The Table 1 footnote states that "categorical variables as count (%)".

Table 1 prints the immunosuppressed group as 9,231 female and 7,263 male (sum 16,494), a race and ethnicity block with six rows that also sum to 16,494, and a body-mass index block with five rows including a missing category that sums to 16,494. Table 2 prints 1,520 (9%) and 2,334 (14%) for the entire immunosuppressed cohort (n = 16,494).

## Deterministic Forensic Verification

Four checks are sealed. Each is a contingency check on a single row of printed counts with the printed percentages, and each reproduces at the printed precision. The overall verdict is REPRODUCED_CLEAN, which requires at least two substantive verified checks and no failing check.

1. Sex, immunosuppressed group (Table 1). Counts 9,231 and 7,263; denominator bound as their sum, 16,494 (derived). Printed 56% and 44% reproduce (derived 55.97% and 44.03%).
2. Race and ethnicity, immunosuppressed group (Table 1). Six counts sum to 16,494 (derived). Printed percentages 2, 10, 23, 48, 1 and 16 reproduce at integer precision (derived 2.03, 10.14, 23.16, 48.44, 0.69 and 15.55).
3. Body-mass index, immunosuppressed group (Table 1). Five counts, including missing, sum to 16,494 (derived). Printed percentages 2, 18, 20, 35 and 25 reproduce (derived 1.99, 17.54, 20.00, 35.09 and 25.37).
4. Outcomes, entire immunosuppressed cohort (Table 2). Counts 1,520 and 2,334 against n = 16,494. Printed 9% and 14% reproduce (derived 9.22% and 14.15%).

Rows run and sealed. Contingency checks on Table 1 and Table 2: 4 run and sealed, all reproduce. Rows not sealed because a kernel check cannot bind them are listed in the inventory and below: the non-immunosuppressed column, the matched-cohort rows, and the hazard ratios. Those rows were recomputed by hand and reproduce within rounding, except as noted in the next section.

Count sums that were also verified and are not separately sealed: the entire-cohort ventilation count 14,740 equals 1,520 + 13,220 (derived), the entire-cohort death count 21,801 equals 2,334 + 19,467 (derived), and the male count 111,269 equals 7,263 + 104,006 (derived). The overall sex total 222,575 equals 16,494 + 206,081 (derived). The overall female count 111,306 (derived) and male count 111,269 (printed in the Findings) sum to 222,575.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed or reproduced value changes the paper's conclusions. The rows closest to a rounding limit are listed here, with the derived values that show how close they are.

- Matched death hazard ratio, 0.97 (0.91 to 1.02). The log-midpoint of the printed interval is 0.963 (derived). Rounding the interval endpoints to their half-units gives a range of about 0.956 to 0.968 for the midpoint (derived), which includes the printed 0.97. The reproduction is inside rounding, but near its upper edge.
- Female matched ventilation hazard ratio, 0.89 (0.81 to 0.99). The log-midpoint is 0.896 (derived). The rounding range is 0.8905 to about 0.8995 (derived), which includes 0.89. Inside rounding, near the edge.
- Female matched death hazard ratio, 0.95 (0.88 to 1.04). The log-midpoint is 0.956 (derived), with a rounding range of about 0.951 to 0.962 (derived). The printed 0.95 is inside the range only at its lower edge.
- E-values. The E-value for the matched ventilation estimate is 1.50, which reproduces from 1 / 0.89 (derived: 1.4963). For death it is 1.21, which reproduces from 1 / 0.97 (derived: 1.2094).

Weighted-mean check. The overall mean age is printed as 59 years. From the two group means (61 years for 16,494 and 59 years for 206,081), the weighted mean is 59.15 (derived), which rounds to 59. The overall share of men, 111,269 of 222,575, is 49.99% (derived), which rounds to the printed 50%.

Percentages in the Results that reproduce from the printed counts: 1,520 / 16,494 and 2,334 / 16,494 (above), 6,878 of 14,740 who had ventilation later died (derived 46.66%, printed 47%), and the cohort-level percentages for diabetes, pulmonary disease and renal disease (derived 22.76%, 16.52% and 13.38%, printed 23%, 17% and 13%).

## Falsification Checks & Alternative Explanations

For the Table 1 and Table 2 checks, the printed row totals are the group totals, and each row is a partition of its group. The alternative denominators the paper leaves open were considered. The Table 1 footnote states the categorical convention, so the printed percentages are counts over the printed group total. A different denominator would not reproduce the printed percentages: for example 9,231 over 16,494 gives 56%, while the non-immunosuppressed total would give 4.5%.

The matched subgroup sizes do not sum to the matched cohort. The male subgroup has 18,798 and the female subgroup 23,199 (printed), which sum to 41,997, against a matched cohort of 42,227 (printed as 12,841 + 29,386). The Methods state that propensity-score matching was repeated within each subgroup, so the subgroups are not a partition of the matched cohort. This is not treated as a finding.

The matched non-immunosuppressed group (29,386) is about 2.3 times the immunosuppressed matched group (12,841), while the Methods describe 4:1 matching without replacement with a calliper. The paper does not state how many controls were dropped by the calliper, so the ratio is not tested.

The abstract's phrase "solid organ transplant (26%)" among medication indications differs from the Results, which give "antimetabolite drugs (4288 [26%])" for the same 26%. Table 1 prints solid organ transplant recipients at 21% (3,423 of 16,494). These are different quantities: indication of medication versus patient characteristic. No numeric discrepancy was found, and the label is left unresolved.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 counts and percentages and the matching abstract and Results statements that restate them. It does not test the survival models, the propensity-score model, or the drug-class estimates, which are in the appendix and were not retrieved. The hazard ratios in Table 2 use middle-dot decimals, so they could not be bound to a kernel check and were compared by hand only, as described above.

Rows not sealed, with reasons:

- Non-immunosuppressed column of Table 1 and the matched-cohort and entire-cohort non-immunosuppressed rows of Table 2. Printed with space thousands separators (for example 102 075), which the binding gate does not parse. Hand recomputation reproduces them: 6,612 / 206,081 = 3.2% (printed 3%), 36,590 / 206,081 = 17.8% (printed 18%), 13,220 / 206,081 = 6.4% (printed 6%), 19,467 / 206,081 = 9.4% (printed 9%), 2,730 / 29,386 = 9.3% (printed 9%), 3,564 / 29,386 = 12.1% (printed 12%).
- Matched immunosuppressed row of Table 2 (1,089 of 12,841, 8.5% printed as 8%; 1,743 of 12,841, 13.6% printed as 14%). The denominator 12,841 is printed with a space and is not the sum of printed counts, so it was not bound. Hand recomputation reproduces both printed percentages; 1,089 / 12,841 = 8.48% rounds to 8%, and 1,743 / 12,841 = 13.57% rounds to 14%.
- Hazard ratios in Table 2. Middle-dot decimals, so they cannot be bound. Hand checks are described above.
- Results text values for diabetes, pulmonary disease, renal disease, rheumatological, antimetabolite and cancer medication groups. Three of these are printed with counts that reproduce, and the drug-class and rituximab hazard ratios are only in the appendix.

Rows run: 4 sealed (all reproduce); hand checks on about 15 further printed values (all reproduce within rounding). The verdict applies only to the printed values in the cached source.
